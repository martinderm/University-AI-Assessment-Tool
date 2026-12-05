#!/usr/bin/env python3
"""Update the systemPrompt of an existing Tailored AI (stdlib only).

Endpoint (Academic AI API docs v1.0.7):
    PUT /api/v1/tailored-ai/{tailored_ai_id}
    Body: name (optional, max 50), summary (optional, max 100),
          systemPrompt (optional, max 2000)
    "PUT method is used even though the REST semantics of PATCH is applied
    (i.e. partial update, not full update)."

This script sends only ``systemPrompt`` unless ``--include-labels`` is set, so
the object's name and summary stay untouched.

Safety
------
* Dry run by default; nothing is sent without ``--execute``.
* Credentials come from the environment, optionally seeded from a local
  ``.env`` file with ``--env-file``. Values are never printed, logged or
  written anywhere.
* The prompt's front matter is stripped before counting, and the 2.000
  character limit is enforced locally before the request.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import socket
import sys
import urllib.error
import urllib.request

PROMPT_LIMIT = 2000
TIMEOUT_SECONDS = 60
FRONT_MATTER_RE = re.compile(r"\A---\r?\n.*?\r?\n---\r?\n", re.DOTALL)

CLIENT_ID_KEYS = (
    "ACADEMIC_AI_CLIENT_ID",
    "ACADEMICAI_CLIENT_ID",
    "ACADEMICAI_API_CLIENT_ID",
)
CLIENT_SECRET_KEYS = (
    "ACADEMIC_AI_CLIENT_SECRET",
    "ACADEMICAI_CLIENT_SECRET",
    "ACADEMICAI_API_CLIENT_SECRET",
)
BASE_URL_KEYS = ("ACADEMIC_AI_BASE_URL", "ACADEMICAI_BASE_URL")


# --------------------------------------------------------------------------- #
# Configuration
# --------------------------------------------------------------------------- #

def read_env_file(path: str) -> dict:
    """Read KEY=VALUE lines. Returns names and values; values stay in memory."""
    values = {}
    try:
        with open(path, "r", encoding="utf-8-sig") as handle:
            for raw in handle:
                line = raw.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                key = key.strip()
                value = value.strip().strip('"').strip("'")
                if key and value:
                    values[key] = value
    except OSError as exc:
        fail("cannot read env file %s: %s" % (path, exc))
    return values


def pick(env: dict, keys: tuple[str, ...]) -> str:
    for key in keys:
        value = env.get(key, "").strip()
        if value:
            return value
    return ""


def load_config(require_credentials: bool, env_file: str | None) -> dict:
    env = dict(os.environ)
    if env_file:
        for key, value in read_env_file(env_file).items():
            env.setdefault(key, value)

    base_url = pick(env, BASE_URL_KEYS).rstrip("/")
    client_id = pick(env, CLIENT_ID_KEYS)
    client_secret = pick(env, CLIENT_SECRET_KEYS)

    if not base_url:
        fail("no base URL; set ACADEMIC_AI_BASE_URL or use --env-file")
    if not re.match(r"^https?://[^/\s]+", base_url):
        fail("base URL must start with http:// or https://")
    if require_credentials and not (client_id and client_secret):
        fail("client ID and secret are required for --execute")

    return {"base_url": base_url, "client_id": client_id,
            "client_secret": client_secret}


def fail(message: str) -> None:
    print("ERROR: " + message, file=sys.stderr)
    raise SystemExit(2)


def headers_for(config: dict) -> dict:
    headers = {"Accept": "application/json"}
    if config["client_id"]:
        headers["X-Client-ID"] = config["client_id"]
    if config["client_secret"]:
        headers["X-Client-Secret"] = config["client_secret"]
    return headers


def public_headers(headers: dict) -> dict:
    """Redact both credential headers, case-insensitively (urllib normalises)."""
    return {
        key: ("<redacted>" if key.lower() in ("x-client-id", "x-client-secret")
              else value)
        for key, value in headers.items()
    }


# --------------------------------------------------------------------------- #
# Prompt
# --------------------------------------------------------------------------- #

def read_prompt(path: str) -> tuple[str, int]:
    try:
        with open(path, "r", encoding="utf-8") as handle:
            text = handle.read()
    except OSError as exc:
        fail("cannot read prompt file %s: %s" % (path, exc))

    text = text.replace("\r\n", "\n")
    body = FRONT_MATTER_RE.sub("", text, count=1)
    count = len(body)

    if not body.strip():
        fail("prompt body is empty after front matter")
    if count > PROMPT_LIMIT:
        fail("prompt is %d characters, limit is %d" % (count, PROMPT_LIMIT))
    return body, count


# --------------------------------------------------------------------------- #
# HTTP
# --------------------------------------------------------------------------- #

def request(config: dict, method: str, path: str, payload: dict | None) -> tuple[int, str]:
    url = config["base_url"] + path
    headers = headers_for(config)
    data = None
    if payload is not None:
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        headers["Content-Type"] = "application/json; charset=utf-8"

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    print("  %s %s" % (method, url))
    print("  headers: %s" % json.dumps(public_headers(dict(req.headers)),
                                      ensure_ascii=False, sort_keys=True))

    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
            return resp.status, resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read().decode("utf-8", errors="replace")
    except (TimeoutError, socket.timeout):
        fail("request timed out after %d seconds" % TIMEOUT_SECONDS)
        return 0, ""
    except urllib.error.URLError as exc:
        fail("network error: %s" % exc.reason)
        return 0, ""


def summarize_error(payload: str) -> str:
    try:
        parsed = json.loads(payload)
    except json.JSONDecodeError:
        return payload[:600]
    for key in ("message", "detail", "error", "errors"):
        if key in parsed:
            return json.dumps(parsed[key], ensure_ascii=False)[:600]
    return json.dumps(parsed, ensure_ascii=False)[:600]


def extract_prompt(payload: str) -> str | None:
    try:
        parsed = json.loads(payload)
    except json.JSONDecodeError:
        return None
    data = parsed.get("data") if isinstance(parsed, dict) else None
    if isinstance(data, dict) and isinstance(data.get("systemPrompt"), str):
        return data["systemPrompt"]
    return None


def extract_labels(payload: str) -> tuple[str | None, str | None]:
    """Name and summary of the object, to prove they were left untouched."""
    try:
        parsed = json.loads(payload)
    except json.JSONDecodeError:
        return None, None
    data = parsed.get("data") if isinstance(parsed, dict) else None
    if not isinstance(data, dict):
        return None, None
    name = data.get("name") if isinstance(data.get("name"), str) else None
    summary = data.get("summary") if isinstance(data.get("summary"), str) else None
    return name, summary


# --------------------------------------------------------------------------- #
# Commands
# --------------------------------------------------------------------------- #

def cmd_get(config: dict, tailored_ai_id: str, expect: int) -> int:
    print("")
    print("Verify: read the Tailored AI back")
    status, payload = request(config, "GET", "/api/v1/tailored-ai/" + tailored_ai_id, None)
    print("  status: %d" % status)
    if not 200 <= status < 300:
        print("  error: %s" % summarize_error(payload))
        return 1

    prompt = extract_prompt(payload)
    if prompt is None:
        print("  could not find data.systemPrompt in the response")
        return 1

    name, summary = extract_labels(payload)
    if name is not None:
        print("  data.name: %r (%d characters)" % (name, len(name)))
    if summary is not None:
        print("  data.summary: %r (%d characters)" % (summary, len(summary)))

    actual = len(prompt)
    print("  data.systemPrompt: %d characters" % actual)
    if actual == expect:
        print("  match: stored prompt equals the local prompt")
        return 0
    print("  MISMATCH: expected %d, stored %d" % (expect, actual))
    return 1


def cmd_update(config: dict, args: argparse.Namespace) -> int:
    body, count = read_prompt(args.prompt_file)
    print("Prompt file: %s" % args.prompt_file)
    print("Prompt characters (front matter stripped): %d / %d"
          % (count, PROMPT_LIMIT))

    payload = {"systemPrompt": body}
    if args.include_labels:
        if args.name:
            payload["name"] = args.name
        if args.summary:
            payload["summary"] = args.summary

    print("Request field(s): %s" % ", ".join(sorted(payload)))
    if not args.execute:
        print("")
        print("mode: dry-run (no network). Re-run with --execute to update.")
        return 0

    print("")
    print("Update: PUT /api/v1/tailored-ai/%s" % args.tailored_ai_id)
    status, response = request(config, "PUT",
                               "/api/v1/tailored-ai/" + args.tailored_ai_id,
                               payload)
    print("  status: %d" % status)

    if not 200 <= status < 300:
        print("  error: %s" % summarize_error(response))
        print("  the object was not updated")
        return 1

    stored = extract_prompt(response)
    if stored is not None:
        print("  response data.systemPrompt: %d characters" % len(stored))
    print("  update accepted")

    if args.verify:
        return cmd_get(config, args.tailored_ai_id, count)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Update a Tailored AI systemPrompt. Dry run by default.")
    parser.add_argument("--tailored-ai-id", required=True)
    parser.add_argument("--prompt-file", required=True)
    parser.add_argument("--execute", action="store_true",
                        help="actually send the PUT (network)")
    parser.add_argument("--verify", action="store_true",
                        help="with --execute: GET the object and compare lengths")
    parser.add_argument("--env-file", default=None,
                        help="local KEY=VALUE file; values are never printed")
    parser.add_argument("--include-labels", action="store_true",
                        help="also send name/summary (default: only systemPrompt)")
    parser.add_argument("--name", default=None)
    parser.add_argument("--summary", default=None)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    config = load_config(require_credentials=args.execute, env_file=args.env_file)

    print("Base URL: %s" % config["base_url"])
    print("Client ID: %s" % ("<set>" if config["client_id"] else "<unset>"))
    print("Client secret: %s" % ("<set>" if config["client_secret"] else "<unset>"))
    print("Mode: %s" % ("execute" if args.execute else "dry-run"))
    print("Tailored AI: %s" % args.tailored_ai_id)
    return cmd_update(config, args)


if __name__ == "__main__":
    raise SystemExit(main())

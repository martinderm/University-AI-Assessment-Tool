#!/usr/bin/env python3
"""Dry-run-first CLI for the BOKU Academic AI API (stdlib only).

Commands
--------
    list-models          GET  /api/v1/llm/models
    list-tailored-ais    GET  /api/v1/tailored-ai/
    create-tailored-ai   POST /api/v1/tailored-ai/
    upload-kb            POST /api/v1/knowledge-base/{id}/files  (one or more files)
    chat                 POST /api/v1/llm/chat

Safety rules
------------
* Without ``--execute`` nothing is sent over the network. The tool prints the
  request it *would* make.
* Base URL and credentials come only from the environment:
  ``ACADEMIC_AI_BASE_URL``, ``ACADEMIC_AI_CLIENT_ID``,
  ``ACADEMIC_AI_CLIENT_SECRET``. They are never written to logs, files or
  error messages.
* The 2.000-character ``systemPrompt`` limit is enforced locally before any
  request. Front matter (a leading ``---`` block) is stripped from prompt
  files so the count matches what the API receives.

Known gaps (deliberate; none of them blocks ``create-tailored-ai``)
-------------------------------------------------------------------
* There is no command for knowledge-base create, ingest, status or link.
  Create the KB and trigger ingestion through the web UI or a reviewed
  follow-up script, poll ``/status`` until ``ready``, then link it manually.
* No update or delete commands for Tailored AIs or Knowledge Bases.
* No retry logic: exactly one attempt per request.

``name`` (max 50) and ``summary`` (max 100) are enforced locally. The 2.000
character ``systemPrompt`` limit is enforced before any request. Front matter
(a leading ``---`` block) is stripped so the count matches the API.
"""

from __future__ import annotations

import argparse
import json
import mimetypes
import os
import re
import socket
import sys
import urllib.error
import urllib.request
import uuid

PROMPT_LIMIT = 2000
TIMEOUT_SECONDS = 60

FRONT_MATTER_RE = re.compile(r"\A---\r?\n.*?\r?\n---\r?\n", re.DOTALL)


# --------------------------------------------------------------------------- #
# Configuration
# --------------------------------------------------------------------------- #

def load_config(require_credentials: bool) -> dict:
    base_url = os.environ.get("ACADEMIC_AI_BASE_URL", "").strip().rstrip("/")
    client_id = os.environ.get("ACADEMIC_AI_CLIENT_ID", "").strip()
    client_secret = os.environ.get("ACADEMIC_AI_CLIENT_SECRET", "").strip()

    if not base_url:
        fail("ACADEMIC_AI_BASE_URL is not set. See config/.env.example.")
    if not re.match(r"^https?://[^/\s]+", base_url):
        fail("ACADEMIC_AI_BASE_URL must start with http:// or https://")

    if require_credentials and (not client_id or not client_secret):
        fail(
            "ACADEMIC_AI_CLIENT_ID and ACADEMIC_AI_CLIENT_SECRET are required "
            "for --execute."
        )

    return {
        "base_url": base_url,
        "client_id": client_id,
        "client_secret": client_secret,
    }


def fail(message: str) -> None:
    print("ERROR: " + message, file=sys.stderr)
    raise SystemExit(2)


def mask(value: str) -> str:
    """Report only whether a credential is present, never its value."""
    return "<set>" if value else "<unset>"


def headers_for(config: dict) -> dict:
    headers = {"Accept": "application/json"}
    if config["client_id"]:
        headers["X-Client-ID"] = config["client_id"]
    if config["client_secret"]:
        headers["X-Client-Secret"] = config["client_secret"]
    return headers


def public_headers(headers: dict) -> dict:
    """Header names with credential values removed, safe for logs.

    urllib normalises header names (for example ``X-client-id``), so the
    comparison must be case-insensitive. The client ID is redacted as well:
    the dry-run output must not expose either half of the credential pair.
    """
    shown = {}
    for key, value in headers.items():
        if key.lower() in ("x-client-id", "x-client-secret"):
            shown[key] = "<redacted>"
        else:
            shown[key] = value
    return shown


# --------------------------------------------------------------------------- #
# Prompt handling
# --------------------------------------------------------------------------- #

def read_prompt(path: str) -> tuple[str, int]:
    try:
        with open(path, "r", encoding="utf-8") as handle:
            text = handle.read()
    except OSError as exc:
        fail("cannot read prompt file %s: %s" % (path, exc))

    text = text.replace("\r\n", "\n")
    body = FRONT_MATTER_RE.sub("", text, count=1)

    # The API counts characters; use code points, not bytes.
    count = len(body)
    if count > PROMPT_LIMIT:
        fail(
            "prompt is %d characters, limit is %d. Shorten %s."
            % (count, PROMPT_LIMIT, path)
        )
    if not body.strip():
        fail("prompt file %s has an empty body after front matter." % path)
    return body, count


# --------------------------------------------------------------------------- #
# HTTP
# --------------------------------------------------------------------------- #

def build_request(config: dict, method: str, path: str, body: bytes | None,
                  content_type: str | None) -> urllib.request.Request:
    url = config["base_url"] + path
    headers = headers_for(config)
    if content_type:
        headers["Content-Type"] = content_type
    return urllib.request.Request(url, data=body, headers=headers, method=method)


def send(request: urllib.request.Request, execute: bool,
         description: str) -> int:
    print(description)
    print("  %s %s" % (request.get_method(), request.full_url))
    print("  headers: %s" % json.dumps(public_headers(dict(request.headers)),
                                      ensure_ascii=False, sort_keys=True))

    if not execute:
        print("  mode: dry-run (no network). Re-run with --execute to send.")
        return 0

    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as resp:
            status = resp.status
            payload = resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        status = exc.code
        payload = exc.read().decode("utf-8", errors="replace")
    except (TimeoutError, socket.timeout):
        fail("request timed out after %d seconds" % TIMEOUT_SECONDS)
        return 1
    except urllib.error.URLError as exc:
        fail("network error: %s" % exc.reason)
        return 1

    print("  status: %s" % status)
    print("  response (truncated to 4000 chars):")
    print(indent(payload[:4000]))
    return 0 if 200 <= status < 300 else 1


def indent(text: str) -> str:
    return "\n".join("    " + line for line in text.splitlines())


# --------------------------------------------------------------------------- #
# Multipart
# --------------------------------------------------------------------------- #

def multipart_body(path: str) -> tuple[bytes, str]:
    """Build a one-file multipart body; the API expects a single 'file' part."""
    boundary = "----academicai-" + uuid.uuid4().hex
    try:
        with open(path, "rb") as handle:
            content = handle.read()
    except OSError as exc:
        fail("cannot read file %s: %s" % (path, exc))

    filename = os.path.basename(path)
    mime = mimetypes.guess_type(filename)[0] or "text/plain"
    chunks = [
        ("--%s\r\n" % boundary).encode("ascii"),
        ('Content-Disposition: form-data; name="file"; filename="%s"\r\n'
         % filename).encode("utf-8"),
        ("Content-Type: %s\r\n\r\n" % mime).encode("ascii"),
        content,
        b"\r\n",
        ("--%s--\r\n" % boundary).encode("ascii"),
    ]
    return b"".join(chunks), "multipart/form-data; boundary=%s" % boundary


# --------------------------------------------------------------------------- #
# Commands
# --------------------------------------------------------------------------- #

def cmd_list_models(config: dict, args: argparse.Namespace) -> int:
    request = build_request(config, "GET", "/api/v1/llm/models", None, None)
    return send(request, args.execute, "List models")


def cmd_list_tailored_ais(config: dict, args: argparse.Namespace) -> int:
    request = build_request(config, "GET", "/api/v1/tailored-ai/", None, None)
    return send(request, args.execute, "List Tailored AIs")


def cmd_create_tailored_ai(config: dict, args: argparse.Namespace) -> int:
    if not 1 <= len(args.name) <= 50:
        fail("--name must be 1-50 characters.")
    if not 1 <= len(args.summary) <= 100:
        fail("--summary must be 1-100 characters.")

    body, count = read_prompt(args.prompt_file)
    print("Prompt: %s" % args.prompt_file)
    print("Prompt characters (front matter stripped): %d / %d" % (count, PROMPT_LIMIT))

    payload = {
        "name": args.name,
        "summary": args.summary,
        "systemPrompt": body,
    }
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    request = build_request(config, "POST", "/api/v1/tailored-ai/", data,
                            "application/json; charset=utf-8")
    return send(request, args.execute, "Create Tailored AI")


def cmd_upload_kb(config: dict, args: argparse.Namespace) -> int:
    if not args.knowledge_base_id:
        fail("--knowledge-base-id is required.")
    if not args.files:
        fail("At least one --file is required.")

    path = "/api/v1/knowledge-base/%s/files" % args.knowledge_base_id
    status = 0
    for file_path in args.files:
        body, content_type = multipart_body(file_path)
        request = build_request(config, "POST", path, body, content_type)
        print("File: %s (%d bytes)" % (file_path, len(body)))
        # One request per file: the API expects exactly one 'file' part.
        status = max(status, send(request, args.execute,
                                  "Upload file to Knowledge Base"))
    return status


def cmd_chat(config: dict, args: argparse.Namespace) -> int:
    if not args.model:
        fail("--model is required (see list-models).")

    if args.message_file:
        with open(args.message_file, "r", encoding="utf-8") as handle:
            message = handle.read()
    else:
        message = args.message or ""
    if not message.strip():
        fail("Provide --message or --message-file.")

    payload = {
        "model": args.model,
        "messages": [{"role": "user", "content": message}],
    }
    if args.tailored_ai_id:
        payload["tailoredAiId"] = args.tailored_ai_id
    if args.temperature is not None:
        payload["temperature"] = args.temperature
    if args.max_tokens is not None:
        payload["maxTokens"] = args.max_tokens

    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    request = build_request(config, "POST", "/api/v1/llm/chat", data,
                            "application/json; charset=utf-8")
    print("Message characters: %d" % len(message))
    return send(request, args.execute, "Chat completion")


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Dry-run-first CLI for the BOKU Academic AI API. "
                    "No request is sent without --execute.")
    sub = parser.add_subparsers(dest="command", required=True)

    def add_common(name: str, help_text: str) -> argparse.ArgumentParser:
        p = sub.add_parser(name, help=help_text)
        p.add_argument("--execute", action="store_true",
                       help="actually send the request (network)")
        return p

    add_common("list-models", "GET /api/v1/llm/models")
    add_common("list-tailored-ais", "GET /api/v1/tailored-ai/")

    p = add_common("create-tailored-ai", "POST /api/v1/tailored-ai/")
    p.add_argument("--name", required=True)
    p.add_argument("--summary", required=True)
    p.add_argument("--prompt-file", required=True)

    p = add_common("upload-kb", "POST /api/v1/knowledge-base/{id}/files")
    p.add_argument("--knowledge-base-id", required=True)
    p.add_argument("--file", dest="files", action="append", required=True)

    p = add_common("chat", "POST /api/v1/llm/chat")
    p.add_argument("--model", required=True)
    p.add_argument("--tailored-ai-id", default=None)
    p.add_argument("--message", default=None)
    p.add_argument("--message-file", default=None)
    p.add_argument("--temperature", type=float, default=None)
    p.add_argument("--max-tokens", type=int, default=None)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    config = load_config(require_credentials=args.execute)
    print("Base URL: %s" % config["base_url"])
    print("Client ID: %s" % mask(config["client_id"]))
    print("Mode: %s" % ("execute" if args.execute else "dry-run"))
    print("")

    handlers = {
        "list-models": cmd_list_models,
        "list-tailored-ais": cmd_list_tailored_ais,
        "create-tailored-ai": cmd_create_tailored_ai,
        "upload-kb": cmd_upload_kb,
        "chat": cmd_chat,
    }
    return handlers[args.command](config, args)


if __name__ == "__main__":
    raise SystemExit(main())

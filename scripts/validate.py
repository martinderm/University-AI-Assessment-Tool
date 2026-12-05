#!/usr/bin/env python3
"""Offline UAAT checks: manifest vs. catalog schema, prompt length vs. manifest and
front matter (<= 2.000), knowledge-base index vs. source/ and upload/. No network."""

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = ROOT.parent / "_schema" / "tailored-ai.schema.json"
LIMIT = 2000
FM = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)
KINDS = {"object": dict, "array": list, "string": str, "boolean": bool, "null": type(None)}
errors, notes = [], []

def load(path, label):
    if not path.is_file():
        return errors.append("%s: not found at %s" % (label, path))
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append("%s: invalid JSON: %s" % (label, exc))

def check(value, rule, path):
    kinds = rule.get("type") or []
    kinds = kinds if isinstance(kinds, list) else [kinds]
    ok = any(isinstance(value, int) and not isinstance(value, bool) if k == "integer"
             else isinstance(value, KINDS.get(k, object)) for k in kinds)
    if kinds and not ok:
        return errors.append("%s: wrong type or value %r" % (path, value))
    if "const" in rule and value != rule["const"]:
        errors.append("%s: must equal %r" % (path, rule["const"]))
    if "enum" in rule and value not in rule["enum"]:
        errors.append("%s: %r not in %s" % (path, value, rule["enum"]))
    if isinstance(value, str):
        if "pattern" in rule and not re.search(rule["pattern"], value):
            errors.append("%s: %r misses %s" % (path, value, rule["pattern"]))
        if not rule.get("minLength", 0) <= len(value) <= rule.get("maxLength", len(value)):
            errors.append("%s: length outside bounds" % path)
    if isinstance(value, int) and not isinstance(value, bool):
        if not rule.get("minimum", value) <= value <= rule.get("maximum", value):
            errors.append("%s: %d outside bounds" % (path, value))
    for item in value if isinstance(value, list) else []:
        check(item, rule.get("items", {}), path + "[]")
    if isinstance(value, dict):
        subs = rule.get("properties", {})
        errors.extend("%s: missing key %r" % (path, k) for k in rule.get("required", []) if k not in value)
        if rule.get("additionalProperties") is False:
            errors.extend("%s: unexpected key %r" % (path, k) for k in sorted(set(value) - set(subs)))
        for key in subs.keys() & value.keys():
            check(value[key], subs[key], "%s.%s" % (path, key))

def check_manifest(manifest):
    schema = load(SCHEMA, "schema")
    if schema is None:
        return (ROOT.parent / "registry.json").is_file() and errors.append(
            "manifest: catalog found but schema missing at %s" % SCHEMA)
    check(manifest, schema, "manifest")
    notes.append("manifest checked against %s" % SCHEMA.name)
    approved = manifest.get("status") == "approved"
    filled = bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(manifest.get("approved_at"))) and manifest.get("approved_by"))
    if approved != filled:
        errors.append("manifest: approved_at/approved_by do not match status %r" % manifest.get("status"))

def check_prompt(manifest):
    academic = manifest["academic_ai"]
    path = (ROOT / academic["system_prompt"]).resolve()
    if not path.is_file():
        return errors.append("prompt: file not found: %s" % academic["system_prompt"])
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    match = FM.match(text)
    body = text[match.end():]
    meta = dict(line.split(":", 1) for line in match.group(1).splitlines() if ":" in line)
    meta = {k.strip(): v.strip().strip('"').strip("'") for k, v in meta.items()}
    notes.append("prompt body: %d characters" % len(body))
    if len(body) > LIMIT:
        errors.append("prompt: %d characters exceed the %d limit" % (len(body), LIMIT))
    for label, found, want in [("manifest char_count", academic.get("system_prompt_char_count"), len(body)),
                               ("front matter char_count", meta.get("char_count"), str(len(body))),
                               ("front matter limit", meta.get("limit"), str(academic.get("system_prompt_limit", LIMIT)))]:
        errors.extend(["prompt: %s is %r, expected %r" % (label, found, want)] if found != want else [])

def check_knowledge_base():
    kb = ROOT / "knowledge-base"
    index = load(kb / "index.json", "knowledge-base/index.json")
    if index is None:
        return
    files, listed = index.get("files") or [], set()
    for item in files:
        label = "knowledge-base order %s" % item.get("order")
        pair = [kb / str(item.get(k)) for k in ("source", "upload")]
        for path in pair:
            listed.add(path.resolve()) if path.is_file() else errors.append("%s: not found: %s" % (label, path.name))
        if all(p.is_file() for p in pair):
            digest = hashlib.sha256(pair[0].read_bytes()).hexdigest()
            if digest != hashlib.sha256(pair[1].read_bytes()).hexdigest():
                errors.append("%s: source/upload differ (sha256 %s)" % (label, digest[:16]))
    for folder in ("source", "upload"):
        for path in sorted({p.resolve() for p in (kb / folder).iterdir() if p.is_file()} - listed):
            errors.append("knowledge-base: unlisted file in %s/: %s" % (folder, path.name))
    notes.append("knowledge-base: %d pairs checked" % len(files))

def main():
    print("UAAT validation\nRoot: %s\n" % ROOT)
    manifest = load(ROOT / "manifest.json", "manifest.json")
    if manifest is not None:
        check_manifest(manifest)
        check_prompt(manifest)
    check_knowledge_base()
    print("\n".join("NOTE  %s" % note for note in notes))
    if errors:
        print("\n".join(["", *("FAIL  %s" % e for e in errors), "", "Result: FAILED (%d)" % len(errors)]))
        return 1
    print("\nResult: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

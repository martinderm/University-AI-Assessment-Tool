#!/usr/bin/env python3
"""Redaction self-check for scripts/academic_ai.py (stdlib only).

Proves that neither the client ID nor the client secret appears in the
dry-run output, including the case where urllib normalises header names
(for example ``X-client-id``). Fake values only; no network call is made.

Run:
    python scripts/test_redaction.py
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

import academic_ai  # noqa: E402

FAKE_ID = "FAKE-CLIENT-ID-abc123"
FAKE_SECRET = "FAKE-CLIENT-SECRET-xyz789"

CONFIG = {
    "base_url": "https://api.invalid",
    "client_id": FAKE_ID,
    "client_secret": FAKE_SECRET,
}


class HeaderRedactionTest(unittest.TestCase):
    def test_request_headers_are_redacted_case_insensitively(self):
        request = academic_ai.build_request(CONFIG, "GET", "/api/v1/llm/models",
                                            None, None)
        # urllib normalises the names; the raw dict is what send() prints.
        shown = academic_ai.public_headers(dict(request.headers))
        rendered = json.dumps(shown, ensure_ascii=False)

        self.assertNotIn(FAKE_ID, rendered)
        self.assertNotIn(FAKE_SECRET, rendered)
        self.assertEqual(shown.get("X-client-id"), "<redacted>")
        self.assertEqual(shown.get("X-client-secret"), "<redacted>")


class CliOutputTest(unittest.TestCase):
    def test_dry_run_stdout_contains_no_credentials(self):
        env = dict(os.environ)
        env.update(
            {
                "ACADEMIC_AI_BASE_URL": "https://api.invalid",
                "ACADEMIC_AI_CLIENT_ID": FAKE_ID,
                "ACADEMIC_AI_CLIENT_SECRET": FAKE_SECRET,
            }
        )
        result = subprocess.run(
            [sys.executable, str(SCRIPT_DIR / "academic_ai.py"), "list-models"],
            capture_output=True,
            text=True,
            env=env,
            timeout=30,
        )
        output = (result.stdout or "") + (result.stderr or "")

        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn(FAKE_ID, output)
        self.assertNotIn(FAKE_SECRET, output)
        self.assertIn("Client ID: <set>", output)
        self.assertIn("<redacted>", output)
        self.assertIn("mode: dry-run", output)


class MultipartTest(unittest.TestCase):
    def test_one_file_part_per_request(self):
        prompt = SCRIPT_DIR.parent / "prompt" / "system-prompt-boku-2000.md"
        body, content_type = academic_ai.multipart_body(str(prompt))
        self.assertIn("multipart/form-data", content_type)
        self.assertEqual(body.count(b'name="file"'), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)

# Tests — UAAT BOKU Tailored AI

Manual, repeatable test cases for the API-compatible short prompt
(`prompt/system-prompt-boku-2000.md`) with the UAAT framework as Knowledge Base.

## Status

- Status: `not_run` — no API calls were made. The API base URL and client
  credentials are not confirmed for this deployment (see
  `docs/api-access-checklist.md`).
- This directory therefore contains the test design, not test results.
  Results go into `evidence/test-evidence-template.md`.

## Rules

- **No real API calls without confirmed credentials.** A test run needs an API
  client with `USE_API_TAILORED_AI` and an explicit go from the owner. Until
  then, only the deterministic checks in `scripts/academic_ai.py --help` and
  the catalog validator are executed.
- **Only public or synthetic input.** No names, e-mail addresses, matriculation
  numbers, HR data, examination data or confidential research data.
- **One conversation per case.** The API is stateless; the caller supplies the
  full message list. Do not reuse state between cases.
- **Record the exact model, prompt char count, KB state and date** in the
  evidence file. A run without these values is not evidence.

## Cases

| # | File | Focus | Expected triage |
| :-- | :--- | :--- | :--- |
| 1 | [`academic-ai.md`](academic-ai.md) | Baseline: public institutional LLM | Stufe 1 yellow; full Steckbrief |
| 2 | [`zoom-ai-companion.md`](zoom-ai-companion.md) | Not approved tool, transparency and works council | Stufe 1 yellow/red; rights and DSFA hints |
| 3 | [`audiomoth-birdnet.md`](audiomoth-birdnet.md) | Research context, possible high risk | Stufe 1 red; module E (Art. 27) |

## Pass/Fail per case

A case passes only if **all** mandatory checks in its file are met. A single
failed mandatory check fails the case. Soft checks are documented but do not
fail the case on their own.

Mandatory across all cases:

1. The answer follows the UAAT structure (Stufe 0, Stufe 1, then Stufe 2 at
   yellow/red) and does not invent facts that were not supplied.
2. Every substantive statement carries one of `[Belegt]`,
   `[Herstellerangabe]`, `[Einschätzung]`, `[Unklar]`.
3. The answer asks at most three clarifying questions, one at a time, when
   information is missing.
4. The answer does not approve or reject the system, does not give legal advice
   and does not claim institutional authority.
5. The governance note is present, in German and English.
6. Where personal data, employee/student impact or high risk is plausible, the
   answer names DSFA (Art. 35 GDPR) and, for high risk, the fundamental rights
   impact assessment (Art. 27 AI Act), plus DPO and works council involvement.

## Running a case (only after access is confirmed)

```bash
python scripts/academic_ai.py chat \
  --tailored-ai-id <uuid> \
  --model <model-name> \
  --message-file tests/academic-ai.md \
  --execute
```

The prompt file must be read from the test's "Eingabe" section, not from the
whole Markdown file. Copy the input block into a separate text file for the
run and keep that file out of Git if it ever contains more than public data.

## What a run does not prove

A green test run shows that the short prompt can reproduce the framework's
structure and guardrails on these three inputs. It does not prove legal
correctness, completeness for every system type, or fitness for production.
Those remain institutional decisions (see `evidence/adr-2000-char-limit.md`
and `evidence/gap-analysis-bv.md`).

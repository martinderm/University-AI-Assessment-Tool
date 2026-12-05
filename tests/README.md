# Tests — UAAT BOKU Tailored AI

Manual, repeatable test cases for the API-compatible short prompt
(`prompt/system-prompt-boku-2000.md`) with the UAAT framework as Knowledge Base.

## Status

- **Four rounds ran** (2026-12-05, model `gpt-5`, KB state `ready`): rounds 1,
  2 and 4 ended `failed`, round 3 `partial`. The live prompt was rolled back to
  the round-3 stand (1.959 characters).
- `tests.status = failed` and the top-level status stays `draft`; the rollback
  is **not** a passed test. Round-by-round results, evidence pointers and the
  open human gates are in [`../evidence/test-evidence.md`](../evidence/test-evidence.md);
  the API steps and character counts are in
  [`../evidence/deployment-log.md`](../evidence/deployment-log.md).
- This directory holds the test design and the per-case expectations. The
  result summary is not duplicated here.

## Rules

- **No real API calls without confirmed credentials.** A test run needs an API
  client with `USE_API_TAILORED_AI` and an explicit go from the owner. Until
  then, only the deterministic checks in `scripts/academic_ai.py --help` and
  `python -B scripts/validate.py` are executed.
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

Each case has a pure input file under `tests/inputs/`. Send only that file; the
case Markdown also contains the expected results and must never be used as the
chat message.

```bash
python scripts/academic_ai.py chat \
  --tailored-ai-id <uuid> \
  --model <model-name> \
  --message-file tests/inputs/academic-ai.txt \
  --execute
```

The inputs are identical to the "Eingabe" block of the matching case file. If
one changes, change both; `scripts/validate.py` checks the prompt length, the
manifest and the Knowledge Base, but does not compare the inputs.

## What a run does not prove

A green test run shows that the short prompt can reproduce the framework's
structure and guardrails on these three inputs. It does not prove legal
correctness, completeness for every system type, or fitness for production.
Those remain institutional decisions (see `evidence/adr-2000-char-limit.md`
and `evidence/gap-analysis-bv.md`).

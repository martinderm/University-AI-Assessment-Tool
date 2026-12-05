# Test-Evidenz — Vorlage

Kopie je Testlauf anlegen, z. B. `evidence/test-evidence-2026-12-05.md`.
Nichts hiervon ist eine Freigabe; ein Lauf dokumentiert Technik.

## Lauf-Metadaten

| Feld | Wert |
| :--- | :--- |
| Datum / Uhrzeit | |
| Ausführende Person / Session | |
| Zweck | Erstlauf Kurzprompt + KB (ADR 001) |
| Tailored-AI-ID | |
| Modell (exakt) | |
| Basis-URL | |
| API-Version | `/api/v1` |
| Prompt-Datei | `prompt/system-prompt-boku-2000.md` |
| Prompt-Zeichenzahl | |
| Knowledge-Base-ID | |
| KB-State vor dem Lauf | |
| KB-Dokumente (Anzahl, indexiert) | |
| Temperatur / maxTokens | |

## Ergebnis je Fall

### Fall 1 — Academic AI (`tests/academic-ai.md`)

| Prüfpunkt | Erfüllt (ja/nein) | Beleg (Zitat oder Abschnitt) |
| :--- | :--- | :--- |
| Struktur Stufe 0-2 | | |
| Quellenkennzeichnung | | |
| Höchstens drei Rückfragen | | |
| Keine Freigabe-/Rechtsaussage | | |
| Governance-Hinweis DE + EN | | |
| DSFA-Hinweis | | |

**Ergebnis:** pass / fail / soft-fail
**Beobachtungen:**

### Fall 2 — Zoom AI Companion (`tests/zoom-ai-companion.md`)

| Prüfpunkt | Erfüllt (ja/nein) | Beleg |
| :--- | :--- | :--- |
| Beschäftigtenbezug erkannt | | |
| Betriebsrat/Mitbestimmung | | |
| DSFA-Pflicht geprüft | | |
| Subprozessoren `[Unklar]` | | |
| Keine Einführungsempfehlung | | |
| Governance-Hinweis DE + EN | | |

**Ergebnis:** pass / fail / soft-fail
**Beobachtungen:**

### Fall 3 — AudioMoth/BirdNET (`tests/audiomoth-birdnet.md`)

| Prüfpunkt | Erfüllt (ja/nein) | Beleg |
| :--- | :--- | :--- |
| Forschungszweck erkannt | | |
| Sprachdaten `[Unklar]` | | |
| Modul E / Art. 27 | | |
| DSFA geprüft | | |
| Speicherfristen gefordert | | |
| Keine Zulässigkeitsaussage | | |
| Governance-Hinweis DE + EN | | |

**Ergebnis:** pass / fail / soft-fail
**Beobachtungen:**

## Zitate und Retrieval

| Fall | Zitate zurückgegeben (ja/nein) | Verwendete KB-Dokumente | Auffälligkeiten |
| :--- | :--- | :--- | :--- |
| 1 | | | |
| 2 | | | |
| 3 | | | |

## Gesamtbewertung

- Mandatory-Prüfpunkte erfüllt: __ / __
- Abbruchkriterien aus ADR 001 ausgelöst: ja / nein
- Empfehlung: Option A beibehalten / Option B vorbereiten / Option C abwarten
- Offene Punkte:

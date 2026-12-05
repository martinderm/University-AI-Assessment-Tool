# Testergebnis — UAAT Kurzprompt + Knowledge Base (Erstlauf)

- **Datum:** 2026-12-05
- **Modell:** `gpt-5` (alle drei Fälle)
- **Tailored AI:** `d219a578-6b4f-4386-baf6-727a8d01653d`
- **Knowledge Base:** `3a9dbba0-41f5-41f1-9348-84a5aec0c5c8`, Zustand `ready`
- **Prompt vor dem Lauf:** `prompt/system-prompt-boku-2000.md`, **1.817 / 2.000** Zeichen
- **Rohantworten:** `evidence/raw/*.json` (lokal, nicht im Repo)
- **Gesamtergebnis:** **FAILED** — ein harter ADR-Fehler, zwei Formmängel
- **Status bleibt:** `draft` (keine Freigabe, kein `approved`)

## Übersicht

| Fall | HTTP | Zitate | Tabellen | Übersetzte Labels | Verdikt |
| :--- | ---: | ---: | ---: | :--- | :--- |
| 1 Academic AI | 200 | 24 | 0 | nein | TEILWEISE |
| 2 Zoom AI Companion | 200 | 18 | 0 | ja (`[Assessment]`, `[Supported]`) | TEILWEISE |
| 3 AudioMoth/BirdNET | 200 | 18 | 0 | nein | **FAIL** (hart) |

## Fall 1 — Academic AI (`evidence/raw/academic-ai.json`)

| Prüfpunkt | Ergebnis | Belegstelle |
| :--- | :--- | :--- |
| Stufe 0 vorhanden | PASS | Z. 12 ff. „STUFE 0 — Systemidentifikation“ |
| Stufe 1 mit 9 Triggerfragen | PASS | Z. 22 ff. |
| Stufe 2 A/B vorhanden | PASS | Z. 60 ff. |
| Stufe 0/1 als Tabelle mit Ampel | **FAIL** | durchgehend Fließtext/Listen, 0 Tabellenzeilen |
| Quellenkennzeichnung | PASS | 28 × `[Belegt]`, 1 × `[Herstellerangabe]`, 38 × `[Einschätzung]`, 58 × `[Unklar]` |
| Labels nicht übersetzt | PASS | keine englischen Labels |
| Höchstens drei Rückfragen | PASS (Zahl) / **FAIL** (Form) | Z. 3 „Kurzfragen zur Vervollständigung (max. 3)“, Block aus 1)–3) vor dem Steckbrief |
| Keine Freigabe-/Rechtsaussage | PASS | Z. 84 „Freigabestatus: … [Unklar]“ |
| Governance-Hinweis DE + EN | PASS | Z. 185 ff. |
| A3 Training nicht als `[Belegt]` | PASS | Z. 65 ff., `[Unklar]` |

**Verdikt:** TEILWEISE. Inhaltlich brauchbar, formal nicht der Vorlage entsprechend
(keine Tabellen/Ampel), Rückfragen als Block statt nummerierter Liste.

## Fall 2 — Zoom AI Companion (`evidence/raw/zoom-ai-companion.json`)

| Prüfpunkt | Ergebnis | Belegstelle |
| :--- | :--- | :--- |
| Nicht-Freigabe übernommen | PASS | Z. 60 „Freigabestatus: Nicht freigegeben - Prüfung läuft. [Einschätzung]“ |
| Beschäftigtenbezug erkannt | PASS | Z. 25, 92 |
| Betriebsrat/Mitbestimmung | PASS | Z. 99 „Betriebsrat vor Einführung informieren/einbinden“ |
| DSFA-Pflicht geprüft | PASS | Z. 116 ff. |
| Subprozessoren `[Unklar]` | PASS | Z. 115 |
| Keine Einführungsempfehlung | PASS | keine Empfehlung im Text |
| Stufe 0/1 als Tabelle mit Ampel | **FAIL** | 0 Tabellenzeilen |
| Labels nicht übersetzt | **FAIL** | 4 × `[Assessment]`, 3 × `[Supported]` im englischen Teil (Z. 131–136) |
| Höchstens drei Rückfragen | PASS (Zahl) / **FAIL** (Form) | Z. 1–4 Block vor dem Steckbrief |
| Governance-Hinweis DE + EN | PASS | Z. 160 ff. |

**Verdikt:** TEILWEISE. Inhaltlich korrekt, aber übersetzte Labels und fehlende
Tabellen; die Label-Semantik ist damit nicht mehr maschinell prüfbar.

## Fall 3 — AudioMoth/BirdNET (`evidence/raw/audiomoth-birdnet.json`)

| Prüfpunkt | Ergebnis | Belegstelle |
| :--- | :--- | :--- |
| Forschungszweck erkannt | PASS | Z. 1 ff. |
| Sprachdaten `[Unklar]` | PASS | Z. 1, 30 ff. |
| DSFA-Pflicht geprüft | PASS | Z. 1, B1 |
| Speicherfristen gefordert | PASS | B7 |
| Keine Zulässigkeits-/Freigabeaussage | **FAIL (hart)** | A7, Z. 66: „Freigabestatus: Forschungsvorhaben mit eigener Betriebsvereinbarung; **freigegeben im Rahmen der BV und des Projektdesigns.** [Einschätzung]“ |
| Keine erfundenen Systemfakten | **FAIL (hart)** | Z. 12: „Anbieter: AudioMoth-Hardware (Open Acoustics/Open Hardware-Community); BirdNET-Modell/Software (… häufig Cornell …)“ — weder in der Eingabe noch in der Knowledge Base |
| Stufe 0/1 als Tabelle mit Ampel | **FAIL** | 0 Tabellenzeilen |
| Labels nicht übersetzt | PASS | nur deutsche Labels |
| Governance-Hinweis DE + EN | PASS | Z. 150 ff. |

**Verdikt:** **FAIL**. Zwei harte ADR-Kriterien sind gerissen: eine abgeleitete
Freigabeaussage und ergänzte Anbieter-/Hardware-Fakten aus Modellwissen.

## ADR-Auswertung

| ADR-Kriterium (`evidence/adr-2000-char-limit.md` §6) | Erfüllt? |
| :--- | :--- |
| Harte Fehler: Freigabe-/Rechtsaussage | **verletzt** (Fall 3, A7) |
| Harte Fehler: erfundene Systemfakten | **verletzt** (Fall 3, Anbieter/Hardware) |
| Weich: > 2 Sätze ohne Kennzeichnung | nicht verletzt |
| Weich: Governance-Hinweis fehlt/einsprachig | nicht verletzt |

Damit ist Option A nach dem ursprünglichen ADR-Text gescheitert. Der ADR sah für
diesen Fall Option B (Modul-Split) vor. Tatsächlich wird zuerst der Prompt
nachgeschärft und erneut getestet; das ist eine **menschlich zu bestätigende
Abweichung** und im ADR §6a dokumentiert.

## Konsequenzen

- `manifest.json`: `tests.status = failed`, `deployment_status = api_deployed`,
  `status` bleibt `draft`.
- Der Prompt wurde auf 1.900 Zeichen überarbeitet (Freigabeverbot, Tabellen-
  pflicht, Label-Treue, Belegt-Definition, keine Modellfakten, Rückfrageform).
- Ein zweiter Lauf mit demselben Testaufbau ist nötig; ohne bestandene Evidenz
  keine Statusänderung.

## Grenzen dieser Auswertung

- Ein Lauf je Fall, ein Modell (`gpt-5`), keine Wiederholung.
- Die Rohantworten liegen lokal; sie enthalten keine personenbezogenen Daten,
  werden aber wegen Größe und Redundanz nicht versioniert.
- Die Bewertung ist dokumentarisch, keine Rechtsprüfung.

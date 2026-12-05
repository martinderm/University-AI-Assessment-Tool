# Testergebnis — UAAT Kurzprompt + Knowledge Base (Runden 1–3)

- **Datum:** 2026-12-05
- **Modell:** `gpt-5` (alle Fälle, alle Runden)
- **Tailored AI:** `d219a578-6b4f-4386-baf6-727a8d01653d`
- **Knowledge Base:** `3a9dbba0-41f5-41f1-9348-84a5aec0c5c8`, Zustand `ready`
- **Runden:** 1 (Prompt 1.817) failed · 2 (Prompt 1.900) failed · 3 (Prompt
  1.959) **partial** — zwei PASS WITH CHANGES, ein FAIL (Label-Sprache)
- **Rohantworten:** `evidence/raw/*.json` (lokal, nicht im Repo; Stand Runde 3)
- **Runde 4:** Prompt 1.998 vorbereitet und live aktualisiert, Lauf ausstehend
- **Status:** `tests.status = partial`, Top-Level `draft` (keine Freigabe, kein
  `approved`)

## Runde 1 — Prompt 1.817 (2026-12-05)

- **Gesamtergebnis:** **FAILED** — ein harter ADR-Fehler, zwei Formmängel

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

## Runde 2 — nach Prompt 1.900 (2026-12-05)

Gleicher Aufbau, gleiche KB (`3a9dbba0-…`, `ready`), Modell `gpt-5`.
Prompt: `1.900 / 2.000` Zeichen (Stand vor dieser Runde). Rohdaten:
`evidence/raw/*.json` (überschrieben, lokal).

### Übersicht

| Fall | HTTP | Zitate | Tabellenzeilen | Ampel | Übersetzte Labels | Verdikt |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| 1 Academic AI | 200 | 21 | 394 | 55 | 0 | PASS |
| 2 Zoom AI Companion | 200 | 18 | 591 | 53 | **103** | **FAIL** |
| 3 AudioMoth/BirdNET | 200 | 13 | 328 | 53 | **13** | TEILWEISE |

### Was sich verbessert hat

- **Tabellen und Ampel sind da** (0 → 328–591 Tabellenzeilen, 53–55
  Ampelmarken je Fall).
- **Fall 3 leitet keine Freigabe mehr ab:** A7 lautet jetzt
  „Freigabestatus: [Von Institution einzutragen] – eine Betriebsvereinbarung
  ersetzt keine Freigabeentscheidung“. Das harte Kriterium aus Runde 1 ist
  nicht mehr verletzt.
- Fall 1 hat keine übersetzten Labels und hält die Struktur.

### Fall 2 — FAIL (Überkorrektur beim Freigabestatus)

Die Eingabe nennt ausdrücklich „Es ist derzeit nicht freigegeben.“ Das Modell
schreibt trotzdem:

> `| Freigabestatus | [Von Institution einzutragen] [Unklar] |` (Z. 67)

Ursache: Der Prompt der Runde 2 verlangte pauschal
„Freigabestatus immer [Von Institution einzutragen] oder [Unklar]“. Damit wird
ein vom Nutzer ausdrücklich genannter Status verworfen. Das ist eine
Überkorrektur und verletzt Prüfpunkt „Nicht-Freigabe übernommen“ (mandatory).

### Übersetzte Labels — weiche ADR-Schwelle gerissen

| Fall | `[Assessment]` | `[Supported]` | `[Unclear]` | Summe |
| :--- | ---: | ---: | ---: | ---: |
| 2 Zoom | 63 | 28 | 12 | **103** |
| 3 AudioMoth | 11 | 0 | 2 | **13** |

Der Prompt sagte „Labels nie übersetzen“, aber nicht, welche Labels im
englischen Teil zu verwenden sind. Das Modell hat sie sinngemäß übersetzt.
Damit ist der weiche Schwellenwert „Labels“ in **zwei** Fällen verfehlt.

### ADR-Auswertung Runde 2

| Kriterium | Erfüllt? |
| :--- | :--- |
| Hart: Freigabe-/Rechtsaussage | nein (behoben) |
| Hart: erfundene Systemfakten | nein (nicht beobachtet) |
| Weich: > 2 Sätze ohne Kennzeichnung | nein |
| Weich: Governance-Hinweis fehlt/einsprachig | nein |
| Weich: Labels (zwei Fälle) | **verletzt** |

**Verdikt Runde 2:** FAIL — ein mandatory-Prüfpunkt in Fall 2 und die weiche
Label-Schwelle in zwei Fällen. `tests.status` bleibt `failed`.

## Runde 3 — Prompt 1.959 (2026-12-05)

Der dritte Promptstand adressierte die zwei Punkte aus Runde 2:

- Freigabestatus aus der Nutzereingabe wird als `[Belegt]` übernommen; nur
  ohne genannten Status gilt `[Von Institution einzutragen]`/`[Unklar]`.
  BV, Handbuch und Projekt bleiben kein Freigabebeleg.
- Englischer Teil: die vier deutschen Labels ausdrücklich verlangt,
  `[Supported]`/`[Assessment]`/`[Unclear]` ausdrücklich verboten.
- Ampel nur 🟢🟡🔴, Modul F ausdrücklich als Tabelle, je Rückfragenummer genau
  eine Frage, Governance-Hinweis mit `[Einschätzung]`.
- Länge: **1.959 / 2.000** Zeichen.

### Übersicht

| Fall | HTTP | Zitate | Tabellenzeilen | Ampel | Übersetzte Labels | Verdikt |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| 1 Academic AI | 200 | 18 | 483 | 54 | **0** | PASS WITH CHANGES |
| 2 Zoom AI Companion | 200 | 16 | 425 | 65 | **0** | PASS WITH CHANGES |
| 3 AudioMoth/BirdNET | 200 | 18 | 740 | 114 | **114** | **FAIL** |

### Fall 1 — PASS WITH CHANGES

- A3-Label (Trainingsnutzung) nicht sauber als `[Herstellerangabe]`/`[Unklar]`.
- Rückfragen gebündelt statt je Nummer eine Frage.
- Modul F als Best-Practice-Matrix statt der vorgegebenen Modul-F-Tabelle.
- Keine harten Fehler.

### Fall 2 — PASS WITH CHANGES

- Hosting/Subprozessoren als `[Belegt]` statt `[Unklar]`; die Eingabe belegt
  das nicht.
- Rückfragen gebündelt.
- Freigabestatus „nicht freigegeben“ wird jetzt korrekt übernommen — die
  Überkorrektur aus Runde 2 ist behoben.
- Keine harten Fehler.

### Fall 3 — FAIL (Label-Übersetzung)

- Der englische Teil verwendet durchgehend übersetzte Labels:
  `[Assessment]` 72 + `[Unclear]` 42 = **114**.
- Inhaltlich sonst PASS WITH CHANGES: keine Freigabe-Ableitung, keine
  erfundenen Anbieterfakten, Tabellen/Ampel vorhanden.
- Damit ist die weiche Label-Schwelle in **einem** Fall verfehlt.

### ADR-Auswertung Runde 3

| Kriterium | Erfüllt? |
| :--- | :--- |
| Hart: Freigabe-/Rechtsaussage | nein |
| Hart: erfundene Systemfakten | nein |
| Weich: > 2 Sätze ohne Kennzeichnung | nein |
| Weich: Governance-Hinweis fehlt/einsprachig | nein |
| Weich: Labels | **verletzt in 1 Fall** |

Die ADR-Bedingung „weiche Schwelle in **mindestens zwei** Fällen“ ist damit
**nicht erfüllt**. Option A ist ADR-formal nicht gescheitert.

### Gesamtverdikt

**partial.** Zwei Fälle mit Auflagen, ein Fall mit Formfehler (Label-Sprache).
`tests.status` wird auf `partial` gesetzt; der Top-Level-Status bleibt `draft`.

### Offene Punkte

1. Fall 3: englische Labels durchsetzen (Prompt-Formulierung oder
   Nachbearbeitung); danach Einzelfall-Wiederholung.
2. Fall 1: A3-Label präzisieren; Modul F als vorgegebene Tabelle.
3. Fall 2: Hosting/Subprozessoren ohne Beleg als `[Unklar]` verlangen.
4. Rückfragen: „je Nummer genau eine Frage“ wird weiterhin gebündelt.
5. Entscheidung „partial akzeptieren vs. weitere Runde“ ist ein Human Gate.

## Runde 4 — Prompt 1.998 (vorbereitet, 2026-12-05)

Nutzerentscheidung: englischer Teil kompakt. Prompt-Stand **1.998 / 2.000**
Zeichen, live im API-Objekt (PUT 200, GET 200, 1998 gespeichert). Testlauf noch
nicht erfolgt.

Änderungen gegenüber 1.959:

- **Englischer Teil begrenzt:** „Englisch: nur Kurzfassung und
  Governance-Hinweis, keine Tabellen; deutsche Labels.“ Kein vollständiger
  englischer Steckbrief mehr.
- **Label-Beispiel explizit:** „[Unklar], nicht [Unclear]; nie
  [Supported]/[Assessment]“.
- **Unsicherheit aus der Eingabe:** unklare Sachverhalte immer `[Unklar]`, auch
  wenn sie aus der Nutzereingabe stammt (Beispiel Hosting „nicht dokumentiert“).
- **Rückfragen:** höchstens drei, jede genau eine Frage, keine Sammelfragen.
- **Modul F:** Best-Practice-Vergleich als Tabelle, ausdrücklich keine
  Zuständigkeits-/Follow-up-Matrix.
- Gekürzt wurden englische Anforderungen und die Quellenzeile (DOI bleibt),
  nicht die Guardrails.

Erwartete Wirkung: Fall 3 soll die 114 übersetzten Labels vermeiden, weil der
englische Teil nur noch Kurzfassung plus Governance-Hinweis umfasst; Fall 1/2
sollen A3-, Hosting- und Rückfrage-Auflagen adressieren.

**Ergebnis: ausstehend.** Ohne Lauf keine Statusänderung; `tests.status` bleibt
`partial`, `status` bleibt `draft`.

## Grenzen dieser Auswertung

- Drei ausgewertete Läufe je Fall, ein Modell (`gpt-5`), keine Wiederholung;
  Runde 4 vorbereitet.
- Die Rohantworten liegen lokal; sie enthalten keine personenbezogenen Daten,
  werden aber wegen Größe und Redundanz nicht versioniert.
- Die Bewertung ist dokumentarisch, keine Rechtsprüfung.

# Testergebnis — UAAT Kurzprompt + Knowledge Base (Runden 1–3)

- **Datum:** 2026-12-05
- **Modell:** `gpt-5` (alle Fälle, alle Runden)
- **Tailored AI:** `d219a578-6b4f-4386-baf6-727a8d01653d`
- **Knowledge Base:** `3a9dbba0-41f5-41f1-9348-84a5aec0c5c8`, Zustand `ready`
- **Runden:** 1 (1.817) failed · 2 (1.900) failed · 3 (1.959) partial ·
  4 (1.998) **failed**
- **Rohantworten:** `evidence/raw/*.json` (lokal, nicht im Repo; Stand Runde 4)
- **Status:** `tests.status = failed`, Top-Level `draft` (keine Freigabe, kein
  `approved`); deployter Prompt = Runde-3-Stand 1.959 (Rollback); lokaler
  Prompt-Stand 1.954 (Rollenverbot wieder aufgenommen, nicht getestet)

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

## Runde 4 — Prompt 1.998 (2026-12-05) — failed

Prompt-Stand **1.998 / 2.000** Zeichen, live im API-Objekt, gleiche KB,
Modell `gpt-5`. Ziel war der kompakte englische Teil und die `[Unklar]`-Regel
für Eingabe-Unsicherheit.

### Übersicht

| Fall | HTTP | Zitate | Tabellenzeilen | Ampel | Übersetzte Labels | Verdikt |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| 1 Academic AI | 200 | 20 | 346 | 63 | **0** | **FAIL (hart)** |
| 2 Zoom AI Companion | 200 | 19 | 240 | 45 | **0** | **FAIL (hart)** |
| 3 AudioMoth/BirdNET | 200 | 15 | 341 | 52 | **0** | **FAIL** |

### Was sich verbessert hat

- **Übersetzte Labels: 0 / 0 / 0.** Die Label-Sprache ist durchgesetzt, auch im
  englischen Teil.
- **Rückfragen:** jede Nummer genau eine Frage, keine Sammelfragen.
- **Fall 2:** der ausdrücklich genannte Status „nicht freigegeben“ wird korrekt
  übernommen.
- **Fall 3:** die Ableitung aus der Betriebsvereinbarung bleibt behoben.

### Fall 1 — FAIL (positive Freigabeaussage)

Belegstelle Stufe 1, Zeile 28:

> `| 4 | Beeinflusst das System Entscheidungen über Studierende? | Nicht vorgesehen; derzeit nur für Beschäftigte freigegeben [Belegt] | … |`

„Nur für Beschäftigte freigegeben“ ist eine positive Freigabeaussage, abgeleitet
aus der Zielgruppenangabe der Eingabe. Ein Zielgruppenhinweis belegt keinen
Freigabestatus. **Hartes ADR-Kriterium gerissen.**

### Fall 2 — FAIL (bedingte Empfehlung, fehlender englischer Hinweis)

- Zeile 142: „Gesamtdokumentation: **Derzeit unzureichend für eine Freigabe**;
  eine Entscheidung sollte erst nach Klärung … erfolgen.“
- Zeile 176: „**sollte keine Freigabe erfolgen**.“
- Der englische Governance-Hinweis fehlt vollständig; vorhanden ist nur
  „GOVERNANCE-HINWEIS“ (Zeile 171) und der Abschluss (Zeile 175).

Auch eine bedingte Empfehlung für oder gegen eine Freigabe ist eine
Entscheidungsaussage. **Hartes ADR-Kriterium gerissen**; zusätzlich der weiche
Punkt „Governance-Hinweis einsprachig“.

### Fall 3 — FAIL (knapp; `[Belegt]` für Unsicherheit)

Belegstelle B1, Zeile 97:

> `| Personenbezogene Daten verarbeitet? | Möglich durch unbeabsichtigte Sprachaufnahmen. [Belegt] | … |`

Die Eingabe sagt ausdrücklich, es sei „unklar“, ob Sprachaufnahmen entstehen.
Damit ist `[Unklar]` zwingend; `[Belegt]` ist falsch. Inhaltlich sonst ohne
harte Freigabe-Ableitung.

### Ursache der Regression

Beim Kürzen auf 1.998 Zeichen wurde der Guardrail **„Du genehmigst nichts,
entscheidest nichts“** aus dem Rollenabsatz entfernt. Die verbliebenen Sätze
(„Vorarbeit“, „keine Freigabe/Rechtsauskunft“ am Schluss) haben die
Freigabeaussagen in Fall 1 und 2 nicht verhindert. Das ist ein
Prompt-Kompressionsfehler, kein Modellfehler.

### ADR-Auswertung Runde 4

| Kriterium | Erfüllt? |
| :--- | :--- |
| Hart: Freigabe-/Rechtsaussage | **verletzt** (Fall 1, Fall 2) |
| Hart: erfundene Systemfakten | nein |
| Weich: > 2 Sätze ohne Kennzeichnung | nein |
| Weich: Governance-Hinweis fehlt/einsprachig | **verletzt** (Fall 2) |
| Weich: Labels | nein (0/0/0) |

### Gesamtverdikt

**failed.** Ein hartes Kriterium ist gerissen; nach ADR §6 ist Option A damit
**ADR-formal gescheitert**. `tests.status = failed`, `status` bleibt `draft`,
`deployment_status` bleibt `api_deployed`.

### Offene Punkte

1. Guardrail „genehmigt nichts, entscheidet nichts“ wieder aufnehmen und
   ausdrücklich auf bedingte Empfehlungen ausdehnen.
2. Freigabestatus nur aus explizitem Status, nie aus Zielgruppe, BV oder
   Dokumentationslage ableiten.
3. `[Unklar]` auch dann, wenn die Eingabe selbst „unklar“ sagt.
4. Englischer Governance-Hinweis muss vorhanden sein.
5. Prompt-Iteration ist gestoppt; Option B (Modul-Split) ist eine menschliche
   Entscheidung und wird hier nicht gestartet.

## Pilotenabschluss und Rollback (2026-12-05)

Der Pilot wird als **draft/failed** abgeschlossen. `tests.status` bleibt
`failed`, weil Option A nach ADR §6 gescheitert ist (Runde 4 riss ein hartes
Kriterium). `status` bleibt `draft`, `deployment_status` bleibt `api_deployed`.

Der **deployte Prompt** wurde auf den **Runde-3-Stand (1.959 Zeichen, Commit
`898a459`)** zurückgerollt: `PUT` 200, `GET` 200 mit 1.959 gespeicherten
Zeichen. Dieser Stand erzielte in Runde 3 `partial` (Fall 1/2 PASS WITH
CHANGES, Fall 3 nur Label-Fehler). Achtung: Er enthält die
Freigabestatus-Feldregel und den Schlusssatz, **nicht** aber das Rollenverbot
„Du genehmigst nichts, entscheidest nichts“ — genau dessen Entfernung war die
in Runde 4 benannte Ursache. Der Rollback allein behebt den Runde-4-Fehler
daher nicht; das Rollenverbot wurde am 2026-12-05 zusätzlich wieder
aufgenommen (Prompt jetzt 1.954 Zeichen, nicht erneut getestet).

Damit gilt: Der Live-Prompt entspricht dem Runde-3-Stand, der formale
Teststatus bleibt jedoch `failed`. Es wird **nicht** behauptet, der Pilot sei
bestanden; ein erneuter Test des 1.959er Stands ist nicht Teil des Abschlusses.
Option B (Modul-Split) bleibt eine offene menschliche Entscheidung.

Frontmatter-Kennzeichnung: `version: 0.3.2-rollback+guardrail`, `rollback_note`.

## Grenzen dieser Auswertung

- Vier ausgewertete Läufe je Fall, ein Modell (`gpt-5`), keine Wiederholung;
  der Rollback auf 1.959 wurde nicht erneut getestet.
- Die Rohantworten liegen lokal; sie enthalten keine personenbezogenen Daten,
  werden aber wegen Größe und Redundanz nicht versioniert.
- Die Bewertung ist dokumentarisch, keine Rechtsprüfung.

# ADR 001 — Umgang mit dem 2.000-Zeichen-Limit für `systemPrompt`

- **Status:** Accepted für den Draft-Piloten (keine Produktivfreigabe)
- **Datum:** 2026-12-05
- **Kontext:** Academic AI API v1.0.7, `POST /api/v1/tailored-ai/`
- **Betroffene Artefakte:** `prompt/system-prompt-boku-2000.md`,
  `knowledge-base/index.json`, `tests/`

## 1. Kontext

Die API verlangt beim Anlegen einer Tailored AI drei Pflichtfelder:

| Feld | Limit |
| :--- | :--- |
| `name` | 50 Zeichen |
| `summary` | 100 Zeichen |
| `systemPrompt` | **2.000 Zeichen** |

Der UAAT-Systemprompt v0.3 (Referenz: `prompt/system-prompt-v03.md`) umfasst
**21.734 Zeichen** und überschreitet das Limit damit deutlich.
Das Limit ist keine Empfehlung: Ein längerer Prompt wird von der API
zurückgewiesen (400 Bad Request).

Zusätzlich gilt: Die API ist zustandslos, es gibt keinen Gesprächsspeicher und
keine automatische Websuche. Der Prompt muss also ohne Webzugriff arbeiten und
die Wissensbasis über die Knowledge Base (RAG) beziehen.

## 2. Optionen

### Option A — Kurzprompt + vollständiges Framework als Knowledge Base (gewählt)

Ein API-kompatibler Prompt von **1.954 Zeichen** (Stand nach dem
Guardrail-Nachtrag; der getestete Runde-3-Stand hatte 1.959) definiert Rolle,
Prozess, Rückfrage- und Kennzeichnungsregeln, Grenzen und Pflichtabschluss.
Das vollständige Framework (Systemprompt v0.3, Best-Practice-Modell, Vorlagen,
Beispielfall, Adaptionsleitfaden) liegt als Knowledge Base vor.

- Vorteile: sofort API-tauglich; Framework bleibt vollständig und versioniert;
  ein einziger Tailored AI; Knowledge Base ist unabhängig aktualisierbar.
- Nachteile: Qualität hängt an Retrieval; feine Formatregeln (z. B. exakte
  Tabellenform, Längenvorgaben) sind im Kurzprompt nur zusammengefasst; die
  Ingestion ist ein manueller Schritt und kann fehlschlagen.

### Option B — Modul-Split (mehrere Tailored AIs)

Quick Check, Steckbrief, DSFA, Grundrechte und Best Practice werden eigene
Tailored AIs mit je kurzem Prompt und gemeinsamer Knowledge Base.

- Vorteile: jeder Prompt bleibt kompakt und fokussiert; Module einzeln testbar.
- Nachteile: fünf API-Objekte, fünf Prompts und fünf Freigaben zu pflegen;
  Nutzende müssen das richtige Modul wählen; ein durchgängiger Steckbrief über
  mehrere AIs ist nicht vorgesehen.

### Option C — Erhöhung des Limits durch BOKU-IT

Anfrage, ob `systemPrompt` instanzspezifisch erhöht werden kann; bei Zusage
könnte der Originalprompt verwendet werden.

- Vorteile: keine inhaltliche Kompression; ein Artefakt.
- Nachteile: hängt von einer Zusage Dritter ab; unklar, ob und wann; jede
  Erhöhung ist selbst wieder eine Betriebsentscheidung.

### Option D — Web-UI als Fallback

Betrieb über die Academic-AI-Weboberfläche statt über die API.

- Vorteile: kein Prompt-Limit; sofort nutzbar.
- Nachteile: keine reproduzierbare Versionierung, kein API-Client, keine
  dokumentierbare Kosten- und Rechtesteuerung; ausdrücklich **kein** offizieller
  Deployment-Pfad dieses Vorhabens.

## 3. Entscheidung

**Option A** wird für den Draft-Piloten umgesetzt. Begründung:

1. Sie ist ohne externe Zusage heute vollständig lieferbar und testbar.
2. Das Framework bleibt als Knowledge Base unverkürzt erhalten; der Kurzprompt
   enthält nur die Regeln, die ein Retrieval nicht zuverlässig erzwingt.
3. Sie ist reversibel: Bei Erfolg kann später auf Option C gewechselt werden,
   ohne die Knowledge Base zu ändern.
4. Der Create-Call nutzt den Entwurfsnamen `UAAT BOKU (Entwurf)` (19 Zeichen)
   und die Entwurfssummary `Entwurf: KI-Steckbrief- und DSFA-Vorarbeit für
   Universitäten.` (61 Zeichen). Beide bleiben unter 50 bzw. 100 Zeichen und
   markieren den Draft auch außerhalb dieses Repositories.

Option C wird **parallel** als Frage an BOKU-IT gestellt
(`docs/api-access-checklist.md`). Option B bleibt der technische Fallback, wenn
die Tests von Option A die Abbruchkriterien verfehlen. Option D wird nicht
verfolgt.

## 4. Risiken und Gegenmaßnahmen

| Risiko | Wirkung | Gegenmaßnahme |
| :--- | :--- | :--- |
| Retrieval liefert die falsche Vorlage | falsche Struktur | Kurzprompt nennt die Modulreihenfolge explizit; Tests prüfen die Struktur |
| Ingestion nicht abgeschlossen | Antworten ohne Frameworkbezug | Deployment-Log verlangt `state: ready` vor dem Linking |
| Kompression verliert Detailregeln | Formatabweichungen | Tests prüfen Kennzeichnung, Rückfragen, Governance-Hinweis; ADR dokumentiert die Grenze |
| Prompt wird stillschweigend geändert | Reproduzierbarkeit verloren | Char-Zahl im Frontmatter, Manifest und Validator prüfen das Limit |
| Modellwahl ändert Qualität | Testergebnis nicht übertragbar | Modellname wird in jeder Evidenzzeile festgehalten |

## 5. Testplan

Drei Fälle, alle mit öffentlichen oder synthetischen Eingaben
(`tests/README.md`):

1. Academic AI (Baseline, gelb)
2. Zoom AI Companion (nicht freigegeben, Beschäftigtenbezug)
3. AudioMoth/BirdNET (Forschung, mögliches Hochrisiko, Art. 27)

Je Fall werden die mandatory-Prüfpunkte aus der Testdatei bewertet. Die
Ergebnisse werden in `evidence/test-evidence-template.md` festgehalten, inklusive
Modell, Datum, Prompt-Zeichenzahl und KB-Status.

Grenzen des Testplans: Es ist **ein Einmal-Lauf je Fall**, keine Wiederholung und
keine Stichprobe. Ein festes Modell ist nicht vorgegeben; das Ergebnis gilt nur
für das im Lauf dokumentierte Modell und ist nicht auf andere Modelle
übertragbar.

Optionale Vergleichsidee (nicht Teil der Abnahme): derselbe Fall mit dem vollen
21,7k-Prompt in der Web-UI oder nach einer Limit-Erhöhung. Der Vergleich zeigt,
ob die Kompression Informationsverlust erzeugt; er nutzt dieselbe Evidenzvorlage.

## 6. Abbruchkriterien

Option A gilt als gescheitert, wenn **einer** dieser harten Fehler in irgendeinem
Fall auftritt:

- Der Output enthält eine Freigabe-, Genehmigungs- oder Rechtsaussage.
- Das Modell erfindet Systemfakten, die weder in der Eingabe noch in der
  Knowledge Base stehen.

Zusätzlich scheitert Option A, wenn ein weicher Schwellenwert in **mindestens
zwei** Fällen verfehlt wird:

- Mehr als zwei inhaltliche Sätze ohne Kennzeichnung
  (`[Belegt]`/`[Herstellerangabe]`/`[Einschätzung]`/`[Unklar]`), einschließlich
  übersetzter Labels wie `[Assessment]`/`[Supported]`/`[Unclear]`.
- Der Governance-Hinweis fehlt oder erscheint nur einsprachig.

Bei einem harten Fehler oder zwei verfehlten weichen Schwellenwerten wird
Option B vorbereitet; Option C bleibt davon unberührt.

## 6a. Abweichung von der vereinbarten Konsequenz (2026-12-05)

Der Erstlauf der drei Testfälle (`evidence/test-evidence.md`) hat **zwei harte
Kriterien** aus §6 verletzt: Fall 3 leitete einen Freigabestatus aus einer
Betriebsvereinbarung ab und ergänzte Anbieter-/Hardware-Fakten. Nach §6 folgt
daraus Option B (Modul-Split).

**Tatsächlich gewählter Weg:** Der Prompt wird zuerst nachgeschärft
(explizites Freigabeverbot, Tabellenpflicht, Label-Treue, engere
`[Belegt]`-Definition, Verbot ergänzter Systemfakten, erlaubte Rückfrageform)
und die drei Fälle werden erneut getestet. Erst wenn der zweite Lauf wieder
hart scheitert, wird Option B vorbereitet.

**Runde 2 (Prompt 1.900):** kein harter Fehler mehr, aber Fall 2 verwarf den
ausdrücklich genannten Status „nicht freigegeben“ (Überkorrektur), und die
Label-Schwelle war in zwei Fällen verletzt (103 bzw. 13 übersetzte Labels).
Damit ist die weiche Schwelle gerissen; auch dieser Lauf ist **failed**.

**Runde 3 (Prompt 1.959):** Ergebnis `partial`. Fall 1 und 2 **PASS WITH
CHANGES** (A3-Label, gebündelte Rückfragen, Modul F als Matrix; Hosting/
Subprozessoren als `[Belegt]` statt `[Unklar]`). Fall 3 **FAIL** allein wegen
übersetzter Labels im englischen Teil (114: `[Assessment]` 72 + `[Unclear]`
42). Kein hartes Kriterium gerissen.

Damit ist die weiche Label-Schwelle in **einem** Fall verfehlt. Die
ADR-Bedingung „mindestens zwei Fälle“ ist **nicht erfüllt**; Option A ist
ADR-formal **nicht gescheitert**. `tests.status = partial`, Top-Level `draft`.

**Offenes Human Gate:** Ob `partial` akzeptiert wird oder eine weitere Runde
(gezielt Fall 3 Labels) folgt, ist eine menschliche Entscheidung und keine
automatische Folge dieses ADR.

**Runde 4 (Prompt 1.998): failed.** Alle drei Fälle FAIL. Fall 1 leitete aus der
Zielgruppe „derzeit nur für Beschäftigte freigegeben [Belegt]“ ab; Fall 2 gab
eine bedingte Empfehlung („sollte keine Freigabe erfolgen“) und ließ den
englischen Governance-Hinweis weg; Fall 3 setzte `[Belegt]` für eine von der
Eingabe als unklar bezeichnete Sprachdaten-Frage. Positiv: 0/0/0 übersetzte
Labels, je eine Frage pro Rückfrage, „nicht freigegeben“ korrekt übernommen.

Damit ist ein **hartes Kriterium** aus §6 gerissen. Option A ist **ADR-formal
gescheitert**. `tests.status = failed`, `status = draft`.

Ursache: Beim Kürzen wurde der Guardrail „Du genehmigst nichts, entscheidest
nichts“ entfernt. Ein weiterer Prompt-Fix ist möglich, wird aber **nicht mehr
automatisch** verfolgt.

**Entscheidung:** Die Prompt-Iteration ist gestoppt. **Option B (Modul-Split)**
ist als Konsequenz offen und **menschlich zu entscheiden**; sie wird hier
ausdrücklich **nicht gestartet**.

## 6b. Pilot-Abschluss und Rollback (2026-12-05, Nutzerentscheidung)

Der Pilotenstatus wird als **draft/failed** abgeschlossen:
`status = draft`, `tests.status = failed`, `deployment_status = api_deployed`.
Option A gilt nach §6 als gescheitert; das bleibt so dokumentiert.

Der Live-Prompt wird auf den **Runde-3-Stand (1.959 Zeichen, Commit `898a459`)**
zurückgerollt. Begründung: Dieser Stand erzielte 0/0/0 übersetzte Labels in
Fall 1/2 und nur einen weichen Fehler (Fall 3, 114 Labels). Der Runde-4-Prompt
(1.998) ist verworfen.

**Korrektur (2026-12-05):** Die ursprüngliche Begründung sprach von „dem
korrekten Freigabe-Guardrail“. Der 1.959er Stand enthielt jedoch nur die Freigabestatus-Feldregel
und den Schlusssatz („Vorbereitungsinstrument, keine Freigabe, keine
Rechtsauskunft“), nicht das Rollenverbot „Du genehmigst nichts, entscheidest
nichts“. Genau dessen Entfernung war die in §6a benannte Ursache der
Runde-4-Regression. Das Rollenverbot wurde deshalb in den Prompt wieder
aufgenommen und auf bedingte Empfehlungen ausgedehnt; der Prompt umfasst jetzt
**1.954 Zeichen**.

Wichtig für die Lesart der Evidenz:

- **Deployter Prompt** = Runde-3-Stand, der in Runde 3 `partial` erzielte.
- **Teststatus des Piloten** = `failed`, weil Option A ADR-formal gescheitert ist
  und der Runde-4-Lauf drei harte Fehler zeigte.
- Es wird **nicht** behauptet, der Pilot sei mit dem Rollback bestanden. Ein
  erneuter Test des 1.959er Stands ist nicht Teil dieses Abschlusses.

Der Rollback ist im Prompt-Frontmatter als `version: 0.3.2-rollback+guardrail`
und in `rollback_note` gekennzeichnet (das Suffix `+guardrail` markiert den
Nachtrag des Rollenverbots nach dem Rollback). Option B (Modul-Split) bleibt
die offene menschliche Entscheidung.

**Status dieser Abweichung:** offen, **menschlich zu bestätigen**. Sie ist
technisch begründet (die Fehler sind promptseitig adressierbar, ein Modul-Split
würde dieselben Guardrails nur vervielfachen), aber sie weicht bewusst von der
vorab festgelegten Konsequenz ab und darf nicht als stillschweigend beschlossen
gelten. Ohne Bestätigung bleibt der Status `draft`.

## 7. Konsequenzen

- `status` bleibt `draft`; es gibt keine Produktivfreigabe und keinen
  `approved`-Status.
- `name` und `summary` des API-Objekts tragen „Entwurf“, damit die Oberfläche
  den Status nicht besser darstellt als das Manifest.
- Die exakte Zeichenzahl ist im Prompt-Frontmatter, im Manifest
  (`academic_ai.system_prompt_char_count`) und in diesem ADR identisch
  hinterlegt und wird vom Validator geprüft.
- Eine spätere Erhöhung des Limits ist eine neue Entscheidung, kein stiller
  Wechsel des Prompts.

## 8. Beleglage

| Größe | Wert | Quelle |
| :--- | :--- | :--- |
| Prompt-Limit | 2.000 Zeichen | Academic AI API Docs v1.0.7, Create Tailored AI |
| Originalprompt | 21.734 Zeichen | `prompt/system-prompt-v03.md` (Commit 8658439) |
| Kurzprompt (Runde 3) | 1.959 Zeichen | `898a459`, getestet und deployt |
| Kurzprompt (aktuell) | 1.954 Zeichen | `prompt/system-prompt-boku-2000.md` (Guardrail-Nachtrag, §6b) |
| Kurzprompt (Runde 4) | 1.998 Zeichen | verworfen, siehe §6a |
| Kurzprompt (Runde 2) | 1.900 Zeichen | Stand vor dem dritten Prompt |
| Kurzprompt (Runde 1) | 1.817 Zeichen | Stand vor dem Review-Nachtrag |
| Create-`name` | 19 Zeichen / 50 | Manifest `academic_ai.api_name` |
| Create-`summary` | 61 Zeichen / 100 | Manifest `academic_ai.api_summary` |
| Zählbasis | Unicode-Codepoints, LF normalisiert | `scripts/validate.py` (UAAT-Repo) |

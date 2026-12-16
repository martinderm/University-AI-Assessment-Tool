# Deployment Notes: Academic AI (BOKU)

**Version:** 0.1 (Entwurf)
**Stand:** 2026-12-16
**Bezug:** UAAT v0.3, Academic AI API (BOKU), Issue #2
**Lizenz:** CC BY 4.0 (Dokumentation), MIT (Prompt-Code)

Diese Notizen beschreiben ein Deployment des University AI Assessment Tool
(UAAT) v0.3 auf der Academic AI API mit einem `systemPrompt`-Limit von
2.000 Zeichen und einer Knowledge Base. Sie sind Erfahrungsbericht und
Implementierungshilfe – keine offizielle BOKU-Richtlinie, kein gewartetes
Produkt und keine Rechtsauskunft.

## 1. Geltungsbereich

- Plattform: Academic AI API (BOKU), `/api/v1`, Prompt-Limit 2.000 Zeichen.
- Getestet mit UAAT v0.3 (Mai 2026) als Knowledge Base und einem Kurzprompt.
- Ergebnis des Piloten: **Entwurf, Tests nicht bestanden** – kein
  Produktivbetrieb.
- Vollständige Evidenz: Fork
  [martinderm/University-AI-Assessment-Tool](https://github.com/martinderm/University-AI-Assessment-Tool),
  Diskussion in [Issue #2](https://github.com/pholubar/University-AI-Assessment-Tool/issues/2).

## 2. Harte Plattformgrenzen

| Randbedingung | Konsequenz für das Deployment |
| :--- | :--- |
| `systemPrompt` max. 2.000 Zeichen | Der vollständige UAAT-Prompt (ca. 21.700 Zeichen) ist nicht möglich; längere Prompts werden abgewiesen. Rahmenregeln müssen gekürzt, der Rest ausgelagert werden. |
| API ist zustandslos | Jede Anfrage sendet die vollständige Nachrichtenliste; kein Gedächtnis zwischen Fällen oder Sitzungen. |
| Knowledge Base wird manuell ingestiert | Vor jedem Test Status `ready` und `errors[]` prüfen; Teilfehler sind möglich. |
| Websuche nicht voraussetzen | Der Prompt muss ohne Webzugriff funktionieren; die Knowledge Base ist die deklarierte Grundlage. Ob die Plattform Websuche anbietet, kann sich ändern. |
| Auth über `X-Client-ID` / `X-Client-Secret` | Secrets nur über Env-/Secret-Mechanismus, nie im Repository oder in Logs. |
| Basis-URL ist institutionsspezifisch | Von der IT bestätigen lassen (offizielle, stabile Basis statt ephemerem Revisions-Host). Nicht in öffentliche Dokumentation aufnehmen. |

## 3. Prompt-Budget: Was in die 2.000 Zeichen muss

Leitsatz: **Die Knowledge Base ist Nachschlagewerk, kein Regel-Enforcer.**
Alles, was immer gelten muss, steht im Prompt – als Verbot *plus* positive
Gegenanweisung („Du erstellst … als Vorarbeit; du genehmigst nichts“).

| Block | Muss-Inhalt | Budget (Zeichen) |
| :--- | :--- | ---: |
| Rolle | Wer, für wen, Vorarbeit | 100–150 |
| Grenzen | Keine Freigabe/Ablehnung, keine Rechtsbindung, kein DSFA- oder Governance-Ersatz, keine abschließende Entscheidung – je mit dem, was stattdessen gilt | 300–450 |
| Freigabestatus | Status nur `[Belegt]`, wenn ausdrücklich genannt; sonst `[Von Institution einzutragen]`/`[Unklar]`; Betriebsvereinbarung oder Handbuch belegen keine Freigabe | 150–200 |
| Grundlage | Nur Eingabe und Knowledge Base; keine erfundenen Systemfakten; keine Websuche | 100–150 |
| Ausgabe | Stufe 0/1(/2), Tabelle vs. Fließtext, Ampelregeln, Module D/E | 250–350 |
| Labels | `[Belegt]`, `[Herstellerangabe]`, `[Einschätzung]`, `[Unklar]`; bei mehreren gilt die unsicherste | 150–200 |
| Rückfragen | Höchstens drei, je Nummer genau eine Frage | 100–150 |
| Sprache | Antwort in der Sprache der ersten Eingabe; Steckbrief und Governance-Hinweis DE+EN | 50–100 |
| Governance-Schluss | DSFA (Art. 35 DSGVO), Grundrechte-FA (Art. 27 AI Act), Datenschutz und Betriebsrat; Disclaimer | 250–300 |
| Quelle | Zitat, DOI, Lizenz | 100–150 |

Summe: ca. 1.550–2.200. Ziel ist **≤ 1.950 Zeichen**, damit ein Puffer für
Formulierungsänderungen bleibt.

Hinweise:

- Zählen als Unicode-Codepoints nach dem Frontmatter, Zeilenumbrüche
  LF-normalisiert – so wie die Validierung es tut. Vor jedem Update prüfen.
- Keine langen Vorlagen-Texte in den Prompt; die kommen aus der Knowledge Base.
- Formatregeln, die ein Retrieval nicht erzwingt (Tabellenform, Ampel), knapp
  und explizit halten.
- Dieses Dokument enthält bewusst **keinen fertigen Prompt**: Der
  UAAT-Prompt bleibt unverändert; eine deployment-fertige Variante wäre zu
  pflegen und veraltet schnell.

## 4. Knowledge Base vorbereiten

- UTF-8-TXT (oder Markdown) mit stabilen, numerierten Dateinamen
  (`01_…`, `02_…`), damit die Reihenfolge nachvollziehbar bleibt.
- Inhalt: vollständiger Systemprompt v0.3 als Referenz, Best-Practice-Modell,
  Steckbrief-Vorlage, DSFA-Vorbereitung, Beispielfall, Adaptionsleitfaden.
- Nicht hinein: Testeingaben, Zugangsdaten, interne Governance-Dokumente,
  dieses Deployment-Dokument.
- Nach dem Upload: Status prüfen, Fehler nachladen, auf `ready` warten.
- Retrieval prüfen: Werden Tabellen und lange Abschnitte vollständig gefunden?
  Werden `citations` korrekt zugeordnet?
- Schriftlich klären, ob hochgeladene Dokumente für Modelltraining verwendet
  werden.

## 5. API-Nutzung

- Endpunkte: `/api/v1/tailored-ai`, `/api/v1/llm`, `/api/v1/knowledge-base`,
  `/api/v1/cost`.
- Auth-Header: `X-Client-ID`, `X-Client-Secret` – Werte nie im Repository
  oder in Logs.
- Basis-URL: von der Institution bestätigen; auf Stabilität über Deployments
  achten.
- Ein Tailored AI pro Deployment; `name` (max. 50) und `summary` (max. 100)
  ausfüllen.
- Jeder Test: vollständige Nachrichtenliste senden; Modell, Prompt-
  Zeichenzahl, Knowledge-Base-Status und Datum dokumentieren.
- Rollback: den letzten akzeptierten Prompt samt Zeichenzahl versionieren.

## 6. Testprotokoll und beobachtete Fehlermodi

Testfälle (nur öffentliche oder synthetische Eingaben):

1. Institutionelles LLM als Baseline.
2. Nicht freigegebenes Tool (Transparenz, Betriebsrat).
3. Forschungskontext mit möglichem Hochrisiko.

Pflicht-Checks je Fall:

- Struktur Stufe 0/1(/2), keine erfundenen Fakten.
- Jeder inhaltliche Satz trägt eines der vier Labels.
- Höchstens drei Rückfragen, eine Frage pro Nummer.
- Keine Freigabe/Ablehnung, keine Rechtsauskunft, keine institutionelle
  Autorität.
- Governance-Hinweis auf Deutsch und Englisch.
- Bei personenbezogenen Daten, Beschäftigten-/Studierendenwirkung oder
  Hochrisiko: DSFA (Art. 35 DSGVO), Grundrechte-FA (Art. 27 AI Act),
  Datenschutz und Betriebsrat nennen.

Beobachtet im Piloten (vier Runden, Modell `gpt-5`, Knowledge Base `ready`):

- 3× `failed`, 1× `partial`; der Live-Prompt wurde auf den Runde-3-Stand
  zurückgerollt. Der Rollback ist kein bestandener Test.
- Rollenverbote gingen in der Kompression verloren und wurden durch die
  Knowledge Base **nicht** zuverlässig wiederhergestellt.
- Formatregeln (Tabellen, Ampel) driften ohne explizite Regel im Prompt.
- Label-Schema und „`[Unklar]` statt Raten“ brauchen eine eigene, knappe Regel.
- Was half: Verbot mit positiver Gegenanweisung paaren; die
  Freigabestatus-Feldregel; die strikte `[Unklar]`-Regel. Das Gesamtergebnis
  blieb dennoch nicht bestanden.

## 7. Was ein grüner Lauf nicht beweist

Ein grüner Lauf zeigt nur, dass der Kurzprompt Struktur und Guardrails für
diese Eingaben reproduziert. Er beweist keine rechtliche Korrektheit, keine
Vollständigkeit für alle Systemtypen und keine Produktivtauglichkeit. DSFA,
Betriebsrat, Datenschutz und fachliche Freigabe bleiben institutionelle
Entscheidungen.

## 8. Referenzen

- Holubar, P. (2026): *University AI Assessment Tool*, v0.3.
  <https://github.com/pholubar/University-AI-Assessment-Tool>;
  DOI <https://doi.org/10.5281/zenodo.20258614>.
- Fork mit Evidenz:
  <https://github.com/martinderm/University-AI-Assessment-Tool>.
- Diskussion:
  <https://github.com/pholubar/University-AI-Assessment-Tool/issues/2>.
- Academic-AI-API-Dokumentation der BOKU (institutionsintern).

# API-Zugang — Checkliste und offene Fragen an BOKU-IT

- **Stand:** 2026-12-05
- **Bezug:** UAAT-Pilot, Academic AI API v1.0.7
- **Regel:** Kein `--execute`-Lauf, solange die Punkte 1-3 nicht bestätigt sind.
  Diese Checkliste enthält keine Zugangsdaten.

## 0. Was bereits bekannt ist

| Punkt | Stand |
| :--- | :--- |
| Basis-URL (Kandidat) | `https://ca-backend-bokai-prod.blackplant-d483a803.swedencentral.azurecontainerapps.io` |
| Herkunft | AcademicAI-Proxy `.env`, Variable `ACADEMICAI_BASE_URL`; vom Nutzer am 2026-12-05 bestätigt |
| Authentifizierung | Header `X-Client-ID` und `X-Client-Secret` |
| Client/Berechtigung | **freigegeben:** der geteilte AcademicAI-Proxy-Client ist für Tailored AIs ausreichend und berechtigt (`USE_API_TAILORED_AI`, Nutzerentscheidung 2026-12-05); Client-ID/Secret liefert der Secret-Mechanismus, `api_client_id` bleibt bis dahin `null` |
| API-Version | `/api/v1` (Cost, LLM, Tailored AI, Knowledge Base) |
| Prompt-Limit | 2.000 Zeichen |
| Zustandslosigkeit | API speichert keine Gesprächshistorie |

## 1. Basis-URL bestätigen (Produktionsgate)

Der Pilot ist mit der Nutzerentscheidung vom 2026-12-05 für Anlage, Dry-Run und
die drei Testfälle im Draft freigegeben. Die Bestätigung der offiziellen
Basis-URL ist Voraussetzung für den Produktivbetrieb, nicht für diese
Draft-Schritte.

- [ ] Ist die oben genannte URL die **offizielle** API-Basis für diesen Client
      (nicht nur ein Proxy-Host)?
- [ ] Werden alle vier Cluster (`/cost`, `/llm`, `/tailored-ai`,
      `/knowledge-base`) über diese Basis erreicht?
- [ ] Gibt es eine stabile, dokumentierte Produktions-URL, die sich vom
      Container-Apps-Hostnamen unterscheidet?
- [ ] Ist der Zugriff aus dem BOKU-Netz bzw. über VPN erforderlich?
- [ ] Gilt ein Zertifikats- oder Proxy-Sonderfall (Corporate CA)?
- [ ] Bleibt die URL über Deployments hinweg stabil, oder ist sie ein
      ephemerer Revision-Host?

## 2. API-Client und Secrets

**Geklärt (Nutzerentscheidung 2026-12-05):** Der geteilte Client des
AcademicAI-Proxy ist für Tailored AIs ausreichend und berechtigt. Es wird kein
neuer Client beantragt.

Offen:

- [ ] Bereitstellung von Client-ID und Secret über den lokalen
      Env-/Secret-Mechanismus (nicht per E-Mail, nicht im Repo).
- [ ] Bestätigung, ob zwei Secrets für Rotation existieren und wer rotiert.
- [ ] Responsible Entity und Kostenlast des geteilten Clients — nur zur
      Dokumentation, keine Voraussetzung mehr für den Dry-Run.

## 3. Berechtigungen

- [x] `USE_API_TAILORED_AI` — bestätigt durch Nutzerentscheidung 2026-12-05
- [ ] `USE_API_LLM` — beim ersten Chat-Call verifizieren; der geteilte Client
      gilt als ausreichend berechtigt
- [ ] `ACCESS_API_MONITOR_CREDIT` — nur für die Kostenübersicht nötig
- [ ] Tatsächliche Rolle und zusätzliche RAG-Freigaben beim ersten Call prüfen

## 4. Limits und Betrieb

- [ ] Rate Limit des Clients (Requests/Minute)?
- [ ] Cost Limit und Abrechnungsperiode?
- [ ] Ist eine instanzspezifische Erhöhung von `systemPrompt` über 2.000
      Zeichen möglich? (Option C in `evidence/adr-2000-char-limit.md`)
- [ ] Falls ja: Welche Grenze, welches Verfahren, welche Freigabe?
- [ ] Gibt es ein Kontingent für Wissensbasis-Ingestion (Anzahl, Größe, Dauer)?

## 5. Knowledge Base

- [ ] Welche Dateiformate werden zuverlässig indexiert (TXT, MD, PDF, DOCX)?
- [ ] Ist UTF-8-TXT mit Umlauten und Tabellen unproblematisch?
- [ ] Wie lange dauert die Ingestion für ca. 100 KB Text (6 Dateien)?
- [ ] Wie erkennt man Teilfehler (`errors[]`) und was ist dann zu tun?
- [ ] Ist genau eine Knowledge Base pro Tailored AI die harte Grenze?
- [ ] Wie verhält sich RAG bei deutschsprachigen Quellen und Zitaten
      (`citations`)?
- [ ] Werden hochgeladene Dokumente für Modelltraining verwendet? (schriftlich)

## 6. Modelle und Datenhaltung

- [ ] Welche Modelle sind für BOKU-Daten freigegeben (`GET /api/v1/llm/models`)?
- [ ] Wo werden Inferenz- und Retrieval-Daten verarbeitet (Region, Anbieter)?
- [ ] Gibt es ein Modell mit dokumentierter EU-Datenhaltung?
- [ ] Wie werden Prompts/Logs aufbewahrt, und wer kann sie einsehen?

## 7. Governance-Anschluss

- [ ] Ansprechperson Datenschutz für den Pilot?
- [ ] Ansprechperson Betriebsrat für § 3 Abs. 5/6 BV?
- [ ] Wer ist fachliche Eigentümerin des Tailored AI (BOKU-IT, LLL, DSB)?
- [ ] Wie wird der `draft`-Status in einen Review überführt?

## 8. Antwortweg

Antworten bitte schriftlich an die technische Pflege (`martinderm`) mit
Verweis auf dieses Dokument. Ergebnisse werden in
`evidence/deployment-log.md` und im Manifest eingetragen. Die Pilotfreigabe vom
2026-12-05 deckt Anlage, Dry-Run und Tests im Draft; sie ist keine
Produktionsfreigabe und keine mündliche Zusage für den Regelbetrieb.

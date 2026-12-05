# API-Zugang — Checkliste und offene Fragen an BOKU-IT

- **Stand:** 2026-12-05
- **Bezug:** UAAT-Pilot, Academic AI API v1.0.7
- **Regel:** Kein `--execute`-Lauf, solange die Punkte 1-3 nicht bestätigt sind.
  Diese Checkliste enthält keine Zugangsdaten.

## 0. Was bereits bekannt ist

| Punkt | Stand |
| :--- | :--- |
| Basis-URL (Kandidat) | `https://ca-backend-bokai-prod.blackplant-d483a803.swedencentral.azurecontainerapps.io` |
| Herkunft | `D:\Programs\AcademicAI-Proxy\.env`, Variable `ACADEMICAI_BASE_URL`; vom Nutzer am 2026-12-05 bestätigt |
| Authentifizierung | Header `X-Client-ID` und `X-Client-Secret` |
| API-Version | `/api/v1` (Cost, LLM, Tailored AI, Knowledge Base) |
| Prompt-Limit | 2.000 Zeichen |
| Zustandslosigkeit | API speichert keine Gesprächshistorie |

## 1. Basis-URL bestätigen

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

- [ ] Wer legt den Client mit `MANAGE_API_CLIENTS` an, und unter welchem
      „Responsible Entity“?
- [ ] Wer erhält Client-ID und Secret, und über welchen Kanal (nicht E-Mail)?
- [ ] Sind zwei Secrets für Rotation vorgesehen, und wer rotiert?
- [ ] Wie werden Secrets im Betrieb abgelegt (Secret Store, nicht `.env` im
      Repo)?
- [ ] Welche Laufzeit/Abteilung trägt die Kosten?

## 3. Berechtigungen

- [ ] `USE_API_TAILORED_AI` — Tailored AI und Knowledge Base
- [ ] `USE_API_LLM` — Chat
- [ ] `ACCESS_API_MONITOR_CREDIT` — Kostenübersicht
- [ ] Welche Rolle ist dem Client zugewiesen, und welche Rolle ist für den
      Pilot vorgesehen?
- [ ] Gibt es zusätzliche Freigaben für RAG/Chat auf Dokumenten?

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
`evidence/deployment-log.md` und im Manifest eingetragen; eine mündliche
Zusage genügt für einen `execute`-Lauf nicht.

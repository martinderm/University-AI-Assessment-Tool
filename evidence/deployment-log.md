# Deployment-Log — UAAT BOKU Tailored AI

**Zweck:** Nachvollziehbarer Nachweis jedes Deployment-Schritts gegen die
Academic AI API. Das Log enthält echte Statuscodes und IDs, aber keine
Zugangsdaten und keine vollständigen Response-Bodies.

## Regeln

- Keine Secrets, keine Client-IDs, keine vollständigen Response-Bodies mit
  personenbezogenen Daten. Nur Statuscodes, IDs (gekürzt), Zustände und
  Artefakt-Hashes.
- Die Pilotfreigabe vom 2026-12-05 deckt Anlage, Dry-Run und die drei Testfälle
  im Draft. Ein Produktivbetrieb braucht zusätzlich die Freigabe der fachlichen
  Eigentümerschaft und die Governance-Schritte aus dem Manifest.
- Vor dem Linking muss die Knowledge Base `state: ready` erreichen.
- Ein fehlgeschlagener Schritt wird nicht überschrieben, sondern als neue Zeile
  ergänzt.

## Umgebung

| Feld | Wert |
| :--- | :--- |
| Basis-URL | `https://ca-backend-bokai-prod.blackplant-d483a803.swedencentral.azurecontainerapps.io` |
| Quelle der Basis-URL | AcademicAI-Proxy `.env`, Variable `ACADEMICAI_BASE_URL`, vom Nutzer bestätigt; offizielle Bestätigung durch BOKU-IT als Produktionsgate offen |
| API-Version | `/api/v1` (Docs v1.0.7) |
| Credentials | geteilter AcademicAI-Proxy-Client, freigegeben (Nutzerentscheidung 2026-12-05); Secret-Bereitstellung über `ACADEMIC_AI_CLIENT_ID` / `ACADEMIC_AI_CLIENT_SECRET` aus der Umgebung offen; nie im Repo |
| Berechtigungen | `USE_API_TAILORED_AI` bestätigt; `USE_API_LLM` (Chat) und `ACCESS_API_MONITOR_CREDIT` (Kosten) beim ersten Call verifizieren |

## Anlage-Parameter (Create-Call)

| Feld | Wert | Grenze |
| :--- | :--- | :--- |
| `name` | `UAAT BOKU (Entwurf)` | 50; 19 Zeichen |
| `summary` | `Entwurf: KI-Steckbrief- und DSFA-Vorarbeit für Universitäten.` | 100; 61 Zeichen |
| `systemPrompt` | `prompt/system-prompt-boku-2000.md` | 2.000; 1.817 Zeichen (Create), aktuell lokal 1.954 |
| `tailored_ai_id` | `d219a578-6b4f-4386-baf6-727a8d01653d` | vergeben am 2026-12-05 |

Der Entwurfsstatus steht bewusst in `name` und `summary`, damit das Objekt auch
in der Academic-AI-Oberfläche nicht als freigegeben erscheint.

## Log

| Datum | Schritt | Endpoint / Ziel | Modus | Ergebnis | Modell | Prompt-Chars | KB-State | Notiz |
| :--- | :--- | :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| 2026-12-05 | Repo-Setup, Overlay, lokale Validierung | — | lokal | ok | — | 1817 | — | Kein API-Kontakt |
| 2026-12-05 (Uhrzeit nicht übermittelt) | Tailored AI anlegen | `POST /api/v1/tailored-ai/` | execute (durch Nutzer, extern) | 201 Created; ID `d219a578-6b4f-4386-baf6-727a8d01653d` | — | 1817 | ausstehend | Name 19/50, Summary 61/100; keine Secrets geloggt |
|  | `list-models` | `GET /api/v1/llm/models` | dry-run |  |  |  |  |  |
|  | `list-tailored-ais` | `GET /api/v1/tailored-ai/` | dry-run |  |  |  |  |  |
| 2026-12-05 (extern) | Knowledge Base anlegen | `POST /api/v1/knowledge-base/` | execute (extern) | KB-ID `3a9dbba0-41f5-41f1-9348-84a5aec0c5c8` | — | — | created | 6 Dateien aus `knowledge-base/upload/` |
| 2026-12-05 (extern) | Ingestion | `POST /api/v1/knowledge-base/3a9dbba0-…/ingest` | execute (extern) | abgeschlossen | — | — | ready | vor dem Testlauf |
| 2026-12-05 | KB verknüpfen | `POST /api/v1/tailored-ai/{id}/knowledge-base` | execute (extern) | verknüpft (GET zeigt 1 KB) | — | — | ready | Verknüpfung im Objekt bestätigt |
| 2026-12-05 | Testfälle 1-3 (Erstlauf) | `POST /api/v1/llm/chat` | execute (extern) | 3 × HTTP 200; 1 hartes FAIL, 2 TEILWEISE | `gpt-5` | 1817 | ready | `evidence/test-evidence.md`, Rohdaten `evidence/raw/*.json` |
| 2026-12-05 | Prompt nachgeschärft | — | lokal | 1900/2000 Zeichen | — | 1900 | ready | Zweiter Lauf ausstehend |
| 2026-12-05 13:07 +01:00 | Prompt im API-Objekt aktualisiert | `PUT /api/v1/tailored-ai/d219a578-…` | execute (diese Session) | **200 OK**, `data.systemPrompt` 1900 Zeichen | — | 1900 | ready | Nur `systemPrompt` gesendet; `name` 19/61 unverändert |
| 2026-12-05 13:07 +01:00 | Update verifiziert | `GET /api/v1/tailored-ai/d219a578-…` | execute (diese Session) | **200 OK**, gespeicherter Prompt 1900 Zeichen, 1 KB | — | 1900 | ready | Zeichenzahl identisch mit lokaler Datei |
| 2026-12-05 (extern) | Testfälle 1-3 (Runde 2) | `POST /api/v1/llm/chat` | execute (extern) | 3 × HTTP 200; Fall 2 FAIL, Fall 3 TEILWEISE, Fall 1 PASS | `gpt-5` | 1900 | ready | `evidence/test-evidence.md` Runde 2 |
| 2026-12-05 13:20 +01:00 | Prompt im API-Objekt aktualisiert (Runde 3) | `PUT /api/v1/tailored-ai/d219a578-…` | execute (diese Session) | **200 OK**, `data.systemPrompt` 1959 Zeichen | — | 1959 | ready | Nur `systemPrompt`; `name` 19/61 unverändert |
| 2026-12-05 13:20 +01:00 | Update verifiziert | `GET /api/v1/tailored-ai/d219a578-…` | execute (diese Session) | **200 OK**, gespeicherter Prompt 1959 Zeichen, 1 KB | — | 1959 | ready | Zeichenzahl identisch mit lokaler Datei |
| 2026-12-05 (extern) | Testfälle 1-3 (Runde 3) | `POST /api/v1/llm/chat` | execute (extern) | 3 × HTTP 200; Fall 1/2 PASS WITH CHANGES, Fall 3 FAIL (114 Labels); **partial** | `gpt-5` | 1959 | ready | `evidence/test-evidence.md` Runde 3 |
| 2026-12-05 13:34 +01:00 | Prompt im API-Objekt aktualisiert (Runde 4) | `PUT /api/v1/tailored-ai/d219a578-…` | execute (diese Session) | **200 OK**, `data.systemPrompt` 1998 Zeichen | — | 1998 | ready | Nur `systemPrompt`; `name` 19/61 unverändert |
| 2026-12-05 13:34 +01:00 | Update verifiziert | `GET /api/v1/tailored-ai/d219a578-…` | execute (diese Session) | **200 OK**, gespeicherter Prompt 1998 Zeichen, 1 KB | — | 1998 | ready | Zeichenzahl identisch mit lokaler Datei |
| 2026-12-05 (extern) | Testfälle 1-3 (Runde 4) | `POST /api/v1/llm/chat` | execute (extern) | 3 × HTTP 200; alle drei FAIL (Freigabeaussagen, `[Belegt]`-Fehler) | `gpt-5` | 1998 | ready | `evidence/test-evidence.md` Runde 4 |
| 2026-12-05 14:08 +01:00 | Prompt-Rollback auf Runde 3 (1.959) | `PUT /api/v1/tailored-ai/d219a578-…` | execute (diese Session) | **200 OK**, `data.systemPrompt` 1959 Zeichen | — | 1959 | ready | Nur `systemPrompt`; `name` 19/61 unverändert |
| 2026-12-05 14:08 +01:00 | Rollback verifiziert | `GET /api/v1/tailored-ai/d219a578-…` | execute (diese Session) | **200 OK**, gespeicherter Prompt 1959 Zeichen, 1 KB | — | 1959 | ready | Zeichenzahl identisch mit lokaler Datei |

## Was ein Eintrag belegen muss

1. Der Modus ist eindeutig (`dry-run` ohne Netzwerk, `execute` mit Netzwerk).
2. Der Endpoint ist vollständig und gehört zu `/api/v1`.
3. Bei `execute`: HTTP-Status und Kurzform der Antwort (ID gekürzt).
4. Bei KB-Schritten: der Zustand vor und nach dem Schritt.
5. Bei Chat-Schritten: Modellname, Prompt-Zeichenzahl und ob Zitate zurückkamen.

## Offene Punkte

- Create-Call, Knowledge Base und die Testläufe liefen am 2026-12-05 extern
  durch den Nutzer. Aus dieser Session stammen die beiden Prompt-Updates
  (PUT 200) samt Verifikation (GET 200).
- Runde 1 (1.817), Runde 2 (1.900) und Runde 4 (1.998) sind **failed**,
  Runde 3 (1.959) **partial** (`evidence/test-evidence.md`). Pilot als
  draft/failed abgeschlossen; der Live-Prompt wurde am 2026-12-05 auf den
  Runde-3-Stand (1.959) zurückgerollt. Der 1.959er Stand enthält die
  Freigabestatus-Feldregel und den Schlusssatz, aber nicht das Rollenverbot;
  dieses wurde lokal wieder aufgenommen (1.954 Zeichen, **nicht** deployt und
  nicht getestet — kein API-Call in diesem Schritt). Option B (Modul-Split) ist
  eine menschliche Entscheidung.
- Kein Eintrag darf als Freigabe gelesen werden. Das Log dokumentiert Technik,
  nicht Governance.

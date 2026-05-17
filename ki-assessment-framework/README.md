# KI-Assessment Framework für Universitäten

**Version:** 0.1 — Diskussionsentwurf  
**Sprache:** Deutsch (primär) / English (secondary)  
**Lizenz:** MIT (Prompt-Code) · CC BY 4.0 (Dokumentation & Best-Practice-Modell)  
**Zenodo DOI:** *10.5281/zenodo.20258614*

---

## Was ist dieses Framework?

Ein offenes, modulares KI-Assessment-Werkzeug für österreichische Universitäten — entwickelt als Custom GPT im Academic AI (ChatGPT auf Azure Secure Landing Zone).

Es unterstützt Universitäten dabei:
- KI-Systeme strukturiert zu dokumentieren (KI-Steckbrief)
- Datenschutzbeauftragte bei der Assessmentvorbereitung zu unterstützen
- Nutzerinformation bereitzustellen
- Institutionelle Governance-Prozesse anzustoßen

Es ersetzt **nicht**:
- Datenschutz-Folgenabschätzungen (DSFA)
- Rechtliche Prüfungen
- Institutionelle Entscheidungen über den KI-Einsatz
- Compliance-Verfahren

---

## Schnellstart

### Als Custom GPT einrichten

1. Im Academic AI (oder einem kompatiblen ChatGPT-Interface) ein neues Custom GPT anlegen
2. Den Inhalt von [`prompt/system-prompt.md`](prompt/system-prompt.md) als Systemprompt einfügen
3. Optional: Dokumente aus [`docs/`](docs/) als Knowledge-Dateien hochladen
4. Optional: Institutionelle Anpassungen gemäß [`docs/adaptation-guide.md`](docs/adaptation-guide.md) vornehmen

### Als Standalone-Prompt nutzen

Den Inhalt von [`prompt/standalone-prompt.md`](prompt/standalone-prompt.md) direkt in ChatGPT, Claude, Gemini oder Copilot kopieren und `[SYSTEMNAME]` ersetzen.

---

## Repository-Struktur

```
ki-assessment-framework/
│
├── README.md                          ← Diese Datei
├── CHANGELOG.md                       ← Versionshistorie
├── LICENSE-MIT.txt                    ← MIT-Lizenz (Prompt-Code)
├── LICENSE-CC-BY.txt                  ← CC BY 4.0 (Dokumentation)
│
├── prompt/                            ← Der Kern: GPT-Prompts
│   ├── system-prompt.md               ← Custom GPT Systemprompt (vollständig)
│   ├── standalone-prompt.md           ← Standalone-Version für jede KI
│   └── prompt-changelog.md            ← Änderungshistorie des Prompts
│
├── best-practice-model/               ← Das Best-Practice-Modell
│   ├── model-v01.md                   ← Modell Version 0.1 (Diskussionsentwurf)
│   ├── sources.md                     ← Vollständiges Quellenverzeichnis
│   └── discussion-questions.md        ← Offene Diskussionsfragen für Universitäten
│
├── docs/                              ← Dokumentation
│   ├── adaptation-guide.md            ← Anleitung zur institutionellen Anpassung
│   ├── methodology.md                 ← Methodische Grundlagen (Ampelsystem etc.)
│   ├── legal-context-austria.md       ← Rechtlicher Kontext Österreich
│   └── faq.md                         ← Häufige Fragen
│
├── templates/                         ← Vorlagen für Universitäten
│   ├── ki-steckbrief-template.md      ← Leere Steckbrief-Vorlage
│   ├── kurzcheck-template.md          ← Kurzcheck-Vorlage
│   └── dsfa-vorbereitung-template.md  ← DSFA-Vorbereitungsvorlage
│
├── examples/                          ← Beispiel-Steckbriefe (anonymisiert)
│   ├── example-gpai-system.md         ← Beispiel: GPAI-System (generisch)
│   └── example-low-risk.md            ← Beispiel: Minimal-Risiko-System
│
├── governance/                        ← Governance-Dokumente
│   ├── contributing.md                ← Wie beitragen?
│   ├── versioning-policy.md           ← Versionierungsrichtlinie
│   └── zenodo-metadata.json           ← Metadaten für Zenodo-Upload
│
└── .github/
    ├── ISSUE_TEMPLATE/
    │   ├── bug-report.md              ← Fehler melden
    │   ├── improvement.md             ← Verbesserungsvorschlag
    │   └── new-dimension.md           ← Neue Best-Practice-Dimension vorschlagen
    └── workflows/
        └── release.yml                ← Automatischer Zenodo-Upload bei Release
```

---

## Für wen ist dieses Framework?

| Zielgruppe | Primärer Nutzen |
|---|---|
| **Datenschutzbeauftragte** | Strukturierte Vorarbeit für KI-Assessments |
| **KI-Verantwortliche an Universitäten** | Dokumentationswerkzeug für neue Systeme |
| **Universitätsleitungen** | Governance-Grundlage und Entscheidungsunterstützung |
| **Betriebsräte** | Strukturierte Information vor Systemeinführung |
| **IT-Abteilungen** | Technische Dokumentationsvorlage |
| **Universitätsnetzwerke** | Gemeinsame Diskussionsgrundlage |

---

## Rechtlicher Kontext (Österreich)

Dieses Framework berücksichtigt:
- **EU AI Act** (VO 2024/1689)
- **DSGVO** (VO 2016/679) + österreichisches **DSG**
- **DSFA-AV** (BGBl. II Nr. 108/2018) — österreichische Whitelist inkl. Forschungsausnahme
- **RTR KI-Servicestelle** als zuständige österreichische AI-Act-Aufsicht
- **ÖAWI-Richtlinien** zur Guten Wissenschaftlichen Praxis

---

## Wie beitragen?

Dieses Framework lebt von institutionellen Erfahrungen und Rückmeldungen.

- **Fehler oder Unklarheiten:** [Issue öffnen](.github/ISSUE_TEMPLATE/bug-report.md)
- **Verbesserungsvorschläge:** [Issue öffnen](.github/ISSUE_TEMPLATE/improvement.md)
- **Neue Best-Practice-Dimensionen:** [Issue öffnen](.github/ISSUE_TEMPLATE/new-dimension.md)
- **Institutionelle Adaptionen teilen:** Pull Request oder Issue

Ausführliche Hinweise: [`governance/contributing.md`](governance/contributing.md)

---

## Zitierhinweis

```
KI-Assessment Framework für Universitäten (2026).
Peter Holubar
BOKU University Vienna
Version 0.1 — Diskussionsentwurf.
GitHub: [https://github.com/pholubar/University-AI-Assessment_Too] | Zenodo DOI: [10.5281/zenodo.20258614]
Lizenz: MIT (Prompt) / CC BY 4.0 (Dokumentation)
```

---

## Kontakt und weiterführende Ressourcen

- **RTR KI-Servicestelle:** https://www.rtr.at/rtr/service/ki-servicestelle/ · ki@rtr.at
- **ÖAWI:** https://oeawi.at
- **uniko:** https://uniko.ac.at
- **Digital University Hub:** https://www.digitaluniversityhub.eu

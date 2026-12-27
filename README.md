# University AI Assessment Tool

**KI-Assessment Framework für Universitäten**  
Ein offenes, modulares KI-Governance-Werkzeug für österreichische Hochschulen

> **Hinweis: modifizierte Deployment-Variante (Fork).** Dieses Repository ist ein Fork von
> [pholubar/University-AI-Assessment-Tool](https://github.com/pholubar/University-AI-Assessment-Tool)
> und keine offizielle Version des Frameworks. Ergänzt wurden ein BOKU-Deployment-Overlay für die
> Academic AI API (2.000-Zeichen-Limit für `systemPrompt`), ein API-Kurzprompt, die Aufbereitung des
> Frameworks als Knowledge Base, API-/Deployment-Skripte, Testfälle mit Evidenz (Academic AI,
> Zoom AI Companion, AudioMoth/BirdNET) sowie eine Gap-Analyse zur KI-Betriebsvereinbarung der BOKU.
> Der ursprüngliche Prompt und die Dokumentation von Peter Holubar bleiben unverändert enthalten.
> Diskussion: [Issue #2](https://github.com/pholubar/University-AI-Assessment-Tool/issues/2).
> Lizenz unverändert: MIT (Prompt-Code) / CC BY 4.0 (Dokumentation).

---

## Was ist dieses Projekt?

Dieses Repository enthält ein Open-Source-Framework zur strukturierten
Bewertung und Dokumentation von KI-Systemen an Universitäten.

Es wurde entwickelt für:
- **Datenschutzbeauftragte** — als strukturierte Vorarbeit für KI-Assessments
- **KI-Verantwortliche** — als Dokumentationswerkzeug für neue Systeme
- **Universitätsleitungen** — als Governance-Grundlage
- **Betriebsräte** — als Informationsgrundlage vor Systemeinführungen

Es ersetzt **nicht**: DSFA, rechtliche Prüfungen oder institutionelle Entscheidungen.

---

## Status und Einsatz

**Dieses Projekt ist ein Proof of Concept und eine Diskussionsanregung — kein gewartetes Produkt.**

- **Getestet** wurde v0.3 ausschließlich mit dem vollständigen Systemprompt (ca. 22.000 Zeichen) in Claude und ChatGPT.
- **Nicht getestet** ist der Einsatz auf Plattformen mit begrenzter Promptlänge (z. B. 2.000 Zeichen) oder mit Auslagerung des Frameworks in eine Knowledge Base.
- **Verantwortung:** Anpassung, Test und Betrieb auf einer konkreten Plattform liegen bei der jeweiligen Institution. Weiterentwicklung erfolgt nach Möglichkeit, ohne Zusage zu Wartung oder Support.

**Bekannte Einschränkungen von v0.3:**
- Der Prompt verweist auf das BOKU Academic AI System; dieser Bezug ist als Beispiel zu verstehen, nicht als getestete Zielplattform.
- Das Modul „Websuche“ und der CHANGELOG gehen noch davon aus, dass Academic AI keinen Internetzugang hat. Inzwischen ist dort Webzugriff verfügbar; ob das Modul genutzt werden kann, hängt von der jeweiligen Plattform ab.

**Erfahrungen aus einem Deployment mit Längenlimit:**
Ein dokumentierter Pilot auf einer Plattform mit 2.000-Zeichen-Limit für den Systemprompt — mit gekürztem Prompt, Knowledge Base, Testprotokollen und plattformspezifischen Deployment-Notizen — findet sich im Fork
[martinderm/University-AI-Assessment-Tool](https://github.com/martinderm/University-AI-Assessment-Tool)
(Diskussion in [Issue #2](https://github.com/pholubar/University-AI-Assessment-Tool/issues/2)). Der Pilot ist als Entwurf abgeschlossen, die Tests wurden nicht bestanden. Zwei Erkenntnisse gelten unabhängig von der Plattform:

- Die Rollenverbote (keine Freigabe, keine Rechtsverbindlichkeit, kein Ersatz für DSFA oder Governance) müssen auch in einer Kurzfassung im Prompt selbst stehen — in einer Knowledge Base werden sie nicht verlässlich angewendet.
- Jedes Verbot braucht eine positive Gegenanweisung, was stattdessen gilt. Ein reines Verbot führt oft zu einem Ausweichen auf eine ähnliche, ebenfalls unerwünschte Formulierung.

Plattformspezifische Anpassungen werden in eigenen Forks gepflegt, nicht in diesem Repository.

Beiträge und Erfahrungsberichte sind willkommen (siehe `governance/contributing.md`).

---

## Schnellstart

→ Alle Inhalte befinden sich im Repository

| Was suche ich? | Wo finde ich es? |
|---|---|
| Custom GPT Systemprompt | [[`prompt/system-prompt-v03.md`](https://github.com/pholubar/University-AI-Assessment-Tool/blob/main/github-upload-v03/prompt/system-prompt-v03.md)]|
| Best-Practice-Modell |([best-practice-model/model-v01.md](https://github.com/pholubar/University-AI-Assessment-Tool/blob/main/github-upload-v03/best-practice-model/model-v01.md)) |
| Leere Steckbrief-Vorlage |[ki-steckbrief-template.md](https://github.com/pholubar/University-AI-Assessment-Tool/blob/main/github-upload-v03/templates/ki-steckbrief-template.md)|
| DSFA-Vorbereitung | [templates/dsfa-vorbereitung-template.md](https://github.com/pholubar/University-AI-Assessment-Tool/blob/main/github-upload-v03/templates/dsfa-vorbereitung-template.md) |
| Beispiel-Steckbrief | [examples/example-gpai-system.md](https://github.com/pholubar/University-AI-Assessment-Tool/blob/main/github-upload-v03/examples/example-gpai-system.md) |
| Adaptionsleitfaden | [docs/adaptation-guide.md](https://github.com/pholubar/University-AI-Assessment-Tool/blob/main/github-upload-v03/docs/adaptation-guide.md)) |
| Wie beitragen? | [`governance/contributing.md`](https://github.com/pholubar/University-AI-Assessment-Tool/blob/main/github-upload-v03/governance/contributing.md) |

---

## Rechtlicher Kontext

Das Framework berücksichtigt:
- EU AI Act (VO 2024/1689)
- DSGVO (VO 2016/679) + österreichisches DSG
- DSFA-AV (BGBl. II Nr. 108/2018)
- RTR KI-Servicestelle als österreichische AI-Act-Aufsicht
- TÜV AUSTRIA/RTR Best Practice Leitfaden Technische Dokumentation (2025)

---

## Version und Lizenz

**Version:** 0.3 — Diskussionsentwurf  
**Prompt-Code:** MIT License  
**Dokumentation & Best-Practice-Modell:** CC BY 4.0  
**Zenodo DOI:** [`10.5281/zenodo.20258614`](https://doi.org/10.5281/zenodo.20258614)

---

## Zitierhinweis

```
Holubar, P. (2026). KI-Assessment Framework für Universitäten —
Custom GPT Systemprompt und Best-Practice-Modell. Version 0.3.
BOKU University Vienna.
GitHub: https://github.com/pholubar/University-AI-Assessment-Tool
DOI: https://doi.org/10.5281/zenodo.20258614
Lizenz: MIT (Prompt) / CC BY 4.0 (Dokumentation)
```

---

## Kontakt und Ressourcen

- **Autor:** Peter Holubar, BOKU University Vienna
- email: peter.holubar@boku.ac.at
- RTR KI-Servicestelle: https://www.rtr.at/rtr/service/ki-servicestelle/
- ÖAWI: https://oeawi.at
- Digital University Hub: https://www.digitaluniversityhub.eu

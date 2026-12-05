# KI-Steckbrief — Beispieldokument (anonymisiert)

**Systemtyp:** KI-Sprachmodell mit allgemeinem Verwendungszweck (GPAI) auf institutioneller Cloud-Infrastruktur  
**Zweck dieses Dokuments:** Demonstration der Steckbrief-Struktur anhand eines typischen Hochschul-Szenarios  
**Hinweis:** Alle institutionellen Angaben sind fiktiv. Technische Angaben orientieren sich an öffentlich verfügbarer Dokumentation für Systeme dieses Typs.  
**Erstellt mit:** KI-Assessment Framework v0.1  
**Datum:** [Beispieldatum]

---

## STUFE 0 — Systemidentifikation

| Feld | Inhalt |
|---|---|
| **Name des Systems** | [Universität XY] Academic AI — Institutional LLM Assistant |
| **Anbieter** | [Cloud-Anbieter], Sitz: [EU-Land]; Basismodell: [Modellhersteller] |
| **Version / Stand** | Geprüfte Dokumentation: [Monat Jahr] |
| **Einsatzkontext** | [Von Institution einzutragen: z. B. „Allgemeine Nutzung durch Lehrende, Forschende und Verwaltungspersonal für Texterstellung, Recherche, Übersetzung"] |
| **Zielgruppe** | Lehrende, Forschende, Verwaltungspersonal — nicht für Studierende freigegeben [Beispiel] |
| **Zugangspfad** | Single Sign-On über Universitätsaccount; Zugang nur im Uninetz oder via VPN |
| **Erstellt von** | [Von Institution: Name, Funktion, Datum] |

---

## STUFE 1 — Kurzcheck / Triage

| # | Triggerfrage | Antwort | Ampel |
|---|---|---|---|
| 1 | Was genau tut das System? | KI-basierter Chatbot auf Basis eines großen Sprachmodells (LLM). Beantwortet Fragen, erstellt Texte, unterstützt Recherche und Übersetzung in natürlicher Sprache. | — |
| 2 | Werden personenbezogene Daten verarbeitet? | Möglich — abhängig von Nutzer-Eingaben. Metadaten (Account-Daten) werden verarbeitet. | 🟡 |
| 3 | Beeinflusst das System Entscheidungen über Beschäftigte? | Nicht vorgesehen, aber nicht technisch ausgeschlossen bei unsachgemäßer Nutzung. | 🟡 |
| 4 | Beeinflusst das System Entscheidungen über Studierende? | Nicht freigegeben für Prüfungskontext. Risiko durch informelle Nutzung nicht ausgeschlossen. | 🟡 |
| 5 | Wo werden Daten verarbeitet? | Cloud-EU — Hosting in europäischen Rechenzentren des Cloud-Anbieters laut Vertrag. | 🟡 |
| 6 | Werden Daten an Dritte weitergegeben? | Laut AVV: nein, außer für Betrieb notwendige Subprozessoren. Vollständige Liste teilweise unklar. | 🟡 |
| 7 | Wer hat Zugriff auf Eingaben/Prompts? | Laut Dokumentation: Anbieter hat eingeschränkten Zugriff für Support und Sicherheit. Details unklar. | 🟡 |
| 8 | AI-Act-Risikoklasse? | Begrenzt (GPAI-Modell mit Transparenzpflichten) — kein Hochrisiko-Einsatz laut aktuellem Einsatzkontext. | 🟡 |
| 9 | Betriebsrat einbezogen (bei Beschäftigtenbezug)? | [Von Institution: Ja / Ausstehend] | 🟡 |

**Ergebnis Stufe 1:** 🟡 **GELB** — Vollständiger Steckbrief erforderlich.

*Begründung: Personenbezug möglich, Cloud-Infrastruktur, GPAI-System mit Transparenzpflichten nach AI Act. Kein unmittelbarer Hochrisiko-Tatbestand erkennbar, aber mehrere klärungsbedürftige Dimensionen.*

---

## STUFE 2 — Vollständiger Steckbrief

### SCHICHT A — Nutzerinformation

**A1 — Wofür ist das System?** 🟢

Dieses System ist ein KI-gestützter Assistent, der auf einem großen Sprachmodell (LLM) basiert. Es wurde von der Universität [XY] über einen Cloud-Anbieter für den institutionellen Einsatz lizenziert und ist über das Universitätsnetzwerk zugänglich.

Das System unterstützt bei: Texterstellung und -überarbeitung, Zusammenfassungen, Übersetzungen, Recherche-Vorarbeiten und allgemeinen Fragen. Es ist für den Einsatz durch Lehrende, Forschende und Verwaltungspersonal vorgesehen.

Das System ist **nicht** geeignet für: automatisierte Prüfungsbewertungen, verbindliche Rechts- oder Medizinauskunft, Verarbeitung streng vertraulicher Daten, Entscheidungen über Personen.

**A2 — Welche Daten werden verarbeitet?** 🟡

Verarbeitet werden: Eingaben der Nutzenden (Prompts), generierte Antworten, Metadaten der Nutzungssitzung (Account-Identifikation, Zeitstempel). Es ist davon auszugehen, dass Eingaben kurzfristig serverseitig gespeichert werden (genaue Fristen: siehe A4). Ob Eingaben für Modelltraining genutzt werden, ist laut institutionellem Vertrag ausgeschlossen — eine unabhängige Verifikation ist nicht möglich.

**A3 — Werden Eingaben für Training genutzt?** 🟢

Laut Auftragsverarbeitungsvertrag (AVV) der Universität: Nein. Eingaben werden nicht für das Training des Basismodells verwendet. *[Herstellerangabe — nicht unabhängig verifizierbar]*

**A4 — Wo werden Daten gespeichert?** 🟡

Hosting in europäischen Rechenzentren des Cloud-Anbieters (laut Vertrag: [EU-Region]). Aufbewahrungsfrist für Sitzungsdaten: [laut Dokumentation X Tage / unklar — von Institution klären]. Subprozessoren: teilweise bekannt (siehe B2).

**A5 — Bekannte Einschränkungen** 🟢

Das System kann sachlich falsche Antworten produzieren (sog. Halluzinationen). Outputs spiegeln Muster in Trainingsdaten wider und können Verzerrungen enthalten. Das System kennt keine aktuellen Ereignisse nach dem Trainings-Cutoff-Datum. Alle Outputs müssen von Nutzenden kritisch geprüft werden.

**A6 — Shadow-IT-Klausel**

> Die Eingabe dienstlicher personenbezogener Daten (z. B. Namen, Matrikelnummern, Gesundheitsdaten, Personaldaten) in dieses oder andere KI-Systeme ohne gültigen Steckbrief ist unzulässig. Dies gilt auch für die informelle Nutzung privater KI-Accounts für dienstliche Zwecke.

**A7 — Institutioneller Status**

| Aspekt | Stand |
|---|---|
| Freigabestatus | [Von Institution: z. B. „Freigegeben für Lehrende und Forschende — nicht für Studierende"] |
| Ansprechperson | [Von Institution: Name, E-Mail] |
| Nutzungsleitlinien | [Von Institution: Link einfügen] |
| Stand dieses Steckbriefs | Version 0.1 — [Datum] |

---

### SCHICHT B — DSB-Vorarbeit

**B1 — Rechtliche Einordnung**

| Frage | Befund | Rechtsgrundlage | Ampel |
|---|---|---|---|
| Fällt das System unter den AI Act? | Ja — GPAI-Modell mit allgemeinem Verwendungszweck | Art. 3 Z 66 AI Act; EU-Kommission Leitlinien 02/2025 | 🟢 |
| Risikoklasse | Begrenzt — GPAI mit Transparenzpflichten; kein Hochrisiko-Einsatz im aktuellen Kontext | Art. 6, 50, 53 AI Act | 🟡 |
| Bildung als Anwendungsbereich? | Nicht primär — aber informelle Nutzung im Bildungskontext möglich | Anhang III Nr. 3 AI Act | 🟡 |
| Grundrechte-Folgenabschätzung (Art. 27) erforderlich? | Zu prüfen — abhängig von konkretem Einsatzkontext; bei Ausweitung auf Studierende: wahrscheinlich ja | Art. 27 AI Act | 🟡 |
| KI-Kompetenzmaßnahmen getroffen? | [Von Institution: Ja / In Planung / Nein] | Art. 4 AI Act (seit 02/2025 verpflichtend) | 🟡 |
| Personenbezogene Daten verarbeitet? | Möglich bei Nutzer-Eingaben; Metadaten: ja | Art. 4 Nr. 1 DSGVO | 🟡 |
| Rechtsgrundlage Art. 6 DSGVO | [Von Institution zu klären: z. B. berechtigtes Interesse / Vertragserfüllung / Einwilligung] | Art. 6 DSGVO | 🟡 |
| Besondere Datenkategorien (Art. 9)? | Nicht vorgesehen; Risiko bei unsachgemäßer Nutzung | Art. 9 DSGVO | 🟡 |
| AVV vorhanden? | Ja — institutioneller Vertrag mit Cloud-Anbieter | Art. 28 DSGVO | 🟢 |
| DSFA erforderlich? | Zu prüfen — bei Ausweitung des Nutzungskreises oder sensiblen Anwendungsfällen wahrscheinlich ja | Art. 35 DSGVO; DSFA-AV BGBl. II 108/2018 | 🟡 |
| Im Verarbeitungsverzeichnis erfasst? | [Von Institution: Ja / In Vorbereitung / Nein] | Art. 30 DSGVO | 🟡 |
| Drittlandtransfer? | Laut Vertrag: nein. Subprozessoren außerhalb EU: teilweise unklar | Art. 44 ff. DSGVO | 🟡 |

**B2 — Technische Dokumentation**

| Kriterium | Befund | Informationsquelle | Ampel |
|---|---|---|---|
| Systembeschreibung vollständig | Teilweise — Grundfunktion gut beschrieben, technische Details eingeschränkt | Offizielle Produktdokumentation | 🟡 |
| Verwendungszweck klar definiert | Ja — allgemeiner Assistent mit definierten Ausschlüssen | Nutzungsbedingungen, Systemdokumentation | 🟢 |
| Vorhersehbare Fehlanwendungen benannt | Teilweise — Acceptable Use Policy vorhanden, hochschulspezifische Szenarien nicht explizit | Acceptable Use Policy des Anbieters | 🟡 |
| Trainingsdaten beschrieben | Eingeschränkt — allgemeine Beschreibung vorhanden, keine vollständige Offenlegung (GPAI-typisch) | Technische Dokumentation des Modellherstellers | 🟡 |
| Subprozessoren bekannt | Teilweise — Hauptsubprozessoren gelistet, Vollständigkeit nicht verifizierbar | AVV, Subprozessorliste | 🟡 |
| Hosting-Ort dokumentiert | Ja — europäische Rechenzentren laut Vertrag | AVV, Cloud-Anbieterdokumentation | 🟢 |
| Wer hat Zugriff auf Prompts/Eingaben? | Teilweise dokumentiert — Anbieter hat eingeschränkten Support-Zugriff; Details unklar | Datenschutzerklärung, AVV | 🟡 |
| Menschliche Aufsichtsmechanismen | Beschrieben auf Systemebene; institutionelle Aufsicht liegt bei Nutzenden | Systemdokumentation | 🟡 |
| Risikoangaben des Anbieters | Vorhanden — allgemeine Limitations-Dokumentation, kein formales Risikodokument | Produktdokumentation, Transparency Note | 🟡 |
| Bias- und Fairness-Angaben | Teilweise — allgemeine Hinweise auf mögliche Verzerrungen, keine detaillierte Bias-Analyse öffentlich verfügbar | Modellhersteller-Dokumentation | 🟡 |
| Welche Gruppen könnten benachteiligt werden? | Nicht explizit dokumentiert. Bekannte Risiken für LLMs: sprachliche Minderheiten, nicht-westliche Perspektiven, Personen mit nicht-standardisiertem Schreibstil. | Wissenschaftliche Literatur (NIST AI RMF) | 🟡 |
| Update- und Änderungsprozesse | Teilweise — regelmäßige Updates angekündigt; Vorankündigung bei wesentlichen Änderungen unklar | Nutzungsbedingungen | 🟡 |
| Cybersicherheitsmaßnahmen | Dokumentiert auf Anbieterebene (ISO 27001 o. ä.); institutionelle Maßnahmen [von Institution zu ergänzen] | Cloud-Anbieterdokumentation | 🟡 |

**B3 — Rote Linien**

Folgende Verwendungen sind für dieses System explizit ausgeschlossen oder kritisch:

- Keine automatisierte Bewertung von Prüfungsleistungen
- Keine Eingabe von Matrikelnummern, Namen oder anderen Studierendendaten ohne Rechtsgrundlage
- Keine Eingabe von Personaldaten, Gehaltsangaben oder Leistungsbeurteilungen
- Keine Nutzung für Recruiting-Entscheidungen ohne Betriebsrats-Einbindung und DSFA
- Keine Eingabe von Forschungsdaten unter Vertraulichkeitsverpflichtung oder Datenschutzauflagen
- Keine Nutzung für medizinische oder juristische Beratung gegenüber Dritten
- Keine Nutzung privater Accounts für dienstliche Zwecke (Shadow-IT)

**B4 — Institutionelle Governance (Ist-Stand)**

| Kriterium | Ist-Stand | Ampel |
|---|---|---|
| Zuständigkeit intern geklärt | [Von Institution] | 🟢🟡🔴 |
| DSB eingebunden | [Von Institution] | 🟢🟡🔴 |
| Betriebsrat informiert / eingebunden | [Von Institution] | 🟢🟡🔴 |
| Nutzungsleitlinien vorhanden | [Von Institution] | 🟢🟡🔴 |
| Beschwerdemechanismus vorhanden | [Von Institution] | 🟢🟡🔴 |
| KI-Kompetenzmaßnahmen getroffen | [Von Institution] | 🟢🟡🔴 |
| Steckbrief dem Betriebsrat vorgelegt | [Von Institution] | 🟢🟡🔴 |

**B5 — Dokumentationsstatus**

| Dokument | Status | Fundstelle | Ampel |
|---|---|---|---|
| Datenschutzerklärung / Privacy Policy | Vorhanden | [Link Anbieter] | 🟢 |
| Auftragsverarbeitungsvertrag (AVV) | Vorhanden | Institutioneller Vertrag | 🟢 |
| Transparency Note | Teilweise | [Link falls vorhanden] | 🟡 |
| Technische Dokumentation (Anbieter) | Teilweise öffentlich | [Link Produktdokumentation] | 🟡 |
| Transfer Impact Assessment (TIA) | [Von Institution: Vorhanden / Ausstehend] | | 🟡 |
| DSFA | [Von Institution: Durchgeführt / Ausstehend] | | 🟡 |
| Eintrag Verarbeitungsverzeichnis | [Von Institution] | | 🟡 |

**B6 — Algo-Score**

| Dimension | Score | Begründung |
|---|---|---|
| AI Governance | C | Grunddokumentation vorhanden; institutionelle Governance-Struktur teilweise aufgebaut; wesentliche Felder noch von Institution zu befüllen |
| Model Fairness | C | Allgemeine Bias-Hinweise vorhanden; keine detaillierte öffentliche Bias-Analyse; Gruppenrisiken nicht explizit dokumentiert |
| Post-Market Monitoring | C | Update-Prozess angekündigt; institutionelles Monitoring nicht beschrieben; Vorfallmeldeprozess unklar |

*Skala: A (sehr gut dokumentiert) — B — C — D — E (wesentliche Dokumentation fehlt)*

**B7 — Offene Fragen und fehlende Informationen**

**Wesentliche fehlende Informationen:**
- Vollständige Subprozessorliste mit Drittlandprüfung
- Genaue Aufbewahrungsfristen für Eingabedaten und Sitzungsverläufe
- Details zum Support-Zugriff auf Nutzereingaben
- Detaillierte Bias-Analyse für den europäischen / deutschsprachigen Kontext
- Vorankündigungsfristen bei wesentlichen Systemänderungen

**Empfohlene Klärungsschritte:**
1. AVV auf vollständige Subprozessorliste und Drittlandklauseln prüfen (DSB)
2. Aufbewahrungsfristen beim Anbieter schriftlich anfragen
3. DSFA-Pflicht prüfen — insbesondere bei Ausweitung auf Studierende (DSB)
4. Betriebsrat informieren und Mitbestimmungspflichten klären (vor Einführung)
5. Institutionelle Nutzungsleitlinien entwickeln und kommunizieren
6. KI-Kompetenzmaßnahmen für Nutzende planen (Art. 4 AI Act)
7. Kontakt RTR KI-Servicestelle bei Unklarheiten zur AI-Act-Einordnung: ki@rtr.at

**Quellenqualität:**
Mittelmäßig bis gut. Grundlegende Vertragsdokumentation (AVV, Datenschutzerklärung) vorhanden. Technische Tiefendokumentation eingeschränkt — für GPAI-Systeme dieser Klasse typisch. Wesentliche institutionelle Felder noch nicht befüllt.

---

## STUFE 3 — Kurzfassung für Nicht-Techniker

1. **Was tut dieses System in einem Satz?** Ein KI-Assistent, der Texte schreibt, Fragen beantwortet und bei Recherchen hilft — ähnlich wie ein sehr leistungsfähiges Textverarbeitungsprogramm mit Sprachverständnis.

2. **Welche Daten werden wie verarbeitet?** Was Nutzende eintippen, wird an Server des Cloud-Anbieters in Europa übertragen und dort verarbeitet. Laut Vertrag werden Eingaben nicht für das Training des Systems verwendet — eine unabhängige Kontrolle ist nicht möglich.

3. **Wo liegen die Daten — und wer kann darauf zugreifen?** Die Daten liegen in europäischen Rechenzentren. Der Anbieter hat eingeschränkten Zugriff für technischen Support. Wer genau und unter welchen Umständen, ist nicht vollständig dokumentiert.

4. **Was darf mit diesem System nicht gemacht werden?** Keine Eingabe von Namen, Matrikelnummern oder anderen personenbezogenen Daten ohne klare Rechtsgrundlage. Keine Prüfungsbewertungen. Keine vertraulichen Forschungsdaten. Keine Personaldaten.

5. **Was ist unklar oder fehlt noch?** Vollständige Liste der Unterauftragnehmer, genaue Datenspeicherfristen, Details zum Datenzugriff durch den Anbieter. Außerdem fehlen noch institutionelle Angaben zu Zuständigkeit, Leitlinien und Betriebsratseinbindung.

6. **Was muss die Universität als nächstes tun?** DSB konsultieren, DSFA-Pflicht prüfen, Betriebsrat einbinden, Nutzungsleitlinien entwickeln und KI-Schulungen für Mitarbeitende planen.

7. **Was bleibt eine institutionelle Entscheidung?** Ob und für wen das System freigegeben wird, welche Nutzungsregeln gelten und wie die laufende Kontrolle organisiert wird — das entscheidet die Universität, nicht dieses Dokument.

---

## GOVERNANCE-HINWEIS

Dieser KI-Steckbrief ist ein strukturiertes Vorbereitungs- und Reflexionsdokument. Er ersetzt keine DSFA, keine rechtliche Prüfung und keine institutionelle Entscheidung über den Einsatz des Systems.

Die Ampelbewertungen geben den Dokumentationsstand zum Zeitpunkt der Erstellung wieder — sie sind keine Aussage über die Qualität oder Zulässigkeit des KI-Systems.

Weitere erforderliche Prozesse je nach Ergebnis:
- DSFA nach Art. 35 DSGVO (bei Ausweitung des Nutzungskreises oder sensiblen Anwendungsfällen)
- Konsultation des/der Datenschutzbeauftragten
- Einbindung des Betriebsrats (ArbVG)
- Einbindung der zuständigen Governance-Gremien der Universität
- Rechtsprüfung durch zuständige Stellen
- Konsultation der RTR KI-Servicestelle: ki@rtr.at

Zuständig für weitere Schritte sind die verantwortlichen Personen und Gremien der jeweiligen Universität — nicht dieses GPT.

---

*KI-Assessment Framework v0.1 — Beispieldokument — nicht für realen Einsatz ohne institutionelle Anpassung*

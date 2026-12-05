# Gap-Analyse — UAAT gegen die KI-Betriebsvereinbarung (BV) der BOKU

- **Status:** Entwurf, keine Rechtsberatung
- **Datum:** 2026-12-05
- **Gegenstand:** University AI Assessment Tool (UAAT) v0.3 gegen die
  Betriebsvereinbarung über den Einsatz von KI im Beschäftigungskontext,
  in Kraft seit 15.10.2026 (BOKU, Mitteilungsblatt Nr. 1, 2026/27)
- **Methode:** Strukturvergleich der BV-Paragraphen mit den UAAT-Modulen und
  Artefakten. Bewertung: `gedeckt` / `teilweise` / `nicht gedeckt`.

> **Grenze:** Diese Analyse ist eine technische und dokumentarische
> Gegenüberstellung. Sie ersetzt keine Rechtsprüfung, keine DSFA und keine
> Bewertung durch Datenschutzbeauftragte, Betriebsrat oder Rektorat.

## 1. Kurzfazit

Das UAAT ist ein starkes **Dokumentations- und Reflexionswerkzeug** für den
KI-Steckbrief nach BV § 3 Abs. 1 und für die DSFA-Vorarbeit. Es ist **kein**
Verfahren, das die BV erfüllt: Nutzungsrichtlinie, Testphase, benannte
verantwortliche Person, zentrale Ablage, jährliches Monitoring und Schulung
liegen außerhalb des Tools. Diese Lücken sind institutionell zu schließen.

## 2. BV § 3 — Einführung neuer KI-Systeme

| BV-Anforderung | UAAT-Modul / Artefakt | Abdeckung | Lücke / Hinweis |
| :--- | :--- | :--- | :--- |
| § 3 (1) a Name und Anbieter | Stufe 0, Feld „Name des Systems“, „Anbieter“ | gedeckt | — |
| § 3 (1) b Zweck, Einsatzbereich, Funktionsweise | Stufe 0 Einsatzkontext, A1, A2 | teilweise | Funktionsweise wird nur beschreibend erfasst, nicht technisch geprüft |
| § 3 (1) c betroffene Datenkategorien | A2, B1 (Art. 9), DSFA-Vorlage 3.2 | gedeckt | Datenkategorien bleiben Selbsteinschätzung |
| § 3 (1) d Auswirkungen auf Beschäftigte | Stufe 1 Frage 3, B4, Modul D Risiko „Automatisierungsbias“ | teilweise | Kein eigenes Feld für konkrete Folgen je Beschäftigtengruppe |
| § 3 (1) e Beteiligung Dritter (Cloud, AVV) | A4, B1 AVV, B2 Subprozessoren, B5 | teilweise | UAAT prüft keine Verträge; Angaben bleiben `[Herstellerangabe]`/`[Unklar]` |
| § 3 (1) f Klassifizierung nach AI Act | B1 (Art. 6/Anhang III), Stufe 1 Frage 8 | gedeckt | Einordnung bleibt Einschätzung, keine rechtliche Feststellung |
| § 3 (2) Nutzungsrichtlinie (Zwecke, Daten, Schutzmaßnahmen, Transparenz/Freiwilligkeit/Mitbestimmung) | B3 Rote Linien, A6 Shadow-IT-Klausel, Adaptionsleitfaden | **nicht gedeckt** | UAAT erzeugt keine Nutzungsrichtlinie; nur Bausteine dafür |
| § 3 (3) DSFA bei personenbezogenen Daten / hohem Risiko | Modul D, DSFA-Vorlage | teilweise | UAAT liefert Vorbereitung, keine DSFA; Entscheidung liegt beim DSB |
| § 3 (4) a DSFA bei Hochrisiko | Modul D, B1 | teilweise | Wie oben |
| § 3 (4) b Technische Dokumentation und Risikomanagement Art. 9 ff. AI Act | B2, Modul D Risikoanalyse | teilweise | Kein Risikomanagementsystem, keine technische Dokumentation im Sinne des AI Act |
| § 3 (4) c Grundrechte-Folgenabschätzung Art. 27 | Modul E | teilweise | Struktur vorhanden, Durchführung und Bewertung offen |
| § 3 (5) Testphase vor Regelbetrieb, Einbindung Beschäftigter und BR, Dokumentation von Leistung/Fehlfunktionen/Diskriminierung | keine Entsprechung | **nicht gedeckt** | Muss institutionell organisiert werden; UAAT kann Testkriterien liefern, führt keine Testphase durch |
| § 3 (6) Frühzeitige Information von BR und DSB; Zustimmung bei Kontrollmaßnahmen | B4 (Ist-Stand), Governance-Hinweis | **nicht gedeckt** | UAAT dokumentiert Beteiligung nur als Feld; kein Workflow, keine Zustimmung |
| § 3 (7) Benannte verantwortliche Person für Betrieb, Monitoring, Datenschutz, Berichterstattung | A7 „Ansprechperson“ | **nicht gedeckt** | Ein Feld genügt der BV-Anforderung nicht; Benennung muss institutionell erfolgen |

## 3. BV § 4 — Datenschutzrechtliche Grundsätze

| BV-Anforderung | UAAT-Modul / Artefakt | Abdeckung | Lücke / Hinweis |
| :--- | :--- | :--- | :--- |
| § 4 (1) Zweckbindung, Datenminimierung, Pseudonymisierung von Trainingsdaten | A3, B2 Trainingsdaten, DSFA-Vorlage 4.1 | teilweise | Keine Prüfung der tatsächlichen Trainingsdaten |
| § 4 (2) Information nach Art. 13–14 DSGVO | A1/A2 (Nutzerinformation), Governance-Hinweis | teilweise | Nutzerinformation ist nicht die Betroffeneninformation nach Art. 13/14 |
| § 4 (3) Keine ausschließlich automatisierte Entscheidung, menschliche Überprüfung | B3 Rote Linien, B1 Art. 22, Modul F 2.5 | teilweise | Regel im Text, keine technische Durchsetzung |
| § 4 (4) Datensicherheit Art. 32 | B2 Cybersicherheitsmaßnahmen | teilweise | Nur Dokumentationsabfrage, keine Prüfung |
| § 4 (5) AVV und Freigabe durch DSB und BR bei externen/Cloud-Systemen | B1 AVV, B5 | **nicht gedeckt** | UAAT ersetzt weder AVV-Prüfung noch Freigabe |
| § 4 (6) Zugriff auf Prompts/Chats/Logs nur nach Art. 6 Abs. 1 lit. c–f | B2 „Wer hat Zugriff auf Prompts/Eingaben?“ | teilweise | Keine Rechtsgrundlagenprüfung |
| § 4 (7) Löschung/Anonymisierung nach Zweckwegfall | A4, DSFA-Vorlage 3.4 | teilweise | Fristen bleiben offen, wenn Anbieter sie nicht nennt |

## 4. BV § 5–8 — Bestand, Transparenz, Schulung, Monitoring

| BV-Anforderung | UAAT-Modul / Artefakt | Abdeckung | Lücke / Hinweis |
| :--- | :--- | :--- | :--- |
| § 5 Nachdokumentation bestehender Systeme binnen 12 Monaten | Steckbrief eignet sich als Vorlage | teilweise | Frist und Vollständigkeit sind institutionell zu steuern |
| § 6 (1)–(2) Information aller Mitarbeitenden, Dokumentation der Information | A7, Governance-Hinweis | **nicht gedeckt** | Kein Informations- oder Nachweisprozess |
| § 6 (3) Kein Einsatz zur Verhaltens- oder Leistungskontrolle | B3 Rote Linien | teilweise | Als Verbot formuliert, nicht geprüft |
| § 7 (1)–(7) Schulung, AI Literacy, Pflichtschulung bei Hochrisiko, dokumentierte Teilnahme, BR-Einsicht | keine Entsprechung | **nicht gedeckt** | Muss institutionell aufgebaut werden |
| § 8 (1) Jährliches Monitoring | B6 Post-Market Monitoring (Score), Modul F 3.6 | teilweise | UAAT bewertet Dokumentation, führt kein Monitoring durch |
| § 8 (2) Zentrale Ablage der Steckbriefe, BR-Zugriff | keine Entsprechung | **nicht gedeckt** | Der Katalog `dev/TailoredAI` ist kein BV-Ablagesystem |
| § 8 (3) Jährliche Evaluierung der BV | keine Entsprechung | **nicht gedeckt** | Institutionelle Aufgabe |

## 5. Empfohlene institutionelle Ergänzungen

1. **Nutzungsrichtlinie** als eigenes Dokument je System, aus B3/A6 und dem
   Adaptionsleitfaden abgeleitet, mit Freigabe durch DSB und BR.
2. **Testphase** nach § 3 Abs. 5 mit vorab definierten Kriterien; die drei
   UAAT-Testfälle sind ein Anfang, kein Ersatz.
3. **Benannte verantwortliche Person** je System, inklusive Monitoring- und
   Berichtspflicht.
4. **Zentrale Ablage** der Steckbriefe mit BR-Zugriff, getrennt vom
   Entwicklungs-Katalog.
5. **Schulungs- und Informationsnachweis** nach § 6 und § 7.
6. **Jährlicher Review** mit Triggerliste (Systemupdate, neue Nutzergruppe,
   Sicherheitsvorfall).

## 6. Was diese Analyse nicht leistet

- Keine Aussage, ob ein konkretes System die BV erfüllt.
- Keine Bewertung der Rechtmäßigkeit der Verarbeitung.
- Keine Freigabe und kein Status `approved`.

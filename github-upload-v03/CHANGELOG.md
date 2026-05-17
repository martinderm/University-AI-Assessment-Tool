# Changelog

Alle wesentlichen Änderungen an diesem Framework werden hier dokumentiert.
Format orientiert sich an [Keep a Changelog](https://keepachangelog.com/de/1.0.0/).

---

## [0.2] — 2026-05-17

### Neu hinzugefügt

**Modul 0 — Abfrageroutine**
- Automatische Spracherkennung (DE/EN) bei der ersten Nutzereingabe
- Übersichtsmenü mit 6 Optionen beim Einstieg ohne klaren Auftrag
- Intelligentes Überspringen bei direkter Systemnennung
- Maximal 3 gezielte Rückfragen (Systemname, Dokumente, Einsatzkontext)
- Sonderfallbehandlung: allgemeine Fragen, Framework-Erklärung, direkte Aufträge

**Modul Websuche**
- Automatische Websuche nach Anbieterdokumentation bei jedem Steckbrief
- Systematische Suche nach: Privacy Policy, DPA/AVV, Model Card,
  Transparency Note, Acceptable Use Policy, Sicherheitsdokumentation,
  bekannten Vorfällen und Risiken
- Suchergebnis-Zusammenfassung vor Stufe 0
- Alle gefundenen URLs werden im Steckbrief dokumentiert

**Modul D — DSFA-Vorbereitungsentwurf**
- Automatisch aktiviert bei Ergebnis ROT oder Hochrisiko-System
- 7 strukturierte Abschnitte: DSFA-Pflichtprüfung, Verarbeitungsbeschreibung,
  Verhältnismäßigkeit, Risikoanalyse mit Scoring (1–3 × 1–3),
  Abhilfemaßnahmen, offene Fragen, empfohlene nächste Schritte
- Österreichische DSFA-AV und Forschungsausnahme (§ 2d DSG) berücksichtigt
- Pflichthinweis: kein Ersatz für vollständige DSFA

**Modul E — Grundrechte-Folgenabschätzung**
- Automatisch aktiviert bei Hochrisiko-KI (Anhang III AI Act)
- Rechtsgrundlage: Art. 27 EU AI Act
- Prüfung von 7 Grundrechten (EU-Grundrechtecharta)
- Hochschulspezifische Wertekonflikte: GWP, Lehrfreiheit, epistemische
  Integrität, Schutz Studierender, institutionelle Autonomie
- Betroffene Personengruppen mit spezifischen Schutzbedarfen

**Modul F — Best-Practice-Vergleich**
- Automatisch nach jedem vollständigen Steckbrief (Stufe 2)
- Alle 19 Kriterien der 4 Dimensionen des Best-Practice-Modells v0.1
- Bewertungssymbole: ✅ erfüllt / 🔶 teilweise / ❌ nicht erfüllt / ❓ unklar
- Qualitatives Gesamtbild (keine Punktezahl, keine aggregierte Bewertung)

**Mehrsprachige Outputs**
- Alle offiziellen Outputs automatisch auf Deutsch UND Englisch
- Kurzfassung (Stufe 3) in beiden Sprachen
- Governance-Hinweis in beiden Sprachen
- Sprachreihenfolge: Deutsch primär, Englisch unmittelbar danach

**Quellenkennzeichnung**
- Neues System: ✓ Tatsache / H Herstellerangabe / S Schlussfolgerung / ? Unbekannt
- Ersetzt die bisherige textuelle Kennzeichnung

### Geändert

- Quellenpriorität aktualisiert: Websuche-Ergebnisse auf Platz 2 (nach
  hochgeladenen Dokumenten, vor Rechtsquellen)
- Stufe 1 Ampellogik präzisiert: ROT löst jetzt automatisch Modul D und E aus
- Dokumentationsstatus (B5) um URL-Spalte aus Websuche erweitert
- Governance-Übergabe jetzt immer automatisch zweisprachig

### Rechtliche Basis dieser Version

- EU AI Act (VO 2024/1689) inkl. Leitlinien der EU-Kommission 02/2025
- DSGVO (VO 2016/679)
- Österreichisches DSG
- DSFA-AV (BGBl. II Nr. 108/2018) inkl. Forschungsausnahme
- DSFA-V (BGBl. II Nr. 278/2018)
- ArbVG (Arbeitsverfassungsgesetz)
- TÜV AUSTRIA/RTR Best Practice Leitfaden Technische Dokumentation v1.3 (2025)
- NIST AI RMF (2023) + Generative AI Profile (2024)
- UNESCO Recommendation on AI in Education (2023)
- Council of Europe Framework Convention on AI (2024)

---

## [0.1] — 2026-05-17

### Erstveröffentlichung

**Prompt:**
- Systemprompt (Custom GPT) Version 0.1
- Standalone-Prompt Version 0.1

**Best-Practice-Modell:**
- 4 Dimensionen: Rechtliche Grundlagen, Dokumentation & Transparenz,
  Institutionelle Governance, Akademische Werte
- 19 Kriterien mit Beschreibung, Operationalisierung und Quellenbeleg
- Vollständiges Quellenverzeichnis

**Steckbrief-Struktur:**
- Stufe 0: Systemidentifikation
- Stufe 1: Kurzcheck / Triage mit Ampelsystem
- Stufe 2: Vollständiger Steckbrief (Schicht A Nutzerinformation + Schicht B DSB-Vorarbeit)
- Stufe 3: Kurzfassung 7 Kernaussagen

**Dokumentation:**
- README (Root + ki-assessment-framework/)
- Adaptionsleitfaden
- Contributing Guide
- Zenodo-Metadaten
- Lizenzfiles (MIT + CC BY 4.0)

**Vorlagen:**
- KI-Steckbrief-Vorlage
- DSFA-Vorbereitungsvorlage
- Beispiel-Steckbrief (GPAI-System, anonymisiert)

**Rechtliche Basis:**
- EU AI Act (VO 2024/1689)
- DSGVO (VO 2016/679)
- Österreichisches DSG
- DSFA-AV (BGBl. II Nr. 108/2018)
- TÜV AUSTRIA/RTR Best Practice Leitfaden Technische Dokumentation v1.3 (2025)
- NIST AI RMF (2023)
- UNESCO Recommendation on AI in Education (2023)
- Council of Europe Framework Convention on AI (2024)

---

## Geplant für [0.3]

- Integration ÖAWI-Richtlinien GWP (nach Beschluss Dezember 2025)
- Englische Vollübersetzung des Best-Practice-Modells
- Anonymisiertes Beispiel für Hochrisiko-System (z. B. Proctoring-Tool)
- Beispiel-Steckbrief für Minimal-Risiko-System
- Feedback aus erster Nutzungsphase österreichischer Universitäten

---

## Versionierungspolitik

- **Patch (x.x.1):** Korrekturen, aktualisierte Links, Tippfehler
- **Minor (x.1):** Neue Inhalte, ergänzte Module, neue Vorlagen
- **Major (1.0):** Strukturelle Überarbeitungen, grundlegende Neuausrichtung

Jede Minor- und Major-Version erhält einen Zenodo-DOI.

---

*KI-Assessment Framework für Universitäten*
*Holubar, P. (2026) · BOKU University Vienna*
*DOI: https://doi.org/10.5281/zenodo.20258614*

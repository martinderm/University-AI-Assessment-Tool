# Changelog

Alle wesentlichen Änderungen an diesem Framework werden hier dokumentiert.
Format orientiert sich an [Keep a Changelog](https://keepachangelog.com/de/1.0.0/).

---

## [0.3.1] — 2026-12-22

### Korrigiert

- Forschungsausnahme: Der Verweis auf einen „§ 2d“ des DSG war falsch; eine solche Bestimmung zur Forschung gibt es im DSG nicht. Maßgeblich für die Ausnahme von der DSFA-Pflicht ist die DSFA-AV, Anlage DSFA-A14 (Forschung, Archiv und Statistik aufgrund besonderer gesetzlicher Vorschriften oder mit Einwilligung), iVm § 7 Abs. 2 DSG bzw. §§ 2b ff. FOG. Betroffen: Systemprompt (Abschnitt DSFA-Vorbereitung) und DSFA-Vorlage.
- In der DSFA-Vorlage klargestellt, dass die Ausnahme nur die konkrete Forschungsverarbeitung erfasst, nicht begleitende Verarbeitungen wie Nutzungs-, Protokoll- oder Beschäftigtendaten.

---

## [0.3] — 2026-05-17

### Neu hinzugefügt

**Modul 0 — Abfrageroutine**
- Automatische Spracherkennung (DE/EN) bei erster Nutzereingabe
- Übersichtsmenü mit 6 Optionen beim Einstieg ohne klaren Auftrag
- Intelligentes Überspringen bei direkter Systemnennung
- Maximal 3 gezielte Rückfragen (Systemname, Dokumente, Einsatzkontext)

**Neue Quellennotation**
- Ersetzt H/S/✓/? durch intuitive Klammerkennzeichnung:
- [Belegt] — aus Vertrag oder offizieller Quelle nachweisbar
- [Herstellerangabe] — nicht unabhängig verifiziert
- [Einschätzung] — abgeleitet, plausibel
- [Unklar] — Information nicht verfügbar oder widersprüchlich

**Formatierungsregeln**
- Explizite Regeln wann Tabellen, wann Fließtext
- Längenvorgaben pro Abschnitt (max. 12 Seiten Gesamtdokument)
- Verbot von flachen Bullet-Listen außer bei Roten Linien

**Neue Publikationen**
- Technical Note v0.2 (Zenodo, separater DOI)
- Technical Report v0.2 (Referenzdokument)

### Geändert
- Systemprompt vollständig überarbeitet: v0.1 → v0.3
- Websuche: Academic AI hat keinen Internetzugang; Nutzer werden
  mit konkreten Suchbegriffen und Dokumenten-Checkliste angeleitet
- Copyright-Hinweis für hochgeladene Dokumente ergänzt

---

## [0.2] — 2026-05-17

### Neu hinzugefügt

**Modul Websuche**
- Automatische Websuche nach Anbieterdokumentation bei jedem Steckbrief
- Systematische Suche nach: Privacy Policy, DPA/AVV, Model Card,
  Transparency Note, Acceptable Use Policy, Sicherheitsdokumentation,
  bekannten Vorfällen und Risiken
- Suchergebnis-Zusammenfassung vor Stufe 0
- Alle gefundenen URLs werden im Steckbrief dokumentiert

**Modul D — DSFA-Vorbereitungsentwurf**
- Automatisch aktiviert bei Ergebnis ROT oder Hochrisiko-System
- 7 strukturierte Abschnitte inkl. Risikoanalyse mit Scoring
- Österreichische DSFA-AV und Forschungsausnahme berücksichtigt (Rechtsgrundlage ursprünglich falsch zitiert, korrigiert in 0.3.1)

**Modul E — Grundrechte-Folgenabschätzung**
- Automatisch aktiviert bei Hochrisiko-KI (Anhang III AI Act)
- Rechtsgrundlage: Art. 27 EU AI Act
- Prüfung von 7 Grundrechten (EU-Grundrechtecharta)
- Hochschulspezifische Wertekonflikte

**Modul F — Best-Practice-Vergleich**
- Automatisch nach jedem vollständigen Steckbrief (Stufe 2)
- Alle 19 Kriterien der 4 Dimensionen des Best-Practice-Modells v0.1
- Keine Gesamtpunktzahl — qualitatives Gesamtbild

**Mehrsprachige Outputs**
- Alle offiziellen Outputs automatisch DE + EN
- Governance-Hinweis immer zweisprachig

### Rechtliche Basis dieser Version
- EU AI Act (VO 2024/1689) inkl. Leitlinien der EU-Kommission 02/2025
- DSGVO (VO 2016/679), Österreichisches DSG, DSFA-AV (BGBl. II 108/2018)
- TÜV AUSTRIA/RTR Best Practice Leitfaden Technische Dokumentation v1.3 (2025)
- NIST AI RMF (2023), UNESCO (2023), Council of Europe (2024)

---

## [0.1] — 2026-05-17

### Erstveröffentlichung

**Prompt:** Systemprompt (Custom GPT) Version 0.1

**Best-Practice-Modell:**
- 4 Dimensionen: Rechtliche Grundlagen, Dokumentation & Transparenz,
  Institutionelle Governance, Akademische Werte
- 19 Kriterien mit Beschreibung, Operationalisierung und Quellenbeleg

**Steckbrief-Struktur:**
- Stufe 0: Systemidentifikation
- Stufe 1: Kurzcheck / Triage mit Ampelsystem
- Stufe 2: Vollständiger Steckbrief (Schicht A + Schicht B)
- Stufe 3: Kurzfassung 7 Kernaussagen

**Dokumentation:** README, Adaptionsleitfaden, Contributing Guide,
Zenodo-Metadaten, Lizenzfiles (MIT + CC BY 4.0)

**Vorlagen:** KI-Steckbrief-Vorlage, DSFA-Vorbereitungsvorlage,
Beispiel-Steckbrief (GPAI-System, anonymisiert)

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

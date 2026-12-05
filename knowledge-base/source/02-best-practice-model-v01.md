# Best-Practice-Modell für den KI-Einsatz an Universitäten

**Version:** 0.1 — Diskussionsentwurf  
**Datum:** 2026  
**Lizenz:** CC BY 4.0  
**Zenodo DOI:** [`10.5281/zenodo.20258614`](https://doi.org/10.5281/zenodo.20258614)  
**Repository:** https://github.com/pholubar/University-AI-Assessment-Tool  
**Zitierhinweis:** KI-Assessment Framework für Universitäten (2026). Best-Practice-Modell v0.1. DOI: https://doi.org/10.5281/zenodo.20258614

---

> **Zur Nutzung dieses Dokuments**
>
> Dieses Dokument ist ein eigenständig lesbares Referenzdokument. Es kann ohne
> Kenntnis des übrigen Frameworks verstanden und genutzt werden.
>
> Es ist Teil eines größeren Open-Source-Frameworks für KI-Governance an
> österreichischen Universitäten. Weiterführende Werkzeuge (KI-Steckbrief,
> DSFA-Vorbereitungsvorlage, Custom GPT Systemprompt) sind im Repository verfügbar.
>
> **Dieses Modell ist ein Diskussionsentwurf — kein fertiger Standard.**
> Es lädt Universitäten ein, die vorgeschlagenen Dimensionen, Kriterien und
> Operationalisierungen zu hinterfragen, zu ergänzen oder abzulehnen.

---

## 1. Zweck und Positionierung

### 1.1 Was dieses Modell beschreibt

Das Best-Practice-Modell beschreibt einen **Sollzustand** — keine Mindestanforderung
und kein Zertifizierungsrahmen. Es antwortet auf die Frage:

> *Wie ist eine Universität idealerweise aufgestellt, wenn sie ein KI-System
> verantwortungsvoll einsetzen will?*

Es ist **kein Compliance-Werkzeug**. Compliance — also die Einhaltung rechtlicher
Mindestanforderungen — ist notwendig, aber nicht hinreichend für verantwortungsvollen
KI-Einsatz. Das Modell geht darüber hinaus und beschreibt institutionelle
Exzellenz in vier Dimensionen.

### 1.2 Was dieses Modell nicht ist

- Kein universeller Standard — Universitäten unterscheiden sich erheblich in
  Größe, Ressourcen, Governance-Strukturen und Fächerprofil
- Kein Entscheidungssystem — das Modell trifft keine Aussage darüber, ob ein
  KI-System eingesetzt werden soll oder nicht
- Keine Rechtsdurchsetzung — es enthält keine Sanktionsmechanismen
- Kein abgeschlossenes Dokument — Regulierung und Praxis entwickeln sich;
  das Modell muss regelmäßig aktualisiert werden

### 1.3 Für wen ist dieses Modell?

| Zielgruppe | Primärer Nutzen |
|---|---|
| Datenschutzbeauftragte | Strukturierter Vergleichsrahmen für KI-Assessments |
| KI-Verantwortliche | Orientierung für institutionelle Aufstellung |
| Universitätsleitungen | Governance-Grundlage für strategische Entscheidungen |
| Betriebsräte | Bewertungsrahmen für Mitbestimmungsprozesse |
| Universitätsnetzwerke (uniko, DUH) | Gemeinsame Diskussionsgrundlage |

---

## 2. Methodische Grundlagen

### 2.1 Entwicklungsansatz

Das Modell wurde **induktiv** aus mehreren unabhängigen Quellen entwickelt:
Was in mehreren unabhängigen Rechts-, Normen- und Wissenschaftsquellen als
wesentlich gilt, hat höhere Legitimität als ein einzelnes Framework.
Wo Quellen divergieren, wird die Divergenz explizit markiert.

Drei Quellentypen wurden systematisch ausgewertet:

1. **Rechtstexte und regulatorische Leitlinien** (EU AI Act, DSGVO, österreichisches
   DSG, DSFA-AV, RTR KI-Servicestelle, TÜV AUSTRIA/RTR Leitfaden)
2. **Internationale Governance-Frameworks** (NIST AI RMF 2023, UNESCO 2023,
   Council of Europe 2024, ENISA 2023)
3. **Hochschulspezifische Dokumente** (EUA-Positionen, ÖAWI-Richtlinien,
   Universitätsgesetz 2002)

### 2.2 Vier-Dimensionen-Struktur

Das Modell ist in vier Dimensionen gegliedert, die **aufeinander aufbauen,
sich aber nicht ersetzen**:

```
Dimension 4: Akademische Werte          ← hochschulspezifisch
Dimension 3: Institutionelle Governance ← qualitativ, prozessorientiert
Dimension 2: Dokumentation & Transparenz ← informationsorientiert
Dimension 1: Rechtliche Grundlagen     ← normativer Boden
```

Eine Universität kann Dimension 1 vollständig erfüllen und bei Dimension 4
vollständig versagen — das wäre rechtlich compliant, aber institutionell
problematisch. **Das Modell beschreibt keine Gesamtbewertung, sondern eine
mehrdimensionale Standortbestimmung.**

### 2.3 Operationalisierungslogik

Jedes Kriterium wird in drei Erfüllungsgraden operationalisiert:

- ✅ **Erfüllt:** Die beschriebene Praxis ist vorhanden, dokumentiert und
  nachweisbar umgesetzt
- 🔶 **Teilweise erfüllt:** Ansätze sind vorhanden, aber nicht vollständig
  umgesetzt, dokumentiert oder institutionalisiert
- ❌ **Nicht erfüllt:** Die beschriebene Praxis fehlt oder ist nicht erkennbar

Diese Grade sind **keine Ampelfarben** im Sinne des KI-Steckbriefs —
sie beschreiben institutionelle Reife, keine Dokumentationsqualität.

---

## 3. Dimension 1: Rechtliche Grundlagen

### Worum es geht

Diese Dimension beschreibt die rechtlichen Anforderungen, die für alle
Universitäten in Österreich beim Einsatz von KI-Systemen gelten. Sie ist
die einzige Dimension, die **binär** bewertet werden kann: erfüllt oder
nicht erfüllt. Nicht-Erfüllung ist kein Qualitätsmangel — es ist ein
Rechtsverstoß.

> 💬 **Diskussionsfrage:** Gibt es rechtliche Anforderungen, die hier fehlen
> oder falsch gewichtet sind? Welche österreichspezifischen Anforderungen
> sollten stärker betont werden?

---

### Kriterium 1.1 — Verarbeitungsverzeichnis

**Beschreibung:**
Das KI-System ist im Verarbeitungsverzeichnis der Universität erfasst und
vollständig dokumentiert.

**Operationalisierung:**

✅ Erfüllt:
- Das System ist im Verarbeitungsverzeichnis eingetragen
- Eintragsinhalt umfasst: Zweck, Datenkategorien, Empfänger, Speicherfristen,
  technisch-organisatorische Maßnahmen
- Der Eintrag ist aktuell und wird bei wesentlichen Änderungen aktualisiert

🔶 Teilweise erfüllt:
- Eintrag vorhanden, aber unvollständig (z. B. Speicherfristen fehlen)
- Eintrag veraltet oder nicht bei letzter Systemänderung aktualisiert

❌ Nicht erfüllt:
- Kein Eintrag im Verarbeitungsverzeichnis

**Quellenbeleg:**
Art. 30 DSGVO (Verzeichnis von Verarbeitungstätigkeiten)

---

### Kriterium 1.2 — Rechtsgrundlage der Verarbeitung

**Beschreibung:**
Für die Verarbeitung personenbezogener Daten durch das KI-System ist eine
Rechtsgrundlage identifiziert, dokumentiert und vertretbar.

**Operationalisierung:**

✅ Erfüllt:
- Rechtsgrundlage nach Art. 6 DSGVO ist schriftlich festgelegt
- Bei berechtigtem Interesse: Interessenabwägung dokumentiert
- Bei besonderen Datenkategorien (Art. 9): erhöhte Anforderungen geprüft
  und dokumentiert

🔶 Teilweise erfüllt:
- Rechtsgrundlage identifiziert, aber nicht dokumentiert
- Rechtsgrundlage unklar oder mehrere Alternativen ohne Entscheidung

❌ Nicht erfüllt:
- Keine Rechtsgrundlage identifiziert
- Verarbeitung ohne erkennbare rechtliche Grundlage

**Quellenbeleg:**
Art. 6 DSGVO (Rechtmäßigkeit der Verarbeitung);
Art. 9 DSGVO (besondere Datenkategorien)

---

### Kriterium 1.3 — DSFA-Prüfung

**Beschreibung:**
Es wurde geprüft, ob eine Datenschutz-Folgenabschätzung erforderlich ist.
Das Ergebnis dieser Prüfung ist dokumentiert. Falls eine DSFA erforderlich
ist, wurde sie durchgeführt.

**Operationalisierung:**

✅ Erfüllt:
- DSFA-Pflicht wurde geprüft und das Ergebnis dokumentiert
- Österreichische DSFA-AV (inkl. Forschungsausnahme) wurde berücksichtigt
- Falls erforderlich: DSFA vollständig durchgeführt und dokumentiert
- DSB war in den Prozess eingebunden

🔶 Teilweise erfüllt:
- DSFA-Prüfung erfolgt, aber nicht dokumentiert
- DSFA begonnen, aber nicht abgeschlossen
- DSB nicht oder nur nachträglich eingebunden

❌ Nicht erfüllt:
- Keine DSFA-Prüfung erfolgt
- DSFA trotz erkennbarer Pflicht nicht durchgeführt

**Quellenbeleg:**
Art. 35 DSGVO (Datenschutz-Folgenabschätzung);
DSFA-AV BGBl. II Nr. 108/2018 (österreichische Ausnahmen);
Art. 27 EU AI Act (Grundrechte-Folgenabschätzung für Hochrisiko-KI)

---

### Kriterium 1.4 — AI-Act-Einordnung

**Beschreibung:**
Das KI-System wurde hinsichtlich seiner Risikoklasse nach dem EU AI Act
eingeordnet. Die daraus folgenden Betreiberpflichten sind bekannt und
werden umgesetzt.

**Operationalisierung:**

✅ Erfüllt:
- Risikoklasse (Minimal / Begrenzt / Hoch / Inakzeptabel) ist bestimmt
  und begründet dokumentiert
- Betreiberpflichten nach Art. 26 AI Act sind bekannt
- Bei Hochrisiko: Grundrechte-Folgenabschätzung (Art. 27) durchgeführt
- Bei GPAI: Transparenzpflichten nach Art. 50 geprüft

🔶 Teilweise erfüllt:
- Einordnung erfolgt, aber nicht dokumentiert oder nicht begründet
- Betreiberpflichten bekannt, aber nicht vollständig umgesetzt

❌ Nicht erfüllt:
- Keine AI-Act-Einordnung erfolgt
- Betreiberpflichten unbekannt

**Quellenbeleg:**
Art. 6 und Anhang III EU AI Act (Hochrisiko-KI);
Art. 26 EU AI Act (Betreiberpflichten);
Art. 27 EU AI Act (Grundrechte-Folgenabschätzung);
Art. 50 EU AI Act (Transparenzpflichten GPAI);
RTR KI-Servicestelle: Risikostufen KI-Systeme

---

### Kriterium 1.5 — KI-Kompetenzpflicht

**Beschreibung:**
Die Universität hat Maßnahmen getroffen, um sicherzustellen, dass alle
Personen, die mit dem KI-System arbeiten, über ausreichende KI-Kompetenz
verfügen.

**Operationalisierung:**

✅ Erfüllt:
- Kompetenzanforderungen für KI-Nutzende sind definiert
- Schulungsangebote oder Informationsmaterialien sind vorhanden
- Umsetzung ist dokumentiert und nachweisbar

🔶 Teilweise erfüllt:
- Maßnahmen geplant, aber noch nicht umgesetzt
- Informationsmaterialien vorhanden, aber keine strukturierte Schulung

❌ Nicht erfüllt:
- Keine Maßnahmen zur KI-Kompetenz getroffen
- Art. 4 AI Act (seit Februar 2025 verpflichtend) nicht beachtet

**Quellenbeleg:**
Art. 4 EU AI Act (KI-Kompetenz, verpflichtend seit 02/2025);
Erwägungsgrund 20 EU AI Act;
RTR KI-Servicestelle: KI-Kompetenz

---

### Kriterium 1.6 — Auftragsverarbeitungsvertrag

**Beschreibung:**
Wenn der KI-Anbieter personenbezogene Daten im Auftrag der Universität
verarbeitet, ist ein rechtswirksamer Auftragsverarbeitungsvertrag (AVV)
abgeschlossen.

**Operationalisierung:**

✅ Erfüllt:
- AVV ist abgeschlossen und enthält alle Pflichtbestandteile nach Art. 28 DSGVO
- Subprozessoren sind im AVV erfasst
- Drittlandtransfers sind geregelt (Standardvertragsklauseln o. ä.)

🔶 Teilweise erfüllt:
- AVV vorhanden, aber unvollständig (z. B. Subprozessorliste fehlt)
- Drittlandtransfer nicht vollständig geregelt

❌ Nicht erfüllt:
- Kein AVV vorhanden obwohl erforderlich

**Quellenbeleg:**
Art. 28 DSGVO (Auftragsverarbeiter);
Art. 44 ff. DSGVO (Drittlandübermittlung)

---

## 4. Dimension 2: Dokumentation und Transparenz

### Worum es geht

Diese Dimension bewertet, ob ausreichend Information über das KI-System
vorliegt, um einen verantwortungsvollen Einsatz zu ermöglichen. Die
Bewertung richtet sich **nicht gegen den Anbieter** — sie bewertet, ob
die Universität als Betreiber auf Basis verfügbarer Information entscheiden
und handeln kann.

> 💬 **Diskussionsfrage:** Wie geht Ihre Universität mit systematisch
> intransparenten Anbietern um? Ab welchem Grad fehlender Dokumentation
> würden Sie ein System nicht einsetzen?

---

### Kriterium 2.1 — Systemdokumentation

**Beschreibung:**
Eine vollständige und verständliche Beschreibung des KI-Systems liegt vor,
einschließlich Zweck, Funktionsweise, Grenzen und vorgesehener Nutzung.

**Operationalisierung:**

✅ Erfüllt:
- Primärzweck und Anwendungsbereich sind klar dokumentiert
- Ausgeschlossene Verwendungszwecke sind explizit benannt
- Bekannte Fehlerquellen und Systemgrenzen sind dokumentiert
- Vorhersehbare Fehlanwendungen sind beschrieben
- Zielgruppen sind definiert

🔶 Teilweise erfüllt:
- Zweck dokumentiert, aber Grenzen und Fehlanwendungen nicht
- Dokumentation vorhanden, aber veraltet oder widersprüchlich

❌ Nicht erfüllt:
- Keine oder nur rudimentäre Systembeschreibung verfügbar

**Quellenbeleg:**
TÜV AUSTRIA/RTR Best Practice Leitfaden Technische Dokumentation v1.3,
Abschnitt 1–2 (2025);
Art. 11 und 13 EU AI Act (Technische Dokumentation, Transparenz)

---

### Kriterium 2.2 — Datenfluss-Transparenz

**Beschreibung:**
Es ist bekannt und dokumentiert, welche Daten das System verarbeitet,
wohin sie fließen, wer darauf zugreifen kann und wie lange sie
gespeichert werden.

**Operationalisierung:**

✅ Erfüllt:
- Verarbeitete Datenkategorien sind vollständig dokumentiert
- Subprozessoren und deren Standorte sind bekannt
- Zugriffsrechte des Anbieters auf Eingaben sind dokumentiert
- Aufbewahrungsfristen sind spezifiziert
- Löschprozesse sind beschrieben

🔶 Teilweise erfüllt:
- Hauptdatenflüsse bekannt, Subprozessoren unvollständig
- Zugriffsrechte des Anbieters unklar oder nur allgemein beschrieben
- Aufbewahrungsfristen nicht spezifiziert

❌ Nicht erfüllt:
- Wesentliche Datenflüsse unbekannt
- Kein Überblick über Zugriffsrechte

**Quellenbeleg:**
TÜV AUSTRIA/RTR Leitfaden v1.3, Abschnitt 6 (Datenverarbeitung);
Art. 30 DSGVO;
NIST AI RMF (2023): MAP 1.5, MAP 2.1

---

### Kriterium 2.3 — Trainingsdaten-Transparenz

**Beschreibung:**
Es ist bekannt oder dokumentiert, auf welcher Datenbasis das KI-System
trainiert wurde — soweit dies für den Systemtyp möglich ist.

**Operationalisierung:**

✅ Erfüllt:
- Trainingsdatenbasis ist öffentlich dokumentiert oder im AVV festgelegt
- Für GPAI-Modelle: öffentliche Zusammenfassung der Trainingsdaten
  vorhanden (Art. 53 AI Act)
- Nutzung von Eingabedaten für Training ist vertraglich ausgeschlossen
  und dokumentiert

🔶 Teilweise erfüllt:
- Allgemeine Beschreibung vorhanden, keine Details
- Vertragliche Ausschlüsse vorhanden, aber nicht unabhängig verifizierbar

❌ Nicht erfüllt:
- Keine Information über Trainingsdaten verfügbar
- Nutzung von Eingabedaten für Training unklar

**Quellenbeleg:**
Art. 53 und Anhang XI EU AI Act (GPAI-Transparenzpflichten);
TÜV AUSTRIA/RTR Leitfaden v1.3, Abschnitt 6c und 12

---

### Kriterium 2.4 — Risiko- und Bias-Dokumentation

**Beschreibung:**
Bekannte Risiken, Einschränkungen und potenzielle Verzerrungen (Bias)
des Systems sind dokumentiert und für Nutzende zugänglich.

**Operationalisierung:**

✅ Erfüllt:
- Bekannte Fehlerquellen und Halluzinationsrisiken sind beschrieben
- Mögliche Diskriminierungsrisiken sind identifiziert und dokumentiert
- Konkrete Gruppen, die benachteiligt werden könnten, sind benannt
- Maßnahmen zur Risikominderung sind beschrieben

🔶 Teilweise erfüllt:
- Allgemeine Risikohinweise vorhanden, aber keine Gruppenspezifik
- Bias-Dokumentation vorhanden, aber nur technische Metriken,
  keine verständliche Erklärung

❌ Nicht erfüllt:
- Keine Risiko- oder Bias-Dokumentation verfügbar

**Quellenbeleg:**
NIST AI RMF (2023): MEASURE 2.5, MEASURE 2.6 (Bias und Fairness);
TÜV AUSTRIA/RTR Leitfaden v1.3, Abschnitt 9;
UNESCO Recommendation on AI (2023): Value 5 (Fairness)

---

### Kriterium 2.5 — Menschliche Aufsicht

**Beschreibung:**
Es ist dokumentiert und institutionell geregelt, wie menschliche Aufsicht
über das KI-System ausgeübt wird und wann menschliches Eingreifen
erforderlich ist.

**Operationalisierung:**

✅ Erfüllt:
- Mechanismen zur menschlichen Aufsicht sind beschrieben
- Szenarien, in denen menschliches Eingreifen erforderlich ist,
  sind definiert
- Automatisierungsbias-Risiken sind adressiert
- Nutzende wissen, wie und wann sie Systemoutputs außer Kraft setzen

🔶 Teilweise erfüllt:
- Aufsichtsmechanismen beschrieben, aber nicht institutionell geregelt
- Hinweise auf Automatisierungsbias vorhanden, aber keine Schulung

❌ Nicht erfüllt:
- Keine Regelung menschlicher Aufsicht
- Vollautomatisierte Entscheidungen ohne Oversight-Regelung

**Quellenbeleg:**
Art. 14 EU AI Act (Menschliche Aufsicht bei Hochrisiko-KI);
Art. 22 DSGVO (Automatisierte Entscheidungen);
TÜV AUSTRIA/RTR Leitfaden v1.3, Abschnitt 7 (Maßnahmen menschliche Überwachung);
Council of Europe Framework Convention on AI (2024), Art. 14

---

## 5. Dimension 3: Institutionelle Governance

### Worum es geht

Diese Dimension beschreibt, wie eine Universität intern organisiert ist,
um KI-Systeme verantwortungsvoll einzuführen, zu betreiben und zu
überprüfen. Sie ist **qualitativ** — es gibt keine binäre Antwort,
aber erkennbare Reifegrade.

> 💬 **Diskussionsfrage:** Wer sollte an Ihrer Universität für KI-Governance
> verantwortlich sein? Wie kann Governance schlank genug bleiben, um nicht
> zum Hindernis zu werden?

---

### Kriterium 3.1 — Klare Zuständigkeiten

**Beschreibung:**
Es ist klar definiert, wer für die Einführung, den Betrieb und die
Überprüfung von KI-Systemen an der Universität institutionell
verantwortlich ist.

**Operationalisierung:**

✅ Erfüllt:
- Verantwortlichkeit für KI-Systeme ist in Organigramm / Zuständigkeiten
  verankert
- DSB ist strukturell in KI-Einführungsprozesse eingebunden
- Es gibt eine benannte Ansprechperson für KI-Governance (intern)
- Verantwortlichkeiten sind schriftlich dokumentiert

🔶 Teilweise erfüllt:
- Zuständigkeiten informell geklärt, aber nicht dokumentiert
- DSB wird konsultiert, aber nicht systematisch eingebunden

❌ Nicht erfüllt:
- Keine klaren Zuständigkeiten vorhanden
- DSB nicht in KI-Prozesse eingebunden

**Quellenbeleg:**
Art. 5 Abs. 2 DSGVO (Accountability-Prinzip);
NIST AI RMF (2023): GOVERN 1.1, GOVERN 1.2;
Council of Europe Framework Convention on AI (2024), Art. 22

---

### Kriterium 3.2 — Strukturierter Einführungsprozess

**Beschreibung:**
Es gibt einen definierten institutionellen Prozess für die Prüfung und
Freigabe neuer KI-Systeme vor dem Einsatz.

**Operationalisierung:**

✅ Erfüllt:
- Einführungsprozess ist schriftlich definiert
- Prozess umfasst mindestens: Dokumentationsprüfung, rechtliche
  Einordnung, DSB-Konsultation
- Prozess ist für alle Einführenden bekannt und zugänglich
- Ergebnisse des Prozesses werden dokumentiert (z. B. KI-Steckbrief)

🔶 Teilweise erfüllt:
- Prozess existiert informell, aber nicht schriftlich fixiert
- Prozess nur für bestimmte Systeme oder Bereiche angewendet

❌ Nicht erfüllt:
- Kein Einführungsprozess vorhanden
- KI-Systeme werden ohne Prüfung eingesetzt

**Quellenbeleg:**
NIST AI RMF (2023): MAP 1.1 (Kontexterfassung vor Deployment);
Art. 9 EU AI Act (Risikomanagementsystem);
TÜV AUSTRIA/RTR Leitfaden v1.3, Abschnitt 5

---

### Kriterium 3.3 — Mitbestimmung und Betriebsrat

**Beschreibung:**
Bei KI-Systemen, die Arbeitsbedingungen von Beschäftigten betreffen,
werden Mitbestimmungsrechte des Betriebsrats gewahrt.

**Operationalisierung:**

✅ Erfüllt:
- Der Betriebsrat wird vor der Einführung informiert und — wenn
  gesetzlich erforderlich — eingebunden
- Der KI-Steckbrief oder ein vergleichbares Dokument wird dem Betriebsrat
  vor Einführung vorgelegt
- Mitbestimmungspflichten nach ArbVG sind bekannt und werden eingehalten
- Bei Systemen mit Auswirkungen auf Arbeitszeit, Leistung oder Kontrolle:
  Betriebsvereinbarung oder nachweisliche Zustimmung

🔶 Teilweise erfüllt:
- Betriebsrat wird informiert, aber erst nach Einführungsentscheidung
- Mitbestimmungspflichten unklar oder nicht vollständig eingehalten

❌ Nicht erfüllt:
- Betriebsrat nicht eingebunden
- Mitbestimmungsrechte ignoriert

**Quellenbeleg:**
§ 96 ArbVG (Zustimmungspflichtige Maßnahmen);
§ 97 ArbVG (Betriebsvereinbarungen);
EUA Policy Guidance on AI in Higher Education (2023)

---

### Kriterium 3.4 — Nutzungsleitlinien

**Beschreibung:**
Es gibt klare, zugängliche institutionelle Leitlinien für den Umgang
mit KI-Systemen — was erlaubt, empfohlen und untersagt ist.

**Operationalisierung:**

✅ Erfüllt:
- Nutzungsleitlinien sind schriftlich verfasst und öffentlich zugänglich
- Leitlinien enthalten: erlaubte Zwecke, Verbote (Rote Linien),
  Shadow-IT-Regelung, Kennzeichnungspflichten
- Leitlinien werden aktiv kommuniziert (nicht nur abgelegt)
- Leitlinien werden bei wesentlichen Änderungen aktualisiert

🔶 Teilweise erfüllt:
- Leitlinien vorhanden, aber nur für Teilbereiche
- Leitlinien nicht aktiv kommuniziert oder schwer auffindbar

❌ Nicht erfüllt:
- Keine Nutzungsleitlinien vorhanden

**Quellenbeleg:**
Art. 4 EU AI Act (KI-Kompetenzpflicht umfasst auch Leitlinien);
NIST AI RMF (2023): GOVERN 6.1;
UNESCO Recommendation on AI (2023): Handlungsempfehlung 26

---

### Kriterium 3.5 — Beschwerdemechanismus

**Beschreibung:**
Nutzende können Probleme, Fehler, Bedenken und Beschwerden zu
KI-Systemen melden. Es gibt eine Stelle, die diese Rückmeldungen
aufnimmt und bearbeitet.

**Operationalisierung:**

✅ Erfüllt:
- Ein konkreter Meldeweg ist bekannt und zugänglich
- Rückmeldungen werden aufgenommen und nachverfolgt
- Beschwerden führen nachweislich zu Überprüfungen
- Betroffene können auch externe Aufsichtsbehörden kontaktieren
  (Hinweis ist gegeben)

🔶 Teilweise erfüllt:
- Meldeweg vorhanden, aber nicht bekannt oder schwer zugänglich
- Rückmeldungen werden aufgenommen, aber ohne strukturierte Nachverfolgung

❌ Nicht erfüllt:
- Kein Beschwerdemechanismus vorhanden

**Quellenbeleg:**
Art. 26 Abs. 1 lit. d EU AI Act (Beschwerdemechanismus für Betreiber);
Council of Europe Framework Convention on AI (2024), Art. 14 (Rechtsmittel);
Art. 77 ff. DSGVO (Beschwerderechte Betroffener)

---

### Kriterium 3.6 — Laufende Überprüfung

**Beschreibung:**
Eingesetzte KI-Systeme werden regelmäßig überprüft. Wesentliche
Änderungen am System lösen eine erneute Prüfung aus.

**Operationalisierung:**

✅ Erfüllt:
- Überprüfungsrhythmus ist definiert (z. B. jährlich)
- Trigger für Neuprüfung sind definiert (Systemupdate, Ausweitung
  Nutzerkreis, neue Verwendungszwecke, Sicherheitsvorfall)
- Überprüfungsergebnisse werden dokumentiert
- Es gibt einen Prozess für die Abschaltung oder Ablösung von Systemen

🔶 Teilweise erfüllt:
- Überprüfung erfolgt anlassbezogen, aber nicht systematisch
- Kein definierter Trigger für Neuprüfung

❌ Nicht erfüllt:
- Keine laufende Überprüfung
- KI-Systeme werden nach Einführung nicht mehr geprüft

**Quellenbeleg:**
Art. 72 EU AI Act (Post-Market Monitoring);
TÜV AUSTRIA/RTR Leitfaden v1.3, Abschnitt 10–11;
NIST AI RMF (2023): MANAGE 4.1

---

## 6. Dimension 4: Akademische Werte und Wissenschaftskultur

### Worum es geht

Diese Dimension ist **hochschulspezifisch**. Sie fragt, ob der
KI-Einsatz mit den Grundwerten akademischer Institutionen vereinbar
ist — Werten, die im Universitätsgesetz, in der ÖAWI-Richtlinie zur
Guten Wissenschaftlichen Praxis und in der EU-Grundrechtecharta
verankert sind.

**Diese Dimension fehlt in allgemeinen KI-Frameworks. Ihre Aufnahme
ist die zentrale Innovation dieses Modells.**

> 💬 **Diskussionsfrage:** Gibt es akademische Werte, die hier nicht
> berücksichtigt sind? Wie verhält sich das Kriterium der institutionellen
> Autonomie zu Cloud-Abhängigkeiten wie Academic AI?

---

### Kriterium 4.1 — Wissenschaftliche Integrität

**Beschreibung:**
Der KI-Einsatz ist mit den Grundsätzen Guter Wissenschaftlicher Praxis
vereinbar. Es gibt klare Regelungen für den Umgang mit KI-generierten
Inhalten in wissenschaftlichen Arbeiten.

**Operationalisierung:**

✅ Erfüllt:
- Kennzeichnungspflichten für KI-generierte Inhalte sind geregelt und
  kommuniziert
- Leitlinien für KI in Forschung und Lehre sind vorhanden
- Der KI-Einsatz widerspricht nicht den ÖAWI-Richtlinien zur GWP
- Bei wissenschaftlichen Publikationen: Umgang mit KI-Nutzung ist geregelt

🔶 Teilweise erfüllt:
- Allgemeine GWP-Richtlinien vorhanden, aber keine KI-spezifischen
  Konkretisierungen
- Kennzeichnungspflichten thematisiert, aber nicht verbindlich geregelt

❌ Nicht erfüllt:
- Keine Regelung des Verhältnisses von KI-Nutzung und GWP
- KI-Nutzung wird in GWP-Kontexten nicht thematisiert

**Quellenbeleg:**
ÖAWI Richtlinien zur Guten Wissenschaftlichen Praxis (2015/2025 in Revision);
§ 2 Abs. 1 Z 6 UG 2002 (Leitende Grundsätze);
UNESCO Recommendation on AI (2023): Value 11 (Wissenschaftsfreiheit)

---

### Kriterium 4.2 — Lehr- und Wissenschaftsfreiheit

**Beschreibung:**
Der KI-Einsatz schränkt die Freiheit der Lehrenden und Forschenden
nicht ein. Die Entscheidung über die Nutzung von KI-Systemen in Lehre
und Forschung bleibt bei den Lehrenden und Forschenden.

**Operationalisierung:**

✅ Erfüllt:
- Lehrende können entscheiden, ob und wie sie KI-Systeme in ihren
  Lehrveranstaltungen einsetzen
- Forschende können entscheiden, ob und wie sie KI in ihrer Forschung
  einsetzen
- Kein institutioneller Zwang zur KI-Nutzung
- Entscheidungen über KI-Einsatz in Prüfungskontexten liegen bei
  den zuständigen Organen, nicht beim Anbieter

🔶 Teilweise erfüllt:
- Formell keine Nutzungspflicht, aber faktischer Druck erkennbar
- KI-Einsatz in einzelnen Bereichen eingeschränkt, ohne klare Grundlage

❌ Nicht erfüllt:
- Nutzungspflicht für bestimmte KI-Systeme
- Einschränkung der Forschungsfreiheit durch KI-Governance-Entscheidungen

**Quellenbeleg:**
Art. 13 EU-Grundrechtecharta (Freiheit der Kunst und Wissenschaft);
§ 3 UG 2002 (Leitende Grundsätze: Lehr- und Lernfreiheit);
UNESCO Recommendation on AI (2023): Value 11

---

### Kriterium 4.3 — Epistemische Integrität

**Beschreibung:**
Das KI-System wird nicht als Autorität eingesetzt, die menschliches
Urteil ersetzt. Nutzende sind sich der Grenzen und Unsicherheiten des
Systems bewusst. Der kritische Umgang mit KI-Outputs ist institutionell
gefördert.

**Operationalisierung:**

✅ Erfüllt:
- Nutzende werden über Grenzen und Unsicherheiten informiert
  (Halluzinationen, Bias, Trainingsdaten-Cutoff)
- Es gibt keine implizite oder explizite Erwartung, KI-Outputs
  unkritisch zu übernehmen
- Schulungen fördern aktiv kritischen Umgang mit KI-Outputs
- Automatisierungsbias ist als Risiko adressiert

🔶 Teilweise erfüllt:
- Hinweise auf Systemgrenzen vorhanden, aber kein aktives
  Förderungsangebot für kritischen Umgang
- Automatisierungsbias nicht thematisiert

❌ Nicht erfüllt:
- KI wird implizit als Autorität positioniert
- Keine Information über Systemgrenzen für Nutzende

**Quellenbeleg:**
NIST AI RMF (2023): MEASURE 2.5 (Explainability und Interpretierbarkeit);
TÜV AUSTRIA/RTR Leitfaden v1.3, Abschnitt 7 (Automatisierungsbias);
UNESCO Recommendation on AI (2023): Value 9 (Human Oversight)

---

### Kriterium 4.4 — Schutz Studierender

**Beschreibung:**
Beim KI-Einsatz gegenüber Studierenden wird dem strukturellen
Abhängigkeitsverhältnis besondere Rechnung getragen. KI-gestützte
Bewertungen und Entscheidungen über Studierende unterliegen
erhöhten Anforderungen.

**Operationalisierung:**

✅ Erfüllt:
- KI-gestützte Prüfungsbewertungen sind rechtlich geprüft und
  (falls eingesetzt) transparent geregelt
- Diskriminierungsrisiken für Studierende mit nicht-standardisiertem
  Schreibstil, Mehrsprachigkeit oder Behinderung sind bedacht
- Studierende haben Auskunfts- und Widerspruchsrechte bei
  KI-gestützten Entscheidungen
- KI wird nicht zur Verhaltensüberwachung von Studierenden eingesetzt
  (ohne explizite rechtliche Grundlage)

🔶 Teilweise erfüllt:
- Prüfungsbewertungen manuell, aber KI in anderen studierendenrelevanten
  Entscheidungen ohne besondere Prüfung
- Diskriminierungsrisiken nicht systematisch bedacht

❌ Nicht erfüllt:
- KI-gestützte Prüfungsbewertungen ohne rechtliche Prüfung
- Keine besonderen Schutzmaßnahmen für Studierende

**Quellenbeleg:**
Anhang III Nr. 3 EU AI Act (KI in Bildung als Hochrisiko);
Art. 22 DSGVO (Automatisierte Entscheidungen mit erheblicher Wirkung);
EUA Guidance on AI in Higher Education (2023);
UNESCO Recommendation on AI (2023): Value 5 (Fairness und Nichtdiskriminierung)

---

### Kriterium 4.5 — Institutionelle Autonomie

**Beschreibung:**
Die Universität bleibt in der Lage, Entscheidungen über den KI-Einsatz
unabhängig zu treffen. Sie ist nicht in einer faktischen Abhängigkeit
von einzelnen Anbietern, die ihre Entscheidungsfreiheit einschränkt.

**Operationalisierung:**

✅ Erfüllt:
- Exit-Optionen (Systemwechsel, Abschaltung) sind bekannt und realistisch
- Vertragliche Lock-in-Risiken sind geprüft und dokumentiert
- Institutionelle Daten können exportiert oder migriert werden
- Abhängigkeit von einem einzelnen Anbieter ist strategisch reflektiert

🔶 Teilweise erfüllt:
- Exit-Optionen theoretisch vorhanden, aber praktisch schwierig
  (Datenmigration, Vertragsfristen)
- Anbieterabhängigkeit erkannt, aber keine Strategie entwickelt

❌ Nicht erfüllt:
- Faktische Abhängigkeit ohne Exit-Option
- Lock-in-Risiken nicht geprüft

**Quellenbeleg:**
§ 2 UG 2002 (Leitende Grundsätze: Autonomie);
ENISA Multilayer Framework for Good Cybersecurity Practices for AI (2023):
  Dimension Resilience;
NIST AI RMF (2023): GOVERN 4.2 (Organisational Risk Tolerance)

---

## 7. Übergreifende Diskussionsfragen für Netzwerke

Diese Fragen richten sich nicht an einzelne Universitäten, sondern an
Netzwerke wie uniko, Digital University Hub oder informelle
Kooperationsverbünde:

1. **Konsistenz:** Sollen österreichische Universitäten ein gemeinsames
   Mindestmodell entwickeln — oder bleibt das Modell bewusst heterogen?

2. **Verbindlichkeit:** Soll das Modell empfehlenden oder verpflichtenden
   Charakter haben — und wer könnte Verbindlichkeit herstellen?

3. **Aktualisierung:** Wer trägt Verantwortung für die Aktualisierung,
   wenn sich Regulierung oder Technologie verändern?

4. **Ressourcen:** Welche Kriterien setzen Ressourcen voraus, die kleinere
   Universitäten nicht haben — und wie geht das Modell damit um?

5. **Anbieterbeziehungen:** Wie können Universitäten gemeinsam Transparenz
   von Anbietern einfordern?

6. **ÖAWI-Anschluss:** Wie wird dieses Modell mit den überarbeiteten
   ÖAWI-Richtlinien zur GWP (Beschluss Dezember 2025) abgestimmt?

---

## 8. Was dieses Modell ausdrücklich offen lässt

- **Gewichtung der Dimensionen:** Sind alle vier Dimensionen gleichwertig?
  Das muss jede Universität selbst entscheiden.
- **Konsequenzen bei Nicht-Erfüllung:** Das Modell beschreibt keinen
  Automatismus. Was bei fehlenden Kriterien folgt, ist institutionelle
  Entscheidung.
- **Sektorspezifische Anpassungen:** Für Kunstuniversitäten, Technische
  Universitäten oder Fachhochschulen können andere Schwerpunkte gelten.
- **Internationale Anschlussfähigkeit:** Ob und wie das Modell mit
  europäischen Frameworks (EUA, UNESCO) kompatibel ist, bleibt zu klären.

---

## 9. Quellenverzeichnis

### Rechtsquellen

- EU AI Act (VO 2024/1689): https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=OJ:L_202401689
- DSGVO (VO 2016/679): https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32016R0679
- EU-Grundrechtecharta: https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:12012P/TXT
- Österreichisches DSG: https://www.ris.bka.gv.at
- DSFA-AV (BGBl. II Nr. 108/2018): https://www.ris.bka.gv.at
- DSFA-V (BGBl. II Nr. 278/2018): https://www.ris.bka.gv.at
- UG 2002 (Universitätsgesetz): https://www.ris.bka.gv.at
- ArbVG (Arbeitsverfassungsgesetz): https://www.ris.bka.gv.at

### Regulatorische Leitlinien

- RTR KI-Servicestelle: https://www.rtr.at/rtr/service/ki-servicestelle/
- TÜV AUSTRIA/RTR Best Practice Leitfaden Technische Dokumentation v1.3 (2025):
  https://ki.rtr.at (CC BY 4.0)
- DSK Orientierungshilfe KI und Datenschutz (2024):
  https://www.datenschutzkonferenz-online.de/media/oh/20240506_DSK_Orientierungshilfe_KI_und_Datenschutz.pdf
- ENISA Multilayer Framework for Good Cybersecurity Practices for AI (2023):
  https://www.enisa.europa.eu

### Internationale Frameworks

- NIST AI Risk Management Framework (2023) + Generative AI Profile (2024):
  https://www.nist.gov/artificial-intelligence
- UNESCO Recommendation on the Ethics of AI (2023):
  https://www.unesco.org/en/artificial-intelligence/recommendation-ethics
- Council of Europe Framework Convention on AI (2024):
  https://www.coe.int/en/web/artificial-intelligence/the-framework-convention-on-ai

### Hochschulspezifische Quellen

- ÖAWI Richtlinien zur Guten Wissenschaftlichen Praxis:
  https://oeawi.at/richtlinien/ (Revision 2025 in Vorbereitung)
- EUA (European University Association) — AI in Higher Education:
  https://eua.eu/topics/learning-teaching/artificial-intelligence.html
- Forgó, N. / Universität Wien (2024): Datenschutz-Folgenabschätzung und
  Grundrechte-Folgenabschätzung in der KI-Forschung

---

## 10. Verweise auf das KI-Assessment Framework

Dieses Dokument ist Teil eines größeren Frameworks. Ergänzende Werkzeuge:

| Dokument | Funktion | Speicherort |
|---|---|---|
| Custom GPT Systemprompt | KI-Steckbrief automatisiert erstellen | `prompt/system-prompt.md` |
| KI-Steckbrief-Vorlage | Steckbrief manuell ausfüllen | `templates/ki-steckbrief-template.md` |
| DSFA-Vorbereitungsvorlage | DSFA strukturiert vorbereiten | `templates/dsfa-vorbereitung-template.md` |
| Beispiel-Steckbrief | Ausgefülltes Referenzbeispiel | `examples/example-gpai-system.md` |
| Adaptionsleitfaden | Institutionelle Anpassung | `docs/adaptation-guide.md` |

---

*KI-Assessment Framework für Universitäten · Best-Practice-Modell v0.1*
*Diskussionsentwurf · CC BY 4.0 · https://github.com/pholubar/University-AI-Assessment-Tool · 10.5281/zenodo.20258614*

*Dieses Modell ist kein universeller Standard. Es ist eine Einladung zur*
*institutionellen Reflexion. Feedback und Adaptionen sind ausdrücklich erwünscht.*

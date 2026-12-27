# DSFA-Vorbereitungsvorlage

**Vollständiger Titel:** Datenschutz-Folgenabschätzung — Vorbereitungsdokument  
**Rechtsgrundlage:** Art. 35 DSGVO; DSFA-AV BGBl. II Nr. 108/2018; DSFA-V BGBl. II Nr. 278/2018  
**Version:** 0.1  
**Lizenz:** CC BY 4.0

---

> **Wichtiger Hinweis**
> Dieses Dokument ist eine strukturierte Vorbereitungshilfe — kein Ersatz für eine vollständige DSFA.
> Die DSFA selbst muss von der verantwortlichen Stelle (Universität) unter Einbindung des/der
> Datenschutzbeauftragten durchgeführt werden. Dieser Leitfaden strukturiert die Vorarbeit.

---

## Schritt 1: DSFA-Pflicht prüfen

Vor der Durchführung einer DSFA ist zu klären, ob eine DSFA tatsächlich erforderlich ist.

### 1.1 Österreichische Muss-Liste prüfen

Die österreichische Datenschutzbehörde hat Verarbeitungstypen definiert, für die eine DSFA
verpflichtend ist. Prüfe, ob das System einen dieser Typen erfüllt:

| Verarbeitungstyp | Trifft zu? | Begründung |
|---|---|---|
| Systematische und umfangreiche Bewertung persönlicher Aspekte inkl. Profiling | Ja / Nein / Unklar | |
| Umfangreiche Verarbeitung besonderer Datenkategorien (Art. 9 DSGVO) | Ja / Nein / Unklar | |
| Systematische, umfangreiche Überwachung öffentlich zugänglicher Bereiche | Ja / Nein / Unklar | |
| Automatisierte Entscheidungen mit rechtlicher oder ähnlich erheblicher Wirkung | Ja / Nein / Unklar | |
| Verarbeitung von Daten schutzbedürftiger Personengruppen (Kinder, Studierende in Abhängigkeit) | Ja / Nein / Unklar | |
| Innovative Technologie mit unbekannten Risiken | Ja / Nein / Unklar | |
| Hinderung an der Ausübung eines Rechts oder Nutzung eines Dienstes | Ja / Nein / Unklar | |

### 1.2 DSFA-Ausnahme prüfen (DSFA-AV Österreich)

Die österreichische DSFA-AV (BGBl. II Nr. 108/2018) enthält eine Whitelist mit Ausnahmen.
Besonders relevant für Universitäten:

| Ausnahmetatbestand | Trifft zu? | Bedingungen |
|---|---|---|
| Forschungsausnahme (DSFA-AV, Anlage DSFA-A14) | Ja / Nein / Zu prüfen | Nur für die konkrete Verarbeitung zu Forschungs-, Archiv- oder Statistikzwecken aufgrund besonderer gesetzlicher Vorschriften (z. B. §§ 2b ff. FOG) oder mit Einwilligung; erfasst nicht begleitende Verarbeitungen wie Nutzungs-, Protokoll- oder Beschäftigtendaten |
| Verarbeitung durch öffentliche Stelle ohne Hochrisiko | Ja / Nein / Zu prüfen | Nur bei fehlendem hohen Risiko |

> **Achtung:** Die Forschungsausnahme gilt nicht automatisch für alle Hochschulverarbeitungen.
> Ob eine KI-Anwendung unter die Ausnahme fällt, ist rechtlich zu prüfen.
> Siehe: Forgó/Universität Wien (2024), DSFA und Grundrechte-Folgenabschätzung in der KI-Forschung.

### 1.3 AI-Act-Überschneidung prüfen

Bei Hochrisiko-KI-Systemen (Anhang III AI Act) ist zusätzlich eine
Grundrechte-Folgenabschätzung nach Art. 27 AI Act zu prüfen.

| Frage | Antwort |
|---|---|
| Ist das System als Hochrisiko-KI eingestuft? | Ja / Nein / Unklar |
| Ist die Universität Betreiber nach Art. 26 AI Act? | Ja / Nein / Unklar |
| Ist eine Grundrechte-Folgenabschätzung (Art. 27) erforderlich? | Ja / Nein / Zu prüfen |

**Empfehlung:** DSFA und Grundrechte-Folgenabschätzung integriert durchführen,
um Doppelarbeit zu vermeiden.

---

**Ergebnis Schritt 1:**

- [ ] DSFA ist erforderlich → weiter mit Schritt 2
- [ ] DSFA ist nicht erforderlich (mit Begründung dokumentieren)
- [ ] DSFA-Pflicht unklar → DSB konsultieren, ggf. Vorabkonsultation bei DSB-Österreich

---

## Schritt 2: Grundinformationen (aus KI-Steckbrief übernehmen)

Dieser Abschnitt wird aus dem KI-Steckbrief befüllt. Verweise auf den Steckbrief sind ausreichend,
wenn dieser aktuell ist.

| Feld | Inhalt | Quelle |
|---|---|---|
| System | | KI-Steckbrief, Stufe 0 |
| Anbieter | | KI-Steckbrief, Stufe 0 |
| Einsatzkontext | | KI-Steckbrief, Stufe 0 |
| Verantwortliche Stelle | [Universität, Organ] | Intern |
| Datenschutzbeauftragte:r | [Name, Kontakt] | Intern |
| Datum der Prüfung | | |
| Referenz KI-Steckbrief | [Version, Datum] | |

---

## Schritt 3: Beschreibung der Verarbeitungsvorgänge

*Mindestinhalt nach Art. 35 Abs. 7 lit. a DSGVO*

### 3.1 Zwecke der Verarbeitung

Beschreibe alle Zwecke, für die das System eingesetzt wird:

| Zweck | Beschreibung | Rechtsgrundlage (Art. 6 DSGVO) |
|---|---|---|
| [Hauptzweck] | | |
| [Nebenzweck falls vorhanden] | | |

Ausgeschlossene Zwecke (aus Steckbrief B3 — Rote Linien):
- [Aus Steckbrief übernehmen]

### 3.2 Verarbeitete Datenkategorien

| Datenkategorie | Betroffene Personen | Umfang | Besondere Kategorie (Art. 9)? |
|---|---|---|---|
| Eingabedaten (Prompts) | Nutzende | [Schätzung] | Möglich, wenn sensible Inhalte eingegeben werden |
| Metadaten (Account, Zeitstempel) | Nutzende | [Schätzung] | Nein |
| [Weitere] | | | |

### 3.3 Empfänger und Datenflüsse

| Empfänger | Rolle | Rechtsgrundlage Übermittlung | Drittland? |
|---|---|---|---|
| [Cloud-Anbieter] | Auftragsverarbeiter | AVV | Nein (EU-Hosting) |
| [Subprozessoren] | Unterauftragsverarbeiter | AVV | Prüfen |
| [Weitere] | | | |

### 3.4 Speicherfristen

| Datenkategorie | Speicherfrist | Grundlage |
|---|---|---|
| Eingabedaten | [Laut AVV / Zu klären] | |
| Metadaten | [Laut AVV / Zu klären] | |
| Protokolldaten | [Laut AVV / Zu klären] | |

---

## Schritt 4: Notwendigkeit und Verhältnismäßigkeit

*Mindestinhalt nach Art. 35 Abs. 7 lit. b DSGVO*

### 4.1 Ist die Verarbeitung für den Zweck notwendig?

| Prüfpunkt | Bewertung | Begründung |
|---|---|---|
| Kann der Zweck ohne KI-System erreicht werden? | Ja / Nein / Teilweise | |
| Ist die Datenverarbeitung auf das notwendige Minimum beschränkt? | Ja / Nein / Teilweise | |
| Werden nur die notwendigen Datenkategorien verarbeitet? | Ja / Nein / Teilweise | |
| Sind die Speicherfristen auf das notwendige Minimum begrenzt? | Ja / Nein / Zu klären | |

### 4.2 Verhältnismäßigkeitsprüfung

Stehen die Risiken für die Betroffenen in einem angemessenen Verhältnis zum Nutzen?

Nutzen: [Beschreiben]

Risiken für Betroffene: [Aus Schritt 5 vorgreifen]

Einschätzung Verhältnismäßigkeit: [Begründete Einschätzung]

---

## Schritt 5: Risikoanalyse

*Mindestinhalt nach Art. 35 Abs. 7 lit. c DSGVO*

### 5.1 Identifizierte Risiken

Bewerte jedes Risiko nach Eintrittswahrscheinlichkeit (1–3) und Schwere (1–3).
Risikostufe = Wahrscheinlichkeit × Schwere.

| Risiko | Beschreibung | Wahrscheinlichkeit | Schwere | Risikostufe |
|---|---|---|---|---|
| Unbeabsichtigte Eingabe personenbezogener Daten | Nutzende geben Namen, Kontakte o. ä. ein | 2 | 2 | 4 |
| Datenzugriff durch Anbieter | Support-Zugriff auf Eingaben | 1 | 3 | 3 |
| Drittlandtransfer durch Subprozessor | Datenübermittlung außerhalb EU | 1 | 3 | 3 |
| Diskriminierung durch Modell-Bias | Benachteiligung bestimmter Gruppen | 2 | 2 | 4 |
| Automatisierungsbias | Unkritische Übernahme von Outputs | 2 | 2 | 4 |
| Shadow-IT | Nutzung privater Accounts für dienstliche Zwecke | 2 | 2 | 4 |
| Datenpanne beim Anbieter | Sicherheitsvorfall mit Expositionsrisiko | 1 | 3 | 3 |
| Zweckentfremdung | Nutzung für nicht freigegebene Zwecke | 2 | 3 | 6 |
| [Systemspezifisches Risiko] | | | | |

*Risikostufen: 1–2 niedrig · 3–4 mittel · 6–9 hoch*

### 5.2 Hochschulspezifische Risiken

| Risiko | Besonderheit im Hochschulkontext |
|---|---|
| Prüfungsintegrität | Nutzung zur Prüfungsleistungserbringung oder -bewertung ohne Regelung |
| Abhängigkeitsverhältnis Studierende | Strukturelle Machtasymmetrie bei Nutzungserwartungen |
| Forschungsdatenvertraulichkeit | Eingabe geschützter Forschungsdaten |
| Wissenschaftsfreiheit | Systemische Einschränkung durch Anbieterabhängigkeit |
| Lehrfreiheit | Impliziter Zwang zur KI-Nutzung durch Kolleg:innen oder Leitungsebene |

---

## Schritt 6: Abhilfemaßnahmen

*Mindestinhalt nach Art. 35 Abs. 7 lit. d DSGVO*

| Risiko | Maßnahme | Zuständig | Frist | Status |
|---|---|---|---|---|
| Unbeabsichtigte Dateneingabe | Nutzungsleitlinien mit konkreten Verboten | [Institution] | [Datum] | |
| Shadow-IT | Kommunikation der Shadow-IT-Klausel, IT-Richtlinie | [Institution] | [Datum] | |
| Automatisierungsbias | Schulung: kritischer Umgang mit KI-Outputs | [Institution] | [Datum] | |
| Zweckentfremdung | Technische Zugangsbeschränkung, Monitoring | [Institution] | [Datum] | |
| Drittlandtransfer unklar | Schriftliche Klärung mit Anbieter | [DSB] | [Datum] | |
| Prüfungsintegrität | Klare Regelung für Prüfungskontext | [Studienrecht] | [Datum] | |
| KI-Kompetenz | Schulungsangebot für alle Nutzenden (Art. 4 AI Act) | [Institution] | [Datum] | |

---

## Schritt 7: Restrisiken

Welche Risiken bleiben nach den Maßnahmen bestehen?

| Restrisiko | Begründung | Akzeptabel? |
|---|---|---|
| Eingeschränkte Transparenz Subprozessoren | Strukturelles Problem bei Cloud-Diensten; AVV vorhanden | [Einschätzung] |
| Modell-Bias nicht vollständig dokumentiert | Für GPAI-Systeme typisch; allgemeine Hinweise an Nutzende | [Einschätzung] |
| [Weiteres Restrisiko] | | |

---

## Schritt 8: Vorabkonsultation (falls erforderlich)

Eine Vorabkonsultation bei der österreichischen Datenschutzbehörde ist erforderlich, wenn
nach den Maßnahmen ein hohes Risiko verbleibt (Art. 36 DSGVO).

| Frage | Antwort |
|---|---|
| Verbleibt nach den Maßnahmen ein hohes Risiko? | Ja / Nein / Unklar |
| Ist eine Vorabkonsultation erforderlich? | Ja / Nein |
| Zuständige Behörde (Österreich) | Österreichische Datenschutzbehörde + RTR KI-Servicestelle (AI Act) |

---

## Schritt 9: Dokumentation und Überprüfung

| Feld | Inhalt |
|---|---|
| DSFA erstellt von | [Name, Funktion] |
| DSB konsultiert am | [Datum] |
| DSB-Stellungnahme | [Zusammenfassung] |
| Genehmigt von | [Leitungsfunktion] |
| Datum der Genehmigung | |
| Nächste Überprüfung | [Datum — empfohlen: jährlich oder bei wesentlichen Änderungen] |
| Trigger für Neuprüfung | Wesentliche Systemänderung / Erweiterung des Nutzerkreises / Neuer Verwendungszweck / Sicherheitsvorfall |

---

## Anhang: Verwendete Quellen und Verweise

| Dokument | Fundstelle |
|---|---|
| KI-Steckbrief (Ausgangsdokument) | [Version, Datum] |
| EU AI Act (VO 2024/1689) | https://eur-lex.europa.eu |
| DSGVO (VO 2016/679) | https://eur-lex.europa.eu |
| DSFA-AV (BGBl. II Nr. 108/2018) | https://www.ris.bka.gv.at |
| DSFA-V (BGBl. II Nr. 278/2018) | https://www.ris.bka.gv.at |
| DSK Orientierungshilfe KI und Datenschutz (2024) | https://www.datenschutzkonferenz-online.de |
| RTR KI-Servicestelle | https://www.rtr.at/rtr/service/ki-servicestelle/ |
| AVV mit Anbieter | [Internes Dokument] |
| Datenschutzerklärung Anbieter | [Link] |

---

## Governance-Hinweis

Dieses Vorbereitungsdokument ist kein Ersatz für eine vollständige DSFA.
Die DSFA muss unter Einbindung des/der Datenschutzbeauftragten durchgeführt
und von der verantwortlichen Stelle dokumentiert werden.

Zuständige Aufsichtsbehörden in Österreich:
- **Datenschutz (DSGVO):** Österreichische Datenschutzbehörde — dsb.gv.at
- **AI Act:** RTR KI-Servicestelle — ki@rtr.at · rtr.at/ki-servicestelle

---

*KI-Assessment Framework v0.1 · CC BY 4.0 · [Repository-URL]*

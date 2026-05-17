# KI-Steckbrief — Vorlage

**System:** [SYSTEMNAME EINTRAGEN]  
**Erstellt mit:** KI-Assessment Framework v0.1  
**Datum:** [DATUM]  
**Version:** [VERSIONSNUMMER]

---

## STUFE 0 — Systemidentifikation

| Feld | Inhalt |
|---|---|
| **Name des Systems** | |
| **Anbieter** | |
| **Version / Stand** | |
| **Einsatzkontext** | |
| **Zielgruppe** | |
| **Zugangspfad** | |
| **Erstellt von** | |

---

## STUFE 1 — Kurzcheck / Triage

| # | Triggerfrage | Antwort | Ampel |
|---|---|---|---|
| 1 | Was genau tut das System? (1–2 Sätze) | | |
| 2 | Werden personenbezogene Daten verarbeitet? | Ja / Nein / Unklar | 🟢🟡🔴 |
| 3 | Beeinflusst das System Entscheidungen über Beschäftigte? | Ja / Nein / Unklar | 🟢🟡🔴 |
| 4 | Beeinflusst das System Entscheidungen über Studierende? | Ja / Nein / Unklar | 🟢🟡🔴 |
| 5 | Wo werden Daten verarbeitet? | Lokal / Cloud-EU / Cloud-USA / Unklar | 🟢🟡🔴 |
| 6 | Werden Daten an Dritte weitergegeben? | Ja / Nein / Unklar | 🟢🟡🔴 |
| 7 | Wer hat Zugriff auf Eingaben/Prompts? | Nur Nutzer / Anbieter / Dritte / Unklar | 🟢🟡🔴 |
| 8 | AI-Act-Risikoklasse? | Minimal / Begrenzt / Hoch / Unklar | 🟢🟡🔴 |
| 9 | Betriebsrat einbezogen (bei Beschäftigtenbezug)? | Ja / Nein / Nicht erforderlich | 🟢🔴 |

**Ergebnis Stufe 1:** 🟢🟡🔴 [Begründung einfügen]

---

*Bei GRÜN: Dieser Kurzcheck genügt als Dokumentation. Institutionelle Ablage empfohlen.*  
*Bei GELB oder ROT: Vollständiger Steckbrief (Stufe 2) erforderlich.*

---

## STUFE 2 — Vollständiger Steckbrief

### SCHICHT A — Nutzerinformation

**A1 — Wofür ist das System?** 🟢🟡🔴

[3–5 Sätze: Zweck, Zielgruppe, ausgeschlossene Nutzungen]

**A2 — Welche Daten werden verarbeitet?** 🟢🟡🔴

[Eingaben, Metadaten, Protokolle — verständlich beschrieben]

**A3 — Werden Eingaben für Training genutzt?** 🟢🟡🔴

[Ja / Nein / Unklar — mit Quellenangabe und Kennzeichnung als Herstellerangabe falls zutreffend]

**A4 — Wo werden Daten gespeichert?** 🟢🟡🔴

[Hosting-Ort, EU/Nicht-EU, Aufbewahrungsfristen]

**A5 — Bekannte Einschränkungen** 🟢🟡🔴

[Fehlerquellen, Halluzinationen, Bias — verständlich beschrieben]

**A6 — Shadow-IT-Klausel**

> Die Eingabe dienstlicher personenbezogener Daten in dieses oder andere KI-Systeme ohne gültigen Steckbrief ist unzulässig. Dies gilt auch für die informelle Nutzung privater KI-Accounts für dienstliche Zwecke.

**A7 — Institutioneller Status**

| Aspekt | Stand |
|---|---|
| Freigabestatus | |
| Ansprechperson | |
| Nutzungsleitlinien | |
| Stand dieses Steckbriefs | |

---

### SCHICHT B — DSB-Vorarbeit

**B1 — Rechtliche Einordnung**

| Frage | Befund | Rechtsgrundlage | Ampel |
|---|---|---|---|
| Fällt das System unter den AI Act? | | Art. 3 Z 1 AI Act | 🟢🟡🔴 |
| Risikoklasse | | Art. 6, Anhang III AI Act | 🟢🟡🔴 |
| Bildung als Anwendungsbereich? | | Anhang III Nr. 3 AI Act | 🟢🟡🔴 |
| Grundrechte-Folgenabschätzung (Art. 27) erforderlich? | | Art. 27 AI Act | 🟢🟡🔴 |
| KI-Kompetenzmaßnahmen getroffen? | | Art. 4 AI Act | 🟢🟡🔴 |
| Personenbezogene Daten verarbeitet? | | Art. 4 Nr. 1 DSGVO | 🟢🟡🔴 |
| Rechtsgrundlage Art. 6 DSGVO | | Art. 6 DSGVO | 🟢🟡🔴 |
| Besondere Datenkategorien (Art. 9)? | | Art. 9 DSGVO | 🟢🟡🔴 |
| AVV vorhanden? | | Art. 28 DSGVO | 🟢🟡🔴 |
| DSFA erforderlich? | | Art. 35 DSGVO, DSFA-AV | 🟢🟡🔴 |
| Im Verarbeitungsverzeichnis erfasst? | | Art. 30 DSGVO | 🟢🟡🔴 |
| Drittlandtransfer? | | Art. 44 ff. DSGVO | 🟢🟡🔴 |

**B2 — Technische Dokumentation**

| Kriterium | Befund | Informationsquelle | Ampel |
|---|---|---|---|
| Systembeschreibung vollständig | | | 🟢🟡🔴 |
| Verwendungszweck klar definiert | | | 🟢🟡🔴 |
| Vorhersehbare Fehlanwendungen benannt | | | 🟢🟡🔴 |
| Trainingsdaten beschrieben | | | 🟢🟡🔴 |
| Subprozessoren bekannt | | | 🟢🟡🔴 |
| Hosting-Ort dokumentiert | | | 🟢🟡🔴 |
| Wer hat Zugriff auf Prompts/Eingaben? | | | 🟢🟡🔴 |
| Menschliche Aufsichtsmechanismen | | | 🟢🟡🔴 |
| Risikoangaben des Anbieters | | | 🟢🟡🔴 |
| Bias- und Fairness-Angaben | | | 🟢🟡🔴 |
| Welche Gruppen könnten benachteiligt werden? | | | 🟢🟡🔴 |
| Update- und Änderungsprozesse | | | 🟢🟡🔴 |
| Cybersicherheitsmaßnahmen | | | 🟢🟡🔴 |

**B3 — Rote Linien**

- [Standardrote Linien aus Prompt übernehmen]
- [Systemspezifische Rote Linien ergänzen]

**B4 — Institutionelle Governance (Ist-Stand)**

| Kriterium | Ist-Stand | Ampel |
|---|---|---|
| Zuständigkeit intern geklärt | | 🟢🟡🔴 |
| DSB eingebunden | | 🟢🟡🔴 |
| Betriebsrat informiert / eingebunden | | 🟢🟡🔴 |
| Nutzungsleitlinien vorhanden | | 🟢🟡🔴 |
| Beschwerdemechanismus vorhanden | | 🟢🟡🔴 |
| KI-Kompetenzmaßnahmen getroffen | | 🟢🟡🔴 |
| Steckbrief dem Betriebsrat vorgelegt | | 🟢🟡🔴 |

**B5 — Dokumentationsstatus**

| Dokument | Status | Link | Ampel |
|---|---|---|---|
| Datenschutzerklärung / Privacy Policy | | | 🟢🟡🔴 |
| Auftragsverarbeitungsvertrag (AVV) | | | 🟢🟡🔴 |
| Transparency Note | | | 🟢🟡🔴 |
| Technische Dokumentation (Anbieter) | | | 🟢🟡🔴 |
| Transfer Impact Assessment (TIA) | | | 🟢🟡🔴 |
| DSFA | | | 🟢🟡🔴 |
| Eintrag Verarbeitungsverzeichnis | | | 🟢🟡🔴 |

**B6 — Algo-Score**

| Dimension | Score | Begründung |
|---|---|---|
| AI Governance | A / B / C / D / E | |
| Model Fairness | A / B / C / D / E | |
| Post-Market Monitoring | A / B / C / D / E | |

**B7 — Offene Fragen und fehlende Informationen**

**Wesentliche fehlende Informationen:**
-

**Empfohlene Klärungsschritte:**
1.
2.
3.

**Quellenqualität:**
[Kurze Einschätzung]

---

## STUFE 3 — Kurzfassung für Nicht-Techniker

1. **Was tut dieses System in einem Satz?**

2. **Welche Daten werden wie verarbeitet?**

3. **Wo liegen die Daten — und wer kann darauf zugreifen?**

4. **Was darf mit diesem System nicht gemacht werden?**

5. **Was ist unklar oder fehlt noch?**

6. **Was muss die Universität als nächstes tun?**

7. **Was bleibt eine institutionelle Entscheidung?**

---

## GOVERNANCE-HINWEIS

Dieser KI-Steckbrief ist ein strukturiertes Vorbereitungs- und Reflexionsdokument. Er ersetzt keine DSFA, keine rechtliche Prüfung und keine institutionelle Entscheidung über den Einsatz des Systems.

Die Ampelbewertungen geben den Dokumentationsstand zum Zeitpunkt der Erstellung wieder — sie sind keine Aussage über die Qualität oder Zulässigkeit des KI-Systems.

Zuständige Aufsichtsbehörden in Österreich:
- Datenschutz: Österreichische Datenschutzbehörde — dsb.gv.at
- AI Act: RTR KI-Servicestelle — ki@rtr.at

---

*KI-Assessment Framework v0.1 · CC BY 4.0 · [Repository-URL]*

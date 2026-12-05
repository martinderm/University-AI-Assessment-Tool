# Anleitung zur institutionellen Anpassung

**Version:** 0.1  
**Zielgruppe:** KI-Verantwortliche und DSBs an Universitäten

---

## Grundprinzip

Dieses Framework ist kein fertiger Standard, sondern ein Ausgangspunkt. Jede Universität hat andere Governance-Strukturen, andere Schwerpunkte und andere rechtliche Interpretationen. Die Anpassung ist erwünscht — nicht die Ausnahme.

---

## Drei Ebenen der Anpassung

### Ebene 1: Promptanpassung (technisch, ohne Fork)
Direkte Anpassung des Systemprompts im Custom GPT.

**Geeignet für:**
- Anpassung von Feldbeschriftungen an institutionelle Terminologie
- Ergänzung institutionsspezifischer Roten Linien
- Einfügen lokaler Ansprechpersonen und Links
- Anpassung der Sprachpolitik

**Vorgehen:**
1. `prompt/system-prompt.md` kopieren
2. Markierte Felder `[Von Institution einzutragen]` befüllen
3. Institutionsspezifische Ergänzungen kennzeichnen (z. B. `[Universität XY]`)
4. Als Systemprompt im Custom GPT einfügen

### Ebene 2: Framework-Anpassung (Fork des Repositories)
Tiefere inhaltliche Anpassung des Frameworks.

**Geeignet für:**
- Hinzufügen eigener Best-Practice-Dimensionen
- Anpassung der Ampellogik
- Integration lokaler Rechtsinterpretationen
- Entwicklung eigener Vorlagen

**Vorgehen:**
1. Repository forken
2. Eigene Anpassungen in einem separaten Branch
3. `README.md` mit Hinweis auf Ursprungsframework versehen
4. Eigene Versionsnummer verwenden (z. B. `0.1-UniWien`)
5. Zenodo-DOI für die eigene Version beantragen (empfohlen)

### Ebene 3: Netzwerk-Kooperation
Gemeinsame Weiterentwicklung zwischen mehreren Universitäten.

**Geeignet für:**
- Abgestimmte Best-Practice-Definitionen
- Geteilte Steckbrief-Datenbank (anonymisiert)
- Gemeinsame Schulungsunterlagen

---

## Was ihr anpassen solltet

### Pflichtanpassungen (vor dem Einsatz)
- [ ] Governance-Hinweis: institutionelle Ansprechpersonen einfügen
- [ ] Institutionellen Freigabeprozess beschreiben
- [ ] Lokale DSB-Kontaktdaten einfügen
- [ ] Verweis auf institutionelle KI-Leitlinien (falls vorhanden)

### Empfohlene Anpassungen
- [ ] Institutionsspezifische Rote Linien ergänzen
- [ ] Betriebsrats-Prozess an lokale Struktur anpassen
- [ ] Lokale DSFA-Muss-Liste der österreichischen DSB prüfen
- [ ] Hochschulspezifische Risikobereiche ergänzen (z. B. Prüfungswesen, Forschungsdaten)

### Optionale Anpassungen
- [ ] Best-Practice-Dimensionen gewichten
- [ ] Algo-Score-Skala anpassen
- [ ] Sprache der Kurzfassung (Stufe 3) anpassen

---

## Was ihr kennzeichnen müsst

Wenn ihr das Framework anpasst und veröffentlicht:

**Pflicht (CC BY 4.0):**
> Basiert auf: KI-Assessment Framework für Universitäten, Version [X.X], [Repository-URL], [Zenodo-DOI]

**Empfohlen:**
> Institutionelle Adaptation: [Universität], Version [X.X-InstitutionKürzel], [Datum]

---

## Häufige Anpassungsfragen

**Kann ich das Ampelsystem ändern?**
Ja — aber dokumentiere die Änderung und begründe sie. Wenn du die Ampellogik grundlegend änderst, kennzeichne das deutlich, damit Nutzende nicht die ursprüngliche Logik erwarten.

**Kann ich Module weglassen?**
Ja. Stufe 0 und die Governance-Übergabe sind empfohlen, aber nicht erzwungen. Dokumentiere, was du weggelassen hast und warum.

**Kann ich das Framework für Fachhochschulen adaptieren?**
Ja. Der rechtliche Kontext (FHG statt UG 2002) und die Governance-Strukturen unterscheiden sich — das Framework lässt sich entsprechend anpassen.

**Was ist mit deutschen oder Schweizer Universitäten?**
Das Framework ist auf österreichisches Recht ausgerichtet (DSG, DSFA-AV, RTR). Für Deutschland oder die Schweiz müssten die rechtlichen Referenzen angepasst werden — die Grundstruktur ist aber übertragbar.

---

## Kontakt für Adaptionsfragen

peter.holubar@boku.ac.at  
RTR KI-Servicestelle: ki@rtr.at

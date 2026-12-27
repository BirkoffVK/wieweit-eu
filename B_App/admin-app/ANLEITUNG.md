# WieWeit? – Admin · Anleitung

Kurz und für jeden verständlich. Wird mit jedem Teil der Admin-App ergänzt.
Stand: Sprint 78 (10. 12. 2026) – Bereiche nach Arbeiten, Assistenten für jede größere Arbeit, alle Inhalte in der Datenbank (kein Build für Inhalte).

## Anmelden

1. E-Mail und Passwort eingeben → **Weiter**.
2. Code aus der Authenticator-App (6 Ziffern) eingeben → **Bestätigen**.
   Beim allerersten Mal: QR-Code mit der App scannen (Google Authenticator, Microsoft Authenticator, Aegis …), dann den Code eingeben.
3. Nur Konten aus der Liste der Admins kommen hinein.

**Abmelden** oben rechts. Das **?** oben rechts öffnet die Hilfe.

## Die Bereiche

Links stehen die Bereiche, oben im Bereich seine Reiter. **Etwas suchen:** Feld in der Kopfzeile (Strg+K) – z. B. „Abo“, „Bahnhof“, „Spielplan“ – führt direkt auf die Seite und den Abschnitt. Die Hilfe (**?**) beginnt mit derselben Liste „Wo ändere ich was?“.

| Bereich | Wofür |
|---|---|
| **Heute** | Was heute zu tun ist und ob das System läuft – für alle aktiven Spiele. Jede Aufgabe führt direkt dorthin. |
| **Assistenten** | Größere Arbeiten Schritt für Schritt: KO-, IR- und nationale Ligen, neue Karte, Duell und Weiche, Spielplan. |
| **Spiele** | Alle Spiele mit dem Stand jedes Schritts; Spiele, Karten und Sprachen; Interrail-Regionen; Partner und neue Buchung. |
| **Inhalte** | Fragen und Antworten (Editor), Übersicht je Sprache, Ausgaben je Fragenquelle, Gruppennamen, Fragenpakete. |
| **Karten** | Netz je Karte (Bahnhöfe, Verbindungen, Texte, Bilder, Streckenregeln, „Netz veröffentlichen“), Strecken und Statistikregionen. |
| **Sprachen** | Sprachen im Spiel, Oberflächentexte, Übersetzung. |
| **Moderation** | Antworten der Spieler prüfen, Antworten des Tages, neue Namen und Ligen. |
| **Spieler** | Spieler finden, Fahrscheine schenken, sperren, Daten exportieren oder löschen. |
| **Betrieb** | Zahlen, alle Regeln und Einstellungen, Abos und Erstattungen, Rechtsseiten, System und Protokoll, Testdaten. |

Ein **ⓘ** neben einer Überschrift erklärt die Seite in einem Satz. **Inhalte brauchen keinen Build:** alles, was hier gespeichert wird,
sehen Spiel und Bahnhofsseiten nach spätestens einer Minute.

## Heute

- **Ampel:** grün = alles läuft · gelb = bald etwas tun (z. B. Spielplan reicht keine 14 Tage mehr, ein Job lief länger nicht) ·
  rot = jetzt nachsehen (ein Job ist fehlgeschlagen oder der Spielplan reicht keine 3 Tage).
- **Wartet auf dich:** offene Antworten, Partner, deren Fahrzeug in den nächsten 7 Tagen endet, Spielplan unter 30 Tagen – **je aktivem Spiel**. Klick = zur Aufgabe.
- **Vorrat** je aktivem Spiel: Spielplan, freie Pakete, Duell-Fragen.
- **Heute bisher:** aktive Spieler, Fahrten, Duelle, Antworten – live.

## Assistenten

Jeder Assistent zeigt oben die Schritte mit ihrem Stand aus der Datenbank: ✅ erledigt · ⚠️ fehlt · ⏳ wartet auf Veröffentlichung.
Man kann jederzeit aufhören – der Schritt steht in der Adresse, beim nächsten Öffnen sieht man, wo man stehen geblieben ist. Fertige Schritte lassen sich anklicken.

| Assistent | Schritte |
|---|---|
| **Spiel starten** | Spiel (vorhandenes oder neu: Karte + Sprache) · Karte · Fragen und Duell · Regeln (eigene oder von einem anderen Spiel übernehmen) · Zeitraum · Strecken · Pakete · Einstellungen und aktivieren · Übersicht → Start · Ergebnis |
| **Neue Karte** | Grunddaten · Umriss (Natural Earth – alle Länder des Zielmarkts liegen bereit) · Bahnhöfe und Verbindungen · Namen je Sprache · Bahnhofstexte · Bilder · Streckenregeln · **Netz veröffentlichen** · aktivieren |
| **Neue Fragenquelle** | Quelle (z. B. en-US) · Ausgangsquelle · Geografie (Fragen fremder Länder weglassen) · Kopie · Übersetzung (macht Claude im Chat) · Gruppennamen · Freigabe · Ausgabe fertig · ins Spiel |
| **Neue Ausgabe** | Quelle und Ausgabe · Fragen · Antworten · Gruppennamen · Varianten · Freigabe · fertig · Spiele umstellen · neue Paketrunde · Spielplan ab Datum ersetzen |
| **Neue Oberflächensprache** | Sprache · Stand (Oberfläche, Erfolge, Bahnhöfe je Karte) · Übersetzung · Prüfung (fehlende Texte, Platzhalter) · Bahnhofsnamen aus Wikidata für alle Karten · ins Sprachmenü |
| **Spielplan** | je Spiel: Zeitraum · Übersicht · Ergebnis; fehlen Strecken oder Pakete, lassen sie sich direkt zusammenstellen; „Künftige Tage löschen“ (nur Tage ohne Fahrten, frühestens morgen). Ohne gewähltes Spiel oben: **alle aktiven Spiele bis zum selben Datum**. |
| **Testdaten** | Spiel · Zeitraum (auch künftige Tage) · alle Parameter · Übersicht → Start · Ergebnis; darunter Löschen |
| **Neue Buchung** | Spiel · Fahrzeug · freie Wochen · Partner mit Logo · Preis/TKP/Garantie · Übersicht → speichern |

## Spiele › Übersicht

Jedes Spiel mit Kacheln für jeden Schritt (Karte, Fragen und Duell, Regeln, Strecken, Pakete, Spielplan, Einstellungen, aktiv). Ein Klick öffnet den Schritt im Assistenten der Liga (KO, IR oder national).

## Moderation › Antworten

Antworten, die das Spiel nicht erkannt hat. **Zuerst prüft die KI, du nur den Rest.**

### KI-Prüfung (oben, die Grundlage)

Jedes Spiel (jede Sprache) für sich – bei mehreren Spielen oben das Spiel wählen.

1. Ein **Paket** anklicken – je Liga eine Zeile: Bundesliga *Fragen 1–2 … 7–8*, jede Regio-Liga ein Paket (*alle Fragen*), denn auch dort
   schreiben Spieler neue Antworten. Die Zahl = offene Antworten ohne KI-Vorschlag. Der Prompt erscheint im Feld darunter
   (so viele Antworten, wie im Feld „Eingaben pro Prompt“ steht – 10 bis 200, vorgegeben 50; zuerst die mit den meisten Spielern).
2. **Prompt kopieren** → in ein KI-Programm einfügen.
3. Die ganze Antwort der KI in **das eine Feld** einfügen → **Anwenden**.
4. Die Zahlen werden neu gezählt. Für die nächsten Antworten dasselbe Paket noch einmal anklicken.

Ist die KI **sicher**, wird sofort entschieden – *Alias* (Tippfehler), *Falsch*, *Heute gültig* oder *Dauerhaft* (neue Antwort für die Liste);
betroffene Fahrten werden neu berechnet. Unsichere Antworten bleiben unten **für dich**, mit dem Vorschlag als gelbem Knopf.
Was die KI entschieden hat, zeigt der Filter **Von KI entschieden** – dort mit **zurück** wieder öffnen, falls etwas nicht stimmt.

### Für dich (eine nach der anderen)

- Oben: Frage (und was gilt), groß die Eingabe des Spielers, wie oft und von wie vielen Spielern; daneben **Ähnlich auf der Liste** und der **Vorschlag der KI** (falls vorhanden).
- **Gilt als:** unter welchem Namen die Antwort in die Liste kommt (für *Heute gültig* und *Dauerhaft*; vorbelegt mit der Eingabe bzw. dem Vorschlag).
- Entscheiden:
  - **Heute gültig** (Taste 1) – nur an diesem Tag richtig.
  - **Dauerhaft** (Taste 2) – richtig, kommt in die Liste.
  - **Alias von …** (Taste 3) – Tippfehler oder anderes Wort für eine Antwort der Liste: suchen, anklicken (Enter = erste).
  - **Falsch** (Taste 4).
  Der vorgeschlagene Knopf ist gelb. Danach kommt sofort die nächste Antwort; betroffene Fahrten werden gleich neu berechnet.
- **Rückgängig** in der Meldung oder **Strg+Z** macht die letzte Entscheidung rückgängig. **← / →** blättern.
- **Filter:** offen / erledigt / von KI entschieden / nach Entscheidung / alle, Liga (Bundesliga oder eine Regio-Liga), ab Datum. Bei erledigten Antworten: **zurück** = wieder offen.

## Spiel und Sprache

Gibt es mehrere Spiele (Sprachen) oder mehrere Sprachen der Oberfläche, erscheinen oben zwei Auswahlfelder:
**Spiel** (welches Spiel du verwaltest, „Alle Spiele“ = alle, die du darfst) und **Sprache** (Sprache der Oberfläche; bleibt für dein Konto gespeichert).
Mit nur einem Spiel und einer Sprache sind sie ausgeblendet.

## Betrieb › Regeln

Links steht ein Verzeichnis aller Abschnitte; ein Klick springt dorthin.

Alle Einstellungen des Spiels, in Gruppen: kostenlose Fahrscheine, Züge (Zeitfenster), Abo, Paket, Gruppen-Herausforderung, Probe, Testmodus.

- Neben jeder Einstellung steht in einem Satz, was sie bewirkt, darunter **Standard: …** (der Ausgangswert) und wann sie zuletzt geändert wurde.
- Wert ändern → die Zeile wird gelb. **Noch ist nichts gespeichert.** *zurücksetzen* stellt den Standard ein.
- Unten erscheint eine Leiste mit allen Änderungen (**alt → neu**): **Speichern** übernimmt alle auf einmal – sie gelten sofort für alle Spieler;
  **Verwerfen** nimmt sie zurück. Ist ein Wert ungültig (z. B. „von“ nach „bis“ bei einem Zug), wird nichts gespeichert.
- Nach dem Speichern: **Rückgängig** in der Meldung stellt die vorherigen Werte wieder her.
- Zeiten der Züge = Ortszeit des Spielers; „bis“ ist ausschließlich (05:09 = letzte Minute 05:08).
- **Erfolge & Bahnpunkte** (weiter unten auf derselben Seite):
  - *Bahnpunkte, Stufen und Tausch*: die Zahlen (Punkte je Fahrt, Ziel, Rakete, Duell …, Stufen, Tausch gegen Fahrscheine) – ändern und speichern wie oben.
  - *Erfolge* nach Gruppen: **Bearbeiten** öffnet Name, Text, Schwellen (Holz → Diamant, genau 8 Zahlen aufsteigend; Andenken: 1) und Bahnpunkte je Stufe,
    *geheim* und *aktiv*. Nach dem Speichern: **Rückgängig** in der Meldung.
  - Änderungen gelten für **künftige** Fahrten und Duelle – Erreichtes bleibt. Die ganze Datenbank wird nie neu berechnet.
  - Bild eines Erfolgs und eines Fahrzeugs: **Bild hochladen** (WebP, höchstens 512 KB) – gilt ohne Build, im Spiel spätestens nach einer Stunde.
- **Betrieb – E-Mail an den Admin:** ab wie vielen offenen Antworten und ab welcher Uhrzeit die E-Mail kommt – höchstens eine pro Tag, mit Zahl je Spiel.
- **Spitznamen – gesperrte Wörter:** reserviert (Anfang des Namens), überall, nur am Wortanfang; geprüft wird der vereinfachte Name. Gilt nach spätestens einer Minute.

## Betrieb › Zahlen

Die Statistik: nur Summen, nie einzelne Spieler.

- **Zeitraum** (von / bis oder 7 Tage · 30 Tage · 90 Tage · seit Start), **Gruppierung** (Tag / Woche / Monat) und **Spiel** (alle oder eine Liga) wählen –
  die Seite lädt sofort neu.
- **Kacheln:** aktive Spieler heute, im Schnitt, pro Woche und Monat, neue Spieler, Fahrten, Duelle, Rückkehr nach 1 / 7 / 30 Tagen, Serien, Ligen, Abos.
  *Aktiv* = an dem Tag eine Fahrt oder eine Duell-Frage.
- **Diagramm** (aktive Spieler), **Verlauf** (Tabelle je Tag / Woche / Monat), **Spiele im Zeitraum**, **Fahrscheine** (Bestand und pro Tag).
- **CSV (Excel)** lädt die Tabelle herunter, **Drucken** macht daraus ein PDF.
- **Heute zählt live mit** (jede Fahrt, jedes Duell erhöht die Zahlen sofort). Ein stündlicher Job schließt den Tag ab, sobald in jedem aktiven Spiel Mitternacht (Zeitzone der Karte) vorbei ist – erst dann stehen
  Wochen- und Monatsaktive, Rückkehr, Serien, Ligen und Abos fest; tagsüber zeigen diese Kacheln den Stand des letzten abgeschlossenen Tages.
- Nach Woche / Monat gruppiert: „Aktive gesamt“ = Wochen- bzw. Monatsaktive am letzten Tag (Monat = die letzten 30 Tage).
  „Spiele im Zeitraum“: Spieler = Durchschnitt pro Tag.
- Alte Tage werden nicht neu berechnet – die Zahlen stehen fest.
- Besuche (Besucher, Länder, Geräte) stehen in Cloudflare Web Analytics.

## Spiele › Partner

Fahrzeuge werden **wochenweise (Montag–Sonntag)** an Partner vergeben. Ein belegtes Fahrzeug zeigt im Spiel das Logo des Partners statt unseres Bildes.

- **Belegung nach Wochen:** offen sind nur Spiele mit Buchung und das oben gewählte Spiel, die übrigen über „Alle Spiele zeigen“. Je Liga und Fahrzeug eine Zeile, je Woche eine Spalte. **+** = frei → Assistent „Neue Buchung“ mit Spiel, Fahrzeug und Woche; ein Name = belegt → Buchung öffnen.
  Rechts: erwartete Anzeigen pro Woche und der Preis aus dem Standard-TKP.
- Oben: ab welcher Woche und wie viele Wochen gezeigt werden, der **Standard-TKP** (Preis je 1.000 Anzeigen) und **Neue Buchung**.
- **Buchung:** Partner, Link, Liga, Fahrzeug, ab Woche, Anzahl Wochen, Vereinbarung (Preis pro Woche, TKP, Garantie – auch kombiniert), Notiz,
  **Logo** (PNG, SVG, WebP oder JPEG, höchstens 300 KB; die Vorschau zeigt es rund wie im Spiel).
- **Regeln der Datenbank:** nichts wird gelöscht; keine Überschneidung auf demselben Fahrzeug; hat eine Buchung begonnen, bleiben Liga, Fahrzeug, Beginn
  und Logo fest (Name, Link, Ende, Vereinbarung und Notiz lassen sich ändern); zwei Tage nach dem Ende ist sie abgeschlossen.
  **Stornieren** geht nur vor dem Beginn.
- **Buchungen:** Liste aller Buchungen im gezeigten Zeitraum mit Status (geplant, läuft, beendet, abgeschlossen, storniert).
- **Berichte (in der Liste der Buchungen, je Buchung):** „Bericht (PDF)“ für den Partner (Kontakte, Reichweite, Klicks, Tage), „Rechnungsgrundlage (PDF)“
  (Leistung, Zeitraum, Festpreis / TKP / Garantie – keine Rechnung), „CSV“ für Excel. Der Bericht erscheint zuerst auf dem Bildschirm;
  „Drucken / PDF“ druckt nur ihn, „Schließen“ kehrt zur Liste zurück. Bis zwei Tage nach dem Ende ist er vorläufig, danach abgeschlossen (Zahlen fest).
- **Oben:** „Mediadaten (PDF)“ (Reichweite, Kontakte und Preis je Fahrzeug und Woche, freie Wochen, Uhrzeiten) und „Alle Buchungen (CSV)“ für den gewählten Zeitraum.
- Reichweite (verschiedene Spieler) wird beim Ende jeder Fahrt gezählt – die Einzelheiten der Antworten werden nach 15 Tagen gelöscht, der Bericht bleibt vollständig.

## Spieler › Suche

- **Suchen:** Spitzname (vom Anfang, mindestens 3 Zeichen), Gast-Nummer (ganz oder die sechs Ziffern aus „Gast-123456“), die **ganze** E-Mail oder die ID.
  Gesucht wird erst mit „Suchen“ oder Enter. Höchstens 20 Treffer; bei genau einem öffnet sich die Karte sofort.
- **Karte:** Konto (E-Mail oder Gast), Stufe und Bahnpunkte, offizielle Fahrten, Duell-Wertung, gültige Fahrscheine, Heimat, Sprache und Spiele, Antworten,
  Abo und Rechte, Freundesligen, die letzten zehn Fahrten. Die Zahlen kommen aus den mitlaufenden Zählern – die Karte öffnet sich auch bei alten Konten sofort.
- **Blockaden unter Spielern** zeigt nur die Anzahl (wer wen blockiert, bleibt privat).
- **Aktionen (unten auf der Karte):** „Fahrscheine zuteilen“ – 1 bis 50 Fahrscheine oder Gruppenfahrscheine, gültig wie kostenlose (7 Tage); der Spieler sieht sie sofort.
  „Spitzname entfernen“ – bei einem unpassenden Namen; der Spieler heißt wieder „Gast-…“, bis er einen neuen wählt. Die Notiz ist intern.
- **Admin-Aktionen zu diesem Spieler:** jede Aktion mit Zeit, Admin und Einzelheiten. Das ganze Protokoll steht unter Betrieb › System.
- **Daten exportieren (JSON):** Kopie aller Daten des Spielers (Auskunft nach DSGVO). Nur auf Anfrage des Kontoinhabers und nur an ihn weitergeben; der Export steht im Protokoll.
- **Sperre:** Stufe („Still“ = für andere unsichtbar, „Hart“ = kann nicht spielen), Grund aus der Liste, Dauer (7 Tage, 30 Tage, auf Dauer). Bei „Sonstiges“ und auf Dauer ist eine Notiz Pflicht.
  Eine abgelaufene Sperre wirkt von selbst nicht mehr; „Sperre aufheben“ beendet sie sofort. **Wirkung:** „Hart“ – keine offizielle Fahrt, kein neues Duell, keine Gruppen-Herausforderung; der Spieler sieht im Spiel Grund, Dauer und kontakt@wieweit.com. „Still“ – spielt normal, erscheint anderen aber als „Gast-…“ ohne Fahrt und Punkte in den Freundesligen und wird im Duell nicht zugeteilt; angemeldete Spieler sehen einen Hinweis, Gäste nicht. Vorgeschlagene Antworten gesperrter Spieler gehen nicht in die Prüfung.
  Regeln (wann welche Stufe, Begründung an den Spieler, Beschwerde, Erstattung): `A_Doku/AC_Sprint/Done/45-02c2_Blokada_Brisanje_Pravila.md`.
- **Konto löschen (ganz unten, endgültig):** nur auf Wunsch des Kontoinhabers (Anfrage von der E-Mail-Adresse des Kontos) oder als letztes Mittel nach einer Sperre.
  „Konto löschen …“ zeigt zuerst, ob ein bezahltes Abo läuft, wie viele Tage nicht genutzt sind und den **Vorschlag für die Erstattung** (Preis × nicht genutzte Tage / Tage der Periode).
  Ablauf bei laufendem Abo: 1. in Paddle kündigen, 2. in Paddle den Betrag erstatten, 3. hier „Abo in Paddle gekündigt“ ankreuzen, Betrag und Paddle-Beleg eintragen,
  4. zur Bestätigung den angezeigten Namen eintippen, 5. „Endgültig löschen“. Das eigene Konto und Admin-Konten lassen sich hier nicht löschen.
  Im Protokoll bleibt nur „Konto gelöscht“ mit Anlass und Erstattung – ohne Namen; frühere Einträge zu diesem Spieler werden anonymisiert.

## Moderation › Namen & Ligen

Die 100 neuesten Freundesligen und die 100 neuesten Spitznamen zum Durchsehen.
- **Liga „Umbenennen“:** neuer Name (3–40 Zeichen); die Mitglieder sehen ihn sofort.
- **„Spitzname entfernen“:** wie auf der Karte; ein Klick auf den Namen öffnet die Karte des Spielers.
- Jede Aktion steht im Protokoll (Betrieb › System).

## Betrieb › System

Nur Anzeige – hier wird nichts geändert. Die Seite lädt beim Öffnen und mit „Neu laden“.

- **Datenbank:** Größe gesamt und die größten Tabellen (Zeilen sind eine Schätzung der Datenbank).
- **Neuberechnung wartet:** Fahrten, deren Ergebnis nach einer anerkannten eigenen Antwort neu berechnet wird. Normal: 0 oder wenige, die älteste nicht älter als eine Stunde.
- **Zählfehler:** Fehler beim Mitzählen (Erfolge, Statistik, Zähler). Sie halten keine Fahrt auf, sollten aber 0 bleiben – steht hier etwas, den Text an Claude geben.
- **Geplante Jobs:** jeder Job mit Zeitplan (UTC), letztem Lauf, Dauer und Status. Rot = fehlgeschlagen. Die Dauer der Nachtjobs zeigt früh, wenn etwas zu schwer wird.
- **Tagesabschluss** (stündlich, je Spiel nach Mitternacht in der Zone der Karte; verlängert den Spielplan 15 Tage im Voraus): wann Erfolge, Zahlen, Spieler-Statistik und das Löschen der Einzelheiten (älter als 15 Tage) zuletzt erledigt wurden.
- **Server-Schlüssel:** nur ob hinterlegt, nie der Wert.
- **Protokoll der Admin-Aktionen:** die letzten 50 Aktionen aller Admins (wer, wann, was, bei wem). Es wird nur ergänzt, nie geändert.

## Betrieb › Abos und Erstattungen

Kündigungen und Widerrufe, Erstattungen, Familien (Family Abo) und Löschfristen. Die Zahl am Reiter und am Bereich zeigt, wie viele Kündigungen, Widerrufe und Erstattungen offen sind.

- **Erstattungen:** löscht ein Spieler sein Konto selbst, solange ein bezahltes Abo läuft, erscheint hier der anteilige Betrag als „offen“. In Paddle erstatten (Kunde und Abo stehen in der Zeile),
  dann Betrag und Paddle-Beleg eintragen und „Erledigt“. Die Preise für den Vorschlag stehen unter Regeln › Abo (in Cent).

## Noch im bisherigen Admin

Nichts mehr – alle Bereiche sind in der Admin-App.

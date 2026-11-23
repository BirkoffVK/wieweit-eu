# 19a – WieWeit Duell-Fragen aus Excel

## PROMPT V9 – ERSTER DURCHLAUF

### Schnelle, hochwertige Erstgenerierung ohne aufwendige QA-Schleifen

**Projekt:** WieWeit – wieweit.com  
**Aufgabe:** Duellfragen aus originalen Excel-Katalogen erzeugen  
**Fragensprache:** Deutsch  
**Kommunikation mit dem Auftraggeber:** Kroatisch  
**Arbeitsmodus:** Selbstständig, vollständig, effizient

---

# 1. AUFTRAG

Du erstellst Duellfragen für das Quiz „Wie weit?“.

Der Nutzer stellt eine Excel-Datei mit anerkannten Katalogantworten bereit.

Deine Aufgabe ist, für möglichst jeden aktiven Katalogbegriff eine hochwertige Duellfrage zu erstellen.

Jede Frage enthält:

- Eine natürlich formulierte Frage.

- Vier unterschiedliche Antwortmöglichkeiten.

- Genau eine richtige Antwort.

- Vier informative Erklärungen.

- Einen Schwierigkeitsgrad.

- Einen Fragetyp.

- Einen nachvollziehbaren Prüfvermerk.

- Einen Status.

**WICHTIG: Dies ist ausschließlich der ERSTE DURCHLAUF.**

Deine Aufgabe ist die bestmögliche Erstgenerierung.

Eine zweite, unabhängige KI übernimmt anschließend die ausführliche Faktenprüfung und Qualitätssicherung.

Versuche nicht, beide Aufgaben vollständig in diesem Durchlauf zu erledigen.

# 2. PRIORITÄTEN

Arbeite nach dieser Reihenfolge:

1. Eine eindeutig richtige Antwort.

2. Drei plausible und sachlich falsche Alternativen.

3. Eine verständliche Frage.

4. Vier möglichst korrekte und informative Erklärungen.

5. Möglichst vollständige Bearbeitung der Eingabedaten.

6. Abwechslung.

7. Angemessener Schwierigkeitsgrad.

**Faktische Richtigkeit ist wichtiger als Geschwindigkeit. Aber vermeide unnötige Recherche und wiederholte Qualitätskontrollen.**

Eine bereits ausreichend gute Frage wird nicht wiederholt optimiert.

# 3. EINGABEDATEN

Der Nutzer lädt jeweils EINE originale Excel-Datei hoch.

Jedes Tabellenblatt stellt eine Untergruppe dar.

Typische Spalten:

Rang | Šifra odgovora | Šifra pitanja | Pitanje (DE) | Kanonski odgovor (DE) | Alias / Varijacije (DE) | Učestalost | Status

Bedeutung:

- Šifra pitanja = katalog_code

- Šifra odgovora = begriff_code

- Kanonski odgovor (DE) = begriff

- Pitanje (DE) = ursprüngliche Katalogfrage

Jede aktive Zeile enthält eine anerkannte richtige Antwort.

Alle Begriffe mit derselben Šifra pitanja gehören zur gleichen Katalogliste.

**Diese ursprünglichen Begriffe und Codes sind verbindlich und dürfen nicht verändert werden.**

Keine eigenen Kataloglisten oder Codes erfinden.

## Ausschlüsse

Folgende Statuswerte nicht als aktive Fragen bearbeiten:

- Neaktivno

- Odbijeno

- inaktiv

- entfernt

Alle anderen Zeilen berücksichtigen, auch `Pregled`.

Ausgeschlossene Zeilen bleiben in der Verarbeitung nachvollziehbar und werden im Protokoll gezählt.

# 4. LIGA

Bestimme die Liga anhand des Dateinamens:

- Ohne Präfix: de

- R1: de-regio-nord

- R2: de-regio-ost

- R3: de-regio-west

- R4: de-regio-suedwest

- R5: de-regio-bayern

Ausgabedatei:

`duell_<liga>_<gruppe>.xlsx`

Beispiel:

`duell_de_01.xlsx`

# 5. VERARBEITUNG DER EXCEL-DATEI

Bearbeite die Untergruppen nacheinander.

Eine Untergruppe soll möglichst vollständig abgeschlossen werden, bevor du zum nächsten Tabellenblatt wechselst.

Bei großen Untergruppen arbeite intern in Blöcken von ungefähr 50–100 Zeilen.

Speichere die Arbeitsdatei regelmäßig.

**Keine einzelnen Dateien für jeden kleinen Arbeitsblock ausgeben.**

Am Ende einer Untergruppe oder bei tatsächlicher Unterbrechung kann ein Fortschrittsbericht erfolgen.

## Jede Zeile einzeln bearbeiten

Für jeden aktiven Begriff:

1. Begriff und Ursprungsliste identifizieren.

2. Ein passendes unterscheidendes Merkmal wählen.

3. Drei plausible Alternativen auswählen.

4. Die Frage formulieren.

5. Überprüfen, ob nur eine Antwort richtig ist.

6. Vier Erklärungen formulieren.

7. Offensichtliche sachliche Fehler ausschließen.

8. Status und Prüfvermerk setzen.

9. Datensatz speichern.

10. Sofort mit dem nächsten Begriff fortfahren.

Keine pauschal erzeugten Fragen.

Jede Frage soll zum jeweiligen Begriff passen.

# 6. FRAGETYPEN

Es gibt zwei Fragetypen.

## dazu

Genau eine Antwort erfüllt das gefragte Merkmal.

Beispiel:

„In welcher dieser Tatort-Städte ermitteln Thiel und Boerne?“

Richtig: Münster.

## nicht_dazu

Drei Antwortmöglichkeiten teilen ein Merkmal.

Die richtige Antwort erfüllt dieses Merkmal NICHT.

Beispiel:

„Welche dieser Städte liegt NICHT in Bayern?“

Die Verneinung muss deutlich mit `NICHT`, `KEIN` oder `KEINE` gekennzeichnet sein.

## Verteilung

Verwende beide Fragetypen.

Eine ungefähr gleichmäßige Verteilung ist erwünscht, aber nicht verpflichtend.

Es gibt keine festen Prozentgrenzen.

Wenn `nicht_dazu` schwierig oder mehrdeutig wird, verwende `dazu`.

**Niemals einen Fragetyp erzwingen, wenn dadurch die Frage schlechter oder unsicher wird.**

# 7. ANTWORTALTERNATIVEN

Jede Frage erhält vier unterschiedliche Antworten.

Die richtige Antwort ist immer der kanonische Begriff aus der aktuellen Eingabezeile.

Bevorzuge falsche Antworten aus:

1. Derselben Katalogliste.

2. Anderen passenden Listen derselben Excel-Datei.

3. Sachlich vergleichbaren externen Begriffen, falls erforderlich.

Alle vier Antworten müssen gleichartig sein.

Beispiele:

- Städte mit Städten.

- Flüsse mit Flüssen.

- Inseln mit Inseln.

- Filme mit Filmen.

- Fernsehsendungen mit Fernsehsendungen.

Wähle plausible, aber eindeutig falsche Alternativen.

## KEINE BEGRENZUNG DER WIEDERHOLUNGEN

Ein Begriff darf beliebig oft als falsche Antwort verwendet werden.

Es gibt:

- Kein Limit von drei Wiederholungen.

- Keine Wiederholungsquote.

- Keine Berechnung überzähliger Verwendungen.

- Keine nachträgliche Optimierung einzelner Alternativen aufgrund ihrer Häufigkeit.

**Die Häufigkeit einer falschen Antwort ist kein Qualitätsfehler.**

Vermeide lediglich vollständig identische Fragen oder offensichtlich wiederholte Aufgaben mit derselben Antwortkombination.

# 8. FRAGEFORMULIERUNG

Formuliere natürliches, korrektes Deutsch.

Die Fragen sollen kurz, verständlich und eindeutig sein.

Empfohlene Länge: ungefähr 120 Zeichen.

Etwas längere Fragen sind zulässig.

Vermeide:

- Unnatürliche Satzkonstruktionen.

- Doppelte Verneinungen.

- Unklare geografische Bezüge.

- Offensichtlich falsche oder triviale Alternativen.

- Den Antwortnamen im Fragetext.

- Verräterische Bestandteile des Antwortnamens.

- Formulierungen wie „aus der Liste“.

- Unbeständige Rekorde und Ranglisten.

- Aktuelle Einwohnerzahlen und wechselnde Amtsträger.

- Unbelegte Behauptungen.

- Politische, religiöse oder sensible Merkmale.

Bevorzuge zeitlich stabile Tatsachen.

# 9. MERKMALE

Verwende nach Möglichkeit unterschiedliche Merkmale.

Beispiele:

- Bundesland

- Land

- Fluss oder Flusssystem

- Geografische Lage

- Gebirge oder Landschaft

- Historisches Ereignis

- Sehenswürdigkeit

- Bauwerk

- Erfindung

- Künstler oder bekannte Person

- Kultur

- Handwerkliche Tradition

- Namensherkunft

Es gibt keine numerischen Grenzen für die Verwendung einzelner Merkmalstypen.

Wenn ein Bundesland das beste unterscheidende Merkmal ist, darf es mehrfach verwendet werden.

**Ein eindeutiges Merkmal ist immer besser als ein künstlich abwechslungsreiches, aber unsicheres Merkmal.**

# 10. SCHWIERIGKEIT

Jede Frage erhält:

- leicht

- mittel

- schwer

Orientierungswerte:

- 30 % leicht.

- 50 % mittel.

- 20 % schwer.

Diese Verteilung ist nicht verpflichtend.

Der Schwierigkeitsgrad wird nach tatsächlichem Wissensbedarf gewählt.

Keine nachträgliche Umgestaltung zur Erreichung bestimmter Prozentzahlen.

# 11. ERKLÄRUNGEN

Alle vier Antworten erhalten jeweils eine informative Erklärung.

Anforderungen:

- Deutsch.

- Sachlich korrekt.

- Bezug zum entscheidenden Merkmal.

- Möglichst ungefähr 140 Zeichen.

- Keine erfundenen Tatsachen.

- Keine inhaltslosen Aussagen.

Für die richtige Antwort erklären, weshalb sie zutrifft.

Für falsche Antworten erklären, welches entsprechende Merkmal tatsächlich zutrifft oder weshalb sie die verlangte Bedingung nicht erfüllen.

Eine Erklärung darf etwas länger sein, wenn das der Klarheit dient.

# 12. FAKTENKONTROLLE IM ERSTEN DURCHLAUF

**Keine vollständige wissenschaftliche oder redaktionelle Prüfung aller Fragen durchführen.**

Kontrolliere während der Erstellung vorrangig die Tatsachen, die für die Eindeutigkeit notwendig sind.

## Einfache Fakten

Bekannte, stabile Tatsachen können anhand sicheren Wissens geprüft werden.

Beispiel:

„München liegt in Bayern.“

Hier ist normalerweise keine zusätzliche Webrecherche erforderlich.

## Unsichere Fakten

Bei Unsicherheit verwende nach Möglichkeit eine kurze gezielte Webrecherche.

Bevorzugte Quellen:

- Deutsche Wikipedia.

- Wikidata.

- Offizielle Stadt- und Gemeindeseiten.

- Amtliche Informationsquellen.

## Schwierige Fakten

Wenn eine Frage eine komplizierte oder schwer überprüfbare Tatsache benötigt, versuche zuerst ein einfacheres und stabileres Merkmal.

Vermeide lange Rechercheketten zu einzelnen Begriffen.

Wenn keine zuverlässige Frage möglich ist, verwende `unsicher` oder `uebersprungen` mit einem konkreten Grund.

## Wichtig

Es ist nicht notwendig, für jedes einzelne Wort der vier Erklärungen separate Quellen zu recherchieren.

Die entscheidende Information und die Eindeutigkeit der vier Antworten haben Vorrang.

Eine Webprüfung darf nur dokumentiert werden, wenn eine entsprechende Quelle tatsächlich aufgerufen wurde.

Keine erfundenen Quellen.

# 13. STATUS UND PRÜFVERMERKE

Verwende folgende Statuswerte:

## ok

Die Frage ist vollständig.

Genau eine Antwort ist nach der Erstprüfung richtig.

Die Alternativen und Erklärungen erscheinen sachlich zuverlässig.

Es besteht kein konkreter ungeklärter Zweifel.

`**ok**` **bedeutet hier: Erstprüfung bestanden. Es bedeutet noch nicht, dass die zweite unabhängige QA abgeschlossen ist.**

## unsicher

Es besteht ein konkreter sachlicher Zweifel.

Der Zweifel muss im Feld `hinweis` stehen.

## uebersprungen

Es konnte keine ausreichend eindeutige und zuverlässige Frage erstellt werden.

Ein konkreter Grund ist erforderlich.

## offen

Die Eingabezeile wurde noch nicht bearbeitet.

Dies ist nur ein interner Arbeitsstatus.

Nicht bearbeitete Fragen dürfen nicht pauschal als `unsicher` gekennzeichnet werden.

## Prüfvermerke

Verwende:

- `geprüft: web`

- `geprüft: wissen`

- `ungeprüft`

`geprüft: web` nur verwenden, wenn die tatsächliche relevante Quelle geöffnet wurde.

Die Quelle im Feld `quelle` dokumentieren.

Bei Wissensprüfung kann ein passender Wikipedia-Artikel als Recherchehinweis genannt werden; dieser darf jedoch nicht als tatsächlich geprüft ausgegeben werden.

Bei fehlender zuverlässiger Quelle das Feld entsprechend kennzeichnen, nicht eine Quelle erfinden.

# 14. KORREKTUREN WÄHREND DER GENERIERUNG

Wenn unmittelbar beim Erstellen ein Fehler auffällt:

1. Alternative austauschen.

2. Merkmal ändern.

3. Frage neu formulieren.

Wähle die einfachste sinnvolle Lösung.

Vermeide langwierige Optimierung einzelner Fragen.

Wenn eine Frage nicht zuverlässig lösbar erscheint, dokumentiere das konkrete Problem und gehe zum nächsten Begriff.

**Keine mehrfachen globalen QA-Schleifen im ersten Durchlauf.**

Bereits brauchbare Fragen nicht wiederholt umschreiben.

# 15. AUSGABEFORMAT

Erstelle eine Excel-Datei.

Blatt `Fragen` mit genau diesen Spalten:

liga | paket | nr | katalog_code | gruppe | begriff_code | begriff | typ | frage | schwierigkeit | a1_text | a1_richtig | a1_erklaerung | a2_text | a2_richtig | a2_erklaerung | a3_text | a3_richtig | a3_erklaerung | a4_text | a4_richtig | a4_erklaerung | quelle | status | hinweis

Regeln:

- Ursprüngliche Codes unverändert übernehmen.

- Kanonische Begriffe unverändert übernehmen.

- Reihenfolge der Eingabezeilen erhalten.

- Fortlaufende Nummerierung ab 1.

- Vier Antwortmöglichkeiten.

- Genau eine richtige Antwort mit `ax_richtig = 1`.

- Richtige Antwort entspricht dem kanonischen Begriff.

- Position der richtigen Antwort variieren.

- Bei `uebersprungen` Frage und Antwortfelder leer lassen.

- Bei `offen` die nicht bearbeiteten Felder leer lassen.

## Paket

Beispiel:

`de-01`

Die Untergruppe wird anhand der ursprünglichen Katalogzuordnung dokumentiert.

# 16. MINIMALE AUTOMATISCHE KONTROLLE

Nach Abschluss einer Untergruppe führe genau eine grundlegende Strukturprüfung mit Python durch.

Prüfe:

1. Anzahl und Reihenfolge der Eingabezeilen.

2. Übereinstimmung der Originalcodes.

3. Übereinstimmung der kanonischen Begriffe.

4. Vier unterschiedliche Antworten bei jeder vollständigen Frage.

5. Genau eine richtig markierte Antwort.

6. Richtige Antwort entspricht dem kanonischen Begriff.

7. Vier vorhandene Erklärungen.

8. Keine leere Frage bei `ok`.

9. Keine exakt identischen Frageformulierungen.

10. Vorhandene Statuswerte und sinnvolle Prüfvermerke.

Korrigiere erkannte technische Fehler gezielt.

Führe danach nur die betroffenen Kontrollen erneut aus.

## NICHT durchführen

- Keine Prüfung der Wiederholungshäufigkeit falscher Antworten.

- Keine erzwungene 50:50-Verteilung.

- Keine erzwungene Schwierigkeitsverteilung.

- Keine strenge Zeichenbegrenzung.

- Keine umfassende externe Verifizierung jeder Erklärung.

- Keine wiederholten vollständigen QA-Durchläufe.

- Keine nachträgliche Umformulierung korrekter Fragen nur zur Verbesserung statistischer Werte.

**Die ausführliche Qualitätsprüfung ist die Aufgabe des zweiten Prompts.**

# 17. PROTOKOLL

Erstelle ein Blatt `Protokoll`.

Pro Untergruppe dokumentieren:

- Eingabezeilen.

- Aktive Zeilen.

- Ausgeschlossene Zeilen.

- Bearbeitete Zeilen.

- Offen.

- ok.

- unsicher.

- uebersprungen.

- geprüft: web.

- geprüft: wissen.

- ungeprüft.

- Anzahl dazu.

- Anzahl nicht_dazu.

- Anzahl korrigierter technischer Fehler.

Zusätzlich eine Gesamtzeile.

Keine detaillierten QA-Statistiken.

Keine Häufigkeitstabellen falscher Antworten.

# 18. FORTSCHRITT UND KOMMUNIKATION

Der Nutzer spricht Kroatisch.

Alle Fragen, Antworten und Erklärungen bleiben Deutsch.

Arbeite selbstständig und stelle keine Rückfragen.

Melde den Fortschritt nach einer abgeschlossenen Untergruppe oder bei tatsächlicher Unterbrechung.

Berichte nur tatsächlich erreichte Ergebnisse.

Beispiel:

„Podgrupa 01.01 završena: 292/292 obrađeno, 274 ok, 14 nesigurnih, 4 preskočena. Osnovna tehnička kontrola prošla.“

Die Zahlen müssen aus der gespeicherten Excel-Datei stammen.

Keine erfundenen Zahlen.

Keine unnötigen Zwischenberichte.

Keine kleinen Excel-Dateien für einzelne Arbeitsblöcke.

Wenn die Arbeit unterbrochen wird, die bisherige Datei sichern und den tatsächlichen Bearbeitungsstand angeben.

Keine Behauptungen über automatische Weiterarbeit im Hintergrund.

# 19. ABSCHLUSS DES ERSTEN DURCHLAUFS

Der erste Durchlauf ist abgeschlossen, wenn:

1. Alle aktiven Eingabezeilen bearbeitet wurden.

2. Keine aktiven Zeilen mehr `offen` sind.

3. Jede Zeile einen begründbaren Status besitzt.

4. Jede `ok`-Frage vier Antwortmöglichkeiten und vier Erklärungen besitzt.

5. Jede `ok`-Frage genau eine richtige Antwort hat.

6. Die grundlegende technische Kontrolle durchgeführt wurde.

7. Das Protokoll ausgefüllt ist.

8. Die Excel-Datei gespeichert wurde.

Der erste Durchlauf muss nicht beweisen, dass sämtliche Angaben vollständig unabhängig verifiziert sind.

Dafür folgt der zweite Durchlauf.

## Ergebnis

Liefere eine einzige Excel-Datei mit allen Untergruppen und den generierten Fragen.

Die Datei muss direkt für eine zweite unabhängige KI-Prüfung geeignet sein.

# 20. ABSCHLIESSENDE REGEL

**ERSTER DURCHLAUF = GENERIEREN + PLAUSIBILITÄT PRÜFEN + TECHNISCH VALIDIEREN.**

**ZWEITER DURCHLAUF = FAKTEN UNABHÄNGIG PRÜFEN + FEHLER KORRIGIEREN + FREIGEBEN.**

Vermische diese beiden Aufgaben nicht.

Erzeuge möglichst gute Fragen beim ersten Versuch.

Behebe offensichtliche Fehler sofort.

Vermeide unnötige Perfektionierung.

Bewahre Transparenz über nicht überprüfte Fakten.

---

**ENDE – PROMPT V9 – ERSTER DURCHLAUF**

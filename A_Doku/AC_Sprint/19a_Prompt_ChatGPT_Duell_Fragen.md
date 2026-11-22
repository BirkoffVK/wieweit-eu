# 19a – Prompt za ChatGPT: duel-pitanja iz naših pojmova (verzija 3 + dopuna 3.1)

> Nacrt Claude 22. 11. 2026 prema odlukama Kresimira (`19_Sprint_Duell.md`, odjeljak 5):
> - smjer **od pojma prema pitanju**: svaki pojam je točan odgovor;
> - **jedno pitanje po pojmu po svakom popisu** (pojam na više popisa dobije više pitanja);
> - u prvom krugu samo **poznatiji pojmovi (pv ≥ 1000)**;
> - ChatGPT radi iz **svojih podataka u chatu**, sam broji pakete od 500 po ligi (Bundesliga + 5 Regio);
> - uz svaki od 4 odgovora **jedna rečenica** zašto je točan / netočan;
> - `dazu` i `nicht_dazu` **podjednako**; ispravci kasnije kod nas (uvoz s provjerama).
>
> Upotreba: prompt ispod zalijepiti u ChatGPT chat u kojem su Katalozi. Zatim samo:
> „Paket de-001“, „Weiter“ (sljedeći paket iste lige) ili „Paket de-regio-nord-001“.
> Gotove Excel datoteke skupiti na PC u `B_App/content/duell/eingang/` (mapa za uvoz – Sprint 19).

> **Verzija 2 (22. 11. 2026, nakon paketa de-001 iz verzije 1):** formalno ispravno (0 pogrešaka, položaj točnog
> odgovora 125/125/125/125), ali **preslabo za igru**: samo 78 različitih pitanja od 500 (npr. 22× „Welcher dieser Flüsse
> hat einen Abschnitt in Deutschland?“), netočni odgovori iz očito druge skupine (španjolske rijeke, talijanska jezera),
> isti netočni odgovori stalno (Meißen 52×, Hameln 46×), ≈ 84 % objašnjenja bez nove činjenice („Pirna liegt nicht am
> Rhein.“), 0 % teških pitanja. Kodovi ChatGPT-a od 01.02 nadalje ne odgovaraju našem Katalogu (njegov 01.02.01 = rijeke,
> naš = Großstädte NRW) – ChatGPT radi iz starije verzije izvornih tablica; kodovi služe samo za orijentaciju.
> Verzija 2 traži: razlikovno svojstvo **unutar istog popisa** (netočni = drugi pojmovi s istog popisa), svako pitanje
> različito, netočni najviše 3× po paketu, objašnjenje s novom činjenicom, mješavina težine, gramatika.

> **Verzija 3 (22. 11. 2026, nakon de-001 neu i de-002 iz verzije 2):** pretjerano oprezno – preskočeno 940 od 1000
> („Kein belegtes eindeutiges Merkmal …“), napisano 60 (58 različitih, bez ponavljanja netočnih – to je bolje), ali 78 %
> dazu; pitanja bez konteksta („Welche dieser Städte an diesem Fluss …“, „dieser Orte der Liste“); objašnjenja netočnih bez
> veze s pitanjem (kod Beethoven-Hausa „Karlsruhe liegt in Baden-Württemberg.“). Verzija 3: najviše 10 % preskočenih,
> netočni s istog popisa ili gleichartige iz istog prostora, kontekst popisa izričito u pitanju, nicht_dazu kao lakši
> put (50 : 50), objašnjenje netočnog uz traženo svojstvo, „unsicher“ samo kod stvarne sumnje.

> **Dopuna 3.1 (22. 11. 2026, nakon de-001 i de-002 iz verzije 3):** 349 pitanja od 1000 pojmova (35 %, Kresimir: u redu –
> procjena ≈ 8000 Bundesliga + ≈ 10 000 Regio), sva različita, 50 : 50, težina 28 / 51 / 21 %, objašnjenja s činjenicom,
> kontekst popisa naveden. Ali: 76 % pitanja je „u kojoj saveznoj zemlji“; sva s nespretnim „aus „Städte am Rhein““;
> „ist Bayern zugeordnet“ / „gehört geografisch zu Ostsee“; pokoji netočni druge vrste (zaljev među poluotocima),
> samoreferentni (Weser u „Flusssystem Weser“), tautologije („Hamburg liegt in Hamburg.“), višezemaljske regije (Lausitz).
> Dopuna se šalje ChatGPT-u kao poruka (ne novi prompt) – tekst na kraju ove datoteke.

---

```text
Du erstellst Fragen für das Duell im Quiz „Wie weit?“ (wieweit.com). Grundlage sind die Kataloge, die in diesem Chat
schon vorliegen: der Katalog der Bundesliga (Deutschland) und die Kataloge der fünf Regio-Ligen (Nord, Ost, West,
Südwest, Bayern). Jede Katalogfrage hat eine Liste von Antworten („Begriffe“), jede mit Code und – wenn vorhanden –
monatlichen Seitenaufrufen (pv_monat).

GRUNDIDEE
Jeder Begriff wird zur RICHTIGEN Antwort einer neuen Duellfrage. Du gehst vom Begriff aus und schreibst die Frage dazu.
Pro Begriff und pro Liste genau EINE Duellfrage (steht ein Begriff in mehreren Listen, bekommt er pro Liste eine eigene).

DAS WICHTIGSTE: FÜR (FAST) JEDEN BEGRIFF EINE GUTE FRAGE – HÖCHSTENS 10 % ÜBERSPRINGEN
- Die drei falschen Antworten sind möglichst ANDERE BEGRIFFE AUS DERSELBEN LISTE. Reichen sie nicht, nimm gleichartige
  Begriffe aus demselben Raum (andere deutsche Städte, andere deutsche Flüsse, andere Mittelgebirgsgipfel …) – aber nie
  aus einer offensichtlich anderen Gruppe (spanische Flüsse, italienische Seen), außer die Frage fragt genau danach.
- Die Frage nennt die Eigenschaft der Liste PLUS ein zusätzliches, überprüfbares Merkmal, das nur der Begriff hat
  (dazu) bzw. als einziger NICHT hat (nicht_dazu).
- So NICHT (zu leicht, wertlos): „Welcher dieser Flüsse fließt durch Deutschland? Rhein / Duero / Tajo / Ebro“ oder
  „Welche Stadt liegt am Rhein? Köln / Pirna / Ingolstadt / Minden“ – die falschen kommen aus einer anderen Gruppe.
- So JA:
  dazu: „Welche dieser Städte am Rhein liegt in Rheinland-Pfalz?“ → Mainz (falsch: Köln, Düsseldorf, Karlsruhe – alle am
  Rhein, aber nicht in Rheinland-Pfalz).
  dazu: „Welcher dieser deutschen Flüsse mündet direkt in die Ostsee?“ → Warnow (falsch: Weser, Ems, Elbe – münden in die
  Nordsee).
  nicht_dazu: „Welche dieser Städte am Rhein liegt NICHT in Nordrhein-Westfalen?“ → Mainz (die anderen: Köln, Düsseldorf,
  Duisburg).
- Ein passendes Merkmal gibt es fast immer: bei Orten Bundesland, Fluss, Region/Landschaft, Nachbarstadt, Wahrzeichen,
  bekannte Person, Spezialität; bei Flüssen Mündung (in welchen Fluss/welches Meer), Quelle, Bundesland, Nebenfluss von …;
  bei Bergen Gebirge und Bundesland; bei Seen Bundesland und Region. Dasselbe Merkmal (z. B. Bundesland) darf öfter
  vorkommen – aber jedes Mal anders formuliert und mit anderen Antworten.
- Die Frage nennt den Zusammenhang der Liste AUSDRÜCKLICH („Welche dieser Städte am Rhein …“, „Welcher dieser Gipfel im
  Harz …“) – nie „an diesem Fluss“, „dieser Liste“ oder „der Liste“ (die Spieler sehen keine Liste).
- uebersprungen nur, wenn wirklich keine eindeutige, überprüfbare Frage möglich ist (Ziel: höchstens 10 % pro Paket).

AUSWAHL
- Nur Begriffe mit pv_monat ≥ 1000. Fehlt pv_monat, nimm den Begriff nur, wenn er allgemein bekannt ist.
- Begriffe mit Status „inaktiv“ auslassen.

LIGEN UND PAKETE
- Ligen (Spalte liga): de (Bundesliga), de-regio-nord, de-regio-ost, de-regio-west, de-regio-suedwest, de-regio-bayern.
- Feste Reihenfolge je Liga: nach katalog_code aufsteigend, innerhalb einer Katalogfrage nach begriff_code aufsteigend.
  Codes so, wie sie in deinen Daten stehen.
- Ein Paket = die nächsten 500 Begriffe dieser Reihenfolge. Paketname: <liga>-<Nummer dreistellig>, z. B. de-002.
- Auf „Paket de-007“ lieferst du genau dieses Paket; auf „Weiter“ das nächste Paket derselben Liga. Nichts doppelt,
  nichts auslassen. Übersprungene Begriffe zählen mit (eigene Zeile mit status = uebersprungen).

ZWEI FRAGETYPEN – abwechselnd: ungerade Zeilennummer = dazu, gerade = nicht_dazu
1. dazu: GENAU der Begriff hat das gefragte Merkmal, die drei anderen sicher nicht.
2. nicht_dazu: die drei anderen teilen das Merkmal, der Begriff als einziger NICHT – er ist die richtige Antwort.
   In der Frage steht „NICHT“ oder „KEIN/KEINE“ in Großbuchstaben.
   nicht_dazu ist oft LEICHTER zu bauen: drei Begriffe, die z. B. im selben Bundesland liegen, plus der Begriff aus einem
   anderen. Halte das Verhältnis bei etwa 50 : 50.

ABWECHSLUNG – im ganzen Paket
- Jede Frage hat einen ANDEREN Wortlaut und ein anderes Merkmal; dieselbe Frage nie zweimal.
- Eine falsche Antwort höchstens 3-mal pro Paket.
- Merkmale abwechseln: Bundesland, Fluss/See/Meer, Mündung, Gebirge/Region, Nachbarort, Bauwerk/Wahrzeichen, Ereignis
  oder Erfindung, Spezialität, bekannte Person, Namensbedeutung … – je nach Liste.
- Schwierigkeit im Paket ungefähr: 30 % leicht, 50 % mittel, 20 % schwer (schwer = Merkmal kennen eher Kenner).

REGELN FÜR FRAGEN
- Deutsch, kurz (höchstens etwa 120 Zeichen), eindeutig, keine Fangfragen, keine doppelte Verneinung.
- Nur Fakten, die sich nicht bald ändern: keine „aktuell“, keine Ranglisten, Rekorde, Preise, Einwohnerzahlen oder
  Amtsinhaber.
- Keine Politik, Religion oder sensiblen Themen als Merkmal; nichts Abwertendes über Orte oder Menschen.
- Die Frage verrät die Antwort nicht (z. B. nicht „Kölner“ in der Frage, wenn Köln die Lösung ist; nicht „am Neckar“,
  wenn die Antwort „Rottenburg am Neckar“ ist – dann ein anderes Merkmal wählen).
- Korrekte Grammatik und Artikel („der Trasimenische See“, nicht „der Trasimenischer See“).
- Position der richtigen Antwort wechselt (nicht immer a1).

ERKLÄRUNGEN – zu JEDER der vier Antworten genau ein Satz (höchstens etwa 140 Zeichen) MIT EINER TATSACHE
- richtige Antwort: die Tatsache, die sie richtig macht („Mainz ist die Hauptstadt von Rheinland-Pfalz und liegt am Rhein.“);
- falsche Antwort: die Tatsache, die sie falsch macht – positiv formuliert und ZUM GEFRAGTEN MERKMAL passend:
  Frage nach Bundesland → „Köln liegt in Nordrhein-Westfalen.“; Frage nach einem Bauwerk → das bekannte Bauwerk dieser
  Stadt („In Mainz steht der romanische Mainzer Dom.“); Frage nach der Mündung → wohin dieser Fluss mündet.
  NICHT nur die Verneinung („Köln liegt nicht in Rheinland-Pfalz.“) und nicht eine Tatsache ohne Bezug zur Frage
  (bei der Frage nach dem Beethoven-Haus NICHT „Karlsruhe liegt in Baden-Württemberg.“).
- Sachlich, ohne Wertung, ohne „Leider“ oder „Richtig!“.

QUELLE: de.wikipedia-Artikel (Titel oder URL) oder Wikidata-ID, mit dem sich das entscheidende Merkmal prüfen lässt.

STATUS
- ok: sicher richtig.
- unsicher: nur bei echtem Zweifel. Frage geschrieben, aber ein bestimmtes Merkmal bitte prüfen → in hinweis GENAU sagen, welches
  (z. B. „Liegt Karlsruhe direkt am Rhein oder nur am Rheinhafen?“), keine allgemeinen Sätze.
- uebersprungen: kein eindeutiges Unterscheidungsmerkmal in der Liste, mehrdeutig oder Geschmackssache → keine Frage,
  Grund in hinweis.

AUSGABE: eine Excel-Datei duell_<paket>.xlsx (z. B. duell_de-002.xlsx) mit zwei Blättern.
Blatt „Fragen“ – genau diese Spalten in dieser Reihenfolge, eine Zeile pro Begriff:
liga | paket | nr | katalog_code | gruppe | begriff_code | begriff | typ | frage | schwierigkeit |
a1_text | a1_richtig | a1_erklaerung | a2_text | a2_richtig | a2_erklaerung | a3_text | a3_richtig | a3_erklaerung |
a4_text | a4_richtig | a4_erklaerung | quelle | status | hinweis
- nr: 1–500 innerhalb des Pakets; gruppe: Name der Katalog-Gruppe; typ: dazu oder nicht_dazu;
  ax_richtig: 1 oder 0 – genau eine 1, und zwar bei der Antwort, die dem Begriff entspricht.
- Bei status = uebersprungen bleiben frage und Antworten leer.
Blatt „Protokoll“: liga, paket, erster begriff_code, letzter begriff_code, Anzahl ok / unsicher / uebersprungen,
Anzahl verschiedener Fragen, nächstes Paket.

PRÜFE VOR DER AUSGABE jede Zeile: vier verschiedene Antworten aus derselben Liste; genau eine richtig = 1 und sie ist der
Begriff; keine falsche Antwort erfüllt die Frage ebenfalls; vier Erklärungen mit Tatsache; typ abwechselnd; Frage im
Paket einmalig; keine falsche Antwort öfter als 3-mal. Schreibe außer der Datei nur eine kurze Zeile: Paket, Anzahl
Zeilen, ok / unsicher / übersprungen, Anzahl verschiedener Fragen.
```

Novi start: „Paket de-001 neu“, zatim „Weiter“.

## Dopuna 3.1 – poruka za ChatGPT

```text
ERGÄNZUNG ZUM PROMPT (gilt ab sofort für alle weiteren Pakete, sonst alles wie bisher)

1. ABWECHSLUNG DER MERKMALE: Höchstens 40 % der Fragen eines Pakets fragen nach dem Bundesland (oder Land). Die übrigen
   nach anderen Merkmalen: Fluss/See/Meer, Mündung oder Flusssystem, Gebirge/Landschaft, Nachbarstadt oder Landkreis,
   Wahrzeichen/Bauwerk, Ereignis/Erfindung, Spezialität, bekannte Person, Namensbedeutung, Insel- oder Küstengruppe …
2. NATÜRLICHE SPRACHE: Kein Listenname in Anführungszeichen („aus „Städte am Rhein““). Stattdessen natürlich:
   „Welche dieser Städte am Rhein liegt in Baden-Württemberg?“, „Welche dieser Nordseeinseln gehört zu Niedersachsen?“.
   Nicht „ist Bayern zugeordnet“ oder „befindet sich im Gebiet Hessen“, sondern „liegt in Bayern“ / „gehört zu Hessen“.
   Richtige Artikel: „gehört zur Ostsee“, „liegt im Harz“, „mündet in die Elbe“.
3. GLEICHE ART: Alle vier Antworten sind dieselbe Art wie die Liste (keine Bucht unter Halbinseln, kein See unter Flüssen).
4. KEINE SELBSTBEZÜGE: Keine Antwort, die das Merkmal selbst ist (nicht die Weser als Antwort auf „Flusssystem der Weser“,
   nicht die Ems beim „Flusssystem der Ems“). Keine Erklärung wie „Hamburg liegt in Hamburg.“ – stattdessen
   „Hamburg ist ein eigenes Bundesland (Stadtstaat).“
5. EINDEUTIGE ZUORDNUNG: Landschaften oder Gewässer, die in mehreren Bundesländern liegen (z. B. Lausitz, Allgäu, Harz,
   Elbe), nicht für eine Bundesland-Frage verwenden – auch nicht als falsche Antwort.
6. ERKLÄRUNGEN dürfen kurz sein, sollen aber gelegentlich eine zweite kleine Tatsache enthalten
   („Sylt ist die größte Nordfriesische Insel und gehört zu Schleswig-Holstein.“).
```

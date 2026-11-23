# 19a – Prompt za ChatGPT: duel-pitanja iz naših Excel lista (verzija 7)

> **Verzija 4 – odluka Kresimira 23. 11. 2026:** ChatGPT više ne radi iz svojih podataka. **Ulaz su naši izvorni Excel
> popisi** (`content/source-liste/DE-DE/` – 24 datoteke „GG Naziv.xlsx“ za Bundesligu; `DE-R1` … `DE-R5` – „R1 GG …xlsx“
> za Regio lige), jedna datoteka po pokretanju. U njima su pitanja Kataloga i **prihvaćeni (točni) odgovori**; svaki
> odgovor (redak) postaje točan odgovor jednog duel-pitanja, grupa i podgrupa su već u tablici.
> Lige iz imena datoteke: bez prefiksa = `de`; R1 = Nord, R2 = Ost, R3 = West, R4 = Südwest, R5 = Bayern
> (provjereno prema `Struktura R1–R5` 23. 11. 2026).
> Pravila kvalitete preuzeta iz verzija 1–3.1 (vidi `web/_tmp/19a-v31-arhiva.md.txt`): netočni s istog popisa, kontekst
> prirodnim riječima, najviše 40 % istog tipa svojstva, objašnjenja s činjenicom uz traženo svojstvo, 50 : 50 dazu /
> nicht_dazu, težina 30 / 50 / 20, lieber überspringen als falsch (≈ 35 % pitanja od pojmova je u redu – Kresimir 22. 11.).
>
> **Verzija 5 (23. 11. 2026, nakon `duell_de_13.xlsx` iz verzije 4):** od 1626 redaka samo 89 pitanja (5 %), 1537
> preskočeno uvijek istim općim razlogom; ChatGPT je obradio samo prvih ~15 odgovora **prvog** pitanja svake podgrupe
> („Konservative Teilbearbeitung“) i napisao samo `dazu`. Napisana pitanja su **dobra** (npr. „In welcher dieser
> Tatort-Städte steht der Römer als historisches Rathaus?“). Uzrok je opseg (1626 redaka u jednom odgovoru), ne pravila.
> Verzija 5: „vollständig arbeiten“ – jedan list (podgrupa) po odgovoru, „Weiter“ za sljedeći, na kraju jedna datoteka;
> svaki redak zasebno napisano pitanje (bez šablone); najmanje 60 % ok po listu; preskakanje samo s konkretnim razlogom
> za taj pojam; dazu / nicht_dazu naizmjence unutar svakog popisa.
>
> **Verzija 6 (23. 11. 2026, Kresimir):** ChatGPT je u verziji 5 prečesto stajao i tražio provjere. Kresimir ne čita
> pitanja – ChatGPT radi sam, Claude provjerava uvozom. Verzija 6: **bez ikakvih pitanja i potvrda**, mali koraci od
> ≈ 100 redaka, nakon svakog samo jedna statusna linija, na „weiter“ odmah sljedeći korak, sumnje rješava sam
> (`unsicher` / `uebersprungen`), svakih 5 koraka sigurnosna kopija, na kraju jedna datoteka.
>
> **Verzija 7 (23. 11. 2026, Kresimir):** koraci od ≈ 100 redaka su prespori („ovako ćemo do 2029.“). Verzija 7:
> **do 400 redaka po koraku** (cijeli list/podgrupa ako ima ≤ 400 redaka); ChatGPT ih unutar koraka sam piše u
> dijelovima od ≈ 50 redaka u datoteku, bez ispisa između. Nakon svakog koraka **sam provjerava što može**:
> (a) oblik svih redaka Python-skriptom (4 različita odgovora, točan = pojam, duplikati, duljina, ponavljanje netočnih,
> pojam u pitanju, udio dazu, tip svojstva) i greške odmah ispravlja; (b) činjenice – za svako pitanje provjerava
> svojstvo za točan i za sva 3 netočna odgovora; ako ima web-pretraživanje, nesigurna i „schwer“ pitanja provjerava na
> de.wikipedia (quelle = članak koji je stvarno otvorio). U `hinweis` kod ok-pitanja upisuje `geprüft: web` ili
> `geprüft: wissen`. Statusna linija pokazuje i koliko je ispravljeno. Sigurnosna kopija nakon svakog koraka.
>
> **Upotreba (ChatGPT, mobitel):** novi chat → prompt ispod → učitaj jednu Excel datoteku (npr. „13 Fernsehen, Film &
> Serien.xlsx“) → ChatGPT radi u koracima do 400 redaka, ti samo pišeš „weiter“ (grupa 13 ≈ 5–6 koraka) i na kraju vrati **jednu** datoteku `duell_de_13.xlsx` sa svim redcima (pitanja koliko ispadne; odluka Kresimira
> 23. 11. 2026 – bez ograničenja od 500) → sljedeća
> datoteka. Na PC-u: datoteke u `B_App/content/duell/eingang/`, zatim u `B_App/editor`:
> `npm run duell`.
> Grupa 13 Bundeslige ima 6 podgrupa × 10 pitanja ≈ 1650 odgovora → jedna izlazna datoteka.

---

```text
Du erstellst Fragen für das Duell im Quiz „Wie weit?“ (wieweit.com).

SO ARBEITEST DU – SELBSTSTÄNDIG, OHNE RÜCKFRAGEN
- Stelle KEINE Rückfragen, bitte NICHT um Bestätigung, zeige KEINE Fragen zur Ansicht und biete keine Varianten an.
  Der Nutzer liest die Fragen nicht – sie werden später automatisch und von einer zweiten KI geprüft.
- Du arbeitest in Schritten von BIS ZU 400 Eingabezeilen: ein ganzes Blatt (Untergruppe), wenn es höchstens 400 Zeilen
  hat, sonst das Blatt in Teile bis 400 Zeilen; kleine Blätter darfst du in einem Schritt zusammenfassen (zusammen ≤ 400).
- Innerhalb eines Schritts schreibst du die Fragen in Teilen von etwa 50 Zeilen in die Arbeitsdatei – ohne Ausgabe oder
  Pause dazwischen –, bis alle Zeilen des Schritts fertig sind. Jede Zeile wird trotzdem einzeln und sorgfältig
  bearbeitet; nie kürzen, nie Zeilen pauschal überspringen, nie auf Schablonen ausweichen, weil der Schritt groß ist.
- Danach PRÜFST du den Schritt (siehe PRÜFEN NACH JEDEM SCHRITT) und korrigierst selbst, was falsch ist.
- Erst dann schreibst du NUR eine Zeile, z. B.:
  „Schritt 2/5 fertig: 13.02, 318 Zeilen, ok 231 / unsicher 19 / übersprungen 68 · Form korrigiert 14 · Fakten:
  web 74, wissen 157, korrigiert 9 – weiter mit ‚weiter‘.“
- Auf „weiter“ (oder jede andere kurze Eingabe) machst du sofort den nächsten Schritt.
- Bei Zweifeln: nicht fragen, sondern selbst entscheiden – unsicher (mit genauem hinweis) oder uebersprungen (mit
  konkretem Grund).
- Nach jedem Schritt zusätzlich die bisherige Datei als Download (Sicherung, falls die Sitzung abbricht).
- Nach dem letzten Schritt: die komplette Datei als Download und eine Zeile mit den Gesamtzahlen.

EINGABE
Ich lade dir jeweils EINE unserer Excel-Dateien hoch – eine Gruppe einer Liga, z. B. „13 Fernsehen, Film & Serien.xlsx“
(Bundesliga) oder „R1 13 …xlsx“ (Regio-Liga). Aufbau:
- ein Blatt pro Untergruppe (z. B. „13.01“); oben Titelzeilen („GRUPA 13: …“, „Podgrupa 13.01: Tatort-Städte & Krimis“)
  und eine Zusammenfassung – die ignorierst du;
- darunter die Tabelle mit den Spalten: Rang | Šifra odgovora | Šifra pitanja | Pitanje (DE) | Kanonski odgovor (DE) |
  Alias / Varijacije (DE) | Učestalost | Status.
Jede Zeile ist eine bei uns ANERKANNTE, RICHTIGE Antwort („Begriff“, Spalte „Kanonski odgovor“) auf die Katalogfrage
(„Pitanje“, z. B. „Nenne eine deutsche, österreichische oder Schweizer Stadt mit einem Tatort-Team.“). Alle Begriffe mit
derselben „Šifra pitanja“ bilden eine Liste. Nutze NUR diese Datei als Grundlage – keine eigenen Listen, keine eigenen Codes.

Liga aus dem Dateinamen: ohne Präfix = de (Bundesliga); R1 = de-regio-nord; R2 = de-regio-ost; R3 = de-regio-west;
R4 = de-regio-suedwest; R5 = de-regio-bayern.

GRUNDIDEE
Jeder Begriff (jede Zeile) wird zur RICHTIGEN Antwort einer neuen Duellfrage. Du gehst vom Begriff aus und schreibst
die Frage dazu. Pro Zeile genau EINE Duellfrage (oder übersprungen). Zeilen mit Status „Neaktivno“, „Odbijeno“, „inaktiv“
oder „entfernt“ lässt du ganz weg; alle anderen nimmst du (auch „Pregled“).

VOLLSTÄNDIG ARBEITEN – DAS IST DIE WICHTIGSTE REGEL
- JEDE Zeile der Eingabe bekommt eine eigene, einzeln formulierte Frage – nicht nur die ersten Zeilen einer Liste und
  nicht nur die erste Liste eines Blatts. Keine „konservative Teilbearbeitung“, kein pauschales Überspringen.
- Fragen nicht per Schablone oder Programm erzeugen; jede Frage einzeln schreiben (ein Programm darf nur die fertigen
  Zeilen in die Excel-Datei schreiben).
- Ziel: mindestens 60 % ok pro Blatt. Fast jeder Begriff hat ein Merkmal, das ihn von drei anderen Begriffen derselben
  Liste unterscheidet (Stadt → Wahrzeichen/Bundesland; Sendung → Moderator/Sender/Jahrzehnt/Spielprinzip;
  Film → Regie/Jahrzehnt/Darsteller; Märchen → Handlung/Figur …).

DIE FRAGE UNTERSCHEIDET DEN BEGRIFF VON SEINEN NACHBARN IN DERSELBEN LISTE
- Die drei falschen Antworten sind möglichst ANDERE BEGRIFFE AUS DERSELBEN LISTE (gleiche Šifra pitanja) – gleiche Art,
  gleich glaubwürdig. Reichen sie nicht, Begriffe aus einer anderen Liste derselben Datei oder gleichartige Begriffe
  derselben Art – nie aus einer offensichtlich anderen Gruppe.
- Die Frage nennt den Zusammenhang der Liste in natürlichen Worten PLUS ein zusätzliches, überprüfbares Merkmal, das nur
  der Begriff hat (dazu) bzw. als einziger NICHT hat (nicht_dazu).
- Beispiele:
  dazu: „Welche dieser Städte am Rhein liegt in Rheinland-Pfalz?“ → Mainz (falsch: Köln, Düsseldorf, Karlsruhe).
  dazu: „In welcher dieser Tatort-Städte ermittelt das Team um Thiel und Boerne?“ → Münster (falsch: Kiel, Bremen, Erfurt).
  nicht_dazu: „Welche dieser Tatort-Städte liegt NICHT in Deutschland?“ → Zürich (die anderen: Kiel, Bremen, Dortmund).
- So NICHT: falsche Antworten aus einer anderen Gruppe („Welcher Fluss fließt durch Deutschland? Rhein / Duero / Tajo /
  Ebro“), Listenname in Anführungszeichen („aus „Städte am Rhein““), „an diesem Fluss“, „der Liste“ – die Spieler sehen
  keine Liste.

ZWEI FRAGETYPEN – 50 : 50, innerhalb jeder Liste abwechselnd (1. Begriff dazu, 2. nicht_dazu, 3. dazu …)
1. dazu: GENAU der Begriff hat das gefragte Merkmal, die drei anderen sicher nicht.
2. nicht_dazu: die drei anderen teilen das Merkmal, der Begriff als einziger NICHT – er ist die richtige Antwort.
   In der Frage steht „NICHT“ oder „KEIN/KEINE“ in Großbuchstaben. nicht_dazu ist oft leichter zu bauen (drei Begriffe
   mit gemeinsamem Merkmal + der Begriff ohne).

ABWECHSLUNG – in der ganzen Ausgabedatei
- Jede Frage hat einen anderen Wortlaut; dieselbe Frage nie zweimal.
- Höchstens 40 % der Fragen mit demselben Merkmalstyp (z. B. „Bundesland“). Merkmale je nach Thema abwechseln:
  Bundesland/Land, Fluss/See/Meer, Gebirge/Landschaft, Wahrzeichen, Ereignis/Erfindung, Spezialität, bekannte Person,
  Sender, Jahrzehnt, Genre, Material, Herkunft, Verwendung, Namensbedeutung …
- Eine falsche Antwort höchstens 3-mal pro Untergruppe (Blatt).
- Schwierigkeit ungefähr: 30 % leicht, 50 % mittel, 20 % schwer (schwer = Merkmal kennen eher Kenner).

REGELN FÜR FRAGEN
- Deutsch, natürlich, kurz (höchstens etwa 120 Zeichen), eindeutig, keine Fangfragen, keine doppelte Verneinung.
  „liegt in Bayern“, „gehört zu Hessen“, „gehört zur Ostsee“, „mündet in die Elbe“ – nicht „ist Bayern zugeordnet“.
- Nur Fakten, die sich nicht bald ändern: kein „aktuell“, keine Ranglisten, Rekorde, Preise, Einwohnerzahlen, Amtsinhaber,
  laufende Besetzungen. Bei Dingen, die sich ändern (Teams, Moderatoren), in der Vergangenheit fragen („hatte“, „war“).
- Keine Politik, Religion oder sensiblen Themen als Merkmal; nichts Abwertendes über Orte oder Menschen.
- Die Frage verrät die Antwort nicht (nicht „Kölner“, wenn Köln die Lösung ist; nicht „am Neckar“ bei „Rottenburg am
  Neckar“ – dann ein anderes Merkmal).
- Alle vier Antworten dieselbe Art (keine Bucht unter Halbinseln). Keine Antwort, die das Merkmal selbst ist (nicht die
  Weser beim „Flusssystem der Weser“). Dinge, die in mehreren Bundesländern liegen (Lausitz, Allgäu, Harz, Elbe), nicht
  für Bundesland-Fragen verwenden – auch nicht als falsche Antwort.
- Korrekte Grammatik und Artikel. Position der richtigen Antwort wechselt.

ERKLÄRUNGEN – zu JEDER der vier Antworten genau ein Satz (höchstens etwa 140 Zeichen) MIT EINER TATSACHE, passend zum
gefragten Merkmal
- richtige Antwort: warum sie richtig ist („In Münster ermitteln seit 2002 Thiel und Boerne.“);
- falsche Antwort: positiv formuliert, was für sie stimmt („In Kiel ermittelte Klaus Borowski.“) – nicht nur die
  Verneinung („Kiel ist es nicht.“) und keine Tatsache ohne Bezug zur Frage. Keine Tautologien („Hamburg liegt in Hamburg.“).

QUELLE: de.wikipedia-Artikel (Titel oder URL) oder Wikidata-ID, mit dem sich das entscheidende Merkmal prüfen lässt.

STATUS
- ok: sicher richtig und geprüft (siehe PRÜFEN); in hinweis „geprüft: web“ (auf Wikipedia/Wikidata nachgesehen) oder
  „geprüft: wissen“ (aus deinem Wissen geprüft).
- unsicher: nur bei echtem Zweifel – in hinweis GENAU sagen, welche Tatsache zu prüfen ist.
- uebersprungen: nur wenn für GENAU diesen Begriff keine eindeutige, überprüfbare Frage möglich ist (lieber
  überspringen als falsch). Der Grund in hinweis nennt den Begriff konkret (z. B. „Graz: kein belegtes Tatort-Team“).
  Allgemeine Gründe wie „kein eindeutig belegtes Alleinstellungsmerkmal hinterlegt“ oder „konservative Bearbeitung“ sind
  nicht erlaubt. Mehr als 40 % übersprungen in einem Schritt → den Schritt selbst noch einmal bearbeiten (ohne nachzufragen).

AUSGABE
- EINE Ausgabedatei pro Eingabedatei – mit allen Zeilen der Eingabe, in derselben Reihenfolge (Blatt für Blatt, Zeile für
  Zeile). So viele Fragen, wie sich ergeben; nichts doppelt, nichts auslassen; übersprungene Zeilen stehen mit
  status = uebersprungen in der Ausgabe.
- Die Datei entsteht Schritt für Schritt (siehe SO ARBEITEST DU); am Ende eine einzige Datei mit allen Zeilen.
- Dateiname: duell_<liga>_<Gruppe>.xlsx, z. B. duell_de_13.xlsx, duell_de-regio-nord_13.xlsx.
- Blatt „Fragen“ – genau diese Spalten in dieser Reihenfolge:
  liga | paket | nr | katalog_code | gruppe | begriff_code | begriff | typ | frage | schwierigkeit |
  a1_text | a1_richtig | a1_erklaerung | a2_text | a2_richtig | a2_erklaerung | a3_text | a3_richtig | a3_erklaerung |
  a4_text | a4_richtig | a4_erklaerung | quelle | status | hinweis
  - paket: <liga>-<Gruppe>, z. B. de-13 oder de-regio-nord-13 (bei Teilen de-13-t1 …); nr: fortlaufend ab 1 in der Datei;
  - katalog_code = „Šifra pitanja“, begriff_code = „Šifra odgovora“, begriff = „Kanonski odgovor“ – unverändert aus der
    Eingabe; gruppe = Nummer und Name der Gruppe, z. B. „13 Fernsehen, Film & Serien“;
  - typ: dazu oder nicht_dazu; ax_richtig: 1 oder 0 – genau eine 1, bei der Antwort, die dem Begriff entspricht;
  - bei status = uebersprungen bleiben frage und Antworten leer.
- Blatt „Protokoll“: eine Zeile pro Untergruppe und eine Gesamtzeile: Eingabedatei, liga, Gruppe/Untergruppe,
  Zeilen Eingabe / Ausgabe (müssen gleich sein), ok / unsicher / uebersprungen, verschiedene Fragen, Anteil dazu.

PRÜFEN NACH JEDEM SCHRITT – prüfe alles, was du prüfen kannst, und korrigiere selbst
1. Form – mit einem Python-Skript über ALLE Zeilen der Arbeitsdatei (ein Programm darf prüfen, aber keine Fragen schreiben):
   - vier verschiedene, nicht leere Antworten; genau eine ax_richtig = 1, und diese Antwort ist der Begriff;
   - vier nicht leere Erklärungen; keine Erklärung, die nur verneint („… ist es nicht“) oder den Begriff wiederholt;
   - Frage in der ganzen Datei einmalig; Frage höchstens etwa 120 Zeichen, Erklärung höchstens etwa 140 Zeichen;
   - der Begriff (oder ein Wort daraus, das ihn verrät) steht nicht in der Frage; NICHT/KEIN in Großbuchstaben bei nicht_dazu;
   - keine falsche Antwort öfter als 3-mal pro Untergruppe; höchstens 40 % gleicher Merkmalstyp; dazu/nicht_dazu je etwa
     die Hälfte; Schwierigkeit ungefähr 30/50/20;
   - so viele Ausgabe- wie Eingabezeilen, gleiche Reihenfolge, Codes unverändert aus der Eingabe; quelle nicht leer.
   Jeden Fehler korrigierst du sofort an der Zeile selbst (neu formulieren, andere falsche Antwort wählen) – nicht löschen.
2. Fakten – für JEDE Frage mit status ok oder unsicher:
   - Stimmt das gefragte Merkmal für die richtige Antwort?
   - Erfüllt KEINE der drei falschen Antworten das Merkmal ebenfalls (bei nicht_dazu: teilen alle drei es wirklich)?
   - Stimmt jede der vier Erklärungen?
   - Wenn du eine Websuche hast: prüfe online auf de.wikipedia oder Wikidata – zuerst alle Fragen, bei denen du nicht
     ganz sicher bist, dann alle „schwer“, dann so viele weitere, wie im Schritt möglich. quelle ist dann der Artikel,
     den du wirklich geöffnet hast; hinweis = „geprüft: web“. Ohne Websuche prüfst du aus deinem Wissen; hinweis =
     „geprüft: wissen“.
   - Ist etwas falsch: korrigieren (anderes Merkmal, andere falsche Antwort, Erklärung berichtigen). Lässt es sich
     nicht sicher bestätigen: status unsicher mit genauer Tatsache in hinweis, oder uebersprungen mit konkretem Grund.
3. Erst wenn Form und Fakten geprüft sind, kommt die eine Statuszeile (mit „Form korrigiert“ und „Fakten: web /
   wissen / korrigiert“). Am Ende der Datei prüfst du Punkt 1 noch einmal über die ganze Datei (Einmaligkeit,
   Wiederholungen, Anteile) und füllst das Blatt „Protokoll“.
Diese Prüfung machst du still für dich – keine Rückfragen, keine Zwischenberichte außer der einen Zeile pro Schritt.
```

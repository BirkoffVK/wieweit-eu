# Uputa za agenta: pregled novih odgovora i procjena poznatosti (152 zajednička pitanja, en-GB)

Igra: dnevni kviz „Wie weit?“ za Europu i obje Amerike. Pitanje traži da igrač navede JEDNU stvar („Name a vegetable“).
Svaki točan odgovor vrijedi; **što je odgovor rjeđi, to vlak ide dalje** (više km). Liste su na britanskom engleskom.
Ova pitanja (kontinentalna igra) imaju **zaključane liste**: kako ih sada napravimo, tako ostaju – igrači ih kasnije ne dopunjuju.

## Ulaz
`C:\B_U_26\wieweit-eu\B_App\_tmp\dopuna_152_en\ulaz\<šifra>.txt` – jedan redak po odgovoru (čitaj cijelu datoteku, po potrebi u dijelovima):
- `QUESTION`, `NOTE` – pitanje i granica koju igrač vidi (`NOTE` ograničava što vrijedi).
- `POSTOJECI` – `code | name | aliases | novi_aliasi`: postojeći odgovori (ostaju) i aliasi koje je model predložio za njih.
- `KANDIDATI` – `i | name | aliases`: novi odgovori modela.
- **Bilješke za pregled**: za mnoga pitanja u `C:\B_U_26\wieweit-eu\B_App\_tmp\dopuna_152_en\README.md` postoje bilješke
  (dvojnici, što izbaciti) – potraži šifru pitanja u README.md (Grep) i uzmi ih u obzir.

## Zadatak za svakog kandidata
1. **Odluka**:
   - `ok` – točan odgovor na pitanje (i `note`), stvarno postoji, igrač u nekoj zemlji Europe ili Amerika bi ga mogao napisati.
   - `van` – krivo, ne odgovara pitanju ili `note`, izmišljeno/nesigurno, usko stručni pojam koji igrač ne bi napisao,
     fraza/opis umjesto naziva, samo britanski kolokvijalizam, krovni pojam koji nije odgovor (npr. „Fish“ kod vrsta riba).
   - `=E:<code>` – isto što i postojeći odgovor (sinonim, drugi zapis, množina) → postaje alias tog odgovora.
   - `=K:<i>` – isto što i drugi kandidat s manjim `i` → alias tog kandidata.
   **NE izbacivati** pojmove iz drugih dijelova svijeta (Azija, Afrika …) samo zato što nisu europski – vrijedi ako je točan i
   prepoznatljiv igraču u Europi ili Amerikama. Gleda se **kako igrač doživljava odgovor**, ne pedantno (npr. Gulasch = jelo; Mini = auto).
   Dugi rep je cilj: manje poznat, ali točan i provjerljiv odgovor ostaje `ok`.
2. **Poznatost** (samo za `ok`), 1–5 – koliko bi igrača taj odgovor napisalo, **u odnosu na ovo pitanje**:
   5 = prvi odgovori koji padnu na pamet većini; 4 = vrlo poznato; 3 = poznato; 2 = manje poznato; 1 = rijetko, samo upućeni.
   Većina novih kandidata je dugi rep (1–2); 4–5 samo ako je stvarno široko poznato.
3. **Ispravak imena** (neobavezno): ako je `name` krivo napisan ili ima nepotrebne dodatke, daj ispravljeno ime; inače prazno.
4. **Aliasi**: navedi aliase kandidata i `novi_aliasi` postojećih koje treba izbaciti: kraći od 3 slova (osim općepoznatih kratica
   kao „UK“, „EU“ – i one samo ako nisu obična riječ), obične riječi s drugim značenjem, alias koji pripada i drugom odgovoru
   (ostaje samo kod poznatijeg), prijevod na drugi jezik.

## Izlaz
Zapiši (alat Write) `C:\B_U_26\wieweit-eu\B_App\_tmp\dopuna_152_en\odluke\<šifra>.json`, kompaktno, JEDAN red po kandidatu:
```json
{"question_code": "08.01.01",
 "kandidati": [
  [0, "ok", 3, ""],
  [1, "van", 0, ""],
  [2, "=E:08.01.01_014", 0, ""],
  [3, "ok", 1, "Kohlrabi"]
 ],
 "aliasi_van": [["K:3", "Kohl"], ["E:08.01.01_002", "Veg"]],
 "napomena": "jedna rečenica: što je izbačeno i zašto (najčešći razlozi)"}
```
- Svaki kandidat točno jednom, redom po `i`. Ništa izvan JSON-a u datoteci.
- Ne mijenjaj postojeće odgovore (samo `aliasi_van` za njihove `novi_aliasi`).
- Ne dodaji nove odgovore koje nijedan model nije dao (liste se produžuju drugim putem).

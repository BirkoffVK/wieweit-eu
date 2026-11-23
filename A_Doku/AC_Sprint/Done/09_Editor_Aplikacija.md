# 09 — Editor-aplikacija (urednik sadržaja)

Prijedlog Claudea 19. 11. 2026, **odluke Kresimira 19. 11. 2026 niže** (imaju prednost pred prijedlogom u ostatku dokumenta). Zamjenjuje 03f.

## Odluke Kresimira (19. 11. 2026)

1. **Tijek:** Excel (ChatGPT, `content/source-liste/`) je **ulazni format**, ne baza. Uvoz u editor → provjera → YAML. ChatGPT-ov dokument „Arhitektura i proces“ (uvoz izravno u Supabase, rang/N, 8 tierova) ne primjenjuje se – vrijedi naš put.
2. **Baza = YAML-datoteke u gitu** (jedna po pitanju); editor je „sučelje baze“ (pretraga, filtri, statusi, uređivanje). Živi skup podataka: puni se i održava stalno, ne jednom.
3. **Bodovanje – kontinuirano, na cijeloj trasi (varijanta 2, kao igra danas):**
   - popis odgovora sortiran po učestalosti (posjećenost de.wikipedia, mjesečno);
   - udio = posjećenost odgovora / zbroj posjećenosti svih odgovora pitanja (ovisi i o broju odgovora);
   - rijetkost r = 1 − ln(1 + 100·udio) / ln(101) (ista formula kao stvarni udjeli igrača nakon 50 vožnji, 03e);
   - **km = duljina trase × (1,5 % + 11 % × r)** – bez stepenica; vozilo je samo prikaz raspona km; na karti i u Fahrtenbuchu uvijek izračunati km i mjesto/kolodvor do kojeg se stiglo;
   - osvajanje polja ostaje isto.
4. **Rakete:** za nova pitanja zasad ne; postojeće ostaju dok se ne odluči kako bi izgledali „stvarno zanimljivi i rijetki“ odgovori (otvoreno). **Radar ostaje** (iznad 110 % trase) – moguć je samo s Raketama.
5. **Duljina popisa se kontrolira:** editor označi pitanja kojima treba produljenje i izveze ih kao listu za ChatGPT.
6. **Posjećenost za svaki pojam** povlači editor (Wikimedia, na Kresimirovom PC-u, cache kao `tools/wikidata_kategorie.py`); pojmovi bez članka/posjećenosti se označe.
7. **Težina** se računa iz učestalosti i broja odgovora; **područje** (8) preko tablice 24 grupe → 8 područja; **granice** predlaže LLM, Kresimir potvrđuje.
8. **Statusi:** uvozi se sve sa statusom; statusi se mijenjaju i provjeravaju u editoru; u plan dana ulaze samo pitanja označena kao spremna.
9. **Šifre** iz Kataloga (`GG.PP.QQ`, odgovori `GG.PP.QQ_RRR`). Za grupu 01 vrijedi „kontrolirana verzija“; „izvorne liste“ se ne uvoze.

## Plan provedbe (prijedlog, 19. 11. 2026)

| Korak | Što |
|---|---|
| **09a – uvoz** ✅ 19. 11. (čeka Kresimirov `npm install` + `npm run import`) | `B_App/editor/`: čitanje Kataloga i datoteka grupa (xlsx) → YAML po pitanju u `content/katalog/` (šifra, grupa, podgrupa, pitanje, status, odgovori s aliasima i posjećenošću, r); izvješće: duplikati, prazni aliasi, pitanja bez odgovora, prekratki popisi |
| **09b – posjećenost** ✅ 19. 11. (čeka Kresimirov `npm run pageviews`) | povlačenje mjesečne posjećenosti s de.wikipedia za svaki odgovor (cache), označavanje pojmova bez članka; ponovni izračun r |
| **09c – editor (sučelje)** ✅ 19. 11. (`npm run editor`) | `npm run editor` → localhost: pregled/filtri/statusi, uređivanje pitanja i odgovora, izvoz „treba produljenje“ za ChatGPT, tablica 24 → 8 područja, granice (LLM-prompt) |
| **09d – moderacija → YAML** ✅ 19. 11. (kartica Moderacija) | „Dauerhaft“/„Alias“ iz baze u pravu datoteku, oznaka gotovo |
| **09e – igra** ✅ 19. 11. (čeka deploy funkcije i prva spremna pitanja) | kontinuirano bodovanje (lib, server, pravila; vozilo kao prikaz), `content/katalog/` u build i plan; preračun nije potreban za stare dane |
| **09f – zalihe i plan** ✅ 19. 11. (kartica Alati) | koliko dana pokriva sadržaj, gumbi za plan/pruefen/data/supabase:tage |


## Situacija

- U igri: **365 YAML kategorija** (`content/kategorien/`, 358 aktivnih) i **405 pitanja s rute** (`content/routenfragen/`), plan za 20 dana.
- **Cilj: pitanja se u principu ne ponavljaju** → oko 16 novih pitanja dnevno (8 Hin + 8 Rück), ~480 mjesečno.
- **Nova pitanja priprema ChatGPT** u Excelu `content/WieWeit - Katalog grupa, podgrupa i pitanja.xlsx`: **1.440 pitanja** (24 grupe, 144 podgrupe), status „Spremno“ – **ali samo tekst pitanja, bez popisa odgovora**.
- Za igrivu kategoriju treba: pitanje, granice („Grenzen“), područje (jedno od 8), težina, tip (otvoreno/zatvoreno), **popis odgovora** (otvorena 100+, zatvorena 30+), aliasi, procjena rijetkosti po odgovoru, 2 Rakete.
- Moderacija stvara „Dauerhaft“ i „Alias“ odluke koje treba upisati u YAML (danas: Claude ručno).

**⚠️ Uočeno u Excelu:** šifre pitanja i podgrupa pretvorene su u **datume** (npr. „2026-01-01“, „2001-01-01“) – vjerojatno je „01.01“ ili „1.01“ automatski protumačeno kao datum. Prije uvoza šifre treba vratiti (stupac kao tekst) ili ih editor dodjeljuje sam.

## Što editor radi (prijedlog modula, po prioritetu)

1. **Uvoz i „tvornica“ kategorija** – iz Excela/CSV-a: za svako pitanje status Entwurf → Antworten (LLM) → geprüft → aktiv. Za popis odgovora editor složi prompt (kopiraj u LLM, zalijepi odgovor – kao LLM-pomoć u adminu), provjeri format, duplikate, minimalnu duljinu, 2 Rakete, aliase, i spremi kao YAML kategoriju. Kasnije po želji automatski preko API-ja.
2. **Moderacija → YAML** – odluke „Dauerhaft“/„Alias“ iz baze koje još nisu u YAML-u (`answer_rules.yaml_done_at`): jedan klik upiše odgovor/alias u pravu kategoriju i označi kao gotovo.
3. **Pregled i uređivanje postojećih kategorija** – filter (područje, težina, tip, modus, korištena/planirana), uređivanje pitanja, granica, odgovora, aliasa, rijetkosti; provjera kao `npm run pruefen` odmah dok uređuješ.
4. **Zalihe i plan** – koliko dana pokriva sadržaj po području i težini, gdje fali; gumbi za `plan`, `pruefen`, `data`, `supabase:tage` (uz pregled i potvrdu prije slanja).
5. *(kasnije)* **Statistika pitanja iz igre** – udio pogodaka, odgovori koje nitko nije našao, najčešći nepriznati upisi → bolja nova pitanja.

## Tehnika (prijedlog)

- Lokalna aplikacija na PC-u: `npm run editor` u `B_App/editor/` → `http://localhost:8095`; Node server bez builda + jednostavna stranica (kao admin).
- Bez prijave (radi samo na tvom računalu, ne sluša mrežu), **nikad se ne objavljuje**.
- Piše izravno u YAML (`content/`); povijest je git (radiš ga ti). Komentari i redoslijed u YAML-u se čuvaju.
- Za bazu (moderacija, statistika) koristi tajni ključ iz `web/.env.local` – samo lokalno.
- Postojeće skripte (`plan`, `pruefen`, `data`, `supabase:tage`) pokreće kao naredbe i pokazuje ispis.

## Odluke za zajednički prolaz

1. **Tijek novih pitanja:** Excel ostaje radni popis (ChatGPT) → uvoz u editor → popisi odgovora preko LLM-a (kopiraj/zalijepi) → tvoja provjera → YAML. *(preporuka: da; API-automatika kasnije)*
2. **24 grupe → 8 područja igre** (svaki dan po jedna kategorija iz svakog područja): jednom napraviti tablicu preslikavanja grupa → područje u editoru. *(preporuka: da; editor predloži, ti potvrdiš)*
3. **Težina, tip, modus (Hin/Rück), „kurzliste“:** LLM predlaže uz popis odgovora, ti potvrđuješ u editoru. *(preporuka: da)*
4. **Rijetkost novih odgovora:** LLM procjena „koliko se ljudi toga sjeti“ (kao postojeći `schaetzung`) poredana od najčešćeg; Wikidata/pregledi kasnije. *(preporuka: da)*
5. **Prioritet za prvu verziju:** moduli 1 + 2, zatim 3 i 4; 5 kasnije. *(preporuka)*
6. **Tehnika** kako gore (lokalno, bez prijave, izravno u YAML, git kod tebe). *(preporuka: da)*
7. **Šifre u Excelu:** popraviti u Excelu ili neka editor dodjeljuje svoje (npr. `g01_s03_q07`). *(pitanje za Kresimira)*

## 09a – stanje (19. 11. 2026)

- `B_App/editor/` (`package.json`, `scripts/import.mjs`, `README.md`); ovisnosti `xlsx` (SheetJS) i `yaml`.
  - exceljs ne čita ChatGPT-ove datoteke (XML s prefiksom `x:`).
- Redak odgovora prepoznaje se po šifri `GG.PP.QQ_RRR`: na listovima 01.02 i 01.03 kontrolirane verzije nema zaglavlja „Rang“.
- Aliasi: odvojeni s `;`, a ako `;` nema, sa `,`. Duplikat imena (npr. „Koeln“ uz „Köln“) se izbacuje, jer igra ionako normalizira.
- Provjereno na tvojim datotekama (u Claudeovom okruženju):
  - 1440 pitanja u Katalogu, tekstovi u datotekama grupa podudaraju se 100 %;
  - 120 pitanja s odgovorima, ukupno 3014 odgovora;
  - **2282 odgovora bez posjećenosti**: cijela grupa 02, te 01.02, 01.03, 01.06 i dio 01.05 u kontroliranoj verziji;
  - 0 duplikata;
  - 83 pitanja ispod praga, po pravilu iz `B_App/CLAUDE.md`: otvorena 100+, ostala 30+, `komplett` bez minimuma. Primjer: 02.03.07 „Hauptstadt an der Donau“ (4 odgovora) treba oznaku `komplett`, a ne produljenje.
- Ponovni uvoz je provjeren:
  - ništa se ne mijenja;
  - uređeni `status`/`grenzen` ostaju.
- Posjećenost (09b) mora se povlačiti na Kresimirovom PC-u, jer Wikimedia API iz Claudeovog okruženja nije dostupan.

## 09b – stanje (19. 11. 2026)

- `npm run pageviews` (`editor/scripts/pageviews.mjs`, zajednički kod u `editor/lib/katalog.mjs`). Radi samo na Kresimirovom PC-u, jer treba internet.
- **Članak:** polje `artikel`, inače ime, pa aliasi. MediaWiki API (50 naslova po upitu) slijedi preusmjeravanja i prepoznaje višeznačne stranice.
- **Posjećenost:** medijan dnevnih pregleda u zadnjih 60 dana × 30 → `pv_monat`, uz `pv_quelle: wiki` i `pv_zeitraum` na pitanju.
  - **Ispravak 19. 11. navečer:** prvo pokretanje dobilo je HTTP 429. Wikimedia od 2026. ograničava zahtjeve bez prijave po satu (najniža objavljena razina je 500 na sat).
  - Zato se članak i posjećenost sada traže u istom MediaWiki zahtjevu (`prop=pageprops|pageviews`), 50 članaka odjednom: oko 100 zahtjeva umjesto oko 5000.
  - Jedan zahtjev u isto vrijeme, pauza 1,5 s; poštuje se Retry-After. Nakon više odbijanja skripta sprema napredak i staje (izlaz 2), a ponovno pokretanje nastavlja.
  - 12 mjeseci po članku moguće je samo s prijavom (bot-lozinka/OAuth, 10 000 zahtjeva na sat). Zasad nije potrebno: rijetkost ovisi samo o udjelima unutar pitanja.
- **Procjena iz Excela (ChatGPT)** se zamjenjuje izmjerenim brojem; izvješće pokazuje medijan omjera Excel/Wikipedija.
- **Bez članka:** `pv_hinweis: fehlt`/`mehrdeutig`, `pv_monat: null`, procjena ostaje u `pv_excel` (u jednom pitanju se ne miješaju procjene i mjerenja).
  - ~~Otvoreno za 09e~~ **Odluka Kresimira (19. 11. 2026):** pokrivenost Wikipedijom nije bitna, jer konačan rezultat uvijek dolazi iz odgovora igrača. Posjećenost je samo početna rijetkost, dok se ne skupi minimalni broj odgovora dana.
    - Odgovor bez `pv_monat` vrijedi kao rijedak (r = 0,95, kao dosadašnje pravilo „bez članka = 0,95“, `B_App/CLAUDE.md` → Početna rijetkost).
    - Nema pravila 80 % i nema zasebne procjene poznatosti zasad. LLM procjena (`schaetzung`) ostaje moguća kasnije (Haiku/Sonnet, oko 0,30–6 $ za cijeli Katalog).
  - Prvo pokretanje (19. 11. navečer):
    - 360 pitanja, 11 615 odgovora, 1286 zahtjeva, bez odbijanja;
    - 8524 s Wikipedije, 1802 bez članka, 1289 višeznačnih; najviše u grupama 03 (kratice), 05 i 06 (opći pojmovi);
    - grupe 01/02 su pokrivene više od 80 %;
    - ChatGPT-ovi brojevi oko 6 puta preveliki, ali poredak se dobro slaže (Spearman oko 0,85, grupa 01).
- **Cache:** `editor/.cache/wiki.json` (u `.gitignore`). Ponovno pokretanje obrađuje samo neriješene odgovore; `--alle` ponovno mjeri sve.
- **Uvoz nakon 09b** više ne upisuje Excel posjećenost u izmjerene ni u označene odgovore.
- **Provjereno u Claudeovom okruženju s lažnim Wikipedia odgovorima** (prava mreža tamo nije dostupna):
  - preusmjeravanje, višeznačnost, alias, ručni `artikel`;
  - cache, ponovno pokretanje, uvoz nakon mjerenja;
  - cijela baza (3014 odgovora) u jednom prolazu.

## 09c – stanje (19. 11. 2026)

- `npm run editor` → http://localhost:8095.
  - `editor/server.mjs`: Node http, sluša samo na 127.0.0.1; odbija strani Host i Origin.
  - `editor/public/`: HTML, JS i CSS bez builda.
- **Pitanja:**
  - filtri: grupa, podgrupa, status, područje, prekratki, bez posjećenosti, bez granica; pretraga i po odgovorima;
  - uređivanje svih polja pitanja i odgovora; dodavanje i uklanjanje odgovora;
  - provjera prije spremanja (duplikati, šifre, prazna polja); zaštita od pregažene datoteke (mtime);
  - prikaz r i % trase za svaki odgovor.
- **Izvoz za ChatGPT:** pitanja s filtra kao zadatak za produljenje (postojeći odgovori, sljedeća šifra, isti Excel format).
- **Područja:** tablica 24 → 8. **Prijedlog Claudea (čeka Kresimirovu potvrdu u editoru):**
  - geografie 01, 02, 05
  - natur 04, 20, 21
  - essen 08, 09
  - sport 18, 19
  - kultur 13, 14, 17
  - wissenschaft 11, 22, 23
  - alltag 03, 06, 07, 10, 12
  - offen 15, 16, 24
- **Alati:** gumbi za uvoz i posjećenost; zalihe po području (uvezeno/spremno, broj dana).
- **Uvoz:** zadržava i polja koja je dodao editor (`schwierigkeit`, `kurzliste` …).
- **Provjereno u Claudeovom okruženju** na kopiji (playwright): spremanje, duplikat odbijen, 409 kod promijenjene datoteke, filtri, izvoz, područja, gumb za uvoz.
- **Težina** se zasad postavlja ručno; automatski izračun (učestalost + broj odgovora) dolazi u 09e/09f.

## 09d – stanje (19. 11. 2026)

- Kartica **Moderacija** (`editor/lib/moderation.mjs`): `answer_rules` s `kind` dauerhaft/alias i `yaml_done_at is null`.
  - Čita se preko REST-a s `SUPABASE_SECRET_KEY` iz `web/.env.local`, samo na serveru editora.
- **Pitanje → datoteka:** polje `id` u kategorijama i pitanjima s rute; za Katalog `kat_GG_PP_QQ`.
  - **Prijedlog Claudea za 09e:** isti `question_id` u igri. Kresimir potvrđuje u 09e.
- **Upis:**
  - novi odgovor na kraj popisa (`seltenheit_start: 0,95`, `quelle: "spieler <datum>"`; Katalog `pv_monat: null`);
  - alias uz postojeći odgovor;
  - zatim `PATCH yaml_done_at`.
- **Stanja:**
  - „za upis“;
  - „već u YAML-u“ (samo označi);
  - „nepoznato pitanje“ / „nema odgovora …“ (samo „Samo označi“ ili ručno).
- **Kategorije i rute mijenjaju se kao tekst.** Provjereno: YAML biblioteka bi u svih 770 datoteka promijenila razmake ispred komentara, a tekstualni upis mijenja samo jedan redak ili dodaje blok.
- **Provjereno u Claudeovom okruženju** s lažnom bazom i kopijama dviju pravih datoteka (achttausender, DE-BB-COT-01): oba upisa, alias, katalog, „već u YAML-u“, nepoznato pitanje, „Samo označi“.

## Testna lista za Kresimira (09a–09d)

1. `cd B_App\editor` → `npm run editor`, pa otvori http://localhost:8095.
   - Popis pitanja se učita (360).
2. **Filtri:**
   - grupa 03 → podgrupa 03.03 → samo ta pitanja;
   - „prekratki“ → samo popisi ispod praga;
   - pretraga „Köln“ nađe i pitanja u kojima je Köln odgovor.
3. **Uređivanje jednog pitanja:**
   - promijeni granice i status u „provjera“, pa Spremi;
   - u VS Codeu se YAML promijenio (git diff), redoslijed i format odgovora su isti.
4. **Odgovori:**
   - dodaj odgovor, Spremi; isti dodaj još jednom → poruka „dvaput“;
   - ukloni testni odgovor, Spremi.
5. **Višeznačni odgovor:** upiši članak (npr. „Zug (Stadt)“), Spremi.
   - Alati → Posjećenost → odgovor dobije broj, a oznaka „mehrdeutig“ nestane.
6. **Područja:**
   - „Preuzmi prijedlog“ → provjeri raspored → „Spremi područja“;
   - `content/katalog/gruppen.yaml` ima `bereich` uz grupe.
7. **Izvoz za ChatGPT:** filtar „prekratki“ + jedna podgrupa → Izvoz → tekst sadrži pitanja, postojeće odgovore i sljedeću šifru.
8. **Moderacija:**
   - „Učitaj iz baze“ → popis neupisanih odluka (ili prazno);
   - ako ih ima: „Upiši“ jednu → `git diff` pokazuje samo dodani blok ili alias;
   - u `web/`: `npm run pruefen` → 0 grešaka.
9. **Uvoz preko editora:** Alati → „Uvoz iz Excela“ → izlaz kao u konzoli, uređeno ostaje.
10. **Duplikat ZSSK** (03.02.10): ukloni jedan u editoru i spremi.

## Odluke Kresimira za 09e (19. 11. 2026, 23:10)

1. `question_id` pitanja iz Kataloga u igri: **`kat_GG_PP_QQ`** (npr. `kat_01_01_01`).
2. **Novo bodovanje** (km = trasa × (1,5 % + 11 % × r)) vrijedi **za sva pitanja**.
3. **Novi Katalog je izvor za sve** (dnevna pitanja dolaze iz Kataloga).
4. **Težina** se računa automatski; Claude predlaže formulu s primjerima.

### Težina – analiza (Claude, 19. 11. 2026)

- **Probano:** težina iz posjećenosti, kao medijan pv_monat pet najposjećenijih odgovora, podijeljeno 4 : 2 : 1 po percentilima.
  - Granice: leicht ≥ 4755, mittel ≥ 1290, schwer ispod toga.
- **Radi za imena:**
  - „Alpenland“ (76 080) i „ICE-Fernbahnhof“ (51 645) ispadaju leicht;
  - „Verkehrsverbund“ (150) ispada schwer.
- **Ne radi za svakodnevne pojmove:** „Was nimmt man für einen Ski- oder Winterurlaub mit?“ (720) ispada schwer, a za ljude je lako. Posjećenost mjeri zanimanje za članak, a ne koliko se lako sjetiti odgovora.
- **Prijedlog:**
  - težina iz procjene „koliko lako prosječna odrasla osoba u Njemačkoj nabroji 3 odgovora“ (1–10), od LLM-a (Sonnet, oko 1 $ za cijeli Katalog) ili kao stupac od ChatGPT-a u Excelu;
  - posjećenost samo kao pomoć kod istih ocjena;
  - podjela 4 : 2 : 1 po percentilima;
  - ručna težina u editoru ima prednost.
- **Posljedica odluke 3** (Katalog za sve): nova pitanja nemaju Rakete, pa s vremenom nestaju Rakete i radar (radar je moguć samo s Raketama). Treba potvrdu Kresimira.

## Rakete i lakoća (19. 11. 2026, kasno navečer)

- **Odluka Kresimira:** Claude sam dodaje po dvije Rakete za svako pitanje.
- **Napravljeno:** svih 360 uvezenih pitanja (grupe 01–06) ima točno 2 odgovora s `jackpot: true` (isto polje kao u starim kategorijama).
  - Kriterij iz `B_App/CLAUDE.md`: točno, poznato, ali neočekivano ili duhovito, ne opskurno; ne iz samog vrha popisa.
  - Primjeri: NRW Großstadt → Bielefeld, Bottrop; europska prijestolnica → Vaduz, Valletta; grad s tramvajem → Bad Schandau, Naumburg; pritok Dunava → Wien (rijeka!), Ilz; morska životinja → Seegurke, Seepferdchen; gradilište → Dixi-Klo, Bauzaun.
- **Lakoća:** usput je svako pitanje dobilo `leichtigkeit` 1–10 (Claudeova procjena: koliko lako prosječna odrasla osoba nabroji 3 odgovora; 10 = vrlo lako).
  - Raspodjela: 2: 3 · 3: 9 · 4: 23 · 5: 55 · 6: 75 · 7: 72 · 8: 61 · 9: 50 · 10: 12.
  - **Prijedlog za 09e:** `schwierigkeit` iz `leichtigkeit` po percentilima 4 : 2 : 1; ručna težina ima prednost.
- **Editor:** stupac 🚀 (kvačica po odgovoru), brojač 🚀 x/2 i polje „Lakoća 1–10“; popis upozori kad pitanje nema točno 2 Rakete.
- `lib/katalog.mjs`: popis odgovora uvijek zadnji u YAML-u.

### Sadržajne greške primijećene pri pregledu (za Kresimira/ChatGPT)

- **04.03.07** (otok u Baltiku izvan Njemačke): „Rügen“ i „Dänholm“ su njemački; „Uznam“ je poljsko ime za Usedom, dakle djelomično njemački.
- **05.05.10** (obala u Europi): „Bondi Beach“ je u Australiji.
- **03.06.02** (njemačka unutarnja luka): „Strasbourg“ je u Francuskoj.
- **04.06.01** (velika rijeka u Njemačkoj): „Schlei“ je morski rukavac, ne rijeka.
- **Duplikati koji bi trebali biti alias:**
  - 03.02.03: „ICE“ / „Intercity-Express“, „IC“ / „Intercity“, „EC“ / „Eurocity“, „RE“ / „Regional-Express“, „RB“ / „Regionalbahn“;
  - 02.04.07: „Durrës“ / „Drač“;
  - 02.06.09: „Neiße“ / „Lausitzer Neiße“;
  - 03.02.10: „ŽSSK“ / „ZSSK“;
  - 06.02.10: „FI-Schutzschalter“ / „Fehlerstromschutzschalter“.
- **03.03.02** (dvoslovna oznaka velegrada): „SU“ (Siegburg), „EN“ (Ennepe-Ruhr-Kreis) i „FÜ“ (Fürth, ima 130 000 st. – u redu) treba provjeriti.
- **Napomena:** odgovor „Wien“ u 04.06.03 je točan (rijeka Wien) i jedna je od Raketa.

## Odluke Kresimira za 09e – plan (19. 11. 2026, 23:35)

1. **Prijelaz – miješati:** plan uzima spremna pitanja iz Kataloga (`status: bereit`), a što fali popuni starim kategorijama; s vremenom Katalog sve preuzme.
2. **Ponavljanje:** pitanje iz Kataloga ide u igru **samo jednom**; plan javi kad u nekom području ponestane pitanja.
3. **Podgrupa:** isti dan najviše jedno pitanje iz iste podgrupe (`basis` = podgrupa).
4. **Težina:** percentili 4 : 2 : 1 iz `leichtigkeit` (najlakših 57 % leicht, sljedećih 29 % mittel, ostatak schwer); ručna težina ima prednost.

## 09e – stanje (19. 11. 2026, kasno navečer)

- **Bodovanje:**
  - `regeln.yaml` → `km_anteil_min: 0.015`, `km_anteil_max: 0.125`;
  - `web/lib/fahrt.ts` → `kmAnteil`, `kmFuer` kontinuirano, `RECHEN_VERSION = 2`; Raketa ostaje fiksna;
  - `Spiel.tsx`: km odgovora iz `kmFuer`, popis odgovora po km;
  - `build-data` prenosi nova pravila; `supabase:sync` pokrenut (server ima istu logiku – **treba deploy funkcije `fahrt`**).
- **Katalog u igri:** `web/scripts/katalog.mjs` (zajedničko za plan, build-data, pruefen).
  - id `kat_GG_PP_QQ`; rijetkost iz posjećenosti; težina po percentilima lakoće; područje iz `gruppen.yaml`; basis = podgrupa.
  - **plan.mjs:** spremna pitanja iz Kataloga imaju prednost, svako samo jednom (bez `--ueberschreiben` pitanja iz postojećih dana su potrošena), ispis koliko ih je preostalo po području.
  - **build-data:** sva uvezena pitanja dostupna kao kategorije (plan ih bira samo spremne).
  - **pruefen:** provjerava spremna pitanja Kataloga (duplikati, kolizije, duljina, 2 Rakete, redoslijed) i javlja pitanja bez područja.
- **Provjereno na privremenoj kopiji** (sva pitanja spremna, prijedlog područja):
  - plan 21 dan, od toga 108 pitanja iz Kataloga (samo geografie, natur i alltag – za ostala područja Katalog još nema grupa);
  - build OK; pruefen našao 2 stvarna duplikata (ŽSSK/ZSSK u 03.02.10, „Sonderpreis Baumarkt“ dvaput u 06.06.04) i 139 prekratkih popisa.
- **Na pravim datotekama:** build-data, supabase:sync i pruefen (0 grešaka; Katalog 0 spremnih – plan nepromijenjen).

### Testna lista 09e (Kresimir)

1. **Deploy:** `npx supabase functions deploy fahrt --remote=fjbgvvpywfjjprdkdnxv --use-api --no-verify-jwt` (iz `B_App`).
2. **Igra lokalno** (`npm run mobil`), Testmodus, jedna vožnja:
   - km po odgovoru više nisu stepenice (npr. „+37“, „+82“), najrjeđi oko 12,5 % trase, Raketa i dalje velika;
   - u popisu odgovora nakon vožnje km rastu odozgo prema dolje.
3. **Editor:**
   - Područja → „Preuzmi prijedlog“ → „Spremi područja“;
   - nekoliko pitanja (npr. jedna podgrupa) status „spremno“, Spremi.
4. **U `web/`:**
   - `npm run pruefen` → „Katalog N spremnih“, popravi greške (duplikati);
   - `npm run plan` → ispis „Katalog – spremnih N, u planu M“ (novi dani dobivaju pitanja iz Kataloga; za sve dane: `-- --ueberschreiben`);
   - `npm run build`, pa igra: pitanje iz Kataloga se pojavljuje i prepoznaje odgovore/aliase.
5. **Moderacija:** nepriznati upis na pitanju iz Kataloga → admin „Dauerhaft“ → editor Moderacija → „Upiši“ → odgovor u `content/katalog/…`.

## 09f – stanje (19. 11. 2026, kasno navečer)

- **Kartica Alati – zalihe** (`/api/zalihe`, računa preko `web/scripts/katalog.mjs`):
  - Katalog po statusu, spremno, već u planu, spremna bez područja;
  - dana u planu i do kojeg datuma;
  - tablica područje × težina (slobodno / spremno);
  - procjena dana iz Kataloga (najslabije područje, 2 pitanja dnevno).
- **Gumbi:**
  - Uvoz, Posjećenost;
  - Provjera sadržaja, Plan: novi dani, Plan: sve iznova (potvrda – prepisuje i objavljene dane), Podaci za igru;
  - Dani: probno, Dani: pošalji (potvrda).
  - Skripte se pokreću lokalno (Node, `cwd` editor/web); upload u Supabase je Kresimirov klik.
- **Pitanja:** „Status za sve s filtra“ (skupna promjena, npr. cijela podgrupa → spremno).
- **Provjereno u Claudeovom okruženju** (zalihe, potvrda „Plan: sve iznova“, uvoz preko gumba, skupni status, odbijen nepoznat status i nepoznata skripta).
- **Sprint 09 je time gotov.** Sljedeće: 10a Regio-spremno.

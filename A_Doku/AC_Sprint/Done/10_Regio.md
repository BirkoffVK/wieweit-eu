# 10 — Regio (regionalne igre u paketu pretplate)

Prijedlog Claudea 19. 11. 2026; odluke Kresimira niže. Kreće nakon editora (09d–09f).

## Odluke Kresimira (19. 11. 2026)

- **Paket:** oko 10 regionalnih igara s po oko 8 milijuna stanovnika.
  - Svatko može igrati svaku.
  - Pitanja su djelomično regionalna, pomiješana s općima.
  - Pretplata; proba ili besplatni dio otvoreno (Sprint 06).
- **Nezavisne igre:** svaka igra ima svoje (manje) kolodvore i svoju kartu, ali je u istom paketu.
- **Naziv:** **Regio** („Regio Nord“, „Regio Bayern“ …); glavna igra ostaje „Wie weit?“.
- **Odmah:** Regio treba ubaciti u aplikaciju (pripremiti je) već sada, prije lansiranja.

## Regije (odluka Kresimira 19. 11. 2026, 23:55: 5 regija; raspored po njegovom zahtjevu predložio Claude)

| Regio | Oznaka (`spiele.id`) | URL | Savezne zemlje | ≈ mil. st. | ≈ km² |
|---|---|---|---|---|---|
| Nord | `de-regio-nord` | `/de/regio/nord/` | Schleswig-Holstein, Hamburg, Bremen, Niedersachsen | 13,7 | 65 000 |
| Ost | `de-regio-ost` | `/de/regio/ost/` | Berlin, Brandenburg, Mecklenburg-Vorpommern, Sachsen, Sachsen-Anhalt, Thüringen | 16,5 | 109 000 |
| West | `de-regio-west` | `/de/regio/west/` | Nordrhein-Westfalen, Rheinland-Pfalz, Saarland | 23,3 | 57 000 |
| Südwest | `de-regio-suedwest` | `/de/regio/suedwest/` | Baden-Württemberg, Hessen | 17,7 | 57 000 |
| Bayern | `de-regio-bayern` | `/de/regio/bayern/` | Bayern | 13,4 | 70 000 |

- **Ost = bivši DDR + Berlin:** cjelovita priča za regionalna pitanja (DDR, Ostsee-otoci Rügen/Usedom, Spreewald, Erzgebirge).
- **West** prati Rajnu (Köln – Koblenz – Mainz – Trier – Saarbrücken); Saarland graniči samo s RLP.
- **Südwest** povezuje Frankfurt – Heidelberg – Stuttgart – Freiburg (Hessen ide ovamo, da West ne bude prevelik).
- **Za svaku regiju (10b):** 40–60 vlastitih kolodvora (i manjih), Tagesdreieck s rutama ≈ 250–400 km, karta i polja regije.
- Prijašnji nacrt s 10 liga ostaje kao povijest u `06_…`; vrijedi ova podjela na 5.

## Novi kolodvori (prijedlog Claude 20. 11. 2026 – potvrdio Kresimir 20. 11. 2026, 09:04)

Datoteka: `B_App/content/routen/orte_regio.yaml` (isti format kao `orte.yaml` + `regio`; prijedlog `orte_regio_kandidaten.yaml` premješten u `routen/_tmp/`).
Kriteriji: putnička pruga, popunjavanje praznina u regiji, nekoliko turističkih točaka (`natur`), razmak do susjeda ≥ 13 km
(sitna polja na karti). Koordinate i stanovnici iz `orte_klein.json` / GeoNames (provjereno da je točka u svojoj zemlji).

| Regio | postojeći | novi | ukupno |
|---|---|---|---|
| Nord | 15 | 34 | 49 |
| Ost | 21 | 34 | 55 |
| West | 15 | 36 | 51 |
| Südwest | 16 | 33 | 49 |
| Bayern | 14 | 34 | 48 |

- **Nord** (+34): Wolfsburg, Salzgitter, Hildesheim, Celle, Peine, Gifhorn, Hameln, Nienburg/Weser, Verden (Aller), Soltau 🌲, Uelzen, Stade, Cuxhaven, Wilhelmshaven, Jever, Leer (Ostfriesland), Norden 🌲, Papenburg, Lingen (Ems), Nordhorn, Cloppenburg, Diepholz, Holzminden, Neumünster, Rendsburg, Husum, Schleswig, Heide, Itzehoe, Elmshorn, Bad Oldesloe, Eckernförde, Fehmarn 🌲, Büsum 🌲
- **Ost** (+34): Stralsund, Greifswald, Wismar, Güstrow, Waren (Müritz) 🌲, Neustrelitz, Heringsdorf 🌲, Ludwigslust, Prenzlau, Eberswalde, Schwedt/Oder, Oranienburg, Brandenburg an der Havel, Wittenberge, Lübbenau/Spreewald 🌲, Eisenhüttenstadt, Stendal, Dessau-Roßlau, Halberstadt, Quedlinburg 🌲, Naumburg (Saale), Gera, Weimar, Gotha, Nordhausen, Suhl, Saalfeld/Saale, Plauen, Freiberg, Meißen, Bautzen, Hoyerswerda, Bad Schandau 🌲, Riesa
- **West** (+36): Duisburg, Wuppertal, Bochum, Hagen, Hamm, Mönchengladbach, Krefeld, Recklinghausen, Gütersloh, Minden, Detmold, Soest, Winterberg 🌲, Kleve, Xanten 🌲, Rheine, Düren, Gummersbach, Bocholt, Lippstadt, Brilon, Lüdenscheid, Euskirchen, Ludwigshafen am Rhein, Worms, Speyer, Neustadt an der Weinstraße, Pirmasens, Bad Kreuznach, Idar-Oberstein, Cochem 🌲, Gerolstein 🌲, Mayen, Bingen am Rhein, Saarlouis, Homburg
- **Südwest** (+33): Pforzheim, Aalen, Schwäbisch Hall, Schwäbisch Gmünd, Heidenheim an der Brenz, Crailsheim, Bad Mergentheim, Friedrichshafen, Ravensburg, Sigmaringen, Tuttlingen, Rottweil, Villingen-Schwenningen, Offenburg, Lörrach, Titisee-Neustadt 🌲, Triberg im Schwarzwald 🌲, Freudenstadt, Biberach an der Riß, Balingen, Bruchsal, Wertheim, Darmstadt, Hanau, Gießen, Limburg an der Lahn, Bad Hersfeld, Eschwege, Korbach, Michelstadt, Alsfeld, Rüdesheim am Rhein 🌲, Bad Homburg vor der Höhe
- **Bayern** (+34): Erlangen, Ansbach, Rothenburg ob der Tauber 🌲, Nördlingen, Donauwörth, Neu-Ulm, Memmingen, Kempten (Allgäu), Kaufbeuren, Oberstdorf 🌲, Bad Tölz, Starnberg, Freising, Landshut, Rosenheim, Prien am Chiemsee 🌲, Traunstein, Bad Reichenhall, Altötting, Straubing, Deggendorf, Zwiesel 🌲, Cham, Weiden in der Oberpfalz, Amberg, Neumarkt in der Oberpfalz, Hof, Coburg, Schweinfurt, Bad Kissingen, Aschaffenburg, Eichstätt, Kulmbach, Gunzenhausen

🌲 = turistička/ikonska točka. Zamijenjeno zbog premalog razmaka: Wolfenbüttel, Bad Harzburg, Delmenhorst, Gelsenkirchen, Oberhausen, Leverkusen, Neuss, Solingen, Neuwied, Offenbach, Esslingen, Reutlingen, Donaueschingen, Wetzlar, Ludwigsburg, Fürth, Mittenwald, Mühldorf.

## Što već postoji

- Tablica dana `daily_offers` ima stupac `country` (zadano `de`) s jedinstvenim `(country, game_date)` i `(country, day_no)`.
- Sve ostalo (vožnje, odgovori, statistika, moderacija) veže se na dan preko `daily_offer_id`.
- Funkcije za upis dana i vožnje (02/03) već primaju `country` iz zahtjeva.
- **Baza je dakle već spremna za više izdanja igre.** Treba samo ukloniti mjesta gdje je `de` zakucan:
  - SQL 04c/05b: `reisen_tag`, `reisen_archiv`, `reisen_uebersicht`, `bahnhof_seite`, `bahnhof_liste` (`where country = 'de'`);
  - Edge Function `fahrt`: dva puta `.eq("country", "de")`;
  - web: `content/plan/de/`, `supabase-tage.mjs` (`country: "de"`), `testdaten.mjs`;
  - Worker: rute `/de/reisen/…`, `/de/bahnhof/…`, `karte-de.svg`, podaci kolodvora iz jedne mreže.

## Prijedlog: „Regio-spremno“ prije lansiranja (10a)

1. **Tablica `spiele`:** `id` (`de`, kasnije npr. `de-nord`), `name`, `art` (`haupt` | `regio`), `premium`, `aktiv`, `reihenfolge`.
   - `daily_offers.country` dobiva strani ključ na `spiele.id`.
   - Stupac se ne preimenuje; komentar: „izdanje igre“.
2. **SQL za čitanje:** dobiva parametar `p_spiel text default 'de'`. Stari pozivi rade bez promjene.
3. **`fahrt`:** prima `spiel` (zadano `de`) i provjerava ga u `spiele`.
   - Provjera pretplate za `premium` igre dolazi sa Sprintom 06 (entitlements).
4. **Web:**
   - `plan.mjs` / `supabase-tage.mjs` / `testdaten.mjs` dobivaju `--spiel` (zadano `de`), s planom u `content/plan/<spiel>/`;
   - igra čita `spiel` iz konfiguracije (zasad uvijek `de`).
5. **Worker:** prefiks rute i karta po igri; `/de/…` ostaje kakav jest.

Igra izvana izgleda isto. Prava Regio igra (regije, kolodvori, mreža, karta, pitanja po regiji) dolazi kasnije (10b+), kad glavna igra krene.

## Odluke Kresimira (19. 11. 2026, 23:00)

1. **Oznaka igre:** `de-regio-<ime>` (npr. `de-regio-nord`, `de-regio-bayern`); glavna igra ostaje `de`.
2. **URL:** `/de/regio/<ime>/…` (npr. `/de/regio/nord/reisen/2026-12-01/`). Bez poddomena.
3. **Fahrtenbuch/Fahrgast:** zasebna statistika za svaku Regio igru i za `de`, plus jedan ukupni pregled svih igara.
4. **Redoslijed:** prvo završiti editor (09d–09f), zatim 10a.

## Otvoreno za Kresimira (riješeno gore, ostavljeno radi povijesti)

1. **Oznaka igre:**
   - `de-nord`, `de-bayern` … (prefiks zemlje, ostavlja mjesta za `at`, `ch`, `at-…`)
   - ili `regio-nord` …
2. **URL:**
   - `/de/regio/nord/reisen/…`
   - ili `/regio-nord/reisen/…`
   - ili poddomena `nord.wieweit.com`
3. **Fahrgast/Fahrtenbuch:** odvojena statistika po igri (prijedlog) ili zajednički zbroj km uz pregled po igri?
4. **Redoslijed:** 10a odmah (prije 09d–09f) ili nakon editora?

## 10a – stanje (19./20. 11. 2026, noću)

- **Migracija** `B_App/supabase/migrations/Done/20261120090000_sprint10a_regio.sql`:
  - tablica `spiele` (zasad samo `de`);
  - strani ključ `daily_offers.country → spiele.id`;
  - javne funkcije s `p_spiel default 'de'` (`reisen_tag`, `reisen_archiv`, `reisen_uebersicht`, `bahnhof_seite`, `bahnhof_liste`).
  - Provjereno na lokalnom Postgresu: prazna baza, ponovljivost, identični rezultati prije/poslije na testnim podacima, strani ključ, prava (detalji u `supabase/README.md`).
- **Edge Function `fahrt`:**
  - `spielAus(b)` (zadano `de`, provjera oznake, zasad samo aktivna `de`);
  - `tagLaden`/`tagLadenVoll`/`angebotId` po izdanju (cache po izdanju);
  - preračun uzima izdanje iz vožnje;
  - cron zasad samo `de`.
  - `deno check` prolazi.
- **Igra:** `web/lib/server.ts` → `SPIEL` (`NEXT_PUBLIC_WIEWEIT_SPIEL`, zadano `de`; šalje se samo kad nije `de`).
- **Skripte:** `supabase-tage.mjs` → `--spiel <id>` (zadano `de`).
- **Worker:**
  - `mitSpiel()` – `p_spiel` samo za Regio (radi i bez migracije);
  - `/de/regio/…` → stranica „Wie weit? Regio – regionale Spiele kommen bald.“ (404, noindex).
  - Provjereno s `wrangler dev` i lažnim Supabaseom (baza nakon migracije): Reisen, arhiva, kolodvori, stanica, sitemap rade kao prije.
- **Za igrače se ništa ne mijenja.**

### Što ostaje za 10b (prava Regio igra)

- **Podaci po igri:** mreža i stanice regije, karta i polja, tekstovi, plan (`content/plan/<spiel>/`, manji Tagesdreieck).
- **Server i Worker:** server s podacima po izdanju (umjesto jednog `SPIELDATEN`), cron po aktivnim izdanjima, Worker stranice `/de/regio/<ime>/…`.
- **Igra:** izbor igre u igri, Fahrgast statistika po igri + ukupno (odluka 3).
- **Pitanja:** iz Kataloga filtrirana po regiji + opća.
- **Pretplata:** provjera za `premium` igre (Sprint 06).

### Testna lista 10a (Kresimir)

1. **SQL Editor:** pokrenuti `20261120090000_sprint10a_regio.sql`. Zatim `select * from public.spiele;` → jedan redak `de`.
2. **Deploy funkcije `fahrt`** (isti deploy kao za 09e).
3. **Igra lokalno:** vožnja radi kao prije (Hin, Rück, Tagesstand).
4. **Worker lokalno** (`npm run dev` u `worker/`):
   - `/de/reisen/`, jedan dan, `/de/bahnhof/` i jedna stanica kao prije;
   - `localhost:8787/de/regio/nord/` → stranica „regionale Spiele kommen bald“.
5. `npm run supabase:tage -- --trocken` radi kao prije; `-- --spiel xx` → poruka o neispravnoj oznaci.

## Odluke Kresimira (20. 11. 2026)

- **Kolodvori:** popis od 171 novog mjesta je u redu (09:04) → `content/routen/orte_regio.yaml`.
- **Pitanja:** za svaku Regio igru **1440 pitanja po istim kategorijama** (24 grupe kao Katalog), ali regionalna. Uz ≈ 5 pitanja dnevno to je zaliha za ≈ 300 dana bez ponavljanja. ChatGPT ih radi u istom formatu (Excel).
- **Regio s 6 pitanja i bez Rückfahrta:** Kresimirova ideja (08:52). Pa sam to tako i napravio za Regio. **Glavna igra je ostala kakva jest** (8 + 8, Rückfahrt) dok ne odlučimo.
- „Kreni dalje s Regio igrama“ → 10b.

## 10b – stanje (20. 11. 2026, prijepodne)

Prijedlozi Claudea (⚑ = Kresimir potvrđuje u testu): sve je u `B_App/content/spiele.yaml`.

### Podaci po igri

- **`content/spiele.yaml`** (novo): 6 igara (`de` + 5 Regio) – ime, putanja, zemlje regije, **start** (Tag 1) i `regio_regeln`. Odgovara tablici `public.spiele`.
- **Kolodvori Regio igre** = postojeći iz `orte.yaml` (po saveznoj zemlji) + novi iz `orte_regio.yaml` (po `regio`): Nord 49, Ost 55, West 51, Südwest 49, Bayern 48.
- **Mreža:** `python tools/netz.py regio` → `routen/netz_de-regio-*.yaml` (isti Gabrielov graf, najdulja veza 75 km). Zabranjene veze preko vode u `orte_regio.yaml` (Weser/Jade, ušće Labe, Stade–Elmshorn, Bodden, Haff, Bodensee, Mannheim–Rüdesheim).
- **Karta:** `python tools/karte_regio.py` → `web/data/karte_de-regio-*.json` – izrez iz karte Njemačke (ista projekcija, povećano ≈ 1,8–2,3×). Zemlje regije bijele, ostale zemlje i susjedi sivo.
- **Polja:** isti izračun kao u glavnoj igri, odrezana granicom regije.
- **Manja mjesta (putokaz):** od 5 000 stanovnika (glavna igra od 15 000), samo unutar regije.

### Pravila Regio igre (⚑)

- **6 pitanja, samo Hinfahrt** (bez Rückfahrta i Streckenmeistera).
- **Trasa:** Tagesdreieck s trasama **300–400 km** (medijan ≈ 310–340 km); stanice trokuta međusobno ≥ 140 km zračno. `ziel_km` = 400.
- **Bodovanje** kao u glavnoj igri, preračunato na 6 pitanja: km = trasa × (2 % + 14,7 % × rijetkost). 6 najrjeđih odgovora = puna trasa.
- **Rakete i vozila:** skalirani s 400 / 1000 × 8 / 6 (Raketa 93 km).
- **Radar** iznad 110 % (440 km).
- **Pitanja po danu:** 6 različitih područja, težina 3 lako : 2 srednje : 1 teško. Isti dan nijedno iz iste podgrupe; svako pitanje samo jednom.

### Regio pitanja i plan

- **Excel od ChatGPT-a** (isti format kao Katalog) ide u `content/source-liste/regio/<regija>/`.
- **Uvoz i posjećenost** (iz `B_App/editor`):
  - uvoz: `npm run import -- --regio nord` → `content/katalog-regio/nord/GG/GG.PP.QQ.yaml`;
  - posjećenost: `npm run pageviews -- --regio nord` (i `--gruppe 07`).
- **Editor za regiju:** `npm run editor -- --regio nord` (naslov „Editor · Regio nord“).
- **Područja:** područje grupe uzima se iz glavnog `katalog/gruppen.yaml`, ako ga regija nema svoje.
- **Šifra u igri:** `kat_nord_GG_PP_QQ`. Moderacija (Dauerhaft/Alias) prepoznaje Regio pitanja.
- **Plan:** `npm run plan:regio` (sve regije) ili `-- --spiel nord` → `content/plan/de-regio-*/tag-XX.yaml`.
- **Test bez Regio pitanja:** `npm run plan:regio -- --opce` posuđuje opća pitanja.
  - Ovako je napravljeno **40 testnih dana po regiji** (`test_opce: true`).
  - `supabase:tage` testne dane ne šalje bez `--test`; isto vrijedi za `build:alle`.
  - Kad stignu prava Regio pitanja: `npm run plan:regio -- --ueberschreiben`.

### Igra

- **Odabir igre:** build-data gradi igru iz `NEXT_PUBLIC_WIEWEIT_SPIEL` (zadano `de`).
  - Lokalno: `npm run regio -- nord mobil` (ili `ost`, `west`, `suedwest`, `bayern`).
  - Podaci svih igara: `web/data/spiele/<id>.json` (za server i Worker).
- **Kako izgleda Regio igra:**
  - uz logo oznaka „Regio Nord“;
  - na karti trokuta piše „Nur Hinfahrt“;
  - upute bez Rückfahrta;
  - nakon Hinfahrta odmah kraj dana;
  - spremanje u pregledniku po igri (`wieweit:de-regio-nord:…`; glavna igra ostaje `wieweit:de:…`).
- **Mehr → „Spiele“:** poveznice na sve igre. Lokalno radi samo igra koja je pokrenuta.
- **Objava:** `npm run build:alle` gradi glavnu igru u `web/out/` i svaku spremnu Regio igru u `web/out/de/regio/<ime>/` (basePath). Worker ih poslužuje iz iste mape.

### Server, baza, Worker

- **`fahrt`:** pravila, mreža i polja po igri (`SPIELDATEN[spiel]`).
  - Regio vožnja se sprema sa `country` = igra.
  - Rückfahrt u Regio igri server odbija.
  - Cron (statistika, konačna rijetkost) radi za svaku igru koja ima dan.
  - `deno check` prolazi.
- **`supabase:sync`** piše podatke svih igara.
- **`supabase:tage -- --spiel nord`** čita `data/spiele/de-regio-nord.json`; Tag 1 = start te igre.
- **Migracija `20261120150000_sprint10b_regio_spiele.sql`:**
  - 5 Regio redaka u `spiele` (premium, **aktiv = false**);
  - provjereno lokalno: ponovljivo, anon vidi samo `de`;
  - upis Regio dana i vožnje s `country` radi, a ista osoba istog dana može imati i vožnju u glavnoj igri.
- **Worker:**
  - podatke stranica čita iz `data/spiele/de.json` (`daten.json` identičan);
  - Regio stranica koja ne postoji → „diese Region kommt bald“.
- **Glavna igra:** `spiel-voll.json`, podaci servera i `rules_version` provjereno identični kao prije. `tsc` (igra u glavnoj i Regio verziji, Worker) prolazi.

### Otvoreno

1. **Glavna igra:** ostaje li 8 + 8 s Rückfahrtom ili i ona prelazi na manje pitanja bez Rückfahrta? (Kresimirova ideja od 08:52 – zasad samo Regio.)
2. **Start Regio igara:** u `spiele.yaml` je zasad 20. 11. 2026 (za test). Prije objave treba upisati stvarni početak.
3. **Fahrgast:** statistika po igri + ukupno (odluka 10a) – još nije napravljena; zasad Fahrgast zbraja sve vožnje.
4. **Pretplata:** provjera za `premium` igre (Sprint 06); zasad je svaka objavljena igra otvorena.
5. **Lokalna pitanja po kolodvoru u Regio igri:** zasad ih nema.
6. **Tekstovi stanica:** 15 Regio stanica ima tekst, ostalih 156 nema.
7. **Worker stranice po igri** (`/de/regio/<ime>/reisen/`, kolodvori): kasnije.

### Testna lista 10b (Kresimir)

1. **SQL Editor:** `20261120150000_sprint10b_regio_spiele.sql` (nakon 10a) → `select id, aktiv from public.spiele;` → `de` + 5 Regio (aktiv = false).
2. **Karte:** `npm run regio -- nord mobil` (pa `ost`, `west`, `suedwest`, `bayern`).
   - Karta regije, mreža, polja i Tagesdreieck izgledaju dobro (300–400 km)?
   - Nema li pruge preko mora/jezera koju treba zabraniti? Ako je ima, javi par.
3. **Regio vožnja (lokalno, bez servera):** u `web/.env.local` privremeno `NEXT_PUBLIC_WIEWEIT_LOKAL=1`.
   - Odigrati 6 pitanja: oznaka „Regio Nord“ uz logo, „Nur Hinfahrt“, nakon Hinfahrta kraj dana bez Rückfahrta.
   - Mehr: popis „Spiele“; So funktioniert's: bez dijela o Rückfahrtu.
4. **Glavna igra:** `npm run mobil` – sve kao prije (8 + 8, Rückfahrt), spremljene vožnje i dalje vidljive.
5. **Server (po želji):**
   - `npm run supabase:sync`, deploy `fahrt`;
   - `npm run supabase:tage -- --spiel nord --test`;
   - `npm run regio -- nord mobil` sa serverom: vožnja se spremi, Tagesstand radi, ista osoba istog dana igra i glavnu igru.
6. **Build za objavu:**
   - `npm run build:alle -- --test` → u `web/out/de/regio/nord/` postoji igra;
   - `npm run dev` u `worker/` → `localhost:8787/de/regio/nord/` otvara Regio igru, a `/de/regio/xyz/` daje „kommt bald“.
7. **Editor Regio:** kad ChatGPT pošalje prvu regiju, staviti je u `content/source-liste/regio/nord/`, pa `npm run import -- --regio nord` i `npm run editor -- --regio nord`.


## Testna Regio pitanja (20. 11. 2026, zahtjev Kresimira)

- Za test cijele baze svaka liga ima **300 testnih pitanja** u izdanju **e90** (`content/katalog-regio/<regija>/e90/`,
  id `kat_<regija>_e90_…`, `test: true`, status bereit, freigabe true) – kopije iz glavnog Kataloga, sadržaj nevažan.
  Alat: `node scripts/regio-testfragen.mjs` (iz `B_App/editor`). **Prije puštanja: mapu e90 maknuti** (u `_tmp`).
- Plan iznova (`npm run plan:regio -- --ueberschreiben`): Nord 33, Ost 35, West 32, Südwest 28, Bayern 22 dana
  (ograničava omjer težina 3:2:1 i područja s manje pitanja). Stari testni dani s posuđenim općim pitanjima (`test_opce`)
  premješteni u `content/_tmp/plan-regio-opce-2026-11-20/`. Regio dani se sada šalju bez `--test`.
- Prava Regio pitanja (R1 Nord, izdanje e01, status entwurf) ostaju netaknuta.

### Testna lista (dopuna)
1. `npm run data` → 5 Regio igara s 22–35 dana.
2. `npm run supabase:sync`, deploy `fahrt`; `npm run supabase:tage -- --spiel nord` (bez `--test`) → dani poslani;
   testna pitanja dobiju `veroeffentlicht` (to je u redu – testna su).
3. `npm run regio -- nord mobil` → igra Regio Nord s 6 pitanja.
4. Dugačko pitanje: tekst se smanji i stane u polje; polje pitanja ima istu visinu kod svih pitanja.

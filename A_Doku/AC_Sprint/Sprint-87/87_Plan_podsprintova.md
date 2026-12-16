# Sprint 87 – Plan podsprintova 87-02 … 87-12 (Vožnja na tri razine)

Složeno 12. 12. 2026. Status: **plan – ništa izvedeno.** Izvodi Claude Code po redu; nakon svakog podsprinta SQL / build / deploy
po uobičajenom redu (SQL u `migrations/` → izvođenje → `Done/`; igra `npm run build` → Worker → Edge → admin).
Osnova: `87-01_Koncept_Voznja_tri_razine.md` (odluke R1–R9), `87-01a_Interrail_popis_regija.md` (27 IR regija, odluke O1–O9).

## Polazno stanje (baza 12. 12.)

- `igre` (kod, karta, jezik, `quellen` = [{izdanje, quelle = zielgruppe}]), `karte` (obris, trasse, farben …), `karta_geometrie`, `netz_orte` / `netz_kanten`.
- Dnevni plan pitanja: `katalog_objave` (edition, code, **spiel**, tag, datum, zielgruppe) – plan je već **po igri**.
- Igra s više jezika (Sprint 81): `zielgruppen.sprache` + `dodatni_jezici`; odgovor vrijedi na svim jezicima igre, jedna ljestvica.
- Pravila igre: `spiel_regeln.regeln` (`fragen_pro_tag` = 8 danas).
- Obrisi: `obrisi_zemalja` (po državi); `heimat_regionen` ima nazive dijelova (US 52, CH 26, DE 16, AT 9, BA 18) – **bez geometrije**;
  `karte_podrucja` (područja karte za pozadine, Sprint 86).
- Čarobnjak Nova karta: osnovno → **obris (jedna država)** → mreža → nazivi → tekstovi → slike → rute → objava → pozadina → aktiv.
- Šifre pitanja i odgovora Vožnje iste u svim skupinama; 152 zajednička pitanja 1:1.

## Načela

- Sve što igra koristi uređuje se u adminu (bez SQL-a za svakodnevni rad); Supabase jedini izvor istine.
- Mali podsprintovi; svaki završava nečim što radi.
- **Pilot regija: IR-DACH** – sve karte (DE, AT, CH) i svi jezici (de, at, chd, chf, chi) već postoje; LI je mali dodatak.
  Druga regija nakon pilota: IR-EXYU (HR, RS, BA postoje; SI, ME, MK, XK nedostaju).

## Podsprintovi

| # | Naziv | Što | Ovisi o |
|---|---|---|---|
| **87-02** | Razina pitanja u bazi | novo polje razine na `katalog_fragen` (vrijednosti `zajednicko` / `ir:<šifra>` / `nac:<ISO>`); početno punjenje: 152 → `zajednicko`, ostalo → `nac:<zemlja skupine>`; 4 pitanja sa „svojom“ zemljom (02.02.10, 05.06.08, 18.03.03, 03.03.10) ostaju `nac` dok se ne napišu neutralno; prikaz i uređivanje u Editor › Katalog | – |
| **87-03** | IR regije u bazi i adminu | tablica IR regija (šifra, naziv po jeziku, dijelovi karte ISO 3166-1 / 3166-2 – dio smije biti u više regija (CH), osnovni + dodatni jezici); upis 27 regija iz 87-01a; admin stranica „Interrail regije“ (popis, uređivanje, koje igre i karte postoje) | – |
| **87-04** | Obrisi dijelova zemalja | geometrija ISO 3166-2 dijelova: kantoni CH (za IR-FR / IR-APEN), savezne države US, provincije CA, države BR, AU; uvoz u bazu (kao `obrisi_zemalja`), prikaz u adminu; nazivi iz `heimat_regionen` gdje postoje | – |
| **87-05** | Čarobnjak karte za IR | korak Obris prima **više država / dijelova** (iz IR regije) → spojeni obris; mreža kolodvora preko granica (više zemalja, granični prijelazi); vremenska zona po regiji; tekstovi kolodvora na jezicima regije; ostali koraci kao danas | 87-03, 87-04 |
| **87-06** | Karta IR-DACH (pilot) | Kresimir u adminu složi kartu IR-DACH čarobnjakom (87-05); Claude popravlja što zapne | 87-05 |
| **87-07** | IR igra i izvor pitanja | IR regija dobiva **izvor pitanja** (zielgruppe po regiji, npr. `ir-DACH`, osnovni + dodatni jezici kao CH) i **igru** (`igre`: karta IR-…, jezici regije); igra s više jezika po mehanizmu Sprinta 81 | 87-03, 87-06 |
| **87-08** | Zajednička Vožnja | jedan dnevni plan **zajedničkih** pitanja za sve igre (isti kodovi isti dan; svaka igra prikazuje tekst na svom jeziku, na svojoj karti); admin Raspored: plan zajedničkog + koliko je dana složeno (R1); zajednička ljestvica preko zemalja (odluka pri izvedbi: jedna ili po igri) | 87-02 |
| **87-09** | Tri Vožnje dnevno u igri | igrač ima **zajedničko, Interrail (njegova regija) i nacionalno** – po **6 pitanja** (`fragen_pro_tag` = 6, R8); regija iz zemlje igrača (CH: DACH + FR / APEN po jeziku); naslovnica (83 / 89), statistika i Putnik po razini; tekstovi u `ui_texte` | 87-07, 87-08 |
| **87-10** | Pitanja IR-DACH | ~180 pitanja (zemljopis + zajedničke osobine kroz naše kategorije, predlošci: rijeke, planine, jezera, gradovi, regije); odgovori s aliasima; učestalost po R3; prijevod 1:1 na jezike regije po metodi (Haiku Batch uz procjenu i „da“, Claude pregled) | 87-02, 87-07 |
| **87-11** | Nacionalna pitanja | po državi `nac:<ISO>`: postojeća lokalna pitanja + dopuna do zalihe; velike zemlje (US, CA, AU, BR) kao cjelina (O9) – za US / CA / AU velik dio već postoji (lokalna pitanja en skupina) | 87-02 |
| **87-12** | Sljedeće regije | IR-EXYU (karte SI, ME, MK, XK + jezici sl, mk, sq), zatim Britanski otoci, Francuska, Apenini; velike zemlje kad budu karte (87-04) – za svaku: karta (87-05), igra (87-07), pitanja (87-10) | 87-06 … 87-10 |

## Redoslijed

1. **Temelj (bez utjecaja na igrače):** 87-02, 87-03, 87-04 – mogu paralelno.
2. **Pilot karta:** 87-05 → 87-06.
3. **Igra:** 87-07, 87-08 → 87-09.
4. **Sadržaj:** 87-10, 87-11 (može početi odmah nakon 87-02; pitanja se generiraju samo uz dogovor i procjenu).
5. **Širenje:** 87-12.

## Otvoreno pri izvedbi (ne blokira plan)

- Jedna zajednička ljestvica za zajedničku Vožnju (sve zemlje) ili po igri – 87-08.
- Lokalne dopune odgovora u zajedničkim pitanjima (R4) – 87-08 / 87-10.
- Izvor obrisa dijelova zemalja (npr. Natural Earth admin-1, GeoNames) i licenca – 87-04.
- Igrači iz zemlje bez IR igre: vide li Interrail tek kad im regija postoji – 87-09.

---

## Izvedeno

### 87-02 Razina pitanja u bazi (12. 12. 2026) ✅ baza; admin čeka build + deploy

- **Baza** (`migrations/Done/20261212600000_sprint87_02_razina_pitanja.sql`, izvedeno): `katalog_fragen.razina` – jedan stupac, vrijednosti
  `zajednicko` · `ir:<IR-šifra>` (npr. `ir:IR-DACH`) · `nac:<ISO>` (provjera oblika u bazi). Razlika od plana: u planu `ir:<šifra>` – šifra regije je već `IR-…`, pa vrijednost glasi `ir:IR-DACH`.
- Početno punjenje (15 skupina s pitanjima, uključujući mk-MK, sl-SI, sq-XK druge sesije): **152 šifre → zajednicko** (156 u svih 15 skupina minus 02.02.10, 05.06.08, 18.03.03, 03.03.10),
  ostalo **45 šifri → nac:<gebiet skupine>** (DE 16, AT 13, CH / FR / IT 9, ostali 12).
- Okidač `katalog_fragen_razina`: novi redak bez razine (kopija u skupinu, novi izvor, uvoz) dobiva razinu iste šifre ako je zajednicko / ir, inače `nac:<gebiet>`.
- Editor › Katalog: stupac i filtar **Vožnja** (sve / zajedničko / Interrail / nacionalno), u pitanju izbornik razine (`admin_ed_fragen` + `p_razina`, `admin_ed_frage`, `admin_ed_frage_speichern` + `p_razina`, `admin_ed_optionen.razine`). Tekstovi `admin.ed_ebene*`.
- Razina se mijenja po retku (skupini); zajednička pitanja imaju istu razinu u svim skupinama.

### 87-03 IR regije u bazi i adminu (12. 12. 2026) ✅ baza; admin čeka build + deploy

- **Baza** (`Done/20261212610000_sprint87_03_ir_regije.sql`): tablica `ir_regije` (šifra, područje EU / US / CA / BR / AU, naziv jsonb de / en / hr, dijelovi ISO 3166-1/2,
  jezici – prvi osnovni, manjinski, stanovnici, redoslijed); **27 regija iz 87-01a upisano**. IR-CA-E: osnovni jezik `caf` (Québec većina), dodatni `cae`.
- `admin_ir_regije()` (stanje: karta postoji, obris, jezik ima oznaku, igre na kartama zemalja regije, broj pitanja `ir:<šifra>`), `admin_ir_speichern(šifra, p)`;
  Editor › Katalog nudi IR regije kao razinu; `admin_ed_frage_speichern` prima `ir:` samo za postojeću regiju.
- **Admin:** Igre › **Interrail** (`components/Interrail.tsx`, `app/igre/interrail/`): tablica regija + uređivanje / nova regija. Tekstovi `admin.ir_*`.
- Nije modelirano: jezik po dijelu regije (npr. caf samo QC i NB) – zapisano u 87-01a, rješava se kod igre (87-07).

### 87-04 Obrisi dijelova zemalja (12. 12. 2026) ✅ baza

- Nalaz: **kantoni CH, savezne države US, provincije CA, države BR i AU već postoje** u obrisima država (`obrisi_zemalja.obris -> laender`, `iso` = ISO 3166-2,
  Natural Earth admin_1, Sprint 78-10, javna domena) – nisu se uvozili ponovno.
- Nedostajali: **FO, GI** (države izvan popisa 78-10) i **US-AK, US-HI** (obris SAD-a ih namjerno izostavlja). `tools/obrisi_ne.py` sada prima i šifru dijela
  (`… US-AK US-HI` → zaseban redak, `land` = ISO 3166-2); provjera `obrisi_zemalja.land` dopušta `XX-YYY`.
  Izvedeno: `Done/20261212620000_sprint87_04_obrisi_dijelova.sql`. **Svih 148 dijelova u 27 regija ima obris.**
- Admin › Interrail: dio je „s obrisom“ i kad je jedinica u obrisu svoje države.
- Za 87-05: IR-US-PAC (Aljaska, Havaji) daleko od ostatka – karta će trebati umetke ili ih izostaviti; odluka kod 87-05 / 87-06.

### 87-05 Čarobnjak karte za IR (12. 12. 2026) ✅ baza; čeka deploy Edgea i admina

- **Šifra IR karte = šifra regije** (`IR-DACH`); `karte_kod_check` dopušta `XX` ili `IR-…`; šifra igre na IR karti: `IG0NN-K-IR-DACH-L-de` (provjera `igre_kod_slozen` vrijedi i dalje).
- **Baza** (`Done/20261212630000_sprint87_05_ir_karta.sql`): `karta_laender(karta)` (države karte – za IR iz dijelova regije), `admin_karta_obris_izvori(karta)`
  (obrisi država i dijelova regije), `admin_karta_obris_setzen(karta, obris)`; tekstovi `admin.ka_ir_*`.
- **Admin, Nova karta:** korak 1 – „Nova Interrail karta“ (regija bez karte, zona, jezik karte = jezik regije koji već ima oznaku; naziv iz regije);
  korak 2 – za IR kartu gumb **„Složi obris iz regije“**: `admin-app/lib/obrisSpoji.ts` vraća putanje izvornih obrisa u lon/lat, projicira ih u novu projekciju
  nad regijom (rub 2 %, 960 px, 0,25 px), djelomične države (CH u IR-FR / IR-APEN) – ostale jedinice postaju susjedi; jezera i susjedi iz svih izvora.
  Provjereno na stvarnim podacima: IR-DACH 62 dijela 741 × 960 px, IR-FR 103 dijela (s 6 kantona) 960 × 936 px.
- Korak 3 (kolodvori): kandidati GeoNames **svih država regije** (Edge `orte_kandidaten` preko `karta_laender`), izvan obrisa otpadaju (npr. ostatak Švicarske u IR-FR);
  `netz_orte.land` za IR kartu = **puna šifra dijela** (CH-BE ≠ DE-BE); Wikidata traži mjesto u bilo kojoj državi regije.
- **Edge `fahrt`:** `KARTA_RE` prima IR šifru (zavičaj `heimat_laden` i dalje samo država), `SPIEL_RE` prima IR igru, objava mreže uzima manja mjesta
  (`mjesta_klein`) svih država regije; `web/lib/karta.ts` `kartaGeometrie` prima više država (`npm run supabase:sync` izveden).
- Admin regexi šifre igre (`lib/orte.ts`, `Netz.tsx`) primaju IR kartu.
- **Ostaje za 87-07 (igra):** Worker `/daten/igra|karta|pozadina|orte` regexi (`worker/src/daten.ts`) i igra – dok IR igra ne postoji, igrač ništa ne vidi.
- **Otvoreno:** IR-US-PAC (Aljaska i Havaji daleko – karta bi bila uglavnom ocean); prijedlog: umetci ili bez AK / HI – odluka Kresimira kod te regije.
  Tekstovi kolodvora na jezicima regije (korak 5) slijede jezike igre na karti – nakon 87-07.

**Za Kresimira (87-05):** deploy Edgea `npx supabase functions deploy fahrt --remote=fjbgvvpywfjjprdkdnxv --use-api` (iz `B_App`) i admina
(`admin-app`: `npm run build` + `npx wrangler@4 deploy`). Zatim **87-06**: Čarobnjaci › Nova karta › „Nova Interrail karta“ → IR-DACH (zona Europe/Berlin, jezik de) →
korak 2 „Složi obris iz regije“ → korak 3 kolodvori … kao kod svake karte.

### Odluke Kresimira 12. 12. (nakon 87-05)

- **IR-US-PAC bez Aljaske i Havaja** (baza: `Done/20261212650000_sprint87_us_pac_bez_ak_hi.sql`; obrisi US-AK / US-HI ostaju u `obrisi_zemalja`, ne koriste se).
- **Ljestvica (87-08):** i zajednička za sve, i po igri, i po IR ligi – „samo pitanje sortiranja i filtera, igrač ionako pripada u te tri lige“.
- **IR-CA-E:** osnovni jezik `caf` ostaje.

### 87-08 Zajednička Vožnja (12. 12. 2026) ✅ baza; admin čeka build + deploy

- **Model:** zajednička vožnja je **zasebna igra** (`igre.razina = 'zajednicko'`) na karti zemlje i na jeziku igrača; IR igra `razina = 'ir'` (IR karta → uvijek ir),
  nacionalna `'nac'` (zadano, sve današnje igre). Jedinstvenost igre: `(karta, jezik, razina)`. Igrač tako pripada u tri igre → ljestvica „sve zajedničke“,
  „po igri“ i „po IR ligi“ je filtar po razini / igri (prikaz u 87-09).
- **Plan:** `zajednicki_plan` (datum → šifre), `zajednicki_plan_erzeugen(od, dana, broj = 6)`: zaliha = šifre `razina = 'zajednicko'` (152), različita područja,
  1 teško + 1 srednje + ostalo lako, krug (najmanje korištena šifra prva). Proba 60 dana: svih 152 šifre, najviše 3 ponavljanja.
- **Dan zajedničke igre:** `zajednicki_paket(igra, datum)` – šifre plana → `kat_id` izvora igre, paket `runde = 0` (ponovno se koristi); `raspored_paket_fuer`,
  `tage_erzeugen` i `admin_raspored_anwenden` za zajedničku igru uzimaju paket iz plana (bez plana: greška „plan nedostaje“); nacionalni krugovi (`raspored_naechstes_paket`)
  preskaču pakete runde 0. Paket smije imati 4–12 pitanja (`pakete_fragen_check`), `raspored_tag` provjerava broj iz paketa (ne više stalno 8).
  Proba u transakciji (poništeno): zajednička igra DE → 3 dana s 6 pitanja, isti kodovi kao plan.
- `igre_liste` vraća `razina`; **putanja** zajedničke igre `/<karta>-zaj/` (npr. `/de-zaj/`), IR igre `/ir-dach/` – igra prepoznaje igru po prvom dijelu adrese.
- **Admin:** Raspored – na vrhu „Zajednička vožnja – plan“ (`ZajednickiPlan.tsx`: stanje, zajedničke igre i do kada imaju raspored, idućih 14 dana, „Složi plan“);
  Igre i karte › Nova igra – izbor razine (nacionalno / zajedničko); u popisu igara razina uz naziv. `admin_igra_neu` + `p_razina`. Tekstovi `admin.zp_*`.
- **Worker** (`worker/src/daten.ts`): `/daten/igra|orte|karta|pozadina` primaju IR šifre (priprema 87-07).
- **Ne aktivirati zajedničku igru prije 87-09** – igra danas prikazuje svaku aktivnu igru kao zasebnu zemlju (zastava prema jeziku); tri vožnje dnevno i znak igre dolaze s 87-09 / 90-07 / 90-10.

### 87-06a Kolodvori IR karte s karata država (13. 12. 2026) ✅ baza; admin čeka build + deploy

Kresimir: „cilj nije da imamo nove kolodvore nego da recikliramo postojeće podatke“.
- **Baza** (`Done/20261213110000_ir_kolodvori_s_karata.sql`): `admin_netz_ir_kandidati(karta)` – aktivni kolodvori karata država regije (`karta_laender`) +
  države bez karte; `admin_netz_ir_uvoz(karta, orte [{karta, ort, id, land}], kanten)` – osnovno kroz `admin_netz_uvoz`, zatim slika, visina, stanje stanovnika
  i `netz_texte` (jezik karte izvora DE de / AT at / CH chd → jezik IR karte; ostali jezici pod svojom oznakom).
- **Admin** `KartaMreza.tsx`: za IR kartu glavni gumb „Preuzmi kolodvore s karata država“ (svi izabrani, izvan obrisa otpadaju, stupac Karta); veze iznova
  (`veze()`, i preko granica); GeoNames ostaje za države bez karte (LI).
- Probni prolaz IR-DACH (transakcija vraćena): 176 kolodvora (DE 81, AT 50, CH 45), 175 veza u probi, 176 s tekstom de, 167 sa slikom; LI bez karte.
- Uz to (`Done/20261213100000_pakete_neispravni.sql`): Pokretanje igre › 7 – brisanje neispravnih paketa (pitanje obrisano iz izvora), korak 9 zaključan dok postoje.

### 87-06b Pozadina IR karte s karata država (13. 12. 2026) ✅ baza; igra, Worker i admin čekaju build + deploy

Kresimir: „imamo boje s karata zemalja i krajolike – zašto to ne koristimo?“
- **Baza** (`Done/20261213120000_ir_pozadina_s_karata.sql`): `karta_pozadina` za IR kartu vraća područja karata država (`DE-alpe`, `CH-tesin` …) i za ostatak
  države krajolik cijele države (`DE`, `AT`, `CH`, `LI`; regije = dijelovi obrisa IR karte), polje `ime` = datoteka u „krajolici“; obične karte nepromijenjene (md5 isti).
  `admin_karta_ir_farben(karta)` – boje karata država.
- **Igra** `Pozadina.tsx` / `lib/liga.ts`: krajolik `ime ?? <KARTA>-<kod>`. **Admin** `KartaPozadina.tsx`: za IR „Boje kao DE / AT / CH“ (pa Spremi), krajolici samo pregled.
- IR-DACH: 17 područja, svih 17 krajolika postoji. Prije prve vožnje (kolodvor nepoznat) IR karta nema osnovni krajolik – donji rub prazan.

### 87-06c Boje IR karte prate vlak (13. 12. 2026) ✅ baza; igra i Worker čekaju build + deploy

Kresimir: „prati vlak gdje je u pojedinom trenutku i tako mijenjaj pozadinu“.
- **Baza** (`Done/20261213130000_ir_pozadina_boje_po_zemlji.sql`): `karta_pozadina` za IR kartu vraća i `laender` (boje karata država regije); za ostale karte `laender` = null.
- **Igra** `Pozadina.tsx`: boja = boja države kolodvora na kojem je vlak (kao krajolik po području); bez vožnje boje IR karte, inače prve države.
  Po kolodvoru, ne po većini trase – trasa i cilj ostaju skriveni do kraja vožnje. `kopf.css`: `@property --pz-a/b/c/b4` + prijelaz 1,2 s (bez kod „manje kretanja“).

### 87-10 Pitanja IR-DACH (13. 12. 2026) ✅ U BAZI (bez odobrenja)
Kresimir: potpuno nova pitanja, iste grupe i podgrupe, nove otvorene liste **bez granice broja odgovora**; tema cijela regija; ≈ 180 pitanja (≈ 30 dana); Haiku Batch, pregled Claude.
- Alat i stanje: `B_App/_tmp/ir_dach_pitanja/README.md`. Haiku 5.5: 2 pilota + 138 podgrupa (255 pitanja) → Claudeov pregled 178 pitanja, 3.613 odgovora; prijevod chf / chi Haiku.
- Baza: izvor `de-DACH` (de + at, chd, chf, chi), izdanje 02, `razina = ir:IR-DACH`, `typ = offen`, `freigabe = false`. Trošak ukupno **0,387 $**.
- **87-07 (igra)**: mehanizam postoji – `admin_igra_neu` za IR kartu daje `razina = ir`, Worker `/ir-dach/` ljuska, izvor s dodatnim jezicima (Sprint 81). Kresimir u adminu:
  odobrenje (Editor) → izdanje gotovo → Spiel starten (IR-DACH, de, izvor de-DACH 02) – **ne aktivirati do 87-09** (paketi su danas po 8 pitanja; IR po 6 dolazi s 87-09).

### 87-12 (dio) Pitanja IR-EXYU (13. 12. 2026) ✅ U BAZI (bez odobrenja)
Kresimir: „mogu li se pitanja DACH iskoristiti za Ex-Yu?“ → da: 106 općih prevedeno s novim listama za Ex-Yu, 54 DACH pitanja kao predložak (hrvatski tekst Claude),
18 otpada (vezano uz DACH ili uz jedan jezik) → nova pitanja za regiju. Haiku Batch + Claudeov pregled i dopuna regionalnih lista. Alat `B_App/_tmp/ir_exyu_pitanja/`.
- Baza: izvor `hr-EXYU` (hr + sr, bs), 167 pitanja `ir:IR-EXYU`, 3.067 odgovora × hr / sr / bs / sl / mk / sq. Trošak 0,40 $.
- **Otvoreno:** jezici sl, mk, sq nisu u `jezici` – potrebni za izvor (dodatni jezici) i za IR-EXYU igru; karta IR-EXYU još ne postoji (čarobnjak Nova karta, kolodvori s karata država – SI, ME, MK, XK još nemaju karte).

### Šifre IR pitanja (13. 12. 2026) ✅ baza
Prvi upis brojio je od 01 → 40 (DACH) i 38 (Ex-Yu) šifri jednako osnovi, 53 različita pitanja iste šifre DACH / Ex-Yu. Ispravljeno (`Done/20261213215900_ir_sifre_zamjena.sql`
+ `…220000_ir_dach_sifre_*` + `…230000_ir_exyu_sifre_*`): DACH `GG.PP.70–71`, Ex-Yu opća = šifra DACH-a (106), predložak / nova 85+ (61); sudara s osnovom 0.
Pravilo za sljedeće regije: `A_Doku/AA_Strategija/wie-weit-ir-pitanja-uputa.md` (poveznica u CLAUDE.md).

### 87-09 Tri Vožnje dnevno (13. 12. 2026) ✅ baza + kod; čeka build igre, Workera i deploy Edgea
Odluke Kresimira 13. 12.: **bodovanje skalirati 8/6**; **nacionalno odmah na 6** (R8).
- **Bodovanje** (`lib/fahrt.ts`, dijeljeno s Edgeom – `npm run supabase:sync` izveden): `fahrtFaktor(L, R, n) = L / ziel_km × 8 / n` – odgovori, raketa i prag radara
  rastu s 8 / n; `endeBerechnen(…, n)`. Partie, Tagesbilanz, testdaten, Edge `fahrt` (hinKontext, complete, preračun). Dan s 8 pitanja: isto kao prije (RECHEN_VERSION ostaje).
- **Paketi** (`Done/20261213240000_sprint87_09_pakete_6.sql`): `pakete_erzeugen_jezik` uzima broj iz `regeln.fragen_pro_tag` (4–8); < 8 → 1 teško + 1 srednje +
  ostala područja lako, sva područja različita. Proba (vraćeno): hr 22 paketa × 6, 4 + 1 + 1. `admin_pakete_neispravni`: neiskorišten paket s drugim brojem
  pitanja od pravila = neispravan → Pokretanje igre › 7 ga briše (prelazak nacionalnih igara odmah).
- **Tri igre igrača** (`lib/liga.ts` `standardSpiele`): zajednička (karta + jezik zemlje) + IR (regija zemlje, po jeziku sučelja – CH) + nacionalna; dok ih nema,
  popunjavaju DE / GB / AT. `igre_liste` + `laender` za IR igre (`Done/…250000`, izlaz za današnje igre isti). Automatski upisan izbor (90-11, oznaka
  `wieweit:spiele_auto`, ili profil = stare zadane) zamjenjuje se novim zadanim; igračev vlastiti izbor ostaje.
- `igra_fuer_geraet`: prva igra uređaja uvijek nacionalna (`Done/…260000`, rezultati za de-DE / de-AT / fr-CH / hr-HR / en-US / it-IT isti).
- Kartice na Heute (90-07) već slažu zajedničko → IR → zemlja i nose naziv razine kad se razine razlikuju.
- **Nije u ovom koraku (87-09b, po dogovoru):** ljestvica po razini / IR ligi (filtar), Statistika i Putnik po razini.
- **Kresimir u adminu:** Betrieb › Regeln `fragen_pro_tag` = **6** → Raspored › Zajednička vožnja „Složi plan“ → Igre i karte › Nova igra (razina zajednička)
  za svaku zemlju → Spiel starten (paketi / dani; korak 7 obriše stare pakete s 8) → aktivirati; IR-DACH nakon odobrenja pitanja (87-10).

### 87-09b Ljestvica po razini (13. 12. 2026) ✅ baza + kod; čeka build igre
- `Done/20261213270000_sprint87_09b_liga_tabelle.sql`: Freundesliga › Heute – uz igru lige ključevi **Zajednička** (`razina:zajednicko`), **Interrail** (`razina:ir`)
  i **Ukupno** (`ukupno`): vožnja svakog člana u bilo kojoj igri te razine (najbolji postotak; igrači iz raznih zemalja voze ista pitanja na svojoj karti),
  ukupno = zbroj postotaka svih vožnji dana + broj vožnji. Ključevi se nude tek kad postoji aktivna igra te razine. Tekstovi `ligen.ukupno`, `ligen.fahrten_n`.
- Igra `Ligen.tsx`: nazivi gumba (`razina.*`, `ligen.ukupno`), u zbirnom pogledu broj vožnji umjesto km i bez karte lige (vožnje su na raznim kartama).
- Statistika: kartice igara već su tri igre igrača (zajednička, IR, zemlja) + „Sve“ – bez posebnog filtra po razini (nije traženo).
- Usporedba s prijašnjom tablicom nije bila moguća (u bazi trenutno nema Freundeslige); za igru lige upit je isti kao prije.

### 87-09c Worker za nove putanje igara (13. 12. 2026) ✅ kod; čeka deploy Workera
- `worker/src/index.ts`: `REISEN` / `TAG` primaju prefiks igre s crticom (`/de-zaj/reisen/`, `/ir-dach/reisen/2026-12-14/`) – prije samo dva slova.
- `worker/src/sprachpfad.ts`: `kartaAusPfad` za putanju igre koja nije karta (`/de-zaj/`) vraća kartu te igre (prije zadana karta – `/hr-zaj/` bi dobio DE);
  `pfadHatKarta` priznaje putanje igara (jezik stranice = jezici karte).
- Kolodvori IR karte vode na stranicu kolodvora karte države (iste šifre kolodvora) – posebne stranice za IR kartu nisu potrebne.

---

## Odluke Kresimira 14. 12. 2026 – tri razine, tri seta pitanja, kontinentalne karte

### Tri seta pitanja (svaka razina svoj)
| Razina | Set | Stanje 14. 12. |
|---|---|---|
| Kontinent (zajednička) | 152 pitanja, 1:1 na svim jezicima; **isti plan za sve kontinente** („zemlja je okrugla – ovo je zabava, ne novac“) | ✅ |
| Interrail | vlastiti set po regiji (uputa `wie-weit-ir-pitanja-uputa.md`) | ✅ IR-DACH 178, IR-EXYU 167 |
| Nacionalna | **vlastiti set po zemlji – samo ta zemlja** (to je nova kategorija) | ❌ samo 9–16 `nac:` po zemlji |

### Nacionalna pitanja (87-11, nova pravila – Kresimir: „sve se slažem“)
- Potpuno nova pitanja (ni iz 152 ni iz IR), iste grupe i podgrupe, otvorene liste bez granice, ≈ 180 po zemlji.
- **Tema samo ta zemlja** – usko je poželjno (rijeke, jela, serije, slatkiši, izreke); kod zemlje s jednim jezikom pitanje smije biti vezano uz jezik
  (CH, CA: isto na svim jezicima zemlje). Postojeća `nac:` pitanja ulaze u set.
- Šifre: s oznakom zemlje (npr. `GG.PP.HR01`) – prije upisa provjeriti da baza i `kat_id` to primaju.
- Pilot **HR**, zatim DE, AT, CH, GB … Prije toga uputa za nacionalna pitanja (kao IR) i procjena; batch samo uz „da“.

### 87-13 Pitanja prema igri (zaštita + filteri) – plan, prije nacionalnih setova
Kresimir: „da se ne desi da kod kreiranja igre izaberem IR kartu a stavim nacionalna pitanja“.
- **Baza (glavna brana):** igra prima samo pitanja svoje razine – zajednička → `zajednicko`, IR → `ir:<karta>`, nacionalna → `nac:<država karte>`;
  slaganje paketa filtrira po tome, pogrešan izvor / izdanje odbija se jasnom porukom.
- **Čarobnjak Spiel starten:** nudi samo odgovarajuće izvore / izdanja; uz izvor broj pitanja te razine i za koliko dana traje.
- **Filteri u adminu** (Editor › Katalog, Izdanja, Paketi): razina, regija / zemlja, jezik.
- **Pregled „Pitanja po kartama“:** po karti broj pitanja po razini, odobreno, dana zalihe.
- Provjera: jesu li postojeće nacionalne igre složene iz 152 zajedničkih → prijelaz bez praznih dana.

### 87-14 Kontinentalne karte (najviša razina) – kasnije
- **Europa** (uključeno GB, IE, TR, UA, MD, BY, CY, MT …; **bez IS, RU, KZ**), **Sjeverna Amerika** (US + CA), **Južna Amerika** (kasnije – sustav postoji, treba sadržaj).
- Na kontinentu **svi isti dan istu trasu i ista pitanja**, svaki na svom jeziku → **jedna igra s više jezika** (mehanizam Sprinta 81), jedna ljestvica.
- Trase preko više država; **gustoća ≈ 300–500 kolodvora** (veliki gradovi, čvorišta), dulje dionice.
- **8 pitanja** na kontinentalnoj karti (više obuhvaćenih kolodvora); IR i nacionalna 6.
- Vremenska zona **na sredini kontinenta** (Europa ≈ Europe/Berlin, Sj. Amerika ≈ America/Chicago).
- **Redoslijed (Kresimir):** najprije karte svih zemalja, zatim IR karte, tek onda kontinentalne. Zemlje bez karte nisu briga ovog koraka.
- Dok kontinentalnih karata nema, zajednička vožnja (87-08) ostaje na karti zemlje; kontinentalna je kasnije zamjenjuje.
- **15. 12.: plan podsprintova 87-14a … g** u `87-14_Kontinentalne_karte.md` (zemlje se dodaju i kasnije; čeka odluke O1–O7).

### Izvedeno 87-13 Pitanja prema igri (14. 12. 2026) ✅ baza; admin čeka build + deploy
Odluka Kresimira: postojećih 7 nacionalnih igara (DE, HR, GB, AT, RS, BA, CH) **ostaje nacionalno s vidljivom privremenom iznimkom**.
- **Baza** (`Done/20261214110000_sprint87_13_pitanja_prema_igri.sql`): `igre.pitanja_prijelaz` (true za 7 igara); `igra_razine(igra)` – zajednička →
  `zajednicko`, IR → `ir:<karta>`, nacionalna → `nac:<karta>` (+ `zajednicko` uz iznimku); `igra_fragen_n` (zajednička = plan, 8; ostale = Regeln);
  `paket_razine_ok`. Brane: `pakete_erzeugen_jezik(…, p_razine)` (`admin_pakete_igra` šalje razine igre), `raspored_naechstes_paket` (samo paketi
  razina igre), `admin_igra_speichern` (izvor bez pitanja razine igre → `admin:izvor_razina`; iznimka samo za nacionalne), `admin_pakete_neispravni`
  (+ `krivo` = pitanja druge razine; zajednički paketi kruga 0 izuzeti od broja pitanja). Pregled: `admin_igra_spremnost` (razine, iznimka, n,
  izvori i brojevi samo razina igre, `dana`, slobodni paketi), `admin_razine_pregled`, `admin_pakete` (+ razine paketa), `admin_izdanja_pregled` (+ razine po izvoru).
- Provjera: svih 7 igara – razine `{nac:XX, zajednicko}`, sljedeći paket isti kao prije, nijedan postojeći paket krive razine; proba
  (rollback): `de-DACH` za `nac:DE` → „nijedan paket“.
- **Admin:** Igre i karte › igra – prekidač „I zajednička pitanja (privremeno)“ (samo nacionalne) i oznaka u popisu; Pokretanje › 3 – razine igre,
  iznimka, „≈ N dana“, upozorenje za izvor bez pitanja razine; procjena krugova po razinama; Paketi – samo paketi razina igre; Izdanja – filtar
  Razina (zajednička / Interrail / nacionalna / pojedina regija ili zemlja) i razine po izvoru; Igre › Pregled – tablica „Pitanja po razinama“ i razine uz igru;
  Zajednički plan – zadano 8 pitanja. Tekstovi de/en/hr (`Done/20261214120000_sprint87_13_texte.sql`).
- **Kad stigne nacionalni set zemlje:** isključiti iznimku na igri te zemlje → Pokretanje › 7 obriše stare miješane pakete → novi paketi samo `nac:`;
  za zajednička pitanja na karti zemlje nova igra razine „zajednička“ (do kontinentalnih karata).

### Izvedeno 87-11 (pilot HR) Nacionalna pitanja hr-HR ed_03 (14. 12. 2026) ✅ U BAZI (bez odobrenja)
Uputa `A_Doku/AA_Strategija/wie-weit-nac-pitanja-uputa.md`; alat `B_App/_tmp/nac_pitanja/hr/` (`upute.md`, `izvor/`, `izlaz*/`, `bauen.mjs`).
- **Haiku agenti (pretplata)**, tri kruga: 1) 146 pitanja → Claude zadržao 82 (55 preopćenitih – isti odgovori u svakoj zemlji – i 9 duplikata van);
  2) test „bi li stranac dao iste odgovore“ → 70 → 54; 3) Claude napisao 40 tema, Haiku liste. Kratke liste ostaju (Kresimir) – produljenje Sonnet, pa Gemini / ChatGPT.
- Claudeovi ispravci: strani odgovori van (serije, portali, karte, instrumenti, Cockta, Najlepše želje …), Cedevita nije Podravka (Atlantic), Zadar = sv. Stošija; početni odgovori.
- Baza (`Done/20261214130000_nac_hr_ed03_00 … 04.sql`): izdanje **03**, **174 pitanja `nac:HR`** (šifre `GG.PP.HRnn`), **1.695 odgovora**, 2 rakete po pitanju, `freigabe = false`.
- **6 starih hrvatskih `nac:HR` ostaje u ed_02** (šifra jedinstvena po izvoru – `katalog_fragen_code_uidx`; paketi aktivne igre) → nacionalna igra HR: izvori **hr-HR 02 + 03**, iznimka 87-13 isključena → 180.
- Vrijeme: agenti 1,5–8 min po krugu (paralelno), Claudeov pregled po krugu nekoliko minuta. Otvoreno: `admin_code_info` prepoznaje samo `GG.PP.NN` (šifre `HRnn` u alatu „šifra“).
- **Produljenje (Sonnet agenti, 14. 12.)**: +2.886 odgovora (`Done/20261214140000_nac_hr_ed03_produljenje_01–02.sql`) → **4.577 aktivnih**; isključeni Prvić, šlager, Herceg Stjepan, tenisice (KRIVO); VK = Vinkovci. 6 agenata × 29 pitanja, 5–7 min paralelno.
- Dalje (Kresimir 14. 12.: nacionalne liste dopunjuju igrači, bez Gemini / ChatGPT): odobrenje u Editoru → izdanje gotovo → igra HR (izvori 02 + 03, iznimka 87-13 isključena).

### Pravilo 14. 12. 2026 (Kresimir): novi odgovori igrača samo u nacionalnim igrama ✅ baza; admin čeka build + deploy
U IR i kontinentalnim (zajedničkim) pitanjima nema novih trajnih odgovora – velike jezične skupine nadjačale bi male.
- `Done/20261214170000_novi_odgovori_samo_nacionalno.sql`: `review_entscheiden` – „dauerhaft“ za pitanje razine ≠ `nac:` → admin: greška `admin:samo_nacionalno`
  („samo danas“ i alias i dalje rade); KI (`admin_vorschlaege`, „neu“) → „heute“. Tekst `admin.app_fehler_samo_nacionalno` (de/en/hr, `…170100_…`).
- Admin `Antworten.tsx`: poruke grešaka preko `aktionFehler` (prije sirova poruka baze).
- Napomena: 7 nacionalnih igara s iznimkom 87-13 vozi i zajednička pitanja – i tamo za zajednička pitanja vrijedi pravilo (samo danas / alias).

### Pravilo 14. 12. 2026 (Kresimir): IR i kontinentalne liste zaključane kod objave ✅ baza; admin čeka build + deploy (tekst)
- **IR i kontinentalne (zajedničke)**: učestalost odgovora zaključana kakva je kod objave, nema novih odgovora (ni igrača ni Editora). Liste prije objave
  produžuje Kresimir (Gemini / ChatGPT). **Nacionalne**: igrači dopisuju nove odgovore.
- Bodovanje već koristi samo učestalost s liste (45-P4, `SELTENHEIT_AUS_SPIELERN = false`) – odgovori igrača samo za prikaz.
- `Done/20261214180000_liste_ir_zajednicko_zakljucane.sql`: `lista_zakljucana(izvor, izdanje, pitanje)` = razina ≠ `nac:` i izdanje `fertig`;
  `admin_ed_antwort_neu` odbija, `admin_ed_antwort_speichern` odbija promjenu pv (naziv i aliasi smiju se ispravljati). Tekst `admin.ed_fehler_lista_zakljucana`.
- Zaključano odmah: 152 zajednička pitanja u 10 izdanja ed_02 (`fertig`). Dopuna 152 (Gemini / ChatGPT, druga sesija) ide SQL-om – nije pogođena;
  za ručne izmjene u Editoru izdanje vratiti u „in_arbeit“.

### Izvedeno 87-11 SR i BA iz HR predloška (14. 12. 2026) ✅ U BAZI (bez odobrenja)
Kresimir: postojeća HR pitanja kao predložak za ostale zemlje (prilagodba zemlji), Haiku pitanja, Sonnet produljenje. Alat `B_App/_tmp/nac_pitanja/predlozak/`
(`zemlje.mjs` – A / B / VAN po zemlji + nove teme, `upute.md`, `upute_produljenje.md`, `bauen.mjs final|sql <k>` – Claudeovi ispravci + čišćenje Sonnet izlaza).
- Claude razvrstao 174 HR pitanja: A (prilagodi), B (preoblikuj: Morava, rijeke u Dunav, turcizmi, krsna slava, ada, skijalište, regionalna jela), VAN (more, otoci,
  picigin, makija, kajkavski, Domovinski rat …) + nove teme (SR: roštilj, zimnica, Badnji dan, epska poezija, pite; BA: sevdalinka, stećci, Bajram, kahva …).
- **sr-RS ed_03: 155 pitanja `nac:RS`, 3.914 odgovora** (`GG.PP.RSnn`); **bs-BA ed_03: 137 pitanja `nac:BA`, 2.580 odgovora** (`GG.PP.BAnn`)
  (`Done/20261214190000_nac_rs_ed03_01–06.sql`, `…_nac_ba_ed03_01–06.sql`).
- Pregled: duplikati iz predloška van; BA bez registracija (od 1998. nema oznaka gradova), kanton → entitet / kanton / distrikt (cijela BiH), bez Smail-age Čengića;
  SR bez Kosova i Dejtona; jedan Sonnet izlaz (SR 2) odbačen i ponovljen strože; u sumnjivim pitanjima novi odgovori poznatosti 1 van; primjeri iz pitanja dodani.
- Vrijeme: Haiku 12 agenata ≈ 2–4,5 min, Sonnet 13 agenata ≈ 3–8 min (paralelno); pregled i upis ≈ 20 min po paru zemalja.
- Otvoreno: stara `nac:RS` / `nac:BA` pitanja u ed_02 (po 12) – provjeriti koja su stvarno domaća (kao HR: 6 od 12); dalje odobrenje → izdanje → igra (izvori 02 + 03).
- **DE i AT (14. 12.) ✅ U BAZI:** de-DE ed_03 **151 pitanje, 5.416 odgovora** (`GG.PP.DEnn`); de-AT ed_03 **142 pitanja, 3.374 odgovora** (`GG.PP.ATnn`)
  (`Done/20261214190000_nac_de_ed03_01–08.sql`, `…_nac_at_ed03_01–06.sql`). Nove teme DE: Biersorten, Karnevalsruf, DDR-Begriffe, Schlager, Ostprodukte,
  Comedians; AT: Skigebiete, Mehlspeisen, Kaffeehaus, Skirennläufer. AT granice 1. dijela prevedene s hrvatskog (Claude). GB: pitanja gotova (143), Sonnet u radu.
- **GB, CH, US, AU (14. 12.) ✅ U BAZI:** en-GB 143 / 6.248; **de-CH 133 pitanja × chd + chf + chi** (3.296 odgovora po jeziku; prijevod Haiku agenti,
  `predlozak/prijevod.mjs`; pitanja bez veze s jednim jezikom, odgovori iz svih dijelova zemlje); en-US 140 / 7.554; en-AU 133 / 4.258.
  Sljedeće: CA (cae + caf, model CH), FR, IT, SI, MK, XK.
- **CA, FR, IT, SI, MK, XK (14. 12.) ✅ U BAZI:** en-CA 124 / 3.552 (cae + caf U BAZI, `Done/20261214230000_nac_ca_ed03_caf_*.sql`); fr-FR 141 / 6.596; it-IT 141 / 5.742;
  sl-SI 136 / 2.275; mk-MK 91 / 1.170; sq-XK 73 / 792 (`Done/20261214190000_nac_{ca,fr,it,si,mk,xk}_ed03_*.sql`).
  MK / XK manji: Haiku ispustio teme bez sigurnih činjenica (Eurovizija, SP …); MK pitanja 75–103 prepisana na makedonski (Haiku miješao srpski);
  XK bez pitanja o oznakama tablica (Kosovo ima brojčane oznake 01–07), dodani predsjednici / premijeri, pisci, olimpijske medalje.
  KRIVO prihvaćeni samo očiti (Épiphanie, Am stram gram, Cabot). `norm()` ispravljen za ćirilicu.

### Izvedeno 87-12 IR pitanja za 9 regija (14. 12. 2026) ✅ U BAZI (bez odobrenja)
Kresimir: „IR pitanja – može u Haiku Batch“. Alat `B_App/_tmp/ir_regije/regija.py` (sve regije; DACH pitanja kao osnova: opća → nova lista,
prilagođena → regiji, uz Ex-Yu primjer; VAN → nova pitanja). Sastavljanje Haiku Batch (1,10 $), pregled 9 Sonnet agenata + Claude, prijevod Haiku Batch (1,18 $).

| Izvor | IR | Pitanja | Odgovora | Jezici | Blok šifri |
|---|---|---|---|---|---|
| en-BRIT | IR-BRIT | 173 | 4.368 | en | 100+ |
| fr-FRMC | IR-FR | 177 | 3.339 | fr, chf (kopija) | 115+ |
| it-APEN | IR-APEN | 162 | 2.871 | it, chi (kopija), mt, en | 130+ |
| es-IBER | IR-IBER | 154 | 3.190 | es, pt, en (ca kasnije) | 145+ |
| pl-V4 | IR-V4 | 167 | 3.052 | pl, cs, sk, hu | 160+ |
| sv-NORD | IR-NORD | 170 | 3.699 | sv, nb, da, fi, is, et, lv, lt | 175+ |
| ro-JIE | IR-JIE | 171 | 3.518 | ro, bg, el, sq | 190+ |
| nl-BENELUX | IR-BENELUX | 174 | 3.392 | nl, fr, de (lb kasnije) | 205+ |
| uk-ISTOK | IR-ISTOK | 161 | 2.619 | uk, ka, hy, az | 220+ |

Opća pitanja (ista kao DACH) zadržavaju šifre DACH-a (70+). IR-EXYU dobio dodatne jezike sl, mk, sq. Simplon čeka dogovor (zemlje dijaspore, jezici).
Otvoreno (Kresimir): odobrenje (Editor) → izdanje → igre na IR kartama kad karte budu gotove.

### Jezici az, hy, ka, ru (14. 12. 2026) ✅ U BAZI
Kresimir: „dodaj njih i dodaj i ruski“. `ui_sprachen` + `jezici`; sučelje igre (1.654 ključa) i Erfolgi prevedeni (Sonnet agenti, provjera zamjena i množine),
u izborniku jezika. Alat `B_App/_tmp/ui_az_hy_ka_ru/`.
- **Simplon (14. 12.) ✅ U BAZI:** izvor `tr-SIMPLON` (IR-TR, naziv Simplon; TR + DE, FR, NL, AT, BE), 161 pitanje, 2.727 odgovora × tr, de, at (= de), fr, nl.
- **ca, lb (14. 12.) ✅:** jezici sučelja i sadržaja; IR Iberija + ca, Benelux + lb. **15. 12. (Kresimir): ca samo sučelje, sadržaj španjolski** – ca maknut iz IR-IBER i es-IBER. **O12:** Cipar, Rusija, Bjelorusija se ne nude nigdje; ruski jezik drugdje ok.

### IR liste produljene (14. 12. 2026) ✅ U BAZI
Kresimir: „pusti Soneta da produži odgovore što je više moguće za svaku IR ligu, unutar tokena iz pretplate, ne batch“; prijevod Haiku Batch.
Alat `B_App/_tmp/ir_produljenje/` (`upute.md`, 79 paketa po ≈ 28 pitanja → Sonnet agenti; `spoji.py pripremi | sql | prevedi [--fali] | prijevod_sql`;
`ciscenje.txt` – novi odgovori van; `krivo_prihvaceno.txt` – 55 postojećih odgovora isključeno).
12 IR liga: **2.015 pitanja, 113.742 aktivna odgovora** (prije ≈ 39.500; prosjek ≈ 20 → **≈ 56 po pitanju**), na svim jezicima regija.
Prijevod novih odgovora Haiku Batch ≈ 1,92 $. Sljedeće (Kresimir): Gemini / ChatGPT prolaz prije objave (lista se kod objave zaključava).

### Nacionalna pitanja još 17 zemalja (14. 12. 2026) ✅ U BAZI (bez odobrenja)
BG, CZ, DK, GR, ES, FI, HU, IS, NO, NL, PL, PT, RO, SK, SE, TR, UA (izvori su postojali). Haiku Batch prilagodba HR predloška + nova pitanja
(`predlozak/nac_batch.py`, effort low – high je potrošio max_tokens na razmišljanje), zatim **Sonnet Batch** provjera + produljenje u jednom prolazu
(`son_batch.py`, `upute_sonnet.md`; VAN samo duplikat / zatvoren skup / nije nacionalno, KRIVO bez „neprovjereno / nejasno“), 45 pitanja s hrvatskog
prevedeno. **2.897 pitanja, ≈ 83.800 odgovora** (≈ 29 po pitanju). Trošak iz API kredita ≈ 1,2 $ (Haiku) + ≈ 10 $ (Sonnet).
Ed_03 sada za 32 zemlje. Otvoreno: 13 zemalja bez izvora (IE, BE, LU, EE, LV, LT, AL, MD, ME, MT, GE, AM, AZ).

### Nacionalna pitanja još 13 zemalja (14. 12. 2026) ✅ U BAZI (bez odobrenja)
Kresimir: „dodaj izvor za tih 13 zemalja i isti postupak na batch api“. Izvori (`zielgruppen`): en-IE, nl-BE (+ fr, de), lb-LU (+ fr, de), et-EE, lv-LV,
lt-LT, sq-AL, ro-MD, sr-ME, en-MT (+ mt), ka-GE, hy-AM, az-AZ. Haiku Batch (0,24 $) → Sonnet Batch provjera + produljenje (≈ 4 $) → `popravi_jezik.py`
(hrvatski ostaci u LV, LT, MD, AZ – izravni Haiku) → `bauen.mjs final | sql`. **1.919 pitanja, 32.385 odgovora.** Prijevodi BE/LU fr+de, MT mt
(`prijevod_batch.py` + `prijevod.mjs`, Haiku Batch 0,15 $). **Ed_03 sada za 45 zemalja.** Otvoreno: odobrenje u Editoru (Kresimir).

### Duel za 27 jezika (14. 12. 2026) ✅ U BAZI (aktivno)
Kresimir: „pusti sve, kvalitetu provjeravamo kada bude gotovo, prilagodi upute“; provjera „što god hoćeš, ali samo s Haiku“.
Jezici bez duela: es, pt, nl, da, sv, nb, fi, is, ga, mt, lb, pl, cs, sk, hu, ro, bg, el, tr, uk, ru, et, lv, lt, az, hy, ka – duel na nacionalnoj
skupini jezika (es-ES, ga-IE, ru-RU …; `spieler_duell_jezik` bira skupinu po jeziku), šifre `<ISO>-<šifra en-GB>` (npr. NL-01.01.11-101).
Alat `B_App/_tmp/duel_jezici/`: `prevedi.py posalji [--ponovo] | preuzmi | spoji | sql`, `upute.md` (po jeziku: varijanta, pismo, egzonimi;
`?` za igre engleskih riječi i usko britansko znanje), `provjera.py auto | natrag | usporedi | puna | puna_primijeni`.
- Izvor en-GB ed_02: 13.160 pitanja (bez `laender:GB` geografije).
- Haiku Batch prijevod 23,87 $ + nadopuna nedostajućih 1,35 $.
- Provjera 1 (automatska: pismo, engleski ostaci, brojevi/godine, prazni/dvostruki odgovori) – izbačeno 0–3 %.
- Provjera 2 (uzorak 100/jezik, povratni prijevod + usporedba): 0–2 % cs, es, ro, ru, sk, uk, da, et, fi, is, nl, pl, pt, sv; 3–5 % el, hu, az, bg, tr, hy, lv;
  6–8 % nb, lt, mt; 13–19 % ka, lb, ga (dio lažnih).
- Provjera 3 (cijeli set, dvojezično, Haiku 4,22 $): izbačeno 1,3–7,5 % (`provjera/puna_<j>.tsv`).
- **Ukupno 315.588 pitanja** (10.668 ka … 12.196 nl), trošak ≈ 29,5 $.
Otvoreno: varijante (es-AR/CL/CO/MX/PE/VE, pt-BR, fr-BE) bez vlastitog duela – kopija ili pad na osnovni jezik kad dobiju igru; katalonski nema skupinu.

### Duel ed_03 iz 152 zajednička pitanja (15. 12. 2026) ✅ U BAZI (aktivno, svih 42 skupine)
Kresimir: „povećati broj pitanja u duelu za sve jezike – prvo engleski iz odgovora 152 zajednička pitanja, zatim samo prevodimo; sve ide u duel ed_03“; samo Haiku u Batchu, jezik po jezik (prvo veliki, DACH, Ex-YU, Simplon).
Alat `B_App/_tmp/duel_152/`: `gen.py` (Haiku: po odgovoru liste s pv ≥ 2.000 pitanje s 4 odgovora – stil B trag / A pripadnost; cijela lista u ulazu da distraktor ne bude točan), `pr.py` (Haiku provjera + upis en-GB), `var.py` (us, au, cae – prilagodba), `tr.py` (prijevod + nadopuna + automatska + puna dvojezična Haiku provjera + upis; CH 1:1 chd/chf/chi).
- en-GB: 7.798 ciljeva → 7.041 → provjera → **6.985**; pilot 5 lista 123/150.
- 42 skupine, **274.309 pitanja** (5.892 ga … 6.985 en-GB); duel po skupini sada ≈ 16.000–20.500, Skretnica ≈ 16.600–18.800.
- Trošak ≈ 27 $ (en 0,9 · varijante 1,15 · de 0,6 · 17 jezika 9,5 · 22 jezika 13,3). Izdanje ed_03 u `duell_izdanje_status` po skupini (admin može isključiti).

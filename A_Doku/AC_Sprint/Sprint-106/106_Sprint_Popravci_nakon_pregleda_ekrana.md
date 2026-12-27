# Sprint 106 – popravci nakon pregleda ekrana (26.–27. 12. 2026)

Stanje (27. 12. 2026): **svih 17 podsprintova izvedeno u kodu, SQL izveden u bazi. Čeka objavu (Krešimir) i probu u pregledniku** – popis je u odjeljku „Izvedba (27. 12. 2026)“. Sva pitanja P1–P13 odgovorena su 27. 12. (odluke su upisane u podsprintove i u popis pitanja na kraju).
Polazište: [IZVJESTAJ.md](../Pregled-ekrana-2026-12-26/IZVJESTAJ.md) (pregled na `test.wieweit.com`, mobilno 375 px i široko 1440 px). Slike su u mapi `../Pregled-ekrana-2026-12-26/`; broj slike = početak naziva datoteke.
Dio pregleda s računom i probom (pet probnih računa, lige, dueli na osam jezika) obavljen je 27. 12. – njegovi nalazi su 106-01 i 106-08 … 106-11.
**Brojevi podsprintova = redoslijed izvedbe** (prenumerirano 27. 12. na Krešimirov zahtjev, drugi put nakon odgovora na pitanja). Brojevi iz prve verzije dokumenta → današnji broj: 09 → 01, 01 → 02, 02 → 03, 03 → 04, 14 → 06, 05 → 07, 11 → 08, 10 → 09, 12 → 10, 13 → 11, 06 → 12, 07 → 15, 04 → 16, 08 → 17. Novi iz odluka o pitanjima: 106-05 (P3), 106-13 (P12), 106-14 (P2).

## Problem

Igra se svugdje otvara i vožnja radi do kraja. Greške su u prikazu (uski zaslon, nazivi zemalja i jezika, karta vožnje, tri ikone) i u brzini prvog otvaranja (Edge funkcija `fahrt`).
**Jedina blokada (27. 12.):** klasični duel se ne može pokrenuti ni na jednom jeziku (106-01). Lige i Skretnica rade na svim pregledanim jezicima.

## Podsprintovi

| # | Što | Gdje | Slika |
|---|---|---|---|
| 106-01 | **Klasični duel ne kreće** – „Los geht's“ nakon 8 s vraća grešku 500 (blokada) | SQL `duell_frei`, `duell_themen_waehlen`, indeksi `duell_fragen` | 98, 99, 110 |
| 106-02 | Popisi zemalja i jezika stanu na uski zaslon | `web/app/globals.css` | 01, 19 |
| 106-03 | Nazivi zemalja i jezika: nikad kod, nikad krivi jezik | `web/lib/texte.ts`, `web/lib/liga.ts`, `web/components/lernen/`, `worker/src/texte.ts` | 01, 19, 41, 42 |
| 106-04 | Zastava odgovara zemlji, ne jeziku (MD, ME, XK, IE, BE) | `web/components/SpielZnak.tsx`, `Willkommen.tsx`, `web/lib/liga.ts`, `worker/src/seiten.ts` | 01, 42, 65, 66 |
| 106-05 | Ulaz u igru: najprije izbor zemlje; igrač bira nacionalnu ligu, IR i KO se dodjeljuju same (P3) | `web/app/page.tsx`, `web/components/Willkommen.tsx`, `web/lib/server.ts`, Fahrgast → Meine Spiele | 01, 39, 40 |
| 106-06 | Edge funkcija `fahrt`: brzi put bez vožnje, geometrija jedne karte, predmemorija po verziji | `supabase/functions/fahrt/index.ts`, `web/lib/server.ts`, `web/components/spiel/Partie.tsx` | 24, 36, 48, 49, 170 |
| 106-07 | Brzina: `fahrt` pri otvaranju, Statistik, prvi odgovor | `web/components/Spiel.tsx`, `web/lib/server.ts`, Edge `fahrt`, SQL `meine_favoriten` | 24, 36, 48, 49 |
| 106-08 | Prijava i proba: „Bitte zuerst anmelden“ nakon prijave, „noch 8 Tage“, prazan `?sprache=` | `web/components/Abo.tsx`, `FahrgastKarten.tsx` | 69, 73, 75 |
| 106-09 | Duel i Skretnica: ocjena 1000 na pregledu, zvjezdica u odgovoru, množina, suvišni zahtjevi | duel u `web/components/`, tekstovi sučelja, podaci Skretnice | 102, 112, 120, 138, 144 |
| 106-10 | Lige: sitnice (nadimak, potvrde, četiri kartice, datum) | `web/components/Ligen.tsx` | 77, 78, 84, 91, 95, 133 |
| 106-11 | Proba ostaje na 3 lige; tekst ponude i poruka granice to moraju reći (P7) | tekstovi sučelja (admin) | 85 |
| 106-12 | Vožnja: svugdje isti naziv mjesta dolaska (P1); natpisi kolodvora na karti se ne preklapaju | `web/lib/felder.ts`, `web/lib/netz.ts`, `web/components/spiel/Tagesbilanz.tsx`, `Partie.tsx`, `Fahrtenbuch.tsx`, `Ligen.tsx`, `SpielerKarte.tsx` | 05, 07, 08, 10, 12, 46, 166 |
| 106-13 | Postotak osvojene karte: po površini, svugdje isti broj; Überblick 0 % je greška (P12) | funkcija statistike u bazi, tekstovi sučelja (admin) | 155, 157, 168 |
| 106-14 | Broj dana igre se igraču ne prikazuje nigdje (P2) | `web/components/Spiel.tsx`, `spiel/Partie.tsx`, `spiel/Tagesbilanz.tsx`, `Statistik.tsx`, `worker/src/seiten.ts`, `bahnhof.ts`, tekstovi sučelja | 26, 155 |
| 106-15 | Čarobnjaci: Fahrgast i Weiche; jedan čarobnjak odjednom, oblačić ❓ samo jednom, ukras ne prelazi preko teksta (P6) | `web/components/Vodic.tsx`, ukrasne animacije naslovnice | 43, 45, 50, 163 |
| 106-16 | Tri ikone Erfolga bez datoteke | sadržaj Erfolga (admin) ili `web/public/erfolge/` | 28, 56 |
| 106-17 | Sitnice u igri i na stranicama Workera | vidi opis | 15, 34, 33, 40, 47, 54 |

Redoslijed izvedbe je redoslijed brojeva: 106-01 (blokada) → 106-02 … 106-04 (isti ekrani: zemlje, jezici, zastave) → 106-05 (ulaz u igru, isti izbor zemlje) → 106-06, 106-07 (brzina; 106-06 korak a rješava najveći dio 106-07) → 106-08 … 106-11 (račun, proba, duel, lige) → 106-12 … 106-14 (vožnja i bilanca: naziv mjesta, postotak karte, broj dana) → 106-15 … 106-17 (čarobnjaci, ikone, sitnice). Nakon svakog podsprinta stati i javiti; bez objave i pusha.

---

### 106-01 – klasični duel ne kreće: „Los geht's“ nakon 8 s vraća grešku (BLOKADA)

**Greška:** Duell → „Duell starten“ → „Klassisch ▶“ → tri teme → „Los geht's“: 8 s se ne događa ništa, zatim poruka „Etwas ist schiefgelaufen.“ (en „Something went wrong.“, tr „Bir şeyler ters gitti.“). RPC `duell_themen_waehlen` traje 8,07–8,19 s i vraća HTTP 500. Ponovljeno dvaput na njemačkom te po jednom na engleskom i turskom, na dva računa – ne ovisi o jeziku ni o izabranim temama. Fahrschein je potrošen; duel ostaje „Gegner wird gesucht · Du bist dran · Runde 1“ i može se još samo prebaciti na Skretnicu. Skretnica tu funkciju ne zove i radi.
**Uzrok (pročitano iz baze, samo čitanje):** `duell_themen_waehlen(p_duell, p_themen)` za svaku od tri teme i do tri razine zove `duell_frei(p_duell, tema, razina)`. `duell_frei` spaja `duell_fragen f` s CTE-om duela preko `duell_quelle_jezik(f.zielgruppe) = d.dj` i filtrira `coalesce(f.thema, f.bereich) = p_bereich`. Plan istovjetnog upita (EXPLAIN ANALYZE): **Seq Scan na `duell_fragen`, 1.106.003 odbačena retka, 1,76 s po pozivu.** Indeks `duell_fragen_jezik_idx` koristi se samo kad je jezik konstanta (tada 20 ms); izraz `coalesce(thema, bereich)` nema indeks. Tri teme × razine + upis prelaze granicu naredbe od 8 s.
**Datoteke:** SQL funkcije `duell_frei` i `duell_themen_waehlen` (`duell_themen_waehlen` je u `supabase/migrations/Done/20261215120000_91_02_duel_red_cekanja.sql`; važeću `duell_frei` pročitati iz baze s `pg_get_functiondef`), tablica `duell_fragen` i njezini indeksi; u igri poruka greške i stanje duela nakon neuspjeha.
**Prijedlog (nova migracija, izvodi se uz Krešimirovo odobrenje):**
1. U `duell_frei` jezik duela najprije spremiti u varijablu i filtrirati tom vrijednošću – plan tada koristi indeks.
2. Indeks na (jezik izvora, `coalesce(thema, bereich)`, razina), ako prvi korak nije dovoljan.
3. Ako biranje tema ne uspije, Fahrschein se vraća ili se nudi ponovni pokušaj – ne duel koji visi.
**Slike:** `98_duell_tri-teme_mobilno.png`, `99_duell_los-gehts_greska-500_mobilno.png`, `110_en_duel_classic_greska-500_mobilno.png`.
**Gotovo znači:** „Los geht's“ ispod 1 s na de, en, tr, sr, mk, es, fr, it; klasični duel odigran do kraja između dva računa (sve tri runde, rezultat, ocjena); EXPLAIN bez Seq Scana na `duell_fragen`; neuspjeh ne troši Fahrschein.

**Izvedba (27. 12.):** napisana migracija `supabase/migrations/20261227100000_106_01_duell_frei_brzo.sql` (**izvedena 27. 12.**, u `Done/`; uz nju `20261227101000_106_01_duell_pos.sql`). Mijenja se samo jedan uvjet u `duell_frei`: jezik duela je podupit, pa se koristi postojeći `duell_fragen_jezik_idx`. Novi indeks (korak 2) nije potreban.
- Mjereno samo čitanjem, tijelo nove funkcije na tri stvarna duela: 21, 29 i 183 ms (prije 1,76 s), bez Seq Scana na `duell_fragen`. Pojednostavljen upit: de 111, tr 11, es 151, mk 9 ms.
- Popis tema (`duell_themen`, zove se jednom) mjeren je 626 ms uz dio podataka s diska; nije mijenjan.
- Korak 3 bez izmjene koda: pogreška poništava cijelu transakciju, duel ostaje na izboru tema i izbor se može ponoviti (pročitano u kodu, nije isprobano).
- Proba klasičnog duela u poništenoj transakciji prošla je do kraja.
- **Ostaje:** isprobati „Los geht's“ na osam jezika i odigrati klasični duel do kraja s dva računa.

### 106-02 – popisi zemalja i jezika stanu na uski zaslon

**Greška:** na 375 px prozor dobrodošlice (izbor zemlje) širok je 399 px, desni rub je na 415 px – desni stupac je odrezan. Isto u uvodu Lernena (izbor materinjeg jezika): stupci 179 + 163 px u okviru od 326 px.
**Uzrok:** `web/app/globals.css:847` – za zaslon ≤ 380 px `.willkommen-liste { grid-template-columns: 1fr 1fr; }`. `1fr` se ne smanjuje ispod najdulje riječi; treba `minmax(0, 1fr)` i prijelom dugog naziva.
**Datoteke:** `web/app/globals.css:842–847`; koriste `web/components/Willkommen.tsx:104,118` i `web/components/lernen/LernenUvod.tsx:69,79`.
**Slike:** `01_dobrodoslica_izbor-zemlje_mobilno.png`, `19_lernen_izbor-jezika_mobilno.png`.
**Gotovo znači:** na 320, 360 i 375 px prozor je unutar zaslona, oba stupca cijela, dugi nazivi („Bosnien und Herzegowina“, „Republik Moldau“) prelomljeni, bez vodoravnog pomicanja.

### 106-03 – nazivi zemalja i jezika: nikad kod, nikad krivi jezik

**Greške:**
1. Dobrodošlica: Armenija, Azerbajdžan i Gruzija pišu se „AM“, „AZ“, „GE“. Kartica zemlje na `/am/` piše „AM“ (slika 41).
2. Lernen (uvod i oba izbornika jezika na pregledu): goli kodovi `at, chd, chf, us, au, cae, caf, bef, brp, mxs, ars, ves`; krivi nazivi: `chi` → „中文“ (uz 🇨🇭), Čile → „Sanskrit“, Kolumbija → „Korsisch“, Peru → „فارسی“.
3. Lernen: dio naziva njemački (Kroatisch, Englisch, Irisch, Isländisch, Mazedonisch, Maltesisch, Latein, Albanisch, Armenisch, Georgisch, Luxemburgisch), dio izvorni (français, српски, български).
4. Izbornik ▾ „Alle Länder“ u zaglavlju: Albanien, Armenien, Aserbaidschan, Bosnien und Herzegowina, Georgien, Nordmazedonien, Kosovo njemački, ostalo izvorno (Česko, Danmark, Eesti …).
5. Worker: popis jezika pravnih stranica dijelom engleski (Irish, Armenian, Icelandic, Georgian, Macedonian, Maltese); čipovi na `/de/reisen/` „Macedonian (North Macedonia)“, „Albanian (Albania)“, a „Deutsch (Deutschland)“, „British English“, „hrvatski“ i „srpski“ dvaput.
6. (27. 12.) Duell na makedonskoj igri: „Дуел: 🇲🇰 **Mazedonisch (Nordmazedonien)**“ – njemački naziv jezika u makedonskom sučelju (slike 130, 135). Na španjolskom, francuskom i talijanskom naziv je na jeziku sučelja („español de España“, „français (France)“, „italiano (Italia)“).
7. (27. 12.) Liga u makedonskom sučelju: datum u njemačkom obliku „So., 27.12.“ (slika 133); španjolski „dom, 27/12“ i francuski „dim. 27/12“ su u redu.
8. (27. 12.) Fahrgast → Profil → „Ändern“ → „Land“: u popisu su kodovi AM, AZ, GE; popis ima 42 stavke i nema HR, RS, GB – provjeriti odakle se popis puni.

**Uzrok:** naziv daje `Intl.DisplayNames`. Kad preglednik (ili Worker) nema podatke za taj jezik, vraća kod ili engleski naziv. U Lernenu se interne oznake skupina (`chi`, `cl…`, `co…`, `pe…`) šalju kao da su ISO kodovi jezika, pa `chi` postaje kineski, a oznaka Čilea sanskrt.
**Pravilo koje se krši:** izbornici jezika i zemlje uvijek izvorni naziv (Ελλάδα, Hrvatska); bez sadržaja se ne pokazuje zamjena.
**Datoteke:** `web/lib/texte.ts:294–341` (`sprachName`, `sprachNameIn`, `sprachKurzName`, tablica `NAZIV`); `web/lib/liga.ts:306–311` (`landName`); `web/components/lernen/LernenUvod.tsx` (`name()`, `SPRACH_NAME` iz `./konstanten`) i izbornici jezika u pregledu Lernena; `web/components/Teile.tsx:126` (izbornik `spiele-menue`); `worker/src/texte.ts:130–151`.
**Prijedlog:** naziv zemlje i jezika iz baze (već postoje nazivi igara i skupina po jeziku), `Intl` samo kao rezerva; oznaka skupine se prije prikaza prevodi u jezik + zemlju (npr. `chi` = italiano, Svizzera). Odluku o izvoru naziva donosi Krešimir.
**Slike:** 01, 19, 20, 41, 42, 26, 30.
**Gotovo znači:** u dobrodošlici, izborniku „Alle Länder“, Lernenu, pravnim stranicama i na Reisen nema nijednog koda ni naziva na krivom jeziku; svaka stavka je na svom jeziku; nema dvostrukih čipova na Reisen. Provjera na svih 39 zemalja i svim jezicima Lernena, u Chromeu i Safariju.

### 106-04 – zastava mora odgovarati zemlji, ne jeziku

Nalaz Krešimira 26. 12.: „moldavija je dobila rumunjsku zastavu i crna gora srpsku. jezične postavke ostavi ali zastave moraju odgovarati.“ **Izbornik jezika i jezične postavke ostaju kakvi jesu – mijenja se samo zastava uz zemlju / igru.**

**Greška:** zastava nacionalne igre slaže se iz jezika igre (`sprache`), a ne iz zemlje. Zemlja koja koristi jezik druge zemlje dobije tuđu zastavu.

**Pogođene zemlje (svih pet u katalogu kojima se zemlja i jezik igre razlikuju):**

| Zemlja | Jezik igre | Pokazuje | Treba |
|---|---|---|---|
| Moldavija (`/md/`) | `ro-RO` | 🇷🇴 | 🇲🇩 |
| Crna Gora (`/me/`) | `sr-RS` | 🇷🇸 | 🇲🇪 |
| Kosovo (`/xk/`) | `sq-AL` | 🇦🇱 | 🇽🇰 |
| Irska (`/ie/`) | `en-GB` | 🇬🇧 | 🇮🇪 |
| Belgija (`/be/`) | `nl-NL` | 🇳🇱 | 🇧🇪 |

U redu su: Austrija (`de-AT` → 🇦🇹), Švicarska (`de-CH` → 🇨🇭) i ostale 32 zemlje (jezik igre nosi oznaku iste zemlje). Luksemburg, Cipar, Malta i Island nemaju nacionalnu igru u katalogu – ako je dobiju s tuđim jezikom, imat će istu grešku.

**Gdje se vidi (svugdje gdje stoji znak igre):** dobrodošlica – izbor zemlje (slika 01); zaglavlje – treća zastavica (slike 65, 66); kartica „Land“ na naslovnici (65, 66); izbornik ▾ „Alle Länder“ (42); Fahrgast → Meine Spiele; zaglavlje stranica Workera (Reisen, kolodvor, pravne stranice). Lige (pregledano 27. 12.): u tablici lige, na kartici člana, u popisu suigrača i na popisu duela nema zastava – odande nema dopune.

**Mjesto u kodu:**
- `web/components/SpielZnak.tsx:10` – `flagge(s.sprache)`; zajednički znak igre za zaglavlje, kartice, izbornik i Fahrgast. Zemlja igre već postoji: `zemljaIgre(s)` u `web/lib/liga.ts:278` (`s.land ?? s.karta`).
- `web/components/Willkommen.tsx:95` – `flagge(ui ?? s.sprache)` u izboru zemlje.
- `web/lib/liga.ts:427` – `flagge(sprache)` prima jezik i uzima drugi dio oznake (`ro-RO` → RO).
- `worker/src/seiten.ts:143` – ugrađena skripta zaglavlja Workera: zastava iz `x.s` (jezik), osim za kontinent.

**Ne dirati:** `SprachKnopf.tsx` (izbornik jezika sučelja), redak „Duell: 🇩🇪 Deutsch“ i parovi jezika u Lernenu – to su zastave jezika i ostaju.
**Usput (odluka):** kartica na 375 px reže dugi naziv („Republica M…“, slika 66). UK je u popisu dok G2 nije uključen – ne dirati kodom.
**Slike:** `01_dobrodoslica_izbor-zemlje_mobilno.png`, `42_izbornik_Alle-Laender_mobilno.png`, `65_zastava_Crna-Gora-srpska_mobilno.png`, `66_zastava_Moldavija-rumunjska_mobilno.png`.
**Gotovo znači:** svih 39 nacionalnih igara pokazuje zastavu svoje zemlje na svim mjestima s popisa (igra i Worker); izbornik jezika pokazuje iste zastave kao prije; kontinent i IR znakovi nepromijenjeni.

### 106-05 – ulaz u igru: najprije izbor zemlje; igrač bira nacionalnu ligu, IR i KO se dodjeljuju same

**Odluka (P3, Krešimir 27. 12.):** „prvo i igrač bira uvijek i prvo nacionalnu ligu koja može imati jezične podvarijante. IR liga i KO liga se same izaberu. Ako ima više IR liga kojima jedna zemlja pripada, onda može biti izbor jedne od njih.“
**Danas:** `/` prebacuje na zapamćenu igru, a novog posjetitelja na prvu aktivnu igru po redoslijedu iz admina (`web/app/page.tsx:21`) – to je `/ir-dach/`. Prozor za izbor zemlje otvara se tek preko te igre; nakon izbora igra ide na `/de/`.
**Pravilo:**
1. Novi posjetitelj na `/` najprije dobije izbor zemlje (nacionalne lige). Nijedna igra se prije toga ne učitava i u adresi ne stoji igra koju nije birao.
2. Ako nacionalna liga ima jezične podvarijante (Švicarska chd / chf / chi, Kanada cae / caf …), izbor jezika dolazi odmah nakon zemlje.
3. KO liga (kontinent) i IR liga dodjeljuju se same prema zemlji.
4. Ako zemlja pripada u više IR liga, igrač bira jednu od njih (pri prvom dolasku i kasnije u Fahrgast → Meine Spiele). Primjer: Njemačka pripada u DACH i u Simplon (Simplon = Turska + zemlje zapadne Europe, za tursku dijasporu). Danas se IR liga mijenja i samim otvaranjem adrese (`/ir-tr/`: DACH → Simplon).
5. Poveznica na igru (P4, odlučeno 27. 12.): tko prihvati poveznicu na igru drugog jezika, dobiva sučelje na tom jeziku – ostaje kako jest.
6. IR liga kojoj igračeva nacionalna liga ne pripada igraču se ne prikazuje (P4a, odlučeno 27. 12.): ni preko poveznice, ni u izboru. Svaka zemlja ima barem jednu IR ligu. Izvedba (moje čitanje): adresa takve IR lige igraču otvara njegovu igru, a „Meine Spiele“ se ne mijenja; posjetitelj bez izabrane zemlje najprije bira zemlju (točka 1). Upitom provjeriti da svaka aktivna nacionalna igra pripada barem jednoj IR ligi.
**Prije izvedbe provjeriti što od toga već radi:** nakon izbora „Deutschland“ igrač već dobiva Europe / DACH / Deutschland; nije provjereno postoji li izbor kad zemlja ima više IR liga ni kako izgleda izbor podvarijante.
**Datoteke:** `web/app/page.tsx` (preusmjeravanje s `/`), `web/components/Willkommen.tsx` (izbor zemlje), `web/lib/server.ts` (`spieleSetzen`, `igraMerken`), Fahrgast → Meine Spiele (`web/components/Fahrgast.tsx`, `FahrgastKarten.tsx`), `worker/src/index.ts:126` („prva aktivna igra iz baze“ – isto pravilo na Workeru).
**Slike:** 01, 39, 40.
**Gotovo znači:** novi posjetitelj na `/` vidi izbor zemlje prije ijedne igre (u popisu zahtjeva nema `/ir-dach/`); nakon izbora ima nacionalnu, pripadnu IR i KO ligu; zemlja s više IR liga nudi izbor; adresa IR lige kojoj igračeva zemlja ne pripada ne otvara tu ligu i ne mijenja „Meine Spiele“; zemlja s podvarijantama nudi jezik; igrač koji se vraća ide ravno na svoju zadnju igru. Provjera: Njemačka (dvije IR lige: DACH i Simplon), Švicarska (podvarijante), Hrvatska, mobilno i široko.

### 106-06 – Edge funkcija `fahrt`: što radi na hladnom pozivu i kako je rasteretiti

Dopuna 27. 12. (Krešimir: „jesu li napisani sprintovi i za optimizaciju funkcije fahrt?“). 106-07 opisuje brzinu sa strane igre (koji ekran čeka `fahrt`); ovdje je sama funkcija. **Kod je pročitan, ništa nije mijenjano.** Iznutra nije mjereno – koliko od 1,9–2,6 s hladnog poziva otpada na pokretanje funkcije, a koliko na upite, pokazat će tek korak 0.

**Što funkcija radi pri svakom pozivu (`supabase/functions/fahrt/index.ts`):**

| Korak | Redak | Što učitava | Predmemorija |
|---|---|---|---|
| 1 | 1582, 70–80, 89–135 | `spiel_regeln` (55 redaka, 58 kB), `igre`, `zielgruppen`, `jezici` i **`karta_geometrie` svih karata: 57 karata, mreža 611 kB + polja 891 kB = oko 1,5 MB** (izmjereno 27. 12., samo čitanje); zatim `feldMap` i skup kolodvora za svih 57 karata | 60 s, po instanci |
| 2 | 1586, 217 | provjera tokena (`getClaims`) | u biblioteci |
| 3 | 1591, 152 | RPC `ist_tester` | 60 s po igraču |
| 4 | 888, 413, 240 | dan igre: `daily_offers` + `daily_offer_content.full_day` (sva pitanja i svi odgovori dana) | 5 min po igri i datumu |
| 5 | 270 | `answer_rules` (409 redaka, bez filtra po igri) + `answer_reviews` dana | 60 s |
| 6 | 432–447 | samo kontinent (KO): RPC `tag_fragen_izvor` – pitanja dana na jeziku igrača | 5 min |
| 7 | 889, 775 | `journeys` – ima li igrač vožnju tog dana | – |
| 8 | 892, 1078 | ako vožnja postoji: RPC `claim_recalc_jobs` (uvijek, i kad red ne čeka) | – |
| 9 | 728–758 | ako vožnja postoji: `journey_answers`, `answer_entries`, `answer_daily_stats` | 2 min |

Koraci 1 → 2 → 3 → 4/5 → 7 idu jedan za drugim, ne usporedno.

**Nalazi iz koda:**
1. **Igrač koji danas još nije vozio** (najčešće otvaranje) dobije odgovor `{ fahrt: null }`. Za to treba samo token i jedan upit u `journeys`, a funkcija prije toga učita korake 1–6: 1,5 MB geometrije, sva pravila, cijeli sadržaj dana i (KO) prijevod pitanja.
2. **Geometrija svih 57 karata** učitava se za svaki poziv na hladnoj instanci i ponovno svakih 60 s, iako poziv treba jednu kartu (`hinKontext`, redak 513). Uz 55 igara i malo igrača predmemorija od 60 s gotovo nikad ne pogodi.
3. **KO je najsporiji** (`/ko-eu/` 2,9–3,5 s) jer jedini ima korak 6.
4. **Udjeli odgovora (`anteilLaden`, redak 353):** `fahrtAntwort` (747–758) zove ga usporedno za svaki odgovor svih pitanja. Dok predmemorija nije napunjena, svaki poziv šalje vlastiti isti upit u `answer_daily_stats` – prema kodu onoliko upita koliko dan ima odgovora. Vidi se tek kod igrača s vožnjom (bilanca, Fahrtenbuch). Potvrditi u zapisima funkcije.
5. **Prvi odgovor = dva poziva** (106-07, točka 4): pregled upisa 0,4 s nakon zadnjeg slova (`web/components/spiel/Partie.tsx:794`) i „Senden“ (`:737`) šalju isti `antwort`. Mjereno 746 + 370 ms.
6. **Jedna funkcija nosi i admin poslove** (rute, objava mreže, zavičaj, testni podaci, preračun, cron; uvozi u recima 46–58). Veći paket = dulje pokretanje. Nije mjereno.
7. Igra zove `fahrt` pri svakom otvaranju dana (`Partie.tsx:435`) i pri povratku u prvi plan na ekranu rezultata (`:481`); poziv ide kroz `rufen` (`web/lib/server.ts:232–243`, `serverFahrt` `:324`).

**Prijedlog (redom; nakon svakog koraka mjeriti i stati):**

| # | Što | Gdje | Gotovo znači |
|---|---|---|---|
| 0 | Mjerenje iznutra: funkcija u zapis piše trajanje po koraku (osnovni podaci, token, dan, dopune, vožnja) i je li instanca hladna. Bez promjene ponašanja | `index.ts` (`Deno.serve`) | za deset hladnih poziva poznato koliko je pokretanje, koliko upiti; brojke upisane ovdje |
| a | Brzi put „nema vožnje“: igra najprije pita bazu (RPC s `auth.uid()`, vraća samo da / ne za igru i datum); `fahrt` se zove tek kad vožnja postoji ili kad se predaje. Stariji datumi (Fahrtenbuch) ostaju kako jesu zbog provjere prava. Odlučeno 27. 12. (P13): izravno iz baze | nova migracija (RPC), `web/lib/server.ts`, `Partie.tsx:435` | na Heute prije vožnje, Duellu, Lernenu, Statistiku i Fahrgastu nema nijednog zahtjeva `functions/v1/fahrt`; igrač s vožnjom vidi isto što i danas |
| b | Geometrija samo karte iz zahtjeva (`.eq("karta", …)`), predmemorija po karti; `istStation` (redak 144, samo radnja `profil`) dobiva vlastiti upit | `index.ts:89–135, 62–68, 144` | osnovni upit za nacionalnu igru vraća jednu kartu, ne 57 |
| c | Predmemorija po verziji umjesto po 60 s: jednom u minuti čita se `inhalt_verzija_lesen()` (mali upit), teški podaci se ponovno učitavaju samo kad se verzija promijeni. Provjeriti koje područje pokriva `igre` i `spiel_regeln` (okidači u `20261210290000_sprint78_00b_inhalt_verzija.sql`); pravilo „promjena vidljiva za ≤ 60 s“ ostaje | `index.ts:69–80, 86–135` | bez promjene u adminu topla instanca ne čita geometriju ni pravila ponovno |
| d | Usporedno umjesto redom: token, tijelo zahtjeva, `ist_tester` i osnovni podaci zajedno; u `aktionFahrt` upit u `journeys` usporedno s danom | `index.ts:1582–1591, 886–902` | isti odgovori, kraći zbroj (brojka iz koraka 0) |
| e | `anteilLaden`: jedan upit po danu – u predmemoriju ide obećanje (ili se udjeli učitaju prije petlje) | `index.ts:353–386, 747–758` | pri otvaranju bilance jedan upit u `answer_daily_stats` |
| f | `claim_recalc_jobs` samo kad vožnja ima posao u redu (red danas ima 2 retka) | `index.ts:892, 1078` | otvaranje vožnje bez posla ne zove RPC |
| g | Pregled upisa i „Senden“: ako je tekst isti kao u zadnjem pregledu, koristi se već primljeni odgovor | `Partie.tsx:728–804` | jedan `antwort` po poslanom odgovoru kad se tekst nije promijenio |
| h | Samo ako korak 0 pokaže da je pokretanje glavni dio: admin radnje u posebnu funkciju ili učitavanje modula tek kad zatreba (`testdaten.ts`, `orte.ts`, `heimat.ts`, `trassen.ts`, `karta.ts`, `paddle.ts`) | `supabase/functions/` | pokretanje kraće za izmjereni iznos; admin radnje rade kao prije |

Držanje funkcije toplom zakazanim pozivom ostaje zadnja mogućnost (106-07, točka 2): stalni trošak, a ne pomaže kad platforma pokrene drugu instancu.

**Ne mijenjati:** bodovanje i prepoznavanje (`_shared/lib/` je kopija `web/lib/`), što se sprema (`complete_hin`), pravilo da rješenje ne ide u preglednik prije odgovora – RPC iz koraka a vraća samo postoji li vožnja.
**Datoteke:** `supabase/functions/fahrt/index.ts`, `web/lib/server.ts:232–243, 324`, `web/components/spiel/Partie.tsx:429–469, 728–804`, nova migracija za korak a.
**Objava:** `npm run supabase:sync` samo ako se dira `web/lib/`; funkciju i igru objavljuje Krešimir, redoslijed: SQL → funkcija → igra.
**Gotovo znači:** otvaranje bilo kojeg ekrana bez današnje vožnje ne čeka Edge funkciju; prvi `antwort` hladno ispod 1 s, toplo ispod 0,3 s; `/ko-eu/` hladno ispod 2 s; vožnja odvožena prije i poslije izmjene daje isti rezultat (km, postotak, vozila); mjerenja prije / poslije upisana u ovaj dokument.

### 106-07 – brzina: `fahrt` pri otvaranju, Statistik, prvi odgovor

**Mjereno (brza veza, hladno):**

| Ekran | Vrijeme | Najdulji zahtjev |
|---|---|---|
| `/ko-eu/` | 3,5 s | `fahrt` 2163 ms |
| Duell (`?ansicht=duell`) | 3,3 s | `fahrt` 2627 ms |
| `/de/` nakon izbora zemlje | 2,9 s | `verzija.json` 515 ms, `fahrt` 739 ms |
| Statistik | 2,7 s | `fahrt` 1977 ms, `meine_favoriten` 1713 ms, `duell_fahrtenbuch` 782 ms |
| `/cz/`, `/ir-jie/`, `/ua/`, `/be/` | 2,2–2,6 s | nijedan > 1 s (zbroj) |
| Lernen | 2,4 s; jednom „Lädt …“ > 3 s | `fahrt` 1860 ms |
| prvi odgovor u vožnji | 2,0 s | `fahrt` 1468 + 1126 ms |

Isti poziv kad je topao traje 0,1–0,6 s. Ostali ekrani 0,3–1,4 s.

**Sama funkcija (što učitava, gdje gubi vrijeme, koraci izmjene): 106-06.** Ovdje ostaje strana igre.
**Uzrok:** igra pri svakom otvaranju zove Edge funkciju `fahrt` (`serverFahrt`, `web/lib/server.ts:324`, čitanje današnje vožnje) – i na ekranima kojima vožnja ne treba (Duell, Lernen, Statistik, Freunde). Prvi poziv nakon stanke čeka pokretanje funkcije. Statistik uz to čeka `meine_favoriten`.
**Datoteke:** `web/components/Spiel.tsx` (učitavanje pri otvaranju), `web/lib/server.ts:232–266, 324`, `supabase/functions/fahrt/`, SQL funkcija `meine_favoriten`.
**Prijedlog (redom, svaki mjeriti):**
1. Ekrani koji ne prikazuju vožnju ne čekaju `fahrt` (prikaz odmah, vožnja se učita u pozadini).
2. Današnju vožnju čitati iz baze (RPC) umjesto kroz Edge funkciju, ili funkciju držati toplom (odluka Krešimira; zakazani poziv = stalni trošak).
3. `meine_favoriten`: plan upita i indeks; Statistik prikazati prije nego što favoriti stignu.
4. Prvi odgovor: dva poziva `fahrt` zaredom – to su pregled upisa i „Senden“ (razrada u 106-06, korak g).
5. `/cz/`, `/ir-jie/`, `/ua/`, `/be/`: popis zahtjeva pri otvaranju, naći što čini zbroj.
**Slike:** 24, 36, 48, 49.
**Gotovo znači:** svaki ekran iz tablice hladno ispod 2 s na brzoj vezi, pet mjerenja zaredom; zapis mjerenja u ovom dokumentu.

### 106-08 – prijava i proba

| # | Greška | Datoteka | Slika | Gotovo znači |
|---|---|---|---|---|
| a | Odmah nakon prijave kodom prozor Konto → „Abo“ piše „Bitte zuerst anmelden“ ispod „Angemeldet als …“, gumb u zaglavlju i dalje „Anmelden“; ispravno tek nakon ponovnog otvaranja stranice (ponovljeno na dva računa) | `web/components/Abo.tsx`, zaglavlje | 69 | stanje prijave vidljivo svugdje odmah nakon upisa koda |
| b | Kartica probe odmah nakon pokretanja piše „Probe · noch 8 Tage“ za probu od 7 dana (kasnije „noch 7 Tage“) | `web/components/FahrgastKarten.tsx:53` | 73, 74 | odmah nakon pokretanja „noch 7 Tage“ |
| c | Obavijest novom gostu vodi na `/terms/?sprache=` i `/privacy/?sprache=` (prazan parametar) | obavijest o uvjetima | 75 | parametar nosi jezik sučelja ili ga nema |
| d | Gumb „7 Tage gratis“ postoji samo na kartici u Fahrgastu; u prozoru Konto & Abo → Abo su samo cijene. **Odlučeno 27. 12. (P8): gumb na oba mjesta** | `FahrgastKarten.tsx:36–48, 73–77`, `Abo.tsx:87–91` | 72 | prozor Abo iznad cijena nudi „7 Tage gratis“ igraču koji probu još nije iskoristio; isti tekst i ista radnja kao na kartici u Fahrgastu; tko je probu iskoristio ili ima pretplatu, gumb ne vidi |

### 106-09 – duel i Skretnica: prikaz

Skretnica je odigrana do kraja između računa Proba4 i Proba5 na osam jezika (de, en, tr, sr, mk, es, fr, it): `weiche_starten` 244–504 ms, `weiche_zug` 52–294 ms, ponuda iz reda čekanja, prihvaćanje, rezultat i promjena ocjene rade.

| # | Greška | Slika | Gotovo znači |
|---|---|---|---|
| a | Ocjena na pregledu Duella uvijek piše „1000“, a u duelu i na rezultatu se mijenja (989, 1011, 1030 …); crta grafa se pomiče | 112, 116, 123, 129, 135, 141, 147 | **Odlučeno 27. 12. (P9): stvarna ocjena, 1000 je zaostala greška.** Pregled pokazuje istu ocjenu kao duel i rezultat, od prvog duela; ulazak na ljestvicu i dalje nakon deset duela. Pregled uzima broj iz `MeineDuelle.wertung.rating` (`web/components/Duell.tsx:244`, `web/lib/server.ts:1091`) – uzrok tražiti u funkciji baze koja vraća pregled, nije utvrđen |
| b | Odgovor u Skretnici prikazan sa zvjezdicom: „\*Schwarm“ (oznaka iz podataka) | 102 | oznaka se ne prikazuje; upitom provjeriti koliko odgovora počinje znakom `*` |
| c | Množina u rezultatu: fr „1 juste1 · 2 faux“ i „2 juste2“ (zamjena za „(s)“ ne radi; red iznad piše „2 juste(s)“); es „1 acertadas“, it „1 sbagliate“; u ligi de „1 Mitglieder“ | 144, 138, 77 | jednina i množina ispravne na svim jezicima sučelja ili oblik koji ne ovisi o broju („Justes : 1“) |
| d | Nakon svakog odgovora u Skretnici tri dodatna zahtjeva (`duell_dran`, `gruppe_dran`, `meine_duelle`) | – | tijekom igre ide samo `weiche_zug` |
| e | Turski: put „Rakip: Rakip“; gumbi rezultata nejednake visine („Arkadaşına meydan oku“ u tri reda); podnožje tik uz donju navigaciju | 119, 120 | put bez ponavljanja; tri gumba iste visine na 375 px |
| f | `meine_duelle` 927 ms i `duell_detail` 924 ms odmah nakon pokretanja duela (jednom) | – | mjeriti uz 106-07 |

### 106-10 – lige: sitnice

Lige s pet probnih računa rade: osnivanje, ulazak kodom i poveznicom, tablica, uklanjanje i ponovno puštanje člana, izlazak, preimenovanje, nova poveznica; sve 0,15–1,1 s. Sitnice:

| # | Greška | Slika | Gotovo znači |
|---|---|---|---|
| a | Nakon upisa nadimka tablica i dalje piše `Gast-…`; novi nadimak tek nakon ponovnog otvaranja | 78 | tablica se osvježi odmah |
| b | „Einladung kopiert ✓“ ispisuje se na dnu, ispod „Liga verlassen“ | 78 | potvrda uz gumb „Einladen“ |
| c | Pri uklanjanju člana ✕ padne ispod okvira potvrde | 91 | potvrda ne pomiče redak |
| d | Četiri kartice (Tag, Monat, Statistik, Gruppe): „Gruppe“ pada u drugi red, mobilno i široko | 84, 115, 134 | četiri kartice u jednom redu ili dva puna reda |
| e | „Umbenennen“ nema „Abbrechen“ | 95 | odustajanje bez spremanja |
| f | Član koji igra na igri druge zemlje vidi čip zemlje u kojoj je liga osnovana („Germany“, „Almanya“, „Nemačka“, „Германија“, „Alemania“, „Allemagne“) – pitanje P10. To je čip izbora igre u tablici lige (`Ligen.tsx:714–720`), naziv igre Vožnje = zemlja | 114, 121, 127, 133, 139, 145, 151 | **P10, 27. 12.:** čip pokazuje zemlju igre lige i ne ovisi o jeziku člana – bez izmjene prikaza; provjeriti samo da se nigdje u ligi i duelu jezik ne prikazuje kao zemlja (ni zastavom) i obratno |

**Datoteke:** `web/components/Ligen.tsx` (pozivnica oko redaka 477 i 650), `web/lib/server.ts:1054` (`einladungsLink`).

### 106-11 – proba ostaje na 3 lige; tekst ponude to mora reći

**Odluka (P7, Krešimir 27. 12.):** „ostaje 3. jer netko na probi bi mogao osnovati više od tri i ne uzeti pretplatu. kako od 15 kreiranih liga odabrati kojih 3 ostaju. proba je za probu. probati može, ali ako želi više mora uzeti pretplatu ili ostaje na 3.“
**Što se radi:** granica u bazi (`liga_grenzen`) se **ne mijenja**. Mijenja se samo tekst: gdje se nudi proba, piše da su lige do 3 kao i bez pretplate, a do 20 uz pretplatu; poruka pri dosegnutoj granici na probi („Du hast schon die meisten Ligen (3).“) upućuje na pretplatu. Tekstovi su u bazi (admin), ključ + svi jezici; prije izmjene naći ključeve s „20 eigene Ligen“ i poruku granice.
**Nalaz:** račun na probi smije osnovati 3 lige („Du hast schon die meisten Ligen (3).“), a tekst uz pretplatu obećava „bis zu 20 eigene Ligen“. `liga_grenzen` pita `recht(…, 'abo')`, a to pravo ima samo zapis `abo`; proba (`probe`) ga nema. Statistik, Fahrtenbuch i Lernen probu priznaju (`recht(…, 'premium')`).
**Slika:** `85_lige_granica-3-na-probi_mobilno.png`.
**Gotovo znači:** račun na probi i dalje smije osnovati 3 lige; nijedan tekst uz probu ne obećava 20 liga; poruka granice na probi kaže da je više liga dio pretplate; isto na svim jezicima sučelja.

### 106-12 – vožnja: svugdje isti naziv mjesta dolaska; natpisi na karti se ne preklapaju

#### A – isti naziv mjesta svugdje (odluka P1, Krešimir 27. 12.: „svugdje mora biti isti naziv, to se mora uskladiti“)

**Greška:** ista vožnja pokazuje različita mjesta. 26. 12.: kartica bilance „Paderborn · 416 km“, zaglavlje vožnje i Fahrtenbuch „Bad Pyrmont“ (slike 08, 10, 12). 27. 12. usred vožnje, široko: zaglavlje karte „Büdingen 295 km“, oznaka na karti „Fulda“ (slika 166).
**Uzrok (pročitano u kodu):** naziv mjesta računa se na tri načina:

| Pravilo | Funkcija | Gdje se koristi |
|---|---|---|
| kolodvor **polja** u kojem je vlak stao (može biti sljedeći kolodvor, do kojeg vlak još nije stigao) | `endFeld`, `web/lib/felder.ts:84` → `ende.station` (`web/lib/fahrt.ts:61`), sprema se u rezultat vožnje | `Fahrtenbuch.tsx:398`, `Ligen.tsx:744`, `SpielerKarte.tsx:163`, `spiel/Partie.tsx:259, 678`, `spiel/Tagesbilanz.tsx:354` |
| **zadnji kolodvor trase do kojeg je vlak stvarno stigao** (73-02: „iz jednog izvora“) | `bisOrt`, `spiel/Tagesbilanz.tsx:150–153` | kartica bilance „… km bis X“, oznaka na karti bilance, „Durchfahren“ (`Tagesbilanz.tsx:266`) |
| zadnje prođeno **mjesto**, i malo mjesto uz prugu | `ortBei`, `web/lib/netz.ts:110` | zaglavlje karte za vrijeme vožnje (`spiel/Partie.tsx:516, 898`), ponovljeni prikaz na bilanci (`Tagesbilanz.tsx:185, 280`) |

**Pravilo (ODLUČENO 27. 12., P1a – Krešimir: „zadnji dostignuti kolodvor“):** nakon vožnje svugdje zadnji kolodvor do kojeg je vlak stvarno stigao (pravilo 73-02, već vrijedi na kartici bilance). Za vrijeme vožnje zaglavlje smije pokazivati i malo mjesto, ali oznaka na karti ne smije pokazivati kolodvor do kojeg vlak još nije stigao.
**Što to znači u kodu:** jedna funkcija u `web/lib/` za „mjesto vožnje na km“ koju koriste svi prikazi. Fahrtenbuch, liga i kartica igrača danas imaju samo spremljeni `station` (polje) – ili se u rezultat vožnje sprema i zadnji dostignuti kolodvor, ili se on računa iz trase dana. Osvojena polja (`ids`, `km2`, `proz`) se ne mijenjaju. `web/lib/` dijeli se sa serverom: `npm run supabase:sync` i objava funkcije `fahrt`; ako se mijenja spremljeni rezultat, odlučiti što sa starim vožnjama (bez preračuna – „kako je bilo, bilo je“).
**Slike:** 08, 10, 12, 166.
**Gotovo znači:** za istu vožnju isti naziv na kartici bilance, u zaglavlju vožnje, na oznaci karte, u Fahrtenbuchu, u tablici lige, na kartici igrača i u tekstu za dijeljenje; provjera na vožnji koja stane između dva kolodvora i na vožnji koja stane u polju sljedećeg kolodvora.

#### B – natpisi kolodvora se ne preklapaju

**Greška:** u prikazu „Ganze Strecke“ i u ponovljenom prikazu na bilanci natpisi leže jedan preko drugog („Würzburg“ preko „Bayreuth“, „Paderborn“ preko „Kassel“). Oblačić „Wie weit komme ich?“ pokriva kilometre dugog naziva („Bad Hersfeld 258 km“). Isto mobilno i široko.
**Datoteke:** karta vožnje u `web/components/spiel/` (`Teile.tsx:138` je oblačić; natpisi kolodvora u komponenti karte).
**Slike:** 05, 07, 08, 46.
**Gotovo znači:** dva susjedna natpisa se ne preklapaju (pomak ili skrivanje manje važnog), oblačić ne pokriva naziv ni km trenutnog kolodvora; provjera na `/de/`, `/ko-eu/` i jednoj IR karti, 375 px i 1440 px.

### 106-13 – postotak osvojene karte: po površini, svugdje isti broj

**Odluka (P12, Krešimir 27. 12.):** „da, može po površini i bug se mora riješiti.“
**Nalaz:** bilanca i pogled Karte računaju udio površine (km² osvojenih polja / km² zemlje; `anteilDeutschland`, `web/lib/felder.ts:90`; `Tagesbilanz.tsx:154, 422`; `Ansichten.tsx:79, 100`). Uz broj polja to izgleda kao krivi račun: „8 von 81 Feldern · 12,5 %“, „10 von 81 Feldern · 10,8 %“. Statistik → Überblick istog računa piše „0 % der Karte erobert“ (`u.erobert`, `web/components/Statistik.tsx:308`; funkcija statistike u bazi vraća `'erobert', (v_karte_j->>'proz')`).

| # | Što | Gdje | Slika | Gotovo znači |
|---|---|---|---|---|
| a | **Greška:** Überblick piše 0 %, a bilanca i Karta istog računa 10,8 % | funkcija statistike u bazi (zadnja verzija u `supabase/migrations/Done/`; komentar iz 37-10: bez izabrane igre karta = `de`) – uzrok nije utvrđen, prvo ga naći | 168 | Überblick, odjeljak Karte u Statistiku, bilanca i pogled Karte pokazuju isti postotak za istu igru |
| b | Tekst ne govori da je postotak površina | ključevi `bilanz.deine_karte`, `karte.n_von_feldern` / `pfad.deine_karte`, `stat.land_erobert` (tekst se mijenja u adminu, svi jezici) | 155, 157 | broj polja i postotak površine jasno su odvojeni (npr. „8 von 81 Feldern · 12,5 % der Fläche“); na svim jezicima sučelja |

**Ne dirati:** sam račun površine (`flaeche`, `anteilDeutschland`).

### 106-14 – broj dana igre se igraču ne prikazuje nigdje

**Odluka (P2, Krešimir 27. 12.):** „to ni ne treba pokazivati igračima … možemo li to kompletno maknuti iz svih prikaza? podatak u bazi nam treba ali ga ne moramo prikazivati igračima … svakako mora biti ujednačeno.“
**Greška koju odluka rješava:** igra na naslovnici piše „Tag 11“ / „Dan 12“ (redni broj u učitanom rasporedu), a Reisen i Statistik „Tag 2605“ (`daily_offers.day_no` = `igre.prvi_dan_nr` + …; slike 26, 155).
**Pravilo:** broj dana ostaje u bazi i u adminu (`day_no`, `prvi_dan_nr`), igraču se ne prikazuje. Gdje dan treba prepoznati (Fahrtenbuch, arhiva Reisen, dijeljenje, Statistik), piše **datum**.

**Mjesta u igri i na Workeru (sva koja koriste broj dana):**

| Mjesto | Datoteka | Tekst (ključ) |
|---|---|---|
| naslov pogleda „Tag N“ | `web/components/Spiel.tsx:486` | `spiel.tag_nr` |
| kartica vožnje „Fahrt des Tages · Tag N“ | `web/components/spiel/Partie.tsx:936` | `start.fahrt_tag` |
| naslov za čitače zaslona „WieWeit? · Tag N“ | `web/components/spiel/Teile.tsx:29` | `kopf.sr_titel` |
| tekst za dijeljenje „WieWeit? · Tag N“ | `web/components/spiel/Tagesbilanz.tsx:155` | `teilen.liga_zeile` |
| kopiranje odbijenih upisa „WieWeit? Tag N – abgelehnt“ | `web/components/spiel/Tagesbilanz.tsx:520` | `bilanz.abgelehnt_kopf` |
| popis dana „· Tag N“ | `web/components/Ansichten.tsx:167` | `spiel.tag_nr` |
| broj dana u retku dana | `web/components/Teile.tsx:191` | – (`tagAnzeige`) |
| Statistik: najbolji dan „datum · Tag N“ | `web/components/Statistik.tsx:62` | `stat2.datum_tag` |
| Reisen: naslovnica, dan, arhiva | `worker/src/seiten.ts:400, 433, 449, 454` | `spiel.tag_nr` |
| Reisen: opis stranice za tražilice „Tag N: …“ | `worker/src/seiten.ts:359` | `worker.tag_beschreibung` |
| stranica kolodvora: popis dana | `worker/src/bahnhof.ts:208` | `spiel.tag_nr` |

**Tekstovi:** ključevi nose `{n}` na svim jezicima sučelja. Postojeći tekst mijenja se u adminu (baza), ne u kodu: ili postojeći ključ bez broja, ili novi ključ + svi jezici; ključ koji više nitko ne koristi ostaje u bazi (ništa se ne briše). Prije izmjene upitom popisati sve ključeve čiji tekst sadrži broj dana – popis gore je iz `web/texte/de-DE.json` i iz koda.
**Ne dirati:** `day_no`, `prvi_dan_nr`, adrese Reisen (već su po datumu), admin, Testmodus (`TestTag` smije i dalje birati dan po broju).
**Gotovo znači:** na naslovnici, u vožnji, bilanci, dijeljenom tekstu, Fahrtenbuchu, Statistiku, na Reisen i na stranicama kolodvora nema broja dana; gdje je stajao broj, stoji datum ili ništa; isto na svim jezicima; pretraga koda za `tag_nr`, `tagAnzeige(` i `n: tagNr` vraća samo admin i Testmodus.

### 106-15 – čarobnjaci: Fahrgast i Weiche

**Greške:**
1. Fahrgast (`napredak`): brojač „1 / 3“, vide se dva koraka. Treći je oblačić kod ❓ u zaglavlju, a zaglavlje je tada izvan zaslona. Čarobnjak se ne zatvori i pri sljedećem otvaranju Fahrgasta kreće opet od 1 / 3.
2. U koraku 2 označena kartica „Meine Spiele“ dijelom je iznad ruba zaslona.
3. ❓ → „Weiche“ gostu otvori Duell bez ikakvog vodiča (prvi element `weiche-wahl` gost nema); u adresi ostane stari `tab=dnevnik`.
4. „Deine Spiele wählen“ otvori Fahrgast, a čarobnjak najprije označi drugu karticu („Mein Fortschritt“).
**Datoteke:** `web/components/Vodic.tsx:23–94` (koraci, `HILFE`), `:107–123` (`finde`, `sljedeci`).
**Slike:** 43, 45, 50.
**Gotovo znači:** svaki čarobnjak pokaže onoliko koraka koliko piše u brojaču; prije koraka stranica se pomakne tako da je označeni element cijeli vidljiv; nakon zadnjeg koraka više se ne pokreće sam; stavka u ❓ koja gostu ne može pokazati ništa ili je nema u popisu ili vodi na prijavu.

**Dopuna – odluka P6 (Krešimir 27. 12.: „može, prijedlozi kako si predložio“):**

| # | Danas | Treba | Slika |
|---|---|---|---|
| 5 | Nakon prve vožnje otvore se dva čarobnjaka jedan za drugim | odmah samo jedan; drugi pri sljedećem otvaranju igre | – |
| 6 | Oblačić „Alle Anleitungen findest du hier“ (3 / 3) pojavi se pri svakom otvaranju dok ga igrač ne zatvori, i na svakom novom računu u istom pregledniku | pokaže se jednom i više nikad, i kad ga igrač nije zatvorio | 163 |
| 7 | Ukrasni avion i leptir prelaze preko teksta | lete iza teksta ili po praznom dijelu zaslona, nikad preko teksta ni gumba | – |

**Gotovo znači (dopuna):** novi igrač nakon prve vožnje vidi jedan čarobnjak; oblačić ❓ nakon prvog prikaza se ne vraća (ni nakon ponovnog otvaranja, ni nakon prijave); na naslovnici, u vožnji i na bilanci ukras ne prelazi preko teksta, 375 px i 1440 px.

### 106-16 – tri ikone Erfolga bez datoteke

**Greška:** `/de/erfolge/` traži `/erfolge/weichensteller.webp`, `/erfolge/schnellzug.webp`, `/erfolge/fehlerfrei.webp` – sve tri 404 (greška u konzoli, prazno mjesto umjesto ikone).
**Uzrok:** nazivi ikona su u sadržaju Erfolga (baza), datoteka s tim nazivom nema u `web/public/erfolge/`.
**Slike:** `28_erfolge_javna-stranica_mobilno.png`, `56_erfolge_javna-stranica_siroko.png`.
**Gotovo znači:** ili su tri ikone dodane, ili je naziv ikone u adminu ispravljen na postojeću; `/de/erfolge/` i Erfolgi u igri bez 404. Provjeriti upitom koje sve ikone iz baze nemaju datoteku.

### 106-17 – sitnice u igri i na stranicama Workera

| # | Greška | Datoteka | Slika | Gotovo znači |
|---|---|---|---|---|
| a | `/cancel/` na 375 px: polje datuma preko natpisa „bestimmten Tag“ | `worker/src/stil.ts:126–132`, `worker/src/vertrag.ts:43` | 34 | polje datuma u novom redu ispod natpisa |
| b | `/pricing/` na 375 px: tablica 529 px, stupac Family skriven dok se ne pomakne ustranu | `worker/src/recht.ts`, `stil.ts` | 33 | sva tri stupca vidljiva ili jasna oznaka pomicanja |
| c | Fahrgast gosta: naslov „Fahrscheine“ bez sadržaja | `web/components/Fahrgast.tsx:129` | 15 | bez sadržaja nema ni naslova |
| d | Četiri kartice igara na 375 px: dvije INTERRAIL kartice stisnute | kartice igara na naslovnici (`web/components/spiel/Teile.tsx`) | 40 | četiri kartice čitljive (dva reda ili pomicanje) |
| e | `<html lang>` ne prati jezik sučelja nakon promjene jezika | `web/lib/texte.ts:209` | – | `lang` = jezik sučelja nakon svake promjene |
| f | Široko: podnožje igre leži preko ukrasnog krajolika, poveznice (Impressum, Kündigen …) teško čitljive | podnožje i pozadina u `web/app/` | 47 | podnožje čitljivo (podloga ili razmak) |
| g | `/de/reisen/` široko: red čipova s klizačem, odabrani čip odrezan | `worker/src/seiten.ts` | 54 | odabrani čip vidljiv pri otvaranju |
| h | Stranica Fahrtenbucha ima naslov „Statistik“ | `web/components/Statistik.tsx` | 44 | naslov odgovara stavci koja je otvorena |
| i | (27. 12.) Bilanca u njemačkom sučelju: „Neues Andenken: State Champion“ i „Neuer Erfolg: Souvenir · Holz“ – engleski nazivi (u Erfolgima isti Erfolg piše „Andenken“) | sadržaj Andenkena i Erfolga (admin) | 168 | naziv na jeziku sučelja; upitom provjeriti koji nazivi nemaju prijevod |
| j | (27. 12.) Popis liga: kartica piše „1/5 gefahren · du 1. · Monat 3. · Proba1 64 %“ – ime uz postotak čita se kao rezultat tog člana | `web/components/Ligen.tsx` | 169 | jasno odvojeno tko je što (ili ime maknuto) |
| k | (27. 12.) Lernen: `lern_saetze` se pri otvaranju linije zove dvaput (621 i 624 ms); `lern_version` 1,2 s pri otvaranju Lernena | `web/components/lernen/` | 161, 162 | jedan poziv; mjeriti uz 106-07 |
| l | (27. 12.) Statistik → Karte: zemlje kodovima (AL, AM, AT …) | `web/components/Statistik.tsx` | 157 | uz 106-03 (naziv ili zastava zemlje) |

## Izvedba (27. 12. 2026)

Provjereno: tipovi igre i Workera bez greške; Edge funkcija ima jednu grešku tipa koja je postojala i prije (`orte.ts:38`). SQL je provjeren upitima. **Nije isprobano u pregledniku** ni na 375 / 1440 px.

| # | Izvedeno | Ostaje |
|---|---|---|
| 106-01 | `duell_frei` koristi indeks jezika (21–183 ms umjesto 1,76 s) | proba na osam jezika, duel dva računa |
| 106-02 | popisi zemalja i jezika unutar uskog zaslona | – |
| 106-03 | nazivi zemalja i jezika iz tekstova (`eigen.*`), datumi na jeziku sučelja | proba mk, sr, Lernen |
| 106-04 | zastava igre = zemlja | – |
| 106-05 | `/` najprije izbor zemlje; izbor IR regije kad ih je više (npr. DE: DACH / Simplon) | proba novim posjetiteljem |
| 106-06 | otvaranje bez vožnje pita bazu (`voznja_postoji`), ne Edge funkciju | mjerenje nakon objave |
| 106-07 | riješeno kroz 106-06; ostalo bez izmjene | mjerenje nakon objave (i /cz/, /ir-jie/, /ua/, /be/) |
| 106-08 | prijava kodom odmah vidljiva svugdje, dani probe, gumb probe i u Abo | proba prijave |
| 106-09 | ocjena stvarna i po vrsti duela, rezultat Skretnice znakovima, „\*“ ispred odgovora maknuta u bazi | – |
| 106-10, 106-11 | lige: nadimak, kopiranje, kartice, preimenovanje; ograničenje bez pretplate i tekst probe | – |
| 106-12 | svugdje zadnji dostignuti kolodvor (`letzteStation`, SQL `ruta_stigao`); natpisi na karti se ne preklapaju | karta na 375 i 1440 px |
| 106-13, 106-14 | postotak površine svugdje isti; broj dana se ne prikazuje, umjesto njega datum | – |
| 106-15 | jedan čarobnjak po otvaranju, ❓ jednom, točan brojač; duel i Skretnica nisu u popisu gosta; ukras leti samo visinom bez teksta | proba |
| 106-16 | bez datoteke je bilo pet ikona, ne tri (još `erste_weiche`, `beide_gleise`); sve pokazuju postojeće ikone | vlastite ikone po želji, u adminu |
| 106-17 | a–l izvedeno | – |

**Uzroci nađeni uz 106-17:**
- **i:** igraču bez izabranog jezika sučelja `ui_sprache_von` je davala jezik prve igre, a to je od 87-14e Europa (engleski). Sada vrijedi nacionalna igra. Usput dodani prijevodi pet Erfolga Skretnice na 31 jezik (prije njemački).
- **k:** dva poziva `lern_saetze` nisu dvostruki – materinji i ciljni jezik. Spori dio bio je `max(geaendert)` bez indeksa: 755 ms → 0,3 ms.
- **e:** `lang` se postavljao prije nego što je jezik igre upisan.

**SQL (svi u `supabase/migrations/Done/`):** `20261227100000` … `20261227109000` (106_*).

**Redoslijed objave (Krešimir):** SQL je izveden → Edge funkcija `fahrt` → igra (web build) → Worker.

**Nalazi izvan sprinta:**
- Točni odgovori u duelu počinjali su znakom „\*“, što ih je odavalo. **Riješeno 27. 12. u bazi** (`20261227110000_duel_zvjezdice_01…03`): 13.430 odgovora, uz to \*…\* oko naslova u 1.777 pitanja i 5.274 objašnjenja. Ostaju \*NSYNC, M\*A\*S\*H, Q\*bert i pitanja o samom znaku. Skrivanje u kodu igre (`ohneStern`) opet je maknuto.
- Latvijski: 26 njemačkih tekstova prevedeno, Skretnica je svugdje „Pārmija“. **Riješeno** (`20261227111000_lv_tekstovi`), uz jedan norveški netočni odgovor koji je bio isti kao točan.
- Skretnica ima vlastitu ljestvicu; klasična broji samo klasične duele.
- Zavičaj: Hrvatska (6.699 mjesta), Srbija (1.152) i UK (23.747) dodani iz GeoNamesa. **Riješeno** (`20261227112000_heimat_*`).

## Pitanja prije izvedbe (odlučuje Krešimir)

- **P1** Bilanca: „Paderborn · 416 km“ na kartici, „Bad Pyrmont“ u zaglavlju vožnje i Fahrtenbuchu (slike 08, 10, 12). **ODLUČENO 27. 12. (Krešimir): svugdje mora biti isti naziv, to se mora uskladiti → 106-12 A.**
- **P1a** (uz P1) Koji naziv vrijedi svugdje: zadnji kolodvor do kojeg je vlak stvarno stigao (Paderborn; pravilo 73-02) ili kolodvor polja u kojem je stao (Bad Pyrmont; može biti kolodvor do kojeg još nije stigao)? **ODLUČENO 27. 12. (Krešimir): zadnji dostignuti kolodvor.**
- **P2** „Tag 2605“ na `/de/reisen/`, „Tag 11“ u igri (slika 26). **ODLUČENO 27. 12. (Krešimir): broj dana se igračima ne prikazuje nigdje; podatak ostaje u bazi → 106-14.**
- **P3** `/` vodi novog posjetitelja na `/ir-dach/` prije izbora zemlje. **ODLUČENO 27. 12. (Krešimir): najprije izbor zemlje; igrač uvijek bira nacionalnu ligu (s jezičnim podvarijantama), IR i KO se dodjeljuju same, uz izbor kad zemlja pripada u više IR liga → 106-05.**
- **P4** Otvaranje adrese druge igre mijenja gostu jezik sučelja i „moje igre“ (slike 39, 40). **ODLUČENO 27. 12. (Krešimir): u redu je da se sučelje postavi na jezik poveznice koju je igrač prihvatio od nekoga („živimo u zajednici stranaca u Njemačkoj gdje su ljudi zaista dvojezični“; takvih slučajeva neće biti previše) – ne mijenja se.**
- **P4a** (uz P4 i P3) Poveznica na IR ligu kojoj igračeva zemlja ne pripada (npr. `/ir-tr/` igraču iz Njemačke) danas zamijeni njegovu IR ligu u „Meine Spiele“ (DACH → Simplon). Po P3 se IR liga dodjeljuje prema zemlji. **ODGOVOR 27. 12. (Krešimir): Njemačka pripada i regiji Simplon – ta je regija napravljena za veliku tursku dijasporu u zapadnoj Europi (Turska + zemlje zapadne Europe). Primjer je dakle ispravan: to je izbor između dviju IR liga iste zemlje (106-05, točka 4).** **ODLUČENO 27. 12. (Krešimir): „poveznica na IR ligu kojoj nacionalna liga ne pripada ne mogu se ni prikazati. vrlo jednostavno. svaka zemlja ima barem 1 IR ligu“ → 106-05, točka 6.**
- **P5** Sadržaj: polasci Луганськ (`/ua/`) i გალი (`/ge/`) 26. 12. **ODLUČENO 27. 12. (Krešimir): „ako je međunarodno priznato kao Ukrajina i Gruzija, onda tako i pokazujemo … idemo po službenim podacima“ – ostaje kako jest, bez izmjene.** Usput za sadržaj (bez odluke): „Montabaur“ (Stadt an Autobahn) i „Element of Crime“ (njemački bend) su točni odgovori kojih nema u listama.
- **P6** Čarobnjaci: dva zaredom nakon prve vožnje; oblačić ❓ se vraća pri svakom otvaranju; ukrasne animacije preko teksta. **ODLUČENO 27. 12. (Krešimir): sva tri po prijedlogu – jedan čarobnjak odmah, drugi pri sljedećem otvaranju; oblačić jednom i nikad više; ukras nikad preko teksta → 106-15, točke 5–7.**
- **P7** Proba od 7 dana: vrijede li za nju granice liga kao za pretplatu (20 osnovanih) ili kao bez pretplate (3)? Danas 3 (slika 85). **ODLUČENO 27. 12. (Krešimir): ostaje 3 – proba je za probu; tko želi više liga, uzima pretplatu. Mijenja se samo tekst → 106-11.**
- **P8** Treba li gumb „7 Tage gratis“ biti i u prozoru Konto & Abo → Abo, ili samo na kartici u Fahrgastu (slika 72)? **ODLUČENO 27. 12. (Krešimir): na oba mjesta → 106-08 d.**
- **P9** Ocjena „1000“ na pregledu Duella: namjerno do desetog duela (uz „Noch 10 Duelle bis zur Rangliste“) ili greška prikaza? **ODLUČENO 27. 12. (Krešimir): stvarna ocjena; „to što je sada je neki zaostali bug“ → 106-09 a.**
- **P10** Liga osnovana na njemačkoj igri: članovi na drugim igrama vide čip „Deutschland“ na svom jeziku. Treba li svaki član vidjeti svoju zemlju ili zemlju lige? **ODGOVOR 27. 12. (Krešimir): „duele određuje jezik. jezik i zemlja nisu isto i to ne treba miješati … to su dva različita pojma i trebaju se različito tretirati u igri. u USA možemo imati zemlja USA a jezik španjolski“.** Primjena (moje čitanje, Krešimir potvrđuje): čip u tablici lige je naziv igre Vožnje (`spielAuswahlName` → `ligaName`, `web/components/Ligen.tsx:574, 714–720`), dakle zemlja, a ne jezik člana – ostaje zemlja lige. Opće pravilo je upisano u Pravila → 106-10 f.
- **P11** Meksički španjolski: u popisu zemalja nema meksičke igre (oznaka `mxs` postoji samo u Lernenu). Lige i duel pregledani su na španjolskoj igri (`/es/`, „español de España“). Planira li se meksička igra prije otvaranja? **ODGOVOR 27. 12. (Krešimir): „igre za Latinsku Ameriku i inače za cijelu Ameriku moramo napraviti. u Brazil ne možemo ići zbog pravnih peripetija, ali Ameriku ćemo svakako napraviti“.** To je posao novih zemalja (karte, kolodvori, nacionalna pitanja), ne popravak iz ovog pregleda – nije dio Sprinta 106; rok nije određen.
- **P12** Postotak karte: račun s 8 polja piše „8 von 81 Feldern · 12,5 %“, račun s 10 polja „10 von 81 Feldern · 10,8 %“, a Überblick „0 % der Karte erobert“ (slike 155, 157, 168). Koji se postotak računa iz čega? Ako je greška → novi podsprint. **Nalaz iz koda (27. 12.):** postotak na bilanci i u pogledu Karte je udio **površine** (km² osvojenih polja / km² zemlje; `anteilDeutschland`, `web/lib/felder.ts:90`, `Tagesbilanz.tsx:154, 422`, `Ansichten.tsx:79, 100`), a ne broj polja kroz 81 – zato 8 većih polja daje više od 10 manjih; to nije greška računa, ali tekst „8 von 81 Feldern · 12,5 %“ izgleda kao krivi račun. Überblick u Statistiku uzima broj s poslužitelja (`u.erobert`, `Statistik.tsx:308`) – zašto je 0 % za račun s 10 polja nije utvrđeno. **ODLUČENO 27. 12. (Krešimir): po površini; greška se mora riješiti → 106-13.**
- **P13** (106-06, korak a) Smije li igra pri otvaranju pitati bazu izravno (RPC koji vraća samo „imam / nemam vožnju danas“) umjesto Edge funkcije? **ODLUČENO 27. 12. (Krešimir): da, izravno iz baze.** Otvaranje bez vožnje više ne čeka pokretanje funkcije.
- Uz **P4** (27. 12.): isto vrijedi i za prijavljenog igrača – obilazak adresa drugih igara promijenio je računu „moje igre“ (DACH → Simplon); vidi P4a.

## Pravila

- Tekst koji igrač vidi ne ide u kod; novi tekst = ključ + svi jezici.
- Izbornici jezika i zemlje: izvorni naziv. Bez sadržaja se ne pokazuje zamjena.
- Jezik i zemlja su dva različita pojma (Krešimir 27. 12.): Vožnju i lige određuje zemlja (igra, karta), duel određuje jezik. Jezik se nikad ne prikazuje kao zemlja ni zastavom zemlje, zemlja nikad kao jezik. Primjer: zemlja USA, jezik španjolski.
- Zaglavlje, navigacija i čipovi: jedan izvor, `web/app/kopf.css`.
- Bez prettiera na postojećim datotekama. Objavu pokreće Krešimir.

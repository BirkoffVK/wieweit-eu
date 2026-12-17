# Dopuna IR lista (Gemini / ChatGPT) – sve IR lige

**Postupak za svaku ligu (od 15. 12. 2026): `A_Doku/AA_Strategija/wie-weit-ir-dopuna-uputa.md`.**

Kresimir 14. 12. 2026: IR i kontinentalne liste **zaključane su kod objave** (`lista_zakljucana`) – kako ih sada napravimo, tako ostaju.
Zato prije objave dugi rep preko Gemini / ChatGPT, isto kao `_tmp/dopuna_152_en/`. Nacionalne liste ne idu ovuda (njih dopunjuju igrači).

- `izvoz.py` – samo čita bazu (izvor de-DACH / hr-EXYU, izdanje 02, `razina = ir:IR-<regija>`), slaže pakete po 5 pitanja.
  Pokretanje iz B_App: `py -X utf8 _tmp/dopuna_ir/izvoz.py [DACH|EXYU]`.
- `uputa_dach.md` – odgovori na **njemačkom**, cijela regija DE/AT/CH/LI, austrijske i švicarske riječi kao alias.
- `uputa_exyu.md` – odgovori na **hrvatskom** (latinica), cijela regija HR/RS/BA/SI/ME/MK/XK, srpski/bosanski oblici (ekavica) kao alias.
- `<regija>/paketi/paket_NN.md` – svaki se cijeli kopira u chat; **jedno pitanje po odgovoru modela**, nakon svakog „continue“.
- `<regija>/izvoz.json` – pitanja + postojeći odgovori iz baze (za spajanje).
- `<regija>/odgovori/<model>/paket_NN.txt` – ovdje se spremaju odgovori modela (Claude ih sprema kad se zalijepe u chat).

| Regija | Pitanja | Postojeći odgovori | Paketa |
|---|---|---|---|
| DACH | 178 | 3.613 | 36 |
| EXYU | 167 | 3.083 | 34 |
| BRIT (en) | 173 | 13.373 | 35 |
| FR (fr) | 177 | 11.577 | 36 |
| APEN (it) | 162 | 9.620 | 33 |
| IBER (es) | 154 | 10.338 | 31 |
| BENELUX (nl) | 174 | 9.090 | 35 |
| V4 (pl) | 167 | 7.736 | 34 |
| NORD (sv) | 170 | 9.058 | 34 |
| JIE (ro) | 171 | 7.903 | 35 |
| ISTOK (uk) | 161 | 6.223 | 33 |
| SIMPLON (tr) | 161 | 8.909 | 33 |

**14. 12. 2026: ostale lige** – mape `brit/ fr/ apen/ iber/ benelux/ v4/ nord/ jie/ istok/ simplon/`, zajednička uputa `uputa_ir.md`
(podaci regije u `izvoz.py` › `REGIJE`; odgovori na jeziku izvora lige). `py -X utf8 _tmp/dopuna_ir/izvoz.py` bez argumenta slaže
samo ove lige (DACH / EXYU samo po imenu, da se ne pregaze već poslani paketi).

Nakon odgovora: spajanje (kao `dopuna_152_en/spoji.py`), pregled + procjena poznatosti (Sonnet agenti), upis u izvor regije SQL-om,
prijevod novih odgovora na ostale jezike regije (Haiku Batch po metodi – procjena i „da“).

## Zamjena 24.05.85 (14. 12. 2026) ✅ U BAZI
IR-EXYU 24.05.85 „Navedi slavenski jezik.“ bilo je isto pitanje kao zajedničko 24.05.03 → obrisano; novo pitanje **24.05.86 „Navedi pismo kojim se piše
ili se nekad pisalo.“** (33 odgovora × hr/bs/sr/sl/mk/sq, rakete Brajevo i Runsko pismo, bez odobrenja). Alat `zamjena_24_05_85.py`,
SQL `supabase/migrations/Done/20261214200000_ir_exyu_24_05_85_zamjena.sql`. Paketi EXYU složeni nanovo.

## APEN – dugi rep iz Claudea u chatu (15. 12. 2026)
- `apen/odgovori/claude/<šifra>.txt` – 104 pitanja koja Gemini nije pokrio, jedan odgovor po retku `naziv|alias|alias`.
- Pisanje 08:01–08:57; očišćeno (sumnjivi „?“ i duplikati van). `py -X utf8 claude_novo.py .` iz `apen/`: predloženo 11.458, **novo 8.746** (postojalo 5.575).
- ✅ **U BAZI 15. 12.:** 8.712 novih odgovora u it-APEN (it + chi, pv 400, `pv_hinweis` „Claude dopuna dugi rep (claude)“), SQL `Done/20261215120000_ir_apen_dopuna_claude_01…04.sql`.
  Alati: `spoji_ir.py <regija>` (Gemini + Claude → `spojeno.json`), `sql_ir.py <regija> --izvor claude|gemini` (`max.json` = najveća šifra po pitanju iz baze).
  Aliasi postojećim odgovorima NE upisuju se (automatsko podudaranje daje krive aliase, npr. Lemongrass → verbena).
- Otvoreno: **en i mt** za tih 8.712 (Haiku Batch, procjena + „da“); **Gemini dio (58 pitanja, 32.292 kandidata)** – napuhan složenicama
  („Tagliere per X in legno“, „Pietra di <mjesto>“) i odgovorima izvan pitanja/regije → treba strogi pregled prije SQL-a.

## APEN – linearna poznatost (Haiku Batch, 15. 12. 2026)
- Dogovor Kresimir (opcija B): svih 18.332 aktivnih odgovora it-APEN, Haiku 5.5, 3 prolaza, medijan. Haiku procjenjuje % od 100 odraslih u regiji
  koji bi dali odgovor (0–100, ispod 1 u koracima 0,1); **pv_monat = 400 + 1000 × postotak** (linearno; 0 % = 400, 100 % = 100.400).
- Alat `poznatost.py` (izvoz / posalji [--rupe] / stanje / preuzmi / spoji / sql), podaci `apen/poznatost/`. Haiku 5.5 mora imati
  `thinking: disabled` (prvi batch je sav izlaz potrošio na razmišljanje → ponovljen). Trošak 0,19 + 0,12 = **0,31 $**.
- 166 rupa (kraj dugih lista: domene 16.04.70, 17.02.130, 17.05.70) popunio Claude (`ispravci.json`).
- Provjera: medijan po starom stupnju 400 → 1,2 % · 2.000 → 4 % · 8.000 → 10 % · 30.000 → 40 % · 100.000 → 88 % (redoslijed se drži).
- ✅ U BAZI: `it` + `chi` (349 različitih pv), SQL `Done/20261215140000_ir_apen_poznatost_01…04.sql`. **en i mt imaju još stare stupnjeve.**

## APEN – prijevod dopune na en i mt (15. 12. 2026)
- Alat `prijevod_ir.py` (posalji [--fali] / stanje / preuzmi / tsv / sql), podaci `apen/prijevod/`. Prompt isti kao 14. 12. (`ir_produljenje/spoji.py`).
- **Haiku 5.5 za prijevod treba razmišljanje** (`output_config: effort low`); s `thinking: disabled` ostavio je većinu na talijanskom
  (izlaz `izlaz_bez_razmisljanja/`, odbačen). Za procjenu poznatosti obrnuto: razmišljanje isključiti.
- Ponovljeni paketi: en (7 paketa bio na malteškom) uz „write English, never Maltese“; mt 12 pitanja s općim pojmovima uz „translate common nouns“.
- Talijanski oblici nisu aliasi en/mt (bez miješanja jezika). Stari en retci na malteškom (801 kandidat) ponovno prevedeni: 667 promijenjeno
  (`en_popravak_promjene.tsv`), ostalo su imena koja su ista (Majorca, Mġarr …).
- Trošak: 0,063 (odbačeno) + 0,125 + 0,010 + 0,011 = **0,21 $**.
- ✅ U BAZI: it / chi / en / mt po 18.332, isti pv na svim jezicima. SQL `Done/20261215160000_ir_apen_prijevod_01…08.sql`.

## DACH – Gemini dopuna, strogi pregled (15. 12. 2026)
- Gemini paketi (36) → `dach/odgovori/gemini/` (8 datoteka, 174 od 178 pitanja); 4 nepokrivena (14.05.70, 15.05.71, 15.06.71, 16.03.71) napisao Claude
  (`dach/odgovori/claude/`, 329 nakon čišćenja). `spoji_ir.py` dobio njemačke članove i ß = ss.
- Spajanje prema izvozu od 14. 12.: 95.317 Gemini kandidata (napuhano: izmišljeni „X-Höhen“, „…-Inseln“, gradovi kao planine, turski gradovi među markama).
- **Haiku Batch pregled** (iznimka, dogovor Kresimir): `pregled_ir.py`, 3 prolaza s razmišljanjem (effort low), većina glasova →
  42.945 ok / 52.361 krivo / 11 nejasno. Trošak **1,92 $** (procjena bila 1,25 $, granica 1,60 $ – razmišljanje dalo 6,7 M izlaza umjesto 4,3 M).
- **Sonnet pregled** (10 agenata iz pretplate, `dach/pregled/claude/ulaz_NN` → `izlaz_NN`, samo izbačeni): 24.795 izbačeno, strogost neujednačena
  (18 % … 87 %). Claude ponovno prošao pitanja s > 70 % izbacivanja i vratio 169 pravih (`pregled/vrati.json`, npr. Sommer-Linde, Tichu, Kaiserslautern).
- **Baza je u međuvremenu imala 11.892 odgovora** (8.279 Sonnet produljenje 14. 12.), ne 3.613 iz izvoza → `baza_sada.json`, `max.json` iz baze;
  ponovno uklanjanje duplikata (ključ bez razmaka, crtica, ß, naglasaka): 5.072 već postoji.
- ✅ **U BAZI 15. 12.:** 13.665 novih (13.312 Gemini + 169 vraćeno + 184 Claude), pv 400; `de` / `at` / `chd` po **25.557** (at = de, chd = de uz ß → ss).
  SQL `Done/20261215120000_ir_dach_dopuna_sve_01…06.sql`, `Done/20261215170000_ir_dach_dopuna_at_chd.sql`.
- ✅ **Poznatost** (15. 12.): Haiku Batch 3 prolaza, njemački prompt, 25.555 + 2 ručno (Tinkerbell, Kapitän Hook = 3 %), pv = 400 + 1000×% na de/at/chd
  (`Done/20261215140000_ir_dach_poznatost_01…05.sql`); **0,168 $** (procjena 0,15 $). Raspodjela: < 0,5 % 7.921 · 0,5–1 3.188 · 1–5 7.121 · 5–20 4.352 · 20–50 1.852 · ≥ 50 1.121.
- ✅ **Prijevod chf / chi** (15. 12.): 13.665 novih, Haiku Batch s razmišljanjem (opće imenice prevesti, imena i marke ostaju) **0,272 $** + dopuna 4 zahtjeva
  (max_tokens) 0,004 $; `prijevod_ir.py` sada čita i četveroznamenkaste brojeve (16.03.70_1000+). Pregled: isti naziv kao de uglavnom imena / mjesta / marke;
  opći pojmovi prevedeni (životinje, alati, bolnički odjeli, mišići, cvijeće 0 neprevedenih). `Done/20261215160000_ir_dach_prijevod_01…11.sql`.
- ✅ Provjera baze: de / at / chd / chf / chi po **25.557**, pv jednak na svima. Generator razlikovnih riječi izveden za svih 5 (de 90 %, chf 83 %, chi 84 % s riječju).
- **Ukupno DACH dopuna 15. 12.: ≈ 2,36 $** (pregled 1,92 + poznatost 0,17 + prijevod 0,28). Liga spremna za objavu.

## EXYU – dugi rep Sonnet agenti (15. 12. 2026)
- Bez Gemini paketa (Kresimir: ručno kopiranje predugo). `exyu/sonnet/uputa_agent.md` + `exyu/sonnet/ulaz/<šifra>.txt` (pitanje, granice, sve u igri).
- Pilot 1 Sonnet agent na 10 pitanja → prekratko i oprezno → uputa dopunjena („rijetko ≠ sumnjivo“, „Sedam zemalja – prođi svaku posebno“).
- Val 1: 8 Sonnet agenata iz pretplate (≈ 220k tokena po agentu, 15 min) → `exyu/odgovori/claude/` (9.579 redaka). **Agenti su dijelili privremenu
  datoteku i skripte nad cijelom mapom** – u drugom valu: samo Write, posebna mapa `claude2/`, bez skripti.
- Val 2 „zemlju po zemlju“: 4 agenta, 31 pitanje (`sonnet/ulaz2/` = baza + val 1) → `claude2/` 868 redaka, Claude izbacio 188 (`sonnet/izbaci2.json`).
- ✅ **U BAZI:** 10.212 novih na hr (`konacno.json`, `Done/20261215120000_ir_exyu_dopuna_claude_01…05.sql`) → **hr-EXYU 18.235** (prije 8.023).
- ✅ Poznatost Haiku Batch (hrvatski prompt) 0,128 $ + dopuna 0,017 $; Haiku često pisao «postotak<TAB>naziv» bez broja – `poznatost.py spoji`
  sada čita i to (po nazivu / po redu); 19 ručno (`exyu/poznatost/ispravci.json`).
- ✅ Prijevod sr/bs/sl/mk/sq Haiku Batch s razmišljanjem **0,508 $** (procjena 0,43 $); ispravci: mk 36 naziva s miješanim pismom, sr 3 ijekavice.
- ✅ Provjera: hr/sr/bs/sl/mk/sq po **18.235**, pv jednak; generator razlikovnih riječi za svih 6 (85–87 %). **Ukupno API 0,65 $.** Liga spremna za objavu.

## IR-V4 (pl-V4, izdanje 03) – 16. 12. 2026, dopuna gotova
- Prije dopune 75 pitanja preoblikovano da uključe Ukrajinu (pl/cs/sk/hu; `v4/ukrajina/`, `Done/20261216230000_ir_v4_ukrajina_pitanja.sql`).
- Val 1: 8 Sonnet agenata (`v4/odgovori/claude/`, 9.212 prijedloga) + val 2 samo Ukrajina, 4 agenta (`v4/odgovori/claude_ua/`, 640).
  Claudeov pregled `v4/ciscenje/` (`spoji.mjs`, `izbaci.json`: 603 izbačena) → **9.149 novih**, pv 400 (`v4/sql_v4.mjs`, `Done/20261216233000_ir_v4_dopuna_01…04`).
- Poznatost: `poznatost.py … v4` (poljski prompt, izdanje 03) za svih 16.885 → `Done/20261216235000_ir_v4_poznatost_*`; 37 rupa (max_tokens) zadržava stari pv.
- Prijevod `prijevod_ir.py … v4`: cs/sk/hu novih + 4.684 iz 14. 12. koji nisu bili prevedeni (`v4/fali_csskhu.json`), uk cijela liga + 167 pitanja
  (`v4/sql_uk_pitanja.mjs`); ispravci uk (miješano pismo) `v4/prijevod/ispravci_uk.tsv`. Pazi: `--fali` sada daje jedinstvene custom_id (prije prepisivao izlaze).
- Provjera: pl/cs/sk/hu/uk po 16.885, pv jednak; pitanja 167 × 5; razlikovne riječi za 5 jezika (84–89 %); `ir_regije.dopuna_gotova` postavljen.
- **API ukupno ≈ 0,84 $** (poznatost 0,12 · prijevod 0,71 · dopune 0,01).

## IR-BRIT (en-BRIT, izdanje 03) – 16. 12. 2026, dopuna gotova
- 8 Sonnet agenata (brit/sonnet/uputa_agent.md, ulazi brit/sonnet/ulaz) → 12.429 prijedloga; dup 32; Claude pregled izbacio 1.546 (brit/ciscenje/izb1-4.txt → izbaci.json) → **10.851 novih** (brit/sql_brit.mjs) → 24.224 odgovora.
- Linearna poznatost Haiku Batch (poznatost.py brit, engleski prompt): 0,145 $; 34 rupe (max_tokens) zadržavaju pv 400.
- Samo engleski – bez prijevoda. Razlikovne riječi en-BRIT:en (83 %). `ir_regije.dopuna_gotova` postavljen.

## IR-FR / FRMC (fr-FRMC, izdanje 03, fr + chf) – 16. 12. 2026, dopuna gotova
- 8 Sonnet agenata (frmc/sonnet/uputa_agent.md) → 7.465 prijedloga; dup 22; Claude pregled izbacio 1.003 (frmc/ciscenje/izb1-4.txt, `*` = cijelo pitanje) → **6.440 novih** → 18.020 odgovora.
- chf = kopija fr (nazivi i pitanja jednaki) – frmc/sql_frmc.mjs upisuje oba teksta; bez prijevoda.
- Linearna poznatost Haiku Batch (poznatost.py frmc, francuski prompt): 0,115 $. Razlikovne riječi fr-FRMC:fr i :chf (87 %). `dopuna_gotova` postavljen.

## IR-IBER (es-IBER, izdanje 03, es + pt + en; ca samo stari retci) – 16. 12. 2026, dopuna gotova
- 7 Sonnet agenata (iber/sonnet/uputa_agent.md, 154 pitanja) → 6.399 prijedloga; dup 28; Claude pregled izbacio 1.276 (iber/ciscenje/izb1-4.txt, `*` = cijelo pitanje, npr. 22.01.70) → **5.095 novih** (iber/sql_iber.mjs) → 15.440 odgovora.
- Linearna poznatost Haiku Batch (poznatost.py iber, španjolski prompt, uključuje ca retke): 0,106 $; 67 rupa (max_tokens) zadržava pv 400.
- Prijevod novih na pt (europski) i en (Gibraltar) Haiku Batch (prijevod_ir.py iber): 0,116 $; ispravci aliasa (doslovni prijevodi naziva, preopći aliasi) `iber/prijevod/ispravci_{pt,en}.tsv`. Novi odgovori bez ca.
- Provjera: es/pt/en po 15.440, ca 10.345; pv jednak. Razlikovne riječi es 88 %, pt 85 %, en 84 %, ca 89 %. `ir_regije.dopuna_gotova` postavljen. **API ukupno ≈ 0,22 $.**

## IR-BENELUX (nl-BENELUX, izdanje 03, nl + fr + de + lb) – 16. 12. 2026, dopuna gotova
- 8 Sonnet agenata (benelux/sonnet/uputa_agent.md, 174 pitanja; Valonija i Luksemburg posebno) → 6.133 prijedloga; dup 38; Claude pregled izbacio 984 (benelux/ciscenje/izb1-3.txt, `*` = cijelo pitanje: 01.03.206, 21.05.205, 21.06.70, 22.01.70, 22.01.71) → **5.111 novih** (benelux/sql_benelux.mjs, samo nl) → 14.205 odgovora.
- Linearna poznatost Haiku Batch (poznatost.py benelux, nizozemski prompt, svi jezici): 0,098 $; 9 rupa (max_tokens), 11 odgovora ostaje na pv 400.
- Prijevod novih na fr (belgijski), de (LU/Istočna Belgija) i lb Haiku Batch (prijevod_ir.py benelux): 0,159 $; ispravci `benelux/prijevod/ispravci_{fr,de,lb}.tsv` (preopći aliasi, okkernoot = orah, Pokémon u lb po njemačkom).
- Provjera: nl/fr/de/lb po 14.205; pv jednak. Razlikovne riječi nl 92 %, fr 86 %, de 91 %, lb 93 %. `ir_regije.dopuna_gotova` postavljen. **API ukupno ≈ 0,26 $.**

## IR-NORD (sv-NORD, izdanje 03, sv + nb + da + fi + is + et + lv + lt) – 17. 12. 2026, dopuna gotova
- 8 Sonnet agenata (nord/sonnet/uputa_agent.md, 170 pitanja; osam zemalja posebno, Island/Finska/Baltik posebno dopuniti) → 6.783 prijedloga; dup 49;
  Claude pregled izbacio 503 (nord/ciscenje/izb1-4.txt, `*` = cijelo pitanje: 01.06.175 izmišljene „Xregionen“, 22.01.71) → **6.231 novih** (nord/sql_nord.mjs) → 15.289 odgovora.
  `ciscenje/spoji.mjs` normalizira ø/æ/ð/þ.
- Linearna poznatost Haiku Batch (poznatost.py nord, švedski prompt, svi jezici): 0,099 $; 30 rupa (max_tokens) ostaje na pv 400.
- Prijevod novih na nb/da/fi/is/et/lv/lt Haiku Batch (prijevod_ir.py nord): 0,423 $ (procjena 0,356 $) + popravak 0,002 $ (et 31, lt 102 nedostajalo).
  lv paket 12.03–13.02 dvaput vratio švedske nazive s finskim aliasima (ulazni aliasi agenata su višejezični) → `izlaz_odbaceno/`, Claude ručno
  `prijevod/ispravci_lv.tsv` (cipele, tkanine, nakit, torbe, kape); et 23.02.70 (umjetnički pravci) `ispravci_et.tsv`.
- Provjera: svih 8 jezika po 15.289, pv jednak (0 razlika). Razlikovne riječi sv 92 %, nb 91, da 90, fi 91, is 91, et 91, lv 87, lt 88 %. `ir_regije.dopuna_gotova` postavljen.
  **API ukupno ≈ 0,52 $.**

## IR-JIE (ro-JIE, izdanje 03, ro + bg + el + sq) – 17. 12. 2026, dopuna gotova
- 8 Sonnet agenata (jie/sonnet/uputa_agent.md, 171 pitanje; pet zemalja posebno, MD/BG/GR/AL posebno dopuniti) → 5.518 prijedloga; dup 1.332, naziv na ćirilici/grčkom 28;
  Claude pregled izbacio 636 (jie/ciscenje/izb.txt → izbaci.json; `*` = 13.01.190 gradovi iz krimića, 17.02.190 karnevali – generički gradovi) → **3.522 novih** → 11.425 odgovora.
  `ciscenje/spoji.mjs`: ćirilični/grčki aliasi OSTAJU (naziv mora biti latinica).
- Poznatost (poznatost.py jie, rumunjski prompt, SVI odgovori – liga je prije imala samo 5 pv): 0,079 $; 0 rupa.
- Prijevod novih na bg/el/sq (prijevod_ir.py jie): 0,137 $ (procjena 0,093 $ – izlaz opet veći od procjene). 1 el redak (Velniș) ručno.
- Provjera: 4 jezika po 11.425, pv jednak. Razlikovne riječi ro 89 %, bg 87, el 88, sq 88 %. `dopuna_gotova` postavljen. **API ukupno ≈ 0,22 $.**

## IR-ISTOK = Kavkaz (az-ISTOK, izdanje 03, az + ka + hy) – 17. 12. 2026, dopuna gotova
- 8 Sonnet agenata (istok_az/sonnet/uputa_agent.md, 161 pitanje, AZ/GE/AM posebno) → 4.042 prijedloga; spajanje `alati_sonnet/spoji_reg.mjs istok_az` (dup 7, pismo 14);
  Claude pregled izbacio 174 (istok_az/ciscenje/izbaci.json) → **3.847 novih** (`alati_sonnet/sql_reg.mjs`) → 9.321 aktivnih.
- Poznatost (poznatost.py istok_az, azerbajdžanski prompt, svi odgovori): 0,074 $; 13 rupa (max_tokens) ostaje na pv 400.
- Prijevod na ka/hy (prijevod_ir.py istok_az): 0,111 $. **Haiku je u dijelu izlaza vratio 4 stupca (nr, izvor, prijevod, aliasi)** → `ima()` za istok_az/v4 pomiče stupac;
  ka paket 007 vraćen neprevedeno → Claude ručno `istok_az/prijevod/ispravci_ka.tsv` (~140 redaka: sredstva za čišćenje, začini, kobasice, salate, kava, kolači).
- Usput: 15 zaostalih ukrajinskih odgovora isključeno (kartice Kijev/Lavov, ukrajinski alati, predmeti, .укр, Kyivstar TV), 9 hy i 3 ka naziva s krivim pismom ispravljeno
  (Done/20261217230000_ir_istok_az_ostaci_ua.sql). Aktivno 9.306.
- Provjera: az/ka/hy po 9.306, pv jednak. Razlikovne riječi az/ka/hy 88 %. `dopuna_gotova` postavljen. **API ukupno ≈ 0,19 $.**
- Kratka lista i dalje: 13.01.220 (2 odgovora), 22.04.220 (5).

## IR-TR = Simplon (tr-SIMPLON, izdanje 03, tr + de + at + fr + nl) – 17. 12. 2026, dopuna gotova
- 8 Sonnet agenata (simplon/sonnet/uputa_agent.md, Turska + turska dijaspora DE/AT/NL/BE/FR) → 8.009 prijedloga; dup 85;
  Claude pregled izbacio 376 (simplon/ciscenje/izbaci.json; brane umjesto jezera, mješavine začina, top-lige u 2./3. ligi, US/UK slatkiši, igrači bez nastupa na SP …)
  → **7.548 novih** → 16.457 odgovora.
- Poznatost (poznatost.py simplon, turski prompt, svi odgovori): 0,114 $; 223 rupe (max_tokens) ostaju na pv 400.
- Prijevod na de/fr/nl (prijevod_ir.py simplon): 0,220 $ (+ nl popravak 63 retka ≈ 0 $). Ispravci `simplon/prijevod/ispravci_{fr,nl}.tsv` (zračne luke fr ostale „Havalimanı“, doline nl, otoci).
  Turska mjesta, jela i serije ostaju na turskom (namjerno).
- **at = kopija de** (prijevod_ir ne pokriva at): Done/20261217223500_ir_simplon_at_iz_de.sql (novi retci + pv s tr).
- Provjera: tr/de/at/fr/nl po 16.457, pv jednak. Razlikovne riječi tr 89 %, de/at 91, fr 88, nl 91 %. `dopuna_gotova` postavljen. **API ukupno ≈ 0,33 $.**

## Usput 17. 12.: IR-V4 prijevodi s pomaknutim stupcem
- Isti 4-stupčani Haiku izlaz u v4: 61 hu i 9 cs redaka imali poljski/mađarski izvorni naziv (Done/20261217233000_ir_v4_prijevod_pomak.sql);
  cs i sk za 11.03.160_029–065 i 11.03.71_025–048 bili neprevedeni poljski → Claude ručno (Done/20261217233500_ir_v4_cs_sk_medicina.sql).
- exyu/jie 4-stupčani retci su u redu (2. stupac = prijevod, 3. = dodatak), ne diraju se.
- 17./18. 12. (Kresimir): Kavkaz 13.01.220 prošireno na „autor krimića/trilera koji se čita u GE/AM/AZ“ (az/ka/hy); 7 autora rođenih u regiji = raketa (jackpot),
  +61 prevođeni autor (svjetski i ruski) → 68 odgovora (Done/20261217235500_…, 20261218000000_ir_istok_az_13_01_220_prosireno.sql).

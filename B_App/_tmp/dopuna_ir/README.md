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

---
name: sadrzaj-duel
description: Izrada duel pitanja i oznaka za Skretnicu u igri Wie weit? iz odgovora gotovih lista (KO, IR, nacionalne) - pravila za pitanje i distraktore, živi bazen koji raste, kamo koje pitanje ide, prijevod 1:1, provjera i popravak, naredbe. Koristi za nova duel pitanja, provjeru distraktora, Skretnicu, duel paket izdanja ili kad Kresimir spomene duel, distraktore ili skretnice.
argument-hint: "ed_04 ko | ed_04 ir EXYU | ed_04 nac HR"
---

# Duel i Skretnica

## Živi bazen (Kresimir 22. 12. 2026)

- **Duel pitanje se piše jednom po jeziku i ostaje zauvijek.** Pitanja ranijih izdanja ostaju u igri, novo izdanje samo dodaje paket. Isto vrijedi za prijevode.
- **Ništa ne isključujemo i ne postrožujemo granice koje su već određene.** Pitanje s greškom ide na popravak, ne u smeće.
- Isti odgovor smije doći opet, ali s drugim pitanjem. Zato alat uspoređuje novo pitanje s cijelim bazenom tog jezika.

| Bazen odgovora | Piše se | Ide u |
|---|---|---|
| KO | jednom, na engleskom | **sve** jezike, prijevod 1:1 |
| IR | jednom po regiji, na jeziku izvora lige | jezične pakete te regije, prijevod 1:1 |
| nacionalni | jednom, na jeziku zemlje | samo paket te zemlje |

BE, IE, ME, MD, AL i XK nemaju svoj duel paket, jer duel ide po jeziku. Njihova pitanja idu u zajednički jezični paket, a **zemlja uvijek piše u pitanju**
(Claudeov prijedlog od 22. 12.; Kresimir ga nije ni potvrdio ni odbio, pa ga podsjeti prije nacionalnog dijela).

## Pravila za pitanje

- 4 odgovora, točno 1 ispravan. Stil **B** (trag: činjenica koja vrijedi samo za točan odgovor) ima prednost pred **A** (pripadnost: „Što od ovoga je …?“).
- Pitanje ne odaje odgovor, ni dijelom riječi. Činjenica mora biti sigurna; ako nije, pitanje se ne piše.
- KO i IR: ništa što ovisi o riječi, pisanju ili početnom slovu, jer se prevodi 1:1.

- U tekstu u bazi nema oznaka: ni `*` ispred točnog odgovora, ni `*naslov*` u pitanju ili objašnjenju. Igra ih prikazuje doslovno, a `*` odaje odgovor (27. 12. očišćeno 20.000 redaka ed_02 i ed_03). Prije SQL-a potražiti `*`; smiju ostati samo pravi nazivi (*NSYNC, M*A*S*H, Q*bert).

## Distraktori

- Iste vrste i slične duljine kao točan odgovor, stvarna mogućnost koju bi igrač odabrao. Bez šaljivih i bez stalno istih.
- Kod stila A **ne smije biti na našoj listi, a mora i stvarno biti netočan**: lista je otvorena, pa „nije na listi“ još ne znači „netočno“.
- Kod stila B smije biti s liste, jer ga trag čini netočnim.

## Skretnica

Skretnica pokaže pitanje i samo **jedan** odgovor; igrač kaže točno ili netočno. Distraktor koji u duelu ne smeta ondje je očit („Mehl“ za prašak za pranje).

| Oznaka pisca | U bazi `duell_optionen.weiche` | Značenje |
|---|---|---|
| `*` | null | točan odgovor |
| `+` | true | netočan, ali uvjerljiv i kad stoji sam |
| `-` | false | sam je očito netočan; u Skretnicu ne ide, **u duelu ostaje** |

Cilj su barem dva `+` po pitanju. Bez ijednog `+` pitanje dobiva `duell_fragen.weiche_grund = 'bez_distraktora'` i ne ide u Skretnicu, inače `'ok'`.
Oznaka se daje jednom na izvorniku i prenosi s prijevodom (isti broj odgovora 1-4).

Otvoreno (Sprint 99, provjereno u bazi 22. 12.): funkcija `weiche_niz_bauen` još ne čita `weiche`, a stara pitanja (ed_02, ed_03) nisu ocijenjena. Dok se 99-05 ne izvede, oznake
nemaju učinka. Pojedinosti: `A_Doku/AC_Sprint/Sprint-99/99_Sprint_Skretnica_kvaliteta_tvrdnji.md`.

## Postupak

Prije slanja učitaj `sadrzaj-baza` (procjena, „da“). Iz `B_App/`: `py -X utf8 tools/izdanje/duel.py <ed> <ko|ir|nac> <igra> <korak>`

1. `izvor`: ciljevi su poznati odgovori. KO `pv ≥ 10400` (zna ih oko 10 % ljudi); IR i nacionalne uz `--po 15` po pitanju.
2. `pisanje --da` → `preuzmi` → `spoji` (oblik, distraktor na listi, odaje odgovor, već postoji)
3. `popravak --da` i `distraktori --da` → `preuzmi` → `spoji`. Haiku rado ubaci jedan smiješan distraktor; ovaj korak ga zamijeni uvjerljivim.
4. Pregled svakog pitanja. **Iz pretplate (Kresimir 22. 12., kad ima limita):** `paketi` → Sonnet agenti po `tools/izdanje/upute/duel_pregled.md`, 4-5 paketa po agentu → `spoji`. Batchem: `provjera --da` → `primijeni` → `popravak`. Što i dalje ne valja, popravi Claude ručno.
5. `uzorak 30`: pročitaj ih kao igrač. Pogledaj i raspodjelu `+` koju ispiše `spoji`.
6. Prijevod iz pretplate: odlomak „Prijevod iz pretplate“ niže. Varijante (at, chd, chf, chi, us, au, cae, sr, bs): `duel_varijanta.py`, uputa `duel_varijanta.md`.
7. SQL: `py -X utf8 tools/izdanje/duel_sql.py 04 ko <j> …` (neaktivno, `in_arbeit`, smije se ponoviti). Pokreće ga Kresimir: `izvedi_sql.ps1 -Uzorak "20261223*_ed04_duel_ko_*.sql"`. Datoteke koje su već u `Done/` ne slagati ponovno bez razloga. **Nova skupina s vlastitim jezikom (varijanta) mora u `duell_quelle_jezik`** (inače ide u osnovni jezik, npr. es-MX u `es`; popravljeno 28. 12., zatim `reindex` dva indeksa `duell_fragen_jezik*`).
8. Kresimir: čarobnjak Duel i Skretnica, korak Izdanja, pa Skretnica (osvježenje).

Upute za Haiku su u `tools/izdanje/upute/duel.md`: promjena pravila ovdje znači promjenu i ondje.

## Trošak (stvarno, ed_03)

Pisanje ≈ 0,10 $ na 1.000 pitanja, provjera ≈ 0,01 $, prijevod s provjerom ≈ 0,09 $ na 1.000 pitanja **po jeziku**. Prijevod je gotovo sav trošak.

## Pouke iz ed_04 KO (22. 12. 2026.)

Redoslijed koji je dao dobar rezultat: Haiku piše → `distraktori` → Sonnet pregled (`paketi`, `duel_pregled.md`) → **slijepo rješavanje** (`duel_slijepo.md`, usporedba `duel_slijepo.py 04 ko`) → ručni ispravci (`duel_rucno.py`) → sve naknadno promijenjeno još jednom naslijepo → `gotovo_en-GB.json`.
- Haiku sam nije dovoljan: Sonnet je promijenio 40 % pitanja. Slijepi krug je nakon toga označio još 23 od 8.472 (krivi Oscar, zastarjelo, dva točna, isti pojam pod dva imena).
- Slijepi krug slabo vidi da pitanje odaje odgovor. To traži skripta (zajednički korijen riječi), a odlučuje agent.
- Nakon spajanja provjeriti da je ispravak **stvarno** u `kandidati.json`: stara zamjena distraktora jednom je poništila kasnije ispravke.
- Agentu izričito dati popis šifri koje mora riješiti; jedan je dio pitanja s „Problem:“ preskočio.
- Objašnjenje vidi igrač: bez „believable“, „plausible“, „wrong“, „correct“.
- Engleski je britanski (Aubergine, Torch, Aeroplane, Trainer); liste imaju i američke oblike.
- Paralelni agenti ne smiju dijeliti pomoćne datoteke; najsigurnije je samo alat Write.
- Potrošnja: 33 Sonnet agenta za 8.500 pitanja = oko 2 % tjednog limita Ultre (tjedan s 2× limitom).

## Prijevod iz pretplate (ed_04 KO, od 22. 12.)
Alat `tools/izdanje/duel_prijevod.py 04 ko …`, upute `duel_prijevod.md`, `duel_prijevod_pregled.md`, `duel_slijepo.md`. Redoslijed po jeziku:
1. `pripremi <j>` → 17 Sonnet agenata (po 5 paketa od 100; Haiku se pokazao preslabim) → `spoji <j>` (popis u `<j>/provjeri/`).
2. 17 Sonnet pregleda (po 5 paketa) po `<j>/uputa_pregled.md` → `spoji <j>`.
3. `slijepo <j>` → 5 Sonnet agenata po 5 datoteka → `usporedi <j>` → ručni ispravci u `<j>/pregled/z_rucno.txt`.
- **Haiku ponekad pomakne redoslijed odgovora** (njemački: četrdesetak pitanja, u paketu 69 čak 18), pa bi krivi odgovor bio točan. Zato izlaz mora imati oznaku `*`/`-`, a `spoji` javlja „KRIVA OZNAKA TOČNOG“. Slijepa provjera se ne preskače.
- Najčešća greška prijevoda: pitanje odaje odgovor (složenice, isti korijen). Sonnet je u njemačkom ispravio oko 23 % pitanja.
- Engleski izvor se mijenja samo ovako: `duel_rucno.py` / `izlaz_objasnjenja/9_rucno.txt` (čita se zadnja) → `duel_gotovo.py` (čuva redoslijed odgovora, piše `prijevod/izmijenjeno.txt`) → `duel_prijevod.py … izvor`. Nakon toga izmijenjena pitanja prenijeti u gotove jezike.
- Kad se distraktor zamijeni, objašnjenje se piše nanovo: 623 objašnjenja bila su netočna ili o krivom pojmu, nađena tek potpunim čitanjem (`duel_objasnjenja.md`).
- **Voditelj po jeziku** (`upute/duel_voditelj.md`): jedan Sonnet agent pokreće prijevod, pregled i slijepu provjeru i vraća samo nalaz.
- Hrvatski: Haiku je bio slab, Sonnet je prepravio 6.534 od 8.497 pitanja. Naslovi se na kraju ujednačuju skriptom (`duel_naslovi_hr.py`). Oznaka `*` ne sprječava zamjenu tekstova: `duel_pomak.py 04 ko <j> de hr` traži imena na krivom mjestu.
- U slijepoj provjeri „KRIVO“ je češće greška agenta nego pitanja: svaki nalaz pročitati, ključ ne mijenjati naslijepo. Prave greške: sinonimi (vrtuljak/karusel, bingo/tombola) i pitanja o britanskom nazivu.
- **Kasne izmjene:** nakon svake promjene izvora `prijevod/izmijenjeno.txt` kopirati u `kasne_izmjene.txt`; gotov jezik se usklađuje jednim Sonnet agentom po `upute/duel_kasne_izmjene.md` (ispis blokova: `duel_blok.py`). Prije SQL-a zadnji krug za sve jezike.
- **Loši netočni odgovori za prijevod** (izbjeći već u engleskom): srodne riječi koje su drugdje sinonimi (kardigan uz jaknu, astronaut/kozmonaut, elf/goblin, tifus/pjegavac, kašmir = paisley), igre riječi u nazivu (crop, bread and butter pickles), riječ bez prijevoda (hatchling), naziv emojija kao odgovor, pitanje u jednini uz odgovore u množini.
- Slijepi rješavači znaju pomaknuti niz odgovora (nizovi „KRIVO“ s očito točnim ključem): odgovor se piše uz šifru, bez naknadnog pridruživanja skriptom; nula grešaka na cijelom jeziku = ponoviti s novim agentima.
- Najviše 64 istodobna podagenta u sesiji: oko 3–4 jezika odjednom.
- Potrošnja: oko 1–1,5 % tjednog limita (Ultra) po jeziku.

## Potrošnja i redoslijed (pouka 22. 12. 2026.)
- KO ed_04 (8.497 pitanja × oko 35 jezika) potrošio je oko 68 % tjednog limita Ultre s 2× limitom u jednom danu, **do 2 % po jeziku**. Prije svakog novog kruga (IR, nacionalna) pokazati broj pitanja, broj jezika i procjenu. Na 90 % ne pokretati ništa novo i javiti se.
- **Izvor zaključati prije prvog prijevoda.** Izmjene izvora tijekom prijevoda (225 pitanja) tražile su još jedan krug u gotovo svakom jeziku. Primjedbe iz prijevoda skupljati u `duel/<igra>/odgodeno.txt` i riješiti jednom zakrpom na kraju.
- U prvi pregled prijevoda odmah uključiti: strojne sumnje, engleske ostatke (`duel_englesko.py popis`), odgovore koji su u tom jeziku također točni.
- `duel_englesko.py prosiri` ispis uvijek pročitati: ista riječ može biti marka, klub ili jezik (Lotus, Hearts, Penguin, Mohawk).
- Mali jezici (lb, ga, mt, is) trebaju jači jezični pregled; naslovi po znanju modela nisu provjereni.

## IR izvori iz pretplate (ed_04, 22. 12. 2026.)
Tijek po regiji vodi jedan voditelj po `tools/izdanje/upute/duel_ir_voditelj.md`: `duel.py 04 ir <R> izvor --po 15` → `pisi_paketi` → Sonnet piše → `spoji` → `paketi` (pregled) → `slijepo` → `duel_slijepo.py` → ručno → `duel_ir_zakljucaj.py`.
- 12 regija, 31.026 pitanja: oko 10-14 % tjednog limita (2× Ultra). Najviše 6-7 regija istodobno.
- Slijepi krug s 0 krivih nije dokaz (isti model piše i rješava): uvijek i jedno strogo čitanje s objašnjenjima (`duel_drugo_citanje.md`). Ono nalazi imena, jezik i slaba objašnjenja, 1-3 % pitanja.
- Isti pojam u više lista daje gotovo isto pitanje; voditelj na kraju traži parove s istim točnim odgovorom.
- Šifre se među regijama ponavljaju s drugim odgovorom: u ID pitanja mora ući regija. Prijenos oznaka ili tekstova nikad po rednom broju u ID-u, nego po šifri izvora (greška 99-04).
- Agentima izričito zabraniti brisanje i pisanje u `/tmp` (to je korisnikov Temp).

## Duel postoji samo po jeziku (Krešimir, 27. 12. 2026.)
- Interrail i kontinentalna igra nemaju svoj duel. Ne govoriti „IR duel“ ni „KO duel“; to su duel pitanja jezika X, napisana iz odgovora tih lista.
- Pitanja iz IR lista ne prevode se: svako ide samo u duel jezika na kojem je napisano (`tools/izdanje/duel_dopuna_sql.py`).
- Prije upisa usporediti s pitanjima tog jezika u bazi; isti odgovor i preklapanje riječi pitanja od 0,5 naviše = isto pitanje, preskače se.

## Zemlje izvan Europe (27. 12. 2026.)
- Tijek kao za IR izvore, i za `nac`; voditelj po `duel_ir_voditelj.md` (zadnji odlomak). Glavna sesija: `spoji` → `duel_ir_zakljucaj.py 04 <mapa>` → `duel_svijet_sql.py 04 <vrijeme> <jezik>`. Zaključavati mapu po mapu: ostale odmah vide nova ponavljanja.
- **Prije SQL-a pretražiti pitanja na proste i uvredljive riječi i novije tragedije** (pucnjave, ubojstva djece); izbaciti ili zamijeniti preko `svijet_zakrpa.json`. Slijepi krug i pregled to ne javljaju.
- `bez_kurziva` pokvari M*A*S*H u MAS*H; velika početna slova odgovora ujednačuje `duel_svijet_sql.py`. Quebec: bez razmaka ispred ? ! ;
- Potrošnja: 43.000 pitanja = oko 17 % tjednog limita (Ultra 2x), 8-9 voditelja odjednom prolazi.
- **Varijanta za novu zemlju** (npr. mxs iz es, caf iz fr): redak u `duel_varijanta.py` (`IZ`) i `upute/duel_varijanta.md`, pa jedan voditelj po `upute/duel_varijanta_voditelj.md`; oko 1,5 % tjednog limita. Naslove filmova i serija glavna sesija pročita posebno: ondje ostaje najviše europskih inačica. Na kraju usporediti s pitanjima iz listi iste zemlje (`svijet_ponavlja_ko.json`).

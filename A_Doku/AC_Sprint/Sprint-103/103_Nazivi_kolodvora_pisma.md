# Sprint 103 – nazivi kolodvora na jeziku i u pismu igrača (sve karte, svi jezici)

Stanje: **GOTOVO 23. 12. 2026**, samo baza (bez builda). Povod: Kresimir vozi Balkan na hrvatskom, a mjesta u Srbiji, Crnoj Gori i
Sjevernoj Makedoniji su na ćirilici. Zahtjev: „nakon ovoga posla sve mora biti ispravno u bazi za sve jezike i pisma“.

## Pravilo
Za svaku aktivnu kartu, svaki jezik naziva (36: az bg bs cs da de el en es et fi fr ga hr hu hy is it ka lt lv mk mt nb nl pl pt ro ru
sk sl sq sr sv tr uk; varijante i ca/lb/la koriste osnovni jezik) i svaki kolodvor igrač vidi naziv u pismu svog jezika:
ćirilica bg mk ru uk, grčki el, gruzijski ka, armenski hy, ostalo latinica (sr u igri latinicom).

## Izvedba (sve u `B_App/supabase/migrations/Done/`)

| # | SQL | Što |
|---|---|---|
| 103-01 | `20261223230100_nazivi_01_s_drugih_karata.sql` | naziv koji fali preuzet s druge karte za isti kolodvor (isti id i položaj), najprije karta države; time vraćen i 181 naziv izgubljen pri slaganju IR/KO karata (IR-EXYU hr 57, IR-DACH fr/it 68, KO-EU en 26, IR-FR 24, IR-APEN it 6) |
| 103-02 | `20261223230200_nazivi_02_prikaz_carobnjak.sql` | `igra_daten`: nazivi na jeziku igre (Balkan hr: Skoplje, Bitolj, Podgorica); `orte_sprache`: bez naziva na jeziku igrača, a izvorni u drugom pismu → engleski (zaštita za buduće kolodvore); `netz_ir_tekstovi` (čarobnjaci): postojeći redak s praznim nazivom dobiva naziv s karte države |
| 103-03 | `20261223230300_nazivi_03_dio01.sql` | **9.842** naziva (karta × jezik × kolodvor): Wikidata 137, ostalo 5.397 jedinstvenih (jezik × kolodvor) – Haiku (12 agenata), Sonnet pregled (211 ispravaka), strojna provjera pisma i azbuke (mk/bg/ru/uk) |
| 103-04 | `20261223230400_nazivi_04_stari_neispravni.sql` | 81 stari neispravan naziv: slova drugog pisma koja izgledaju isto (az s ćiriličnim а/о, ru s grčkim ο, mk „Тулузa“), krivo pismo (sr Камјанске, ka napisan armenski), zagrade |
| 103-05 | `20261223230500_nazivi_05_mikkeli_nb.sql` | nb Mikkeli (S:t Michel je švedski) |

## Provjera (23. 12. 2026)
- Praznine u pismu: **0** (prije 9.911). Izgubljeni nazivi IR/KO karata: **0** (prije 181).
- Revizija svih 66.457 naziva: 4 dopuštene iznimke (sv „S:t Michel“, bg „Дробета – Турну Северин“ na dvije karte).
- 52 aktivne igre na svom jeziku: 4.073 naziva, **0** u krivom pismu. Uzorak igrača na drugom jeziku (KO-EU mk/hr/el/hy, Balkan de/ka): 0.
- Provjera za ubuduće: `B_App/tools/nazivi_provjera.sql` (pokrenuti nakon nove karte, „Dodaj zemlju“ ili novih kolodvora).

## Nova karta ili novi kolodvori
1. `tools/nazivi_provjera.sql` – praznine.
2. Wikidata (rdfs:label po Q-broju), zatim agenti za ostatak (popis: jezik, id, izvorni, engleski, zemlja → naziv), Sonnet pregled,
   strojna provjera pisma i azbuke, SQL samo za prazne nazive. Skripte: `B_App/tools/nazivi/` – `praznine_izvoz.sql` (izvoz praznina u gap.json), `wikidata.mjs`, `spoji.mjs`, `provjeri.mjs`, `sql.mjs` (radna mapa kao argument).

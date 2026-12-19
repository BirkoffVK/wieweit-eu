# ed_04 / ir / ir-ISTOK

## Korak 1 – izvoz (17. 12. 2026 18:11)
Izvor **az-ISTOK** (az), razina `ir:IR-ISTOK`, 161 postojećih pitanja (sva izdanja).

| Područje | Postoji | Podgrupa | Kandidata | U izdanje |
|---|---|---|---|---|
| geografie | ed_03 16 | 18 | 26 | 21 |
| natur | ed_03 25 | 18 | 26 | 21 |
| essen | ed_03 27 | 18 | 26 | 21 |
| sport | ed_03 14 | 18 | 26 | 21 |
| kultur | ed_03 16 | 18 | 26 | 21 |
| wissenschaft | ed_03 22 | 18 | 26 | 21 |
| alltag | ed_03 25 | 18 | 26 | 21 |
| offen | ed_03 16 | 18 | 26 | 21 |

## Korak 2 – teme iz banke (17. 12. 2026 18:11)
208 tema (`izvor/teme.json`, zapis u `banka/iskoristeno.tsv`).

| Područje | Tema | L / M / S |
|---|---|---|
| geografie | 26 | 11 / 15 / 0 |
| natur | 26 | 13 / 10 / 3 |
| essen | 26 | 17 / 6 / 3 |
| sport | 26 | 18 / 8 / 0 |
| kultur | 26 | 17 / 7 / 2 |
| wissenschaft | 26 | 17 / 6 / 3 |
| alltag | 26 | 17 / 7 / 2 |
| offen | 26 | 16 / 7 / 3 |

## Korak 2 – teme iz banke (17. 12. 2026 18:21)
208 tema (`izvor/teme.json`, zapis u `banka/iskoristeno.tsv`).

| Područje | Tema | L / M / S |
|---|---|---|
| geografie | 26 | 11 / 15 / 0 |
| natur | 26 | 13 / 10 / 3 |
| essen | 26 | 17 / 6 / 3 |
| sport | 26 | 18 / 8 / 0 |
| kultur | 26 | 17 / 7 / 2 |
| wissenschaft | 26 | 17 / 6 / 3 |
| alltag | 26 | 17 / 7 / 2 |
| offen | 26 | 16 / 7 / 3 |

## Batch pisanje_ir-ISTOK poslan (17. 12. 2026 18:26)
- msgbatch_013KatdSfD5t3SULW61mXipN: 129 zahtjeva, procjena 0.14 $

## Batch pisanje_ir-ISTOK_20261217_1826 preuzet (17. 12. 2026 18:36)
- ulaz 121,891 · izlaz 511,773 tokena · **0.134 $**

## Korak 3 – kandidati (17. 12. 2026 18:36)
209 kandidata, 2723 odgovora.

## Korak 4 – strojna provjera (17. 12. 2026 18:36)
209 kandidata → **158 dalje** (53 sumnjivih u pregled), 51 izbačeno (`pregled/izbaceno_strojno.json`).

## Korak 5 – pregled (17. 12. 2026 19:17)
158 → **113** (izbačeno 46; odgovora maknuto 23).

## Korak 6 – dugi rep (17. 12. 2026 20:40)
3349 novih odgovora; ukupno 5195.

## Batch poznatost_ir-ISTOK poslan (18. 12. 2026 08:22)
- msgbatch_01F6NqbYuwczcpM2SdyFbdQu: 339 zahtjeva, procjena 0.03 $

## Batch poznatost_ir-ISTOK_20261218_0822 preuzet (18. 12. 2026 08:29)
- ulaz 285,411 · izlaz 79,178 tokena · **0.034 $**
- greške: ['z__K1104_01__0__1: prekinuto (max_tokens)']

## Korak 7 – poznatost (18. 12. 2026 08:29)
pv = 400 + 1000 × medijan %; rupa (bez procjene, pv iz stupnja 1–5): 0.

## Korak 8 – odabir po matrici (18. 12. 2026 08:33)
113 pitanja u izdanje, 0 u rezervu (`final/rezerva.json`), kratkih lista 1.

| Područje | L | M | S | Ukupno | Fali |
|---|---|---|---|---|---|
| geografie | 6 | 2 | 1 | 9 | 12 |
| natur | 4 | 2 | 0 | 6 | 15 |
| essen | 9 | 4 | 2 | 15 | 6 |
| sport | 10 | 4 | 2 | 16 | 5 |
| kultur | 11 | 4 | 2 | 17 | 4 |
| wissenschaft | 10 | 4 | 2 | 16 | 5 |
| alltag | 13 | 5 | 2 | 20 | 1 |
| offen | 8 | 4 | 2 | 14 | 7 |

Simulacija generatora paketa (medijan 15 izvlačenja): **6 dana** bez ponavljanja.

**Manjak (O4, javiti Kresimiru):** {'geografie': 12, 'natur': 15, 'essen': 6, 'sport': 5, 'kultur': 4, 'wissenschaft': 5, 'alltag': 1, 'offen': 7}

## Korak 8 – odabir po matrici (18. 12. 2026 09:57)
141 pitanja u izdanje, 2 u rezervu (`final/rezerva.json`), kratkih lista 1.

| Područje | L | M | S | Ukupno | Fali |
|---|---|---|---|---|---|
| geografie | 8 | 4 | 2 | 14 | 7 |
| natur | 7 | 2 | 1 | 10 | 11 |
| essen | 12 | 4 | 2 | 18 | 3 |
| sport | 12 | 5 | 2 | 19 | 2 |
| kultur | 12 | 4 | 2 | 18 | 3 |
| wissenschaft | 13 | 5 | 2 | 20 | 1 |
| alltag | 13 | 5 | 3 | 21 | – |
| offen | 13 | 5 | 3 | 21 | – |

Simulacija generatora paketa (medijan 15 izvlačenja): **10 dana** bez ponavljanja.

**Manjak (O4, javiti Kresimiru):** {'geografie': 7, 'natur': 11, 'essen': 3, 'sport': 2, 'kultur': 3, 'wissenschaft': 1}

## Korak 8 – odabir po matrici (18. 12. 2026 10:22)
167 pitanja u izdanje, 17 u rezervu (`final/rezerva.json`), kratkih lista 2.

| Područje | L | M | S | Ukupno | Fali |
|---|---|---|---|---|---|
| geografie | 13 | 5 | 3 | 21 | – |
| natur | 13 | 5 | 3 | 21 | – |
| essen | 13 | 5 | 3 | 21 | – |
| sport | 13 | 5 | 2 | 20 | 1 |
| kultur | 13 | 5 | 3 | 21 | – |
| wissenschaft | 13 | 5 | 3 | 21 | – |
| alltag | 13 | 5 | 3 | 21 | – |
| offen | 13 | 5 | 3 | 21 | – |

Simulacija generatora paketa (medijan 15 izvlačenja): **20 dana** bez ponavljanja.

**Manjak (O4, javiti Kresimiru):** {'sport': 1}

## Korak 8 – odabir po matrici (18. 12. 2026 10:28)
180 pitanja u izdanje, 4 u rezervu (`final/rezerva.json`), kratkih lista 3.

| Područje | L | M | S | Ukupno | Fali |
|---|---|---|---|---|---|
| geografie | 13 | 6 | 3 | 22 | 2 |
| natur | 15 | 6 | 3 | 24 | – |
| essen | 15 | 6 | 3 | 24 | – |
| sport | 13 | 5 | 2 | 20 | 4 |
| kultur | 14 | 6 | 3 | 23 | 1 |
| wissenschaft | 14 | 6 | 3 | 23 | 1 |
| alltag | 13 | 5 | 3 | 21 | 3 |
| offen | 14 | 6 | 3 | 23 | 1 |

Simulacija generatora paketa (medijan 15 izvlačenja): **20 dana** bez ponavljanja (najmanje u 50 izvlačenja: 20).

**Manjak (O4, javiti Kresimiru):** {'geografie': 2, 'sport': 4, 'kultur': 1, 'wissenschaft': 1, 'alltag': 3, 'offen': 1}

## Korak 8 – odabir po matrici (18. 12. 2026 11:50)
168 pitanja u izdanje, 35 u rezervu (`final/rezerva.json`), kratkih lista 1.

| Područje | L | M | S | Ukupno | Fali |
|---|---|---|---|---|---|
| geografie | 13 | 5 | 3 | 21 | – |
| natur | 13 | 5 | 3 | 21 | – |
| essen | 13 | 5 | 3 | 21 | – |
| sport | 13 | 5 | 3 | 21 | – |
| kultur | 13 | 5 | 3 | 21 | – |
| wissenschaft | 13 | 5 | 3 | 21 | – |
| alltag | 13 | 5 | 3 | 21 | – |
| offen | 13 | 5 | 3 | 21 | – |

Simulacija generatora paketa (medijan 15 izvlačenja): **20 dana** bez ponavljanja (najmanje u 50 izvlačenja: 20).

## Korak 8 – odabir po matrici (18. 12. 2026 11:52)
192 pitanja u izdanje, 11 u rezervu (`final/rezerva.json`), kratkih lista 3.

| Područje | L | M | S | Ukupno | Fali |
|---|---|---|---|---|---|
| geografie | 15 | 6 | 3 | 24 | – |
| natur | 15 | 6 | 3 | 24 | – |
| essen | 15 | 6 | 3 | 24 | – |
| sport | 15 | 6 | 3 | 24 | – |
| kultur | 15 | 6 | 3 | 24 | – |
| wissenschaft | 15 | 6 | 3 | 24 | – |
| alltag | 15 | 6 | 3 | 24 | – |
| offen | 15 | 6 | 3 | 24 | – |

Simulacija generatora paketa (medijan 15 izvlačenja): **24 dana** bez ponavljanja (najmanje u 50 izvlačenja: 23).

## Batch prijevod_ir-ISTOK poslan (18. 12. 2026 12:33)
- msgbatch_011QJBSY8W8UXmDh2SJZfE5N: 64 zahtjeva, procjena 0.08 $

## Batch prijevod_ir-ISTOK_20261218_1233 preuzet (18. 12. 2026 12:39)
- ulaz 341,970 · izlaz 899,771 tokena · **0.242 $**

## Korak 10 – prijevod hy (18. 12. 2026 12:41)
hy: 192 / 192 pitanja · bez prijevoda 0 [] · odgovora bez prijevoda 0 · „prijevod = izvor“ 8% · pismo krivo 3 ['10.02.73', '13.06.236', '19.03.71']

## Korak 10 – prijevod ka (18. 12. 2026 12:41)
ka: 192 / 192 pitanja · bez prijevoda 0 [] · odgovora bez prijevoda 0 · „prijevod = izvor“ 2% · pismo krivo 0 []

## Korak 11 – SQL (18. 12. 2026 13:38)
13 datoteka `20261218133525_ed04_ir_istok_*.sql` u supabase/migrations/ (izvesti redom, zatim `Done/`; nakon velikog upisa `VACUUM (ANALYZE)` po tablici, nikad FULL).

# V-17 kamera – Ekspres bez napretka (EP17)

**Uz sprint:** `V-17-Ekspres-bez-napretka.md`
**Stanje:** prijedlog 19. 12. 2026., čeka Kresimira
**Format:** 9:16, 24 sličice/s, 10 s = 001–240. Vremena su iz jezgre sprinta (sprint nije izveden; postoji samo A183 u `proba_nove.py`).

## Načelo

Sprint traži dva kadra: krupni plan stopala i spojeva, zatim tričetvrtinski uz trake u kojem je stup između traka vidljiv cijelo vrijeme. Točka druge kamere se ne miče: šala je da 100 hoda, a stoji uz isti stup, i to se vidi samo ako je kamera nepomična prema stupu. Unutar drugog kadra kamera samo zumira: lik 104 svojim prolaskom sam dođe blizu kamere (spori treptaj), a za namig lika 100 kamera mu zumom priđe. Na kraju se zum vrati da se vidi kako ga traka odnosi iza stupa.

## Kadrovi

| # | Vrijeme | Sličice | Kadar | Položaj kamere | Žarišna | Pokret | Prijelaz na sljedeći |
|---|---|---|---|---|---|---|---|
| 1 | 0–1,5 s | 001–036 | krupni: stopala lika 100 i spojevi trake koji putuju prema kameri | novi `KAM_A`: na osi trake lika 100, oko 1,0 m ispred njegovih stopala, 0,2 m iznad trake, cilj na stopalima | 50 mm | mirno (spojevi i stopala su pokret) | rez na 037 |
| 2 | 1,5–3,5 s | 037–084 | srednje široki tričetvrtinski: 100 cijeli, hoda na mjestu uz stup; obje trake u dubini | novi `KAM_B`: ispred lika 100 u smjeru njegova hoda, sa strane traka lika 104, izvan traka; oko 3,5 m od lika, 1,2 m visoko, oko 30° od osi traka; stup između kamere i staze lika 100 ne smije zakloniti lik prije 220 | 28 mm | mirno | bez reza |
| 2a | 3,5–5,5 s | 085–132 | 104 klizi u susjednom traku prema kameri i prolazi uz 100; kad je najbliže kameri, lice mu je srednje krupno (F13, F03 oko 112–128) | ista točka | 28 mm | mirno | bez reza |
| 2b | 5,5–6,3 s | 133–150 | od srednje širokog do srednjeg: 100 od pasa gore, stup uz njega u kadru | ista točka | 28 → 45 mm | zum prema licu lika 100 nakon što 104 izađe iz kadra, ease-in-out | bez reza |
| 2c | 6,3–8 s | 151–192 | srednji: 100 gleda za 104 (A174), namig (oko bliže kameri), kratki brži korak, staje (A37) | ista točka | 45 mm | mirno | bez reza |
| 2d | 8–10 s | 193–240 | od srednjeg do srednje širokog: traka nosi 100 unatrag, F06, nestaje iza stupa | ista točka | 45 → 32 mm | 193–215 zum unazad, ease-in-out; zatim mirno | kraj |

## Ključne sličice kamere (za skriptu)

| Sličica | Kamera | Žarišna | Cilj |
|---|---|---|---|
| 001 | `KAM_A` (izmjeriti u koraku 01) | 50 mm | stopala lika 100 |
| 036 | `KAM_A` | 50 mm | isto |
| 037 | `KAM_B` (izmjeriti u koraku 01) | 28 mm | između lika 100 i stupa, na visini 0,7 m |
| 133 | `KAM_B` | 28 mm | isto |
| 150 | `KAM_B` | 45 mm | oči lika 100 (`L3_100_ANCHOR_eyes`) |
| 192 | `KAM_B` | 45 mm | isto |
| 215 | `KAM_B` | 32 mm | stup na visini 0,9 m |
| 240 | `KAM_B` | 32 mm | isto |

Interpolacija: Bézier s ravnim krajevima (ease-in-out) na 133–150 i 192–215; ostalo konstantno. Rez = marker s kamerom na 001 i 037. Točka `KAM_B` je ista od 037 do 240.

## Zašto ovako

- Spojevi koji putuju prema kameri u prvih 1,5 s su ono neobično: stopala gaze, a ne idu nikamo.
- Nepomična točka kamere i stup u kadru dokazuju da 100 ne napreduje. Svaki pomak kamere bi to pokvario, pa se kadar mijenja samo zumom.
- 104 vozi prema kameri, pa mu lice samo naraste do srednje krupnog plana upravo kad sporo trepće. Za to ne treba pokret kamere.
- Namig je potpis i procjena („sustići ću ga"): zato zum na lice prije njega. Odmak na 193 pokazuje kamo ga traka nosi i da stup ostaje na mjestu.

## Provjera na slici

- Sličica 020: barem dva spoja trake vidljiva, s pomakom prema kameri između 012 i 024 (sprint, korak 01).
- Sličice 040–084: 100 i stup cijeli u kadru, razmak između njih isti na svakoj slici.
- Sličica 120: zatvoreni kapci lika 104 vidljivi na 540 piksela širine; lice izvan gornjih i donjih 15 %.
- Sličica 160: zatvoreno oko lika 100 vidi se na 540 piksela širine; zatvoreno je oko bliže kameri.
- Sličica 205: F06 vidljiv prije nego što stup zakloni lik. Brzinu trake i trenutak nestanka iza stupa izmjeriti u koraku 03.

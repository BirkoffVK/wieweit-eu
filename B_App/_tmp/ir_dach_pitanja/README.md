# IR-DACH – nova pitanja za Interrail (87-10)

Dogovor Kresimira 13. 12. 2026:
- potpuno nova pitanja (nijedno iz osnovnih paketa), **iste grupe i podgrupe** kao osnova (24 grupe, 144 podgrupe), nove **otvorene liste**;
- **broj odgovora nikad se ne zadaje** (ni min ni max) – koliko bude, bude;
- tema cijela regija (DE, AT, CH, LI): odgovori poznati u cijeloj regiji, pitanja dovoljno zajednička da svatko zna barem nešto;
- cilj **≈ 180 pitanja** (6 dnevno ≈ 30 dana); grupe ne moraju biti ravnomjerne;
- **Haiku 5.5 Batch** sastavlja (njemački), **Claude pregledava** u chatu; at / chd skriptom, chf / chi Haiku prijevod po metodi.

## Alat
- `izvor/osnova.json` – nazivi grupa i podgrupa (de-DE) + postojeća pitanja de-DE / de-AT / de-CH ed 02 (494) – da se ne ponavljaju.
- `upute/ir-dach.md` – upute za Haiku. `ir.py posalji --grupe 01 [--da]`, `stanje`, `preuzmi` → `izlaz/<GG_PP>.txt`.

## Stanje
| Batch | Što | Stanje |
|---|---|---|
| msgbatch_01Qa3bbEnH11CPMQ7Ku5uGZX | pilot grupa 01 (6 podgrupa), procjena 0,02 $ | poslano 13. 12. |
| msgbatch_01RX1k5AUJDi7joKmvJ4CgLu | pilot 2 grupa 01 (strože upute: cijela regija, otvorene kategorije, lista do kraja) | 0,013 $ – dobar |
| msgbatch_01518jLMH3ViQUtdsvNr6dP2 | grupe 02–24 (138 podgrupa) | 0,237 $ – 255 pitanja, 4.653 odgovora |
| msgbatch_01AtLvrS8x86FP9UAQBbmsFg | prijevod chf + chi (60 zahtjeva) | procjena 0,03 $ |

Pilot 1 (0,0055 $, `izlaz_pilot1/`) odbačen: pitanja za jednu zemlju (Elbe, Aare), male zatvorene skupine, liste prestajale rano.

## Pregled (Claude, `odabir.py`)
255 → **178 pitanja, 3.613 odgovora** (6 dnevno ≈ 30 dana): izbačene male zatvorene skupine (43), dio regije / ponavljanja (16), slabija (18);
odgovori: „Bad Schinznach“ (= Schinznach-Bad), „Rasen vertikutieren“ (proljeće); ispravci naziva (218, 254); duple; rakete točno 2 po pitanju.
`bauen.py`: `de` (šifre GG.PP.NN, leichtigkeit iz poznatosti, pv procjena 5→100000 … 1→400) · `chd` (ß → ss) · `prevedi` / `spoji` (chf, chi) · `sql`.

## U BAZI (13. 12. 2026) ✅
`migrations/Done/20261213200000_ir_dach_pitanja_00_izvor.sql … _10.sql`: izvor **de-DACH** (de + at, chd, chf, chi; gebiet IR-DACH), izdanje 02,
**178 pitanja** (`ir:IR-DACH`, typ offen, freigabe = false, qa 00), **3.613 odgovora** × de / chd / chf / chi, 356 raketa.
Prijevod chf / chi: 0,131 $; ujednačeni počeci pitanja (Cite / Cita; 6 talijanskih „Nenne“ ispravljeno). **Ukupni trošak 87-10: 0,387 $.**
Dalje u adminu (Kresimir): Editor › odobrenje → Inhalte › Izdanja „gotovo“ (de-DACH 02) → Spiel starten (karta IR-DACH, jezik de, izvor de-DACH 02), bez aktiviranja do 87-09.

Šifre ispravljene 13. 12.: IR pitanja 70+ (DACH 70–71), Ex-Yu opća = šifre DACH-a, ostala 85+ – vidi A_Doku/AA_Strategija/wie-weit-ir-pitanja-uputa.md.

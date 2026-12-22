# V-20 kamera – Savršena kapa (EP20)

**Uz sprint:** `V-20-Savrsena-kapa.md`
**Stanje:** prijedlog 19. 12. 2026., čeka Kresimira
**Format:** 9:16, 24 sličice/s, 10 s = 001–240. Vremena su iz jezgre sprinta (sprint nije izveden, skripte još nema).

## Načelo

Dva kadra s rezom na 085, kako sprint propisuje. Prvi je nizak, preko stolića: kape u donjoj trećini, lica dvaju likova iznad njih na dvije visine. Kamera tu miruje, jer se priča čita iz pogleda (tko gleda koju kapu). Drugi kadar je bliži dvojac u visini lica, jer se ondje vidi šala (kape na glavama) i oba potpisa. U njemu kamera zumom priđe liku 903 dok zabacuje glavu, da se oči ispod oboda vide na mobitelu, pa se vrati na dvojac za susret pogleda.

Uloge: 903 = lik 107 (0,97 m, oči oko 0,82 m), 104 = lik 127 (1,41 m, oči izmjeriti, oko 1,25 m).

## Kadrovi

| # | Vrijeme | Sličice | Kadar | Položaj kamere | Žarišna | Pokret | Prijelaz na sljedeći |
|---|---|---|---|---|---|---|---|
| 1 | 0–3,5 s | 001–084 | srednji, nizak: dvije kape na stoliću u donjoj trećini, dva lica se nagnu u kadar (104 gore, 903 niže); pogledi na kape | novi `KAM_A`: ispred stolića `DB_Stolic`, oko 0,25 m iznad ploče (visinu ploče izmjeriti), oko 1,4 m od likova, blago nagnuta prema gore, cilj između kapa i lica lika 903 | 32 mm | mirno | rez na 085 |
| 2 | 3,5–5,5 s | 085–132 | srednji dvojac: oba lica i kape na glavama (velika kapa pokriva lice lika 903, mala na tjemenu lika 104), lica jedno iznad drugoga | novi `KAM_B`: oko 1,8 m od likova, oko 1,0 m visoko (između očiju 0,82 i 1,25), gotovo sprijeda, 10–15° u stranu lika 903 | 40 mm | mirno | bez reza |
| 2a | 5,5–6,9 s | 133–165 | od dvojca do krupnog lika 903: obod velike kape i lice ispod | ista točka | 40 → 60 mm | zum, cilj se spušta s između lica na oči lika 903, ease-in-out | bez reza |
| 2b | 6,9–7,7 s | 166–185 | krupni lika 903: oči provire ispod oboda (stanka u zabacivanju) | ista točka | 60 mm | mirno | bez reza |
| 2c | 7,7–8,4 s | 186–201 | natrag na dvojac | ista točka | 60 → 40 mm | zum unazad, cilj natrag između lica, ease-in-out | bez reza |
| 2d | 8,4–10 s | 202–240 | srednji dvojac: pogledi se sretnu; 903 mrda ušima, 104 sporo trepne i F03 | ista točka | 40 mm | mirno | kraj |

## Ključne sličice kamere (za skriptu)

| Sličica | Kamera | Žarišna | Cilj |
|---|---|---|---|
| 001 | `KAM_A` (izmjeriti u koraku 02) | 32 mm | između kapa na stoliću i lica lika 903 |
| 084 | `KAM_A` | 32 mm | isto |
| 085 | `KAM_B` (izmjeriti u koraku 02) | 40 mm | između očiju lika 903 i lika 104 |
| 133 | `KAM_B` | 40 mm | isto |
| 165 | `KAM_B` | 60 mm | oči lika 903 (`L3_107_ANCHOR_eyes`) |
| 185 | `KAM_B` | 60 mm | isto |
| 201 | `KAM_B` | 40 mm | između očiju obaju likova |
| 240 | `KAM_B` | 40 mm | isto |

Interpolacija: Bézier s ravnim krajevima (ease-in-out) na 133–165 i 185–201; ostalo konstantno. Rez = marker s kamerom na 001 i 085. Cilj kao prazni objekt s Track To.

## Zašto ovako

- U prvom kadru kape moraju biti dovoljno velike da se vidi razlika u veličini, a lica dovoljno blizu da se vidi tko gleda koju. Niska kamera preko stolića daje oboje; mirna kamera ne odvlači pažnju od pogleda (037–084).
- Rez na 085 u bliži plan sakriva zamjenu kapa (sprint: zamjena se ne animira) i odmah pokaže šalu.
- Oči ispod oboda su najsitniji detalj priče. Zum na 60 mm daje im veličinu za mobitel u trenutku kad provire.
- Na kraju su potpisi oba lika (uši 903, spori treptaj 104) u istom kadru. Okomiti kadar 9:16 prirodno slaže lica jedno iznad drugoga.

## Provjera na slici

- Sličica 020: obje kape cijele i iznad donjih 15 %; lice lika 104 ispod gornjih 15 % kad se nagne.
- Sličica 060: smjer pogleda svakog lika prema svojoj kapi čitljiv na 360 × 640.
- Sličica 100: velika kapa pokriva lice lika 903, mala kapa na tjemenu lika 104 cijela u kadru.
- Sličica 175: oči lika 903 ispod oboda vidljive na 540 piksela širine.
- Sličice 202–240: uši lika 903 vidljive ispod oboda (provjera iz koraka 01), zatvoreni kapci lika 104 vidljivi; oba lica izvan gornjih i donjih 15 %. Točne sličice ušiju i treptaja upisati nakon koraka 02.

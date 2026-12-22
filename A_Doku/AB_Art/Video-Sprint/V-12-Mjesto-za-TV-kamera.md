# V-12 kamera – Mjesto za TV (EP12)

**Uz sprint:** `V-12-Mjesto-za-TV.md`
**Stanje:** prijedlog 19. 12. 2026., čeka Kresimira
**Format:** 9:16, 24 sličice/s, 10 s = 001–240. Skripte epizode još nema; vremena su iz jezgre sprinta, a sličice pojedinih pokreta su prijedlog za radnju (V-12-02).

## Načelo

Sprint propisuje dvije kamere: sobu iz koje se ne vidi da lampa smeta i kadar preko ramena iz fotelje koji to odmah pokaže. Prijedlog dodaje treći kut koji nosi geg: pogled s mjesta ekrana, u kojem sjenilo u prednjem planu pokriva pola lica lika 100, a on se nagne i proviri pokraj njega. Kraj počinje krupno na liku 903 (uši) i odmakne se dok se ne vidi i 100, još uvijek nakrivljen.

Raspored (iz sprinta, nije izmjereno): soba 6 × 4,6 jedinica modela (oko 4,1 × 3,2 m), kauč uz lijevi zid, komoda s televizorom na desnom zidu, fotelja okrenuta prema televizoru, lampa na liniji oči lika u fotelji - sredina ekrana, bliže fotelji. Sve položaje izmjeriti u koraku 01.

## Kadrovi

| # | Vrijeme | Sličice | Kadar | Položaj kamere | Žarišna | Pokret | Prijelaz na sljedeći |
|---|---|---|---|---|---|---|---|
| 1 | 0–3,0 s | 001–072 | srednji plan: rub televizora s igrom u prednjem planu, 100 nasred sobe gleda prema ekranu i kameri; A178 (oko 006–028), namig (oko 034), dva koraka i sjeda u fotelju (oko 040–070) | uz komodu, pokraj televizora (ne na osi fotelja - ekran), 1,1 m visoko; lampa izvan osi kadra, uz rub, tako da se ne vidi da zaklanja | 35 mm | mirno do 040; zatim panorama i spuštanje 0,25 m za likom do fotelje (040–070) | rez na 073 |
| 2 | 3,0–4,0 s | 073–096 | preko ramena iz fotelje: sjenilo pokriva ekran | iza i malo iznad ramena lika 100 u fotelji, na liniji oči - ekran, 0,3 m iza glave | 35 mm | mirno | rez na 097 |
| 3 | 4,0–6,0 s | 097–144 | srednje krupni sprijeda: sjenilo u prednjem planu pokriva pola lica; F06 (oko 100) na otkrivenom oku; A181 (oko 108–124): 100 se nagne i lice izađe pokraj sjenila, ostane tako | na mjestu ekrana, 0,1 m ispred njega, u visini sredine ekrana, 0,15–0,2 m u stranu nagiba od osi oči - ekran | 50 mm | mirno | rez na 145 |
| 4 | 6,0–7,7 s | 145–184 | srednje krupni: 903 na kauču, noge ravno naprijed, gleda ekran; uši (A175, oko 165) | s komode, uz televizor, 0,9 m visoko, oko 1,5 m od lika 903 | 50 mm | mirno | bez reza |
| 4a | 7,7–10 s | 185–240 | od lika 903 do obaju likova: 903 na kauču i 100 nakrivljen u fotelji s lampom pred sobom | ista točka, malo unatrag uz zid | 50 → 28 mm | zum unazad i blaga panorama prema fotelji, ease-in-out (185–220), pa mirno | kraj |

## Ključne sličice kamere (za skriptu)

| Sličica | Kamera | Žarišna | Cilj |
|---|---|---|---|
| 001 | KAM_1 (uz televizor, 1,1 m) | 35 mm | glava 100 nasred sobe |
| 040 | KAM_1 | 35 mm | isto |
| 070 | KAM_1, 0,25 m niže | 35 mm | glava 100 u fotelji |
| 072 | KAM_1, 0,25 m niže | 35 mm | isto |
| 073 | KAM_2 (preko ramena) | 35 mm | sredina ekrana |
| 096 | KAM_2 | 35 mm | isto |
| 097 | KAM_3 (na mjestu ekrana) | 50 mm | glava 100 u fotelji, točka između uspravne i nagnute glave |
| 144 | KAM_3 | 50 mm | isto |
| 145 | KAM_4 (uz televizor, 0,9 m) | 50 mm | glava 903 |
| 185 | KAM_4 | 50 mm | isto |
| 220 | KAM_4 | 28 mm | sredina između glava 903 i 100 |
| 240 | KAM_4 | 28 mm | isto |

Interpolacija: Bézier s ravnim krajevima na 040–070 i 185–220; ostalo konstantno. Rezovi = markeri s kamerom na 001, 073, 097 i 145, kao u EP13.

## Zašto ovako

- Prvi kadar skriva problem (sprint): kamera je izvan osi fotelja - ekran, a namig je dovoljno krupan.
- Kadar preko ramena traje samo sekundu: dovoljno da se shvati da sjenilo zaklanja ekran.
- Kadar s mjesta ekrana pokazuje lice i lampu zajedno: F06 iza sjenila, pa lice koje proviri sa strane. Nagib se tako čita kao tvrdoglavost, ne kao neudobno sjedenje.
- Odmak na kraju stavlja suprotnost u jednu sliku: 903 vidi sve bez truda, 100 i dalje nakrivljen.

## Provjera na slici

- Sličica 034: namig čitljiv; iz KAM_1 se ne vidi da lampa stoji na liniji pogleda.
- Sličica 080: sjenilo pokriva ekran, ekran ipak prepoznatljiv kao igra.
- Sličica 100: jedno oko i obrva lika 100 vidljivi pokraj sjenila (F06); sličica 130: cijelo lice pokraj sjenila, glava ne dira sjenilo.
- Sličica 165: uši lika 903 čitljive; sličica 230: oba lika i lampa u kadru, lica izvan gornjih i donjih 15 %.

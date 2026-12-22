# V-13 kamera – Nepogrešivi strijelac (EP13)

**Uz sprint:** `V-13-Nepogresivi-strijelac.md`
**Stanje:** prijedlog 19. 12. 2026., čeka Kresimira
**Format:** 9:16, 24 sličice/s, 10 s = 001–240. Vremena su usklađena s izvedenom radnjom (izvještaj V-13, skripta `kompleti/ep13_nepogresivi_strijelac.py`, slike `renderi/ep13_radnja_*.png`).

## Načelo

Skripta ima četiri nepomične kamere s rezovima na 085, 133 i 193, kako sprint traži. Lik 100 gleda prema +y (koš oko y 0), stoji na y -3,0 / -1,5 / -0,33, x = 0,1. Dvije stvari ne rade na slikama: u kadru 1 kamera je iza lika (sličica 049), pa se zatvoreno oko geste i namig ne vide; u kadru 3 (odozgo) glava je u gornjih 15 % (sličica 159). Prijedlog: u kadru 1 kamera se za vrijeme nišanjenja pomakne sa stražnje strane u profil (vidi se oko), u kadru 3 kamera je viša i cilj niži, uz kratak prilaz za vrijeme stanke nad košem. Kadrovi 2 i 4 ostaju.

## Kadrovi

| # | Vrijeme | Sličice | Kadar | Položaj kamere | Žarišna | Pokret | Prijelaz na sljedeći |
|---|---|---|---|---|---|---|---|
| 1 | 0–1,2 s | 001–029 | preko ramena: šaka s kuglicom pred licem, koš u dubini | `CAM_EP13_1_Daleko`: (0,65; -4,1) i 1,15 m iznad poda, cilj koš + 0,25 m | 26 mm | mirno | bez reza |
| 1a | 1,2–3,5 s | 030–084 | od preko ramena do profila: A178 (037–055) sa zatvorenim okom, izbačaj (oko 065), kuglica pada na pola puta (oko y -1,75) | s (0,65; -4,1; 1,15) na (0,95; -2,9; 1,15) iznad poda, cilj ostaje na košu | 26 → 32 mm | bočni pomak 1,25 m oko lika, ease-in-out (030–052); mirno od 052 | rez na 085 |
| 2 | 3,5–5,5 s | 085–132 | bliže: drugi hitac (izbačaj oko 099–110), opet prekratko (oko y -0,8); prva kuglica na podu | `CAM_EP13_2_Blize`: (0,6; -2,45) i 1,05 m iznad poda, cilj koš + 0,2 m | 26 mm | mirno | rez na 133 |
| 3 | 5,5–8,0 s | 133–192 | odozgo: šaka nad samim rubom koša (155), stanka, ispušta (176), kuglica u košu (192) | kao `CAM_EP13_3_Odozgo` (koš + (0,3; 0,55)), ali 1,85 m iznad poda umjesto 1,55; cilj koš + 0,1 m umjesto + 0,2 | 24 mm | mirno do 155; prilaz 0,15 m prema košu za vrijeme stanke (155–176); mirno do 192 | rez na 193 |
| 4 | 8,0–10 s | 193–240 | lice i obje ruke u zraku (A14 s poskokom, veseo od 199), obje promašene kuglice na podu | `CAM_EP13_4_Lice`: (-0,1; 1,1) i 0,9 m iznad poda, cilj lik + 0,75 m | 28 mm | mirno | kraj |

## Ključne sličice kamere (za skriptu)

| Sličica | Kamera | Žarišna | Cilj |
|---|---|---|---|
| 001 | KAM[0] (0,65; -4,1; pod + 1,15) | 26 mm | koš + 0,25 m |
| 030 | KAM[0] | 26 mm | isto |
| 052 | KAM[0] na (0,95; -2,9; pod + 1,15) | 32 mm | isto |
| 084 | KAM[0] na (0,95; -2,9; pod + 1,15) | 32 mm | isto |
| 085 | KAM[1] (0,6; -2,45; pod + 1,05) | 26 mm | koš + 0,2 m |
| 133 | KAM[2] (koš + (0,3; 0,55); pod + 1,85) | 24 mm | koš + 0,1 m |
| 155 | KAM[2] | 24 mm | isto |
| 176 | KAM[2], 0,15 m bliže košu | 24 mm | isto |
| 193 | KAM[3] (-0,1; 1,1; pod + 0,9) | 28 mm | lik + 0,75 m |
| 240 | KAM[3] | 28 mm | isto |

Interpolacija: Bézier s ravnim krajevima na 030–052 i 155–176; ostalo konstantno. Rezovi = postojeći markeri s kamerama na 001, 085, 133 i 193.

## Zašto ovako

- Prvi hitac je pogreška, a potpis lika 100 je namig neposredno prije nje. Iz sadašnjeg kadra iza leđa zatvoreno oko se ne vidi; u profilu se vidi i oko i put kuglice prema košu.
- Kadar 2 ostaje kraći i bez geste: ponavljanje je dio ritma, gledatelj već zna što slijedi.
- Stanka nad košem je „varanje"; mali prilaz za vrijeme stanke pojačava je, a viša kamera drži lice izvan gornjeg ruba.
- Kadar 4 je nagrada: lice, ruke i obje promašene kuglice u jednoj slici (na sličici 223 to već radi).

## Provjera na slici

- Sličica 049: zatvoreno oko lika 100 vidi se na 540 piksela širine. Oko geste bira `odmjeri` prema kameri scene u trenutku poziva, a kamere EP13 nastaju tek poslije u skripti - provjeriti da je zatvoreno oko desno (strana kamere u profilu).
- Sličica 071: kuglica u letu i koš oboje u kadru nakon pomaka kamere.
- Sličica 165: glava lika 100 ispod gornjih 15 %; šaka, kuglica i rub koša jasno odvojeni.
- Sličica 223: lice izvan gornjih 15 %, obje promašene kuglice iznad donjih 15 %.

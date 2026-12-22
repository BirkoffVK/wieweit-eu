# V-10 kamera – Labirint stupića (EP10)

**Uz sprint:** `V-10-Labirint-stupica.md`
**Stanje:** prijedlog 19. 12. 2026., čeka Kresimira
**Format:** 9:16, 24 sličice/s, 10 s = 001–240. Vremena su usklađena s izvedenom radnjom (izvještaj V-10, slike `renderi/ep10_radnja_*.png`).

## Načelo

Sadašnja kamera `CAM_EP10_9x16_Labirint` je jedna, nepomična i visoka: (-0,6; -0,4; 2,3), cilj (-3,4; -0,45; 0,15), 22 mm. Prazan labirint se vidi odmah, ali 100 je na sličici 032 odrezan na desnom rubu (namig se ne vidi), a na kraju oba lika stoje leđima i sitni su pred šalterom. Prijedlog: početi bliže na liku 100 dok odmjerava i namiguje, s labirintom uz njega, zatim dizanje i odmak u sadašnji visoki kadar (prazan red se vidi cijeli), a za kraj rez na kadar sa strane šaltera u kojem se vide lica obaju likova.

## Kadrovi

| # | Vrijeme | Sličice | Kadar | Položaj kamere | Žarišna | Pokret | Prijelaz na sljedeći |
|---|---|---|---|---|---|---|---|
| 1 | 0–1,8 s | 001–044 | srednji plan: 100 s kovčegom pred ulazom, u profilu prema labirintu; prazne trake s lijeve strane kadra | južno od lika 100, izvan labirinta: oko (-1,2; -0,75; 1,2), cilj (-2,2; 0,2; 0,9); lik oko 1,1 m od kamere | 30 mm | mirno; A178 (006–026), namig (vrh 032) | bez reza |
| 1a | 1,8–4,2 s | 044–100 | od srednjeg plana do širokog: cijeli prazni labirint, 100 ulazi u prvu traku (hod od 040), 104 kreće uz sjeverni rub (039) | od KAM_1 do sadašnje točke (-0,6; -0,4; 2,3); cilj s (-2,2; 0,2; 0,9) na sadašnji (-3,4; -0,45; 0,15) | 30 → 22 mm | dizanje 1,1 m, odmak i zum unazad, ease-in-out | bez reza |
| 2 | 4,2–7,3 s | 100–176 | široki (sadašnji kadar): 100 vuče kovčeg kroz zavoje, 104 ravno uz rub i stane pred šalterom (173) | `CAM_EP10_9x16_Labirint` (-0,6; -0,4; 2,3) | 22 mm | mirno | rez na 177 |
| 3 | 7,3–10 s | 177–240 | srednji plan: 104 pred šalterom (spori treptaj 180–196, F03 198), 100 izlazi iza nje (207), F06 (219), A13 (225–240) | jugozapadno od izlaza, uz šalter: oko (-4,75; -2,6; 1,0), cilj između glava (-4,05; -1,15; 1,05); oko 1,6 m od likova. Položaj pulta i zida šaltera izmjeriti u koraku 01 | 35 mm | mirno; vrlo spori prilaz 0,15 m kroz kadar | kraj |

## Ključne sličice kamere (za skriptu)

| Sličica | Kamera | Žarišna | Cilj |
|---|---|---|---|
| 001 | KAM_1 (-1,2; -0,75; 1,2) | 30 mm | (-2,2; 0,2; 0,9) |
| 044 | KAM_1 | 30 mm | isto |
| 100 | KAM (-0,6; -0,4; 2,3) | 22 mm | (-3,4; -0,45; 0,15) |
| 176 | KAM | 22 mm | isto |
| 177 | KAM_3 (-4,75; -2,6; 1,0) | 35 mm | (-4,05; -1,15; 1,05) |
| 240 | KAM_3, 0,15 m bliže | 35 mm | isto |

Interpolacija: Bézier s ravnim krajevima na 044–100; ostalo konstantno. Rez = marker s kamerom na 177, kao u EP13.

## Zašto ovako

- Namig (032) je potpis lika 100 i najava pogreške; mora biti u srednjem planu, a ne na rubu kadra.
- Odmak i dizanje u trenutku kad 100 uđe u labirint otkrivaju ono što on ne vidi: red je prazan i put uz rub je kratak. Sprint za to i traži višu kameru.
- Kraj je obrat: oba lica moraju se vidjeti. Iz sadašnjeg kadra oba lika stoje leđima, pa ide rez sa strane šaltera.

## Provjera na slici

- Sličica 032: zatvoreno oko lika 100 vidi se na 540 piksela širine; lice izvan gornjih 15 %. Oko za gestu bira `odmjeri` prema kameri scene u trenutku poziva - provjeriti da je zatvoreno oko ono bliže KAM_1.
- Sličica 100: sve trake prazne i čitljive, 104 vidljiva na sjevernom rubu.
- Sličica 188 i 219: spori treptaj lika 104 i F06 lika 100 dovoljno krupni. 100 staje samo 0,25 m iza nje (x -3,95 i -4,2), pa provjeriti da je 104 ne zaklanja; ako zaklanja, KAM_3 pomaknuti južnije.

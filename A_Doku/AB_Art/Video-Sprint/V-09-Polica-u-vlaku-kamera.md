# V-09 kamera – Polica u vlaku (EP09)

**Uz sprint:** `V-09-Polica-u-vlaku.md`
**Stanje:** prijedlog 19. 12. 2026., čeka Kresimira
**Format:** 9:16, 24 sličice/s, 10 s = 001–240. Polazi od kamera u `kompleti/ep09_polica_u_vlaku.py`. Sličice označene s „≈" izračunate su iz skripte (hod 0,85 m pri 0,8 × MJ = 0,55 m/s) i ovise o hodu; točne vrijednosti su u rječniku `K` skripte.

## Načelo

Skripta već radi ono što sprint traži: jedna kamera u hodniku (`CAM_EP09_9x16_Polica`, 22 mm) koja se za pogledom lika 104 digne na mali kovčeg, stane, vrati se na 104 i lika 903, pa rez na `CAM_EP09_9x16_Mali`. Prijedlog to zadržava i dodaje samo jedno: blagi zum na mali kovčeg dok kamera na njemu stoji, jer je kovčeg na 22 mm oko 150 piksela širok i sprint traži da se prepozna kao kovčeg lika 903 prije reza.

## Kadrovi

| # | Vrijeme | Sličice | Kadar | Položaj kamere | Žarišna | Pokret | Prijelaz na sljedeći |
|---|---|---|---|---|---|---|---|
| 1 | 0–2,1 s | 001–≈050 | srednji plan po dubini hodnika: 104 s kovčegom dolazi prema kameri, stane (≈040) | `CAM_EP09_9x16_Polica`: (-1,55; -0,08; 0,90), cilj (0,0; 0,0; 0,75); 104 staje na x = -0,1, oko 1,45 m od kamere | 22 mm | mirno do ≈036, zatim kamera počne pratiti lice (cilj 70 % prema licu, z 0,92 m) | bez reza |
| 1a | 2,1–4,1 s | ≈050–≈098 | od lica lika 104 (gesta A178 ≈050–≈074) do malog kovčega na polici pri vrhu kadra | ista točka, diže se s 0,95 na 1,12 m; cilj s lica na sredinu malog kovčega (-0,62; 0,80; 1,48) | 22 mm | nagib gore i dizanje 0,17 m: na lice ≈062, na kovčeg ≈098 (1,5 s), ease-in-out | bez reza |
| 1b | 4,1–6,0 s | ≈098–143 | mali kovčeg između dva velika, stanka | kao 1a | 22 → 32 mm | zum naprijed ≈100–130, pa mirno do 143 | bez reza |
| 1c | 6,0–7,6 s | 143–182 | 104 gleda dolje (147), F06 (≈153); u kadru njeno lice i glava lika 903 ispod police | ista točka, spušta se na 0,98 m; cilj sredina između lica 104 i očiju 903 | 32 → 22 mm | nagib dolje i zum natrag 147–169, ease-in-out; mirno 169–182 | rez na 183 (`REZ = s(7,6)`) |
| 2 | 7,6–10 s | 183–240 | srednje krupni: 903 sjedi uz prozor i gleda van; uši (A175) na ≈205–211, zatim veseo | `CAM_EP09_9x16_Mali`: (-0,95; 0,02; 0,98), cilj (-0,55; 0,72; 0,68), oko 0,86 m od cilja | 26 mm | mirno | kraj |

## Ključne sličice kamere (za skriptu)

Postojeće ključne sličice iz `cam_h()` ostaju; nove su samo žarišne duljine.

| Sličica | Kamera | Žarišna | Cilj |
|---|---|---|---|
| 001 | KAM_H, z 0,90 | 22 mm | C0 (0,0; 0,0; 0,75) |
| ≈036 (`K_GORE` - 0,6 s) | KAM_H, z 0,92 | 22 mm | 70 % od C0 prema licu 104 |
| ≈062 (`K_GORE` + 0,5 s) | KAM_H, z 0,95 | 22 mm | lice 104 |
| ≈098 (`kamera_kovceg`) | KAM_H, z 1,12 | 22 mm | mali kovčeg (-0,62; 0,80; 1,48) |
| ≈130 (novo) | KAM_H, z 1,12 | 32 mm | isto |
| 143 (`s(5,9)`) | KAM_H, z 1,12 | 32 mm | isto |
| 169 (`k_d` + 0,9 s) | KAM_H, z 0,98 | 22 mm | sredina lice 104 - oči 903 |
| 183 (`REZ`) | KAM_M | 26 mm | (-0,55; 0,72; 0,68) |
| 240 | KAM_M | 26 mm | isto |

Interpolacija: Bézier s ravnim krajevima na svim pokretima KAM_H (kao sada); žarišna duljina isto. Rez = postojeći markeri „H" (001) i „M" (183).

## Zašto ovako

- Kamera ide za pogledom lika 104, pa gledatelj otkriva kovčeg u istom trenutku kad i ona. Pokret kreće tek kad ona pogleda gore, kao što sprint traži.
- Zum na kovčeg za vrijeme stanke daje mu dvostruko veću sliku (oko 220 piksela) bez novog reza; vraća se prije F06 da lice lika 104 i 903 stanu u kadar.
- Rez na 903 ostaje blizu (0,86 m): uši su potpis i kraj priče.

## Provjera na slici

- Sličica ≈120: traka i boja malog kovčega čitljivi na 540 piksela širine; kovčeg izvan gornjih 15 %.
- Sličica ≈160: lice lika 104 (F06) i glava lika 903 oboje u kadru, lice 104 ispod gornjih 15 %.
- Sličica ≈208: uši lika 903 jasne; lice izvan gornjih i donjih 15 %.

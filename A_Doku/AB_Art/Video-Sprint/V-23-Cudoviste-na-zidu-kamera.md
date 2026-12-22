# V-23 kamera – Čudovište na zidu (EP23)

**Uz sprint:** `V-23-Cudoviste-na-zidu.md`
**Stanje:** prijedlog 19. 12. 2026., čeka Kresimira
**Format:** 9:16, 24 sličice/s, 10 s = 001–240. Vremena su usklađena s izvedenom radnjom (izvještaj V-23, `ep23_cudoviste_na_zidu.py`): pozdrav sjene 008, gesta 037–055, namig 057–068, pauk se spušta 063–116, pogled na šaku 136 (F06 141), pozdrav na šaci 159, mah 195, F03 205.

## Načelo

Sadašnje kamere: `CAM_EP23_1_Zid` (18 mm), `CAM_EP23_2_Lampa` (24 mm, rez 055) i `CAM_EP23_3_Saka` (40 mm, rez 157). Dva problema: sjena je u prvom kadru odrezana desnim rubom (`ep23_radnja_018`), a namig (057) pada iza reza 055, u bočni kadar, pa se potpis ne vidi kao odgovor na sjenu. Prijedlog: prvi kadar počinje na sjeni i liku u širokom, a za vrijeme geste zumom prilazi licu lika 100 do namiga. Rez na lampu pomiče se na 071. Kadar lampe prati pauka prema dolje do šake. Završni kadar se na mahu malo odmakne da mah ne izađe iz kadra.

## Kadrovi

| # | Vrijeme | Sličice | Kadar | Položaj kamere | Žarišna | Pokret | Prijelaz na sljedeći |
|---|---|---|---|---|---|---|---|
| 1 | 0–1,6 s | 001–039 | široki: sjena cijela na desnom zidu, 100 lijevo ispod nje, gleda gore | `CAM_EP23_1_Zid` (1,35; -1,3; 0,75), cilj pomaknut na (1,45; 0,75; 1,25) umjesto (1,3; 0,65; 1,3) | 18 mm | mirno; pozdrav sjene (008) usred kadra | bez reza |
| 1a | 1,6–2,4 s | 040–056 | od širokog do srednje krupnog: glava i rame lika 100, ispružena ruka izlazi desnim rubom | ista točka | 18 → 40 mm | zum i pan prema glavi lika 100 (0,75; 0,68; visina očiju, izmjeriti), ease-in-out | bez reza |
| 1b | 2,4–2,9 s | 057–070 | srednje krupni: lice u profilu, namig (057–068) | ista točka | 40 mm | mirno | rez na 071 |
| 2 | 2,9–6,5 s | 071–156 | od pauka na niti pred lampom do lica i šake lika 100 | `CAM_EP23_2_Lampa` (1,65; 0,1; 1,25) | 32 → 24 mm | 071–116 nagib prema dolje: cilj prati pauka od z 1,62 do šake, zum se otvara; 117–156 mirno (100 i dalje gleda u zid, 136 pogled na šaku, F06 141) | rez na 157 |
| 3 | 6,5–10 s | 157–240 | krupni: šaka s paukom tik ispod očiju | `CAM_EP23_3_Saka`: NA_SACI + (0,55; -0,25; 0,08), cilj NA_SACI + (0; 0; 0,12) | 40 → 35 mm | 157–190 mirno (pozdrav 159, stanka); 191–212 blagi odmak zumom da mah lijeve ruke (195) stane u kadar; zatim mirno | kraj |

## Ključne sličice kamere (za skriptu)

| Sličica | Kamera | Žarišna | Cilj |
|---|---|---|---|
| 001 | `CAM_EP23_1_Zid` (1,35; -1,3; 0,75) | 18 mm | (1,45; 0,75; 1,25) |
| 039 | isto | 18 mm | isto |
| 056 | isto | 40 mm | glava lika 100: (0,75; 0,68; z očiju) |
| 070 | isto | 40 mm | isto |
| 071 | `CAM_EP23_2_Lampa` (1,65; 0,1; 1,25) | 32 mm | pauk na sličici 071 (x i y kao NA_SACI, z oko 1,6) |
| 116 | isto | 24 mm | (0,8; 1,0; 1,15), kao sada |
| 156 | isto | 24 mm | isto |
| 157 | `CAM_EP23_3_Saka` | 40 mm | NA_SACI + (0; 0; 0,12) |
| 190 | isto | 40 mm | isto |
| 212 | isto | 35 mm | isto |
| 240 | isto | 35 mm | isto |

Interpolacija: Bézier s ravnim krajevima (ease-in-out) na 039–056, 071–116 i 190–212; ostalo konstantno. Rezovi = markeri s kamerom na 001, 071 (sada `REZ2 = s(2.25)` = 055, prijedlog `s(2.9)` = 071) i 157. Cilj na 071–116 najlakše je voditi praznim objektom s Track To koji ima iste ključne sličice visine kao `EP23_Pauk`, samo pomaknut 0,1 m prema dolje.

## Zašto ovako

- Sjena je ono neobično u prvih 1,5 s: mora biti cijela u kadru. Pomak cilja prema zidu to postiže bez promjene točke kamere.
- Gesta odmjeravanja i namig su procjena i potpis lika 100. Zum za vrijeme geste vodi gledatelja od „čudovišta" do lica koje je sigurno u sebe. Namig na 40 mm ima lice oko 40 % širine kadra.
- Kadar lampe kreće na pauku i spušta se s njim do šake: gledatelj sam vidi da je čudovište sićušno i kamo ide. Mirni dio 117–156 ostavlja vremena za šalu da 100 još gleda zid.
- Na slici `ep23_radnja_207` lijeva ruka na mahu izlazi desnim rubom. Blagi odmak od 40 na 35 mm to rješava, a šaka s paukom ostaje tik ispod očiju.

## Provjera na slici

- Sličica 018: cijela silueta sjene i podignuta noga u kadru; lice lika 100 izvan donjih 15 %.
- Sličica 062: zatvoreno oko lika 100 vidi se na 540 piksela širine. Namiguje oko bliže kameri: provjeriti `odmjeri_oko` (kamera je s desne strane lika).
- Sličica 090: pauk i nit u kadru, ne sijeku lice.
- Sličica 141: F06 i pauk na šaci u istom kadru.
- Sličica 200: mah lijeve ruke cijeli u kadru, ne prelazi preko lica; oči ispod gornjih 15 %.

# V-05 kamera – Petlja na terasi (EP05)

**Uz sprint:** `V-05-Petlja-na-terasi.md`
**Stanje:** prijedlog 19. 12. 2026., čeka Kresimira
**Format:** 9:16, 24 sličice/s, 10 s = 001–240. Vremena su iz izvještaja V-05 (zadnja podjela uloga: 104 = lik 127, 903 = lik 107). Sličice 056 (tegla) i 063 (uši) su iz ranije izvedbe: provjeriti nakon nove podjele.

## Načelo

Sadašnji animatic ima jedan nepomični široki kadar (`CAM_EP05_9x16_Petlja`, 24 mm, M(1,0; -4,5) = svijet (0,69; -3,09; 1,05), cilj M(1,0; -1,9) na 0,84 m = svijet (0,69; -1,30; 0,84), oko 1,8 m do cilja). Izvještaj kaže da su oba lika mala, a Kresimirovo pitanje je „kamera bliže ili ovako“. Prijedlog: bliže na početku i na kraju, široko u sredini. Početak i kraj su isti srednji plan, pa petlja 240 → 001 ostaje bez skoka. U sredini kratki umetak na uši lika 903.

## Kadrovi

| # | Vrijeme | Sličice | Kadar | Položaj kamere | Žarišna | Pokret | Prijelaz na sljedeći |
|---|---|---|---|---|---|---|---|
| 1 | 0–1,3 s | 001–032 | srednji plan: 104 za stolom od pasa gore, šalica u kadru, lijeva ruka na satu | KAM_A = sadašnja točka; cilj podignut na glavu lika za stolom (izmjeriti u koraku 01) | 40 mm | mirno | bez reza, prelazi u pokret |
| 1a | 1,3–2,3 s | 033–056 | od srednjeg do širokog: 104 se sa stolicom odmiče (33–45) i počinje ustajati (46), 903 ulazi zdesna (u kadru od 34) | ista točka | 40 → 24 mm, cilj klizi na sadašnji | zum unazad, ease-in-out | rez na 057 |
| 2 | 2,3–3,1 s | 057–075 | krupni: glava i ramena lika 903 kod tegle, rub grma u kadru | KAM_B: oko 1,1 m od lika 903, visina njegovih očiju (pod terase + oko 0,7 m, izmjeriti), sprijeda-lijevo, tako da se vidi lice okrenuto tegli | 50 mm | mirno; uši (063) usred kadra | rez na 076 |
| 3 | 3,1–8,2 s | 076–196 | široki: 104 odlazi lijevo (zadnji dio u kadru 114), 903 hoda do stolice, sjedne (181), primakne se stolu (196); šalica cijelo vrijeme vidljiva | KAM_A, sadašnji cilj | 24 mm | mirno | bez reza |
| 3a | 8,2–9,6 s | 197–229 | od širokog do srednjeg: 903 za stolom | KAM_A | 24 → 40 mm, cilj na glavu lika za stolom (isti kao na 001) | zum naprijed, ease-in-out | bez reza |
| 3b | 9,6–10 s | 230–240 | srednji plan, ista slika kao 001: 903 gleda na sat | KAM_A | 40 mm | mirno | kraj (petlja na 001) |

## Ključne sličice kamere (za skriptu)

| Sličica | Kamera | Žarišna | Cilj |
|---|---|---|---|
| 001 | KAM_A (0,69; -3,09; 1,05) | 40 mm | glava lika 104 za stolom (CILJ_STOL, izmjeriti) |
| 032 | KAM_A | 40 mm | isto |
| 056 | KAM_A | 24 mm | sadašnji cilj (0,69; -1,30; 0,84) |
| 057 | KAM_B (kod tegle) | 50 mm | glava lika 903 na sličici 063 |
| 075 | KAM_B | 50 mm | isto |
| 076 | KAM_A | 24 mm | sadašnji cilj |
| 196 | KAM_A | 24 mm | isto |
| 229 | KAM_A | 40 mm | CILJ_STOL (isti kao 001) |
| 240 | KAM_A | 40 mm | isto |

Interpolacija: Bézier s ravnim krajevima (ease-in-out) na 033–056 i 197–229; ostalo konstantno. Rezovi = markeri s kamerom na 057 i 076, kao u EP13 i EP14. Žarišna i cilj na 240 moraju biti jednaki kao na 001 (petlja).

## Zašto ovako

- Prva i zadnja sličica su ista slika, samo s drugim likom: to je cijela poanta petlje, pa oba lica moraju biti dovoljno velika da se vidi da je lik drugi, a šalica ista.
- Odmak zumom dok 104 ustaje otkriva prolaz i lika 903 koji već dolazi: gledatelj vidi mimoilaženje, likovi ga ne vide.
- Uši (063) su potpis lika 903; u širokom kadru su desetak piksela. Umetak od 0,8 s ih pokaže, a 104 se u međuvremenu tek digne pa se ništa važno ne propusti.
- Sredina ostaje široka i mirna: odlazak, dolazak i ista šalica moraju se čitati u jednoj slici.

## Provjera na slici

- Sličica 001 i 240 jedna uz drugu: isti kadar, lice za stolom u gornjoj polovici, izvan gornjih 15 %; lice malog lika na 240 izvan donjih 15 %.
- Sličica 063: uši lika 903 jasno vidljive na 540 piksela širine; tegla prepoznatljiva u rubu.
- Sličica 090: 104 još u kadru lijevo, 903 desno na putu prema stolu, šalica na stolu.
- Sličica 196: 903 za stolom, šalica pred njim čitljiva u širokom kadru.

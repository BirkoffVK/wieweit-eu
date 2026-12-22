# V-06 kamera – Skok preko lokve (EP06)

**Uz sprint:** `V-06-Skok-preko-lokve.md`
**Stanje:** prijedlog 19. 12. 2026., čeka Kresimira
**Format:** 9:16, 24 sličice/s, 10 s = 001–240. Vremena po jezgri sprinta (sprint još nije izveden); sličice namiga i vrha zamaha su prijedlog, točne iz izvještaja.

## Načelo

Ovdje kamera je geg: nizak kadar vara, visok kadar otkriva. Obje kamere su na istoj osi, na strani lokve na koju 100 skače, tako da 100 cijelo vrijeme gleda prema nama. Prvi kadar je tik iznad tla s dužom žarišnom: tlo se skrati i lokva od oko 4 m izgleda kao traka. Rez na vrhu zamaha. Drugi kadar je ista točka, samo visoko i šire: ista lokva odjednom je duga. Na kraju prilaz na lice za slijeganje ramenima i pogled u kameru.

## Kadrovi

| # | Vrijeme | Sličice | Kadar | Položaj kamere | Žarišna | Pokret | Prijelaz na sljedeći |
|---|---|---|---|---|---|---|---|
| 1 | 0–3 s | 001–072 | nizak srednji plan: 100 dolazi na dalji rub lokve i stane licem prema kameri (od koljena ili pasa gore); lokva je tanka traka pri dnu slike | KAM_A: oko 0,5 m iza bližeg ruba lokve (strana doskoka), 0,12 m iznad tla, oko 4,5 m od lika, gleda duž lokve blago prema gore | 85 mm | mirno; gesta (A178) prema kameri i dolje, namig (oko 060) | bez reza |
| 1a | 3–6 s | 073–144 | isti: zamah (koljena, ruke natrag pa naprijed, nagib) | KAM_A | 85 mm | mirno | rez na vrhu zamaha (145) |
| 2 | 6–8 s | 145–192 | visok široki: cijela lokva po dubini, 100 u doskoku oko trećine duljine od početka, pljusak | KAM_B: ista os, oko 2 m iza bližeg ruba lokve, 3,5 m iznad tla, gleda dolje prema sredini lokve | 28 mm | mirno | bez reza |
| 2a | 8–9,6 s | 193–230 | od širokog do srednjeg: F06, slijeganje ramenima (A36), pogled gore u kameru (A174) | KAM_B | 28 → 55 mm, cilj klizi sa sredine lokve na glavu lika | zum naprijed, ease-in-out | bez reza |
| 2b | 9,6–10 s | 231–240 | srednji plan odozgo: lice lika 100 gleda u kameru, voda oko nogu | KAM_B | 55 mm | mirno | kraj |

## Ključne sličice kamere (za skriptu)

| Sličica | Kamera | Žarišna | Cilj |
|---|---|---|---|
| 001 | KAM_A (0,12 m nad tlom, iza bližeg ruba) | 85 mm | prsa lika 100 na mjestu gdje stane |
| 144 | KAM_A | 85 mm | isto |
| 145 | KAM_B (3,5 m nad tlom, ista os) | 28 mm | sredina lokve |
| 192 | KAM_B | 28 mm | isto |
| 230 | KAM_B | 55 mm | glava lika 100 |
| 240 | KAM_B | 55 mm | isto |

Interpolacija: Bézier s ravnim krajevima (ease-in-out) na 192–230; ostalo konstantno. Rez = marker s kamerom na 145, kao u EP13 i EP14. Sprint V-06-03 traži probu reza 2 sličice ranije i kasnije: markeri na 143, 145 i 147, pljusak uvijek počinje na sličici reza. Položaj i duljina lokve određuju se u koraku 01; obje kamere idu na njezinu os.

## Zašto ovako

- Niska kamera i duža žarišna skraćuju dubinu: lokva od 4 m stane u nekoliko postotaka visine slike, a lik je dovoljno velik za namig.
- Ista os u oba kadra znači da gledatelj zna gdje je; mijenja se samo visina, pa se razlika čita kao otkriće, a ne kao drugo mjesto.
- 100 skače prema kameri pa u drugom kadru stoji licem prema nama i može pogledati gore u kameru (kraj koji priča dopušta samo ovdje).
- Prilaz na kraju: u širokom kadru odozgo lice je premalo za iznenađenje i pogled u kameru.

## Provjera na slici

- Sličica 060: lokva u kadru A izgleda kao jedan korak; zatvoreno oko lika 100 vidi se na 540 piksela širine; lice izvan gornjih 15 %.
- Sličica 145: vidi se cijela lokva i oba ruba; lik je jasno usred vode.
- Sličice 145–160: pljusak ne prekriva lice.
- Sličica 235: lice gleda u kameru, izvan gornjih i donjih 15 %.

# V-01 kamera – Prečac kroz grmlje (EP01)

**Uz sprint:** `V-01-Precac-kroz-grmlje.md`
**Stanje:** prijedlog 19. 12. 2026., čeka Kresimira
**Format:** 9:16, 24 sličice/s, 10 s = 001–240. Vremena su usklađena s izvedenom radnjom (izvještaj V-01).

## Načelo

Sadašnji animatic ima jedan nepomični široki kadar (28 mm, kamera 2,5 m visoko), pa je lice lika 100 oko 20 piksela i namig se na mobitelu ne vidi. Prijedlog: početi blizu na licima (potpis i odluka), odmaknuti se zumom dok 100 ulazi u grm (otkriva se zavoj i dva puta), na kraju rez na srednji plan oba lika za reakciju.

## Kadrovi

| # | Vrijeme | Sličice | Kadar | Položaj kamere | Žarišna | Pokret | Prijelaz na sljedeći |
|---|---|---|---|---|---|---|---|
| 1 | 0–1,7 s | 001–040 | srednje krupni: 100 i 104 od pasa gore, 100 bliže kameri, zavoj staze iza njih | ista kao sada (`CAM_EP01_9x16_Precac`), cilj spušten na glave likova | 55 mm | mirno; namig (34) usred kadra | bez reza, prelazi u pokret |
| 1a | 1,7–5,0 s | 041–120 | od srednjeg plana do širokog: vide se staza sa zavojem, grm i oba lika cijela | ista točka, kamera se diže za 0,3 m | 55 → 28 mm | zum unazad i blago dizanje, ease-in-out; završava prije nestanka u grmu (122) | bez reza |
| 2 | 5,0–8,3 s | 121–200 | široki: grm se trese u srednjem planu, 104 obilazi stazom i stane | kao sada: (0,5; -11,8; 3,7) × MJ, cilj (0,35; -6,7; 0,7) × MJ | 28 mm | mirno | rez na 201 |
| 3 | 8,4–10 s | 201–240 | srednji plan: 100 izlazi i stane, 104 već ispred njega; oba lica | sprijeda nisko, 1,1 m svijeta visoko, oko 3 m ispred izlaza iz grma, cilj između glava | 45 mm | mirno; vrlo spori prilaz (dolly 0,2 m kroz kadar) | kraj |

## Ključne sličice kamere (za skriptu)

| Sličica | Kamera | Žarišna | Cilj |
|---|---|---|---|
| 001 | KAM_A (sadašnja točka) | 55 mm | glave 100 i 104 na početnim mjestima |
| 040 | KAM_A | 55 mm | isto |
| 120 | KAM_A + 0,3 m gore | 28 mm | sadašnji cilj (0,35; -6,7; 0,7) × MJ |
| 200 | KAM_A + 0,3 m gore | 28 mm | isto |
| 201 | KAM_B (blizu izlaza) | 45 mm | između glava na sličici 213 |
| 240 | KAM_B, 0,2 m bliže | 45 mm | isto |

Interpolacija: Bézier s ravnim krajevima (ease-in-out) na 040–120; ostalo konstantno. Rez = marker s kamerom na 201, kao u EP13 i EP14.

## Zašto ovako

- Namig (34) i gesta odmjeravanja (6–26) su potpis i razlog priče: moraju biti u krupnijem planu.
- Odmak zumom u trenutku kad 100 krene otkriva gledatelju isto što lik procjenjuje: zavoj i ravni put. Gledatelj tek tada vidi koliko je grm velik.
- Rez na kraju daje F06 (213), A13 i spori treptaj lika 104 (215) dovoljno veliko lice.

## Provjera na slici

- Sličica 034: zatvoreno oko lika 100 vidi se na 540 piksela širine.
- Sličica 120: oba puta (staza i ravno kroz grm) čitljiva, lik 100 još izvan grma.
- Sličica 215: lice lika 104 dovoljno veliko za spori treptaj; oba lica izvan gornjih i donjih 15 %.

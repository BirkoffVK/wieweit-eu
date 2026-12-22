# V-21 kamera – Posljednja kapa (EP21)

**Uz sprint:** `V-21-Posljednja-kapa.md`
**Stanje:** prijedlog 19. 12. 2026., čeka Kresimira
**Format:** 9:16, 24 sličice/s, 10 s = 001–240. Vremena su iz jezgre sprinta (sprint nije izveden, skripte još nema).

## Načelo

Jedna kamera, sprijeda tričetvrtinski, kako sprint traži: kovčeg u donjoj sredini, lice lika 100 iznad njega. Dva kratka reza u 037–066 su rezovi stanja (ista kamera, samo više kapa u kovčegu). Do pritiska je kadar bliži, da se vide procjep, gesta i namig. U pola sekunde mira kamera se zumom odmakne i otvori prostor iznad glave za let kape. Nakon slijetanja kamera se vrati na lice za pogled na kovčeg i osmijeh.

Lik 100 je visok 1,27 m (oči izmjeriti, oko 1,05 m). Visina kovčega ovisi o odluci iz koraka 01 (pod ili stolić).

## Kadrovi

| # | Vrijeme | Sličice | Kadar | Položaj kamere | Žarišna | Pokret | Prijelaz na sljedeći |
|---|---|---|---|---|---|---|---|
| 1 | 0–1,5 s | 001–036 | srednji: kovčeg u donjoj sredini s kapom koja strši, 100 od prsa gore iznad njega | novi `KAM_A`: sprijeda, oko 25° u stranu, oko 0,95 m visoko, oko 1,3 m od lika (izmjeriti u koraku 01), cilj između procjepa i lica | 35 mm | mirno | rez stanja na 037 |
| 1a | 1,5–2,1 s | 037–051 | isti kadar: više kapa | ista točka | 35 mm | mirno | rez stanja na 052 |
| 1b | 2,1–2,75 s | 052–066 | isti kadar: posljednja kapa druge boje u procjepu | ista točka | 35 mm | mirno | bez reza |
| 1c | 2,75–4,5 s | 067–108 | isti kadar: gesta prema procjepu (A178), namig (oko bliže kameri, odmah nakon geste), pritisak (A184) | ista točka | 35 mm | mirno | bez reza |
| 1d | 4,5–5,5 s | 109–132 | od srednjeg do srednje širokog: 100 cijeli od pasa gore, slobodan prostor iznad glave; kovčeg zatvoren | ista točka | 35 → 26 mm | zum unazad, cilj se diže 0,2 m, ease-in-out | bez reza |
| 2 | 5,5–8 s | 133–192 | srednje široki: poklopac odskoči, kapa leti u luku i sleti na glavu, F06 | ista točka | 26 mm | mirno | bez reza |
| 2a | 8–9 s | 193–216 | od srednje širokog natrag do srednjeg | ista točka | 26 → 35 mm | zum prema licu, cilj natrag između kovčega i lica, ease-in-out | bez reza |
| 2b | 9–10 s | 217–240 | srednji: 100 pogleda kovčeg (A174) i nasmije se (F03), kapa na glavi | ista točka | 35 mm | mirno | kraj |

## Ključne sličice kamere (za skriptu)

| Sličica | Kamera | Žarišna | Cilj |
|---|---|---|---|
| 001 | `KAM_A` (izmjeriti u koraku 01) | 35 mm | između procjepa kovčega i očiju lika 100 |
| 108 | `KAM_A` | 35 mm | isto |
| 132 | `KAM_A` | 26 mm | isto + 0,2 m gore |
| 192 | `KAM_A` | 26 mm | isto |
| 216 | `KAM_A` | 35 mm | kao na 001 |
| 240 | `KAM_A` | 35 mm | isto |

Interpolacija: Bézier s ravnim krajevima (ease-in-out) na 108–132 i 192–216; ostalo konstantno. Nema markera kamere: rezovi na 037 i 052 su promjena sadržaja kovčega (vidljivost kapa), ne kamere. Cilj kao prazni objekt s Track To.

## Zašto ovako

- Tri stanja kovčega su isti kadar, pa rezovi stanja čitljivo „dodaju" kape bez novog mjesta.
- Namig dolazi odmah nakon geste (kao u EP23: kraj geste + 2 sličice), pa pada oko 085–096, u isto vrijeme kad počinje pritisak. Na 35 mm lice je dovoljno veliko za mobitel.
- Odmak u pola sekunde mira je priprema: gledatelj osjeti da će se nešto dogoditi, a kapa u letu ima mjesta iznad glave i ne izlazi iz kadra.
- Kamera miruje od 133 do 192 jer se ondje sve brzo kreće (poklopac, kapa, trzaj lika).
- Povratak na lice daje osmijeh „sada stane" u krupnijem planu.

## Provjera na slici

- Sličica 020: kapa koja strši čitljiva, lice izvan gornjih 15 %, kovčeg iznad donjih 15 %.
- Sličica 060: posljednja kapa jasno druge boje.
- Sličica 090: zatvoreno oko lika 100 vidi se na 540 piksela širine; zatvoreno je oko bliže kameri.
- Sličice 133–192: kapa u letu cijela u kadru, na slijetanju ne pokriva lice (sprint).
- Sličica 230: kapa na glavi i lice ispod gornjih 15 %.

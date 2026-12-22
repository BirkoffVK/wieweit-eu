# V-16 kamera – Samo još jedan vagon (EP16)

**Uz sprint:** `V-16-Samo-jos-jedan-vagon.md`
**Stanje:** prijedlog 19. 12. 2026., čeka Kresimira
**Format:** 9:16, 24 sličice/s, 10 s = 001–240. Vremena su iz jezgre sprinta (sprint nije izveden, skripte i kulise još nema).

## Načelo

Jedan kadar bez reza, jer je film petlja: sličica 240 mora biti jednaka sličici 001, pa i kamera. Kamera stoji tričetvrtinski sa strane, kako sprint traži: lice lika 100 u središnjoj trećini, rampa ispred njega, vagoni u dubini. Kad pogled otvori, kamera zumom priđe licu za osmijeh i namig. Moderni vlak dočeka u tom bližem planu, a zatim se kamera polagano vrati u početni kadar za petlju. Točka kamere se ne miče, mijenjaju se samo žarišna i cilj.

## Kadrovi

| # | Vrijeme | Sličice | Kadar | Položaj kamere | Žarišna | Pokret | Prijelaz na sljedeći |
|---|---|---|---|---|---|---|---|
| 1 | 0–3,5 s | 001–084 | srednje široki: 100 od koljena gore u donjoj polovici, spuštena rampa ispred njega, parni vagoni prolaze iza rampe i pokrivaju gornju polovicu kadra | novi `KAM_A`: oko 1,0 m visoko (malo ispod očiju lika 100, oči oko 1,05 m, izmjeriti), oko 2,5 m od lika, 50–60° od smjera njegova pogleda prema pruzi, cilj na prsima lika | 35 mm | mirno; A03 (001–036), pogled prati vagone (037–084) | bez reza |
| 1a | 3,5–4,6 s | 085–110 | od srednje širokog do srednje krupnog: glava i ramena, iza njih rampa i otvoreni pogled | ista točka | 35 → 50 mm | zum prema licu, cilj se diže s prsa na oči, ease-in-out | bez reza |
| 1b | 4,6–5,5 s | 111–132 | srednje krupni: F02 i namig (oko bliže kameri), iza lica prazna pruga | ista točka | 50 mm | mirno | bez reza |
| 1c | 5,5–6,7 s | 133–160 | srednje krupni: moderni vlak na 133 prekrije pozadinu iza lica; osmijeh nestane (F05) | ista točka | 50 mm | mirno | bez reza |
| 1d | 6,7–9,4 s | 161–225 | od srednje krupnog natrag do početnog: vidi se dugi moderni vlak, 100 gleda na zapešće (A03 od 193) | ista točka | 50 → 35 mm | spori zum unazad, cilj se spušta na prsa, ease-in-out | bez reza |
| 1e | 9,4–10 s | 226–240 | isti kao sličica 001 | ista točka | 35 mm | mirno | petlja na 001 |

## Ključne sličice kamere (za skriptu)

| Sličica | Kamera | Žarišna | Cilj |
|---|---|---|---|
| 001 | `KAM_A` (točka izmjeriti u koraku 01) | 35 mm | prsa lika 100 |
| 084 | `KAM_A` | 35 mm | isto |
| 110 | `KAM_A` | 50 mm | oči lika 100 (`L3_100_ANCHOR_eyes`) |
| 160 | `KAM_A` | 50 mm | isto |
| 225 | `KAM_A` | 35 mm | prsa lika 100 |
| 240 | `KAM_A` | 35 mm | isto (jednako 001) |

Interpolacija: Bézier s ravnim krajevima (ease-in-out) na 084–110 i 160–225; ostalo konstantno. Nema markera reza: jedna kamera cijeli film. Cilj kao prazni objekt s Track To; vrijednosti na 001 i 240 moraju biti iste (provjeriti u skripti, ne samo na slici). Naziv kamere u skripti po uzoru na druge epizode, npr. `CAM_EP16_9x16`.

## Zašto ovako

- Petlja ne podnosi rez ni pomak točke kamere: ono što se mijenja vraća se na početak prije 226.
- Zum na 085 počinje kad se pogled otvori, pa gledatelj osjeti isto olakšanje kao lik. Namig mora biti u krupnijem planu, a završava prije 133.
- Moderni vlak ulazi dok je kamera blizu: pozadina iza lica naglo se zatvori i to se čita i bez zvuka. Odmak 161–225 tek tada pokaže koliko je drugi vlak dug.
- Kamera ne može biti ravno ispred lika jer on gleda prema pruzi (sprint, korak 01). Kut 50–60° daje tričetvrtinsko lice i ostavlja prugu u dubini iza rampe.

## Provjera na slici

- Sličica 001 i 240: isti kadar i ista poza zapešća; iza rampe na obje vidi se isti prizor (sprint, korak 02).
- Sličica 036: sat na zapešću čitljiv kao gesta, lice izvan gornjih 15 %.
- Sličica 120: zatvoreno oko lika 100 vidi se na 540 piksela širine; zatvoreno je oko bliže kameri.
- Sličica 140: moderni vlak jasno drukčiji od parnog (oblik i boja) i u bližem planu.
- Sličice 001–084: vagoni ne pokrivaju lice ni rampu; lice u središnjoj trećini.

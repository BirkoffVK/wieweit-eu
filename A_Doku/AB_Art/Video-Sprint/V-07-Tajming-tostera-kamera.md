# V-07 kamera – Tajming tostera (EP07)

**Uz sprint:** `V-07-Tajming-tostera.md`
**Stanje:** prijedlog 19. 12. 2026., čeka Kresimira
**Format:** 9:16, 24 sličice/s, 10 s = 001–240. Vremena po jezgri sprinta (sprint još nije izveden); sličice kimanja, namiga, skoka tosta i ušiju su prijedlog, točne iz izvještaja.

## Načelo

Sprint traži kadar s tosterom u sredini, lukom leta u gornjoj trećini i stolom s likom 903 u prednjem planu. To je glavni, široki kadar (KAM_A). U njemu je lice lika 100 maleno za namig, pa prijedlog ima umetak: preko ramena lika 903 na lika 100 dok se okreće i namigne, s tosterom iza njegovih leđa. Rez natrag u široki kadar prije nego tost iskoči, da oko na mobitelu prati cijeli let u jednoj, poznatoj slici. Na kraju blagi prilaz na oba lika.

## Kadrovi

| # | Vrijeme | Sličice | Kadar | Položaj kamere | Žarišna | Pokret | Prijelaz na sljedeći |
|---|---|---|---|---|---|---|---|
| 1 | 0–4 s | 001–096 | široki: 903 u prednjem planu dolje lijevo za stolom (poluprofil, tanjur pred njim), 100 u srednjem planu bočno uz toster (profil), toster u sredini, gornja trećina slobodna za luk | KAM_A: iza stola na strani lika 903, oko 1 m iza njega i 0,6 m u stranu, 1,3 m visoko, gleda prema stražnjoj radnoj ploči (toster na `KH_Sitnice`); stol je oko 2,5 m od tostera, ukupno oko 3,5 m do tostera | 26 mm | mirno; dva kruga „sat pa kim“ i stanke | rez na 097 |
| 2 | 4–6 s | 097–146 | srednji plan preko ramena lika 903: 100 od pasa gore okreće se prema 903 (A20) i namigne (oko 125); toster vidljiv iza njegovih leđa | KAM_B: iza i iznad ramena lika 903, 1,1 m visoko, oko 2,3 m od lika 100; rame i uho lika 903 u donjem kutu | 45 mm | mirno | rez na 147 |
| 3 | 6–8,3 s | 147–200 | široki kao 1: tost iskoči (oko 150), let oko 1,2 s u gornjoj trećini, slijetanje na tanjur, 903 prati pogledom, uši (oko 185) | KAM_A | 26 mm | mirno | bez reza |
| 3a | 8,3–9,6 s | 201–230 | od širokog do srednje širokog: 100 se okrene natrag, vidi prazan toster (F06, A13); 903 s tostom u prednjem planu | KAM_A | 26 → 32 mm, cilj između lika 100 i tanjura | blagi zum naprijed, ease-in-out | bez reza |
| 3b | 9,6–10 s | 231–240 | srednje široki: oba lika, tost na tanjuru | KAM_A | 32 mm | mirno | kraj |

## Ključne sličice kamere (za skriptu)

| Sličica | Kamera | Žarišna | Cilj |
|---|---|---|---|
| 001 | KAM_A (iza stola, 1,3 m visoko) | 26 mm | toster, malo iznad (luk u gornjoj trećini) |
| 096 | KAM_A | 26 mm | isto |
| 097 | KAM_B (preko ramena lika 903) | 45 mm | glava lika 100 na sličici 125 |
| 146 | KAM_B | 45 mm | isto |
| 147 | KAM_A | 26 mm | toster, kao na 001 |
| 200 | KAM_A | 26 mm | isto |
| 230 | KAM_A | 32 mm | između glave lika 100 i tanjura |
| 240 | KAM_A | 32 mm | isto |

Interpolacija: Bézier s ravnim krajevima (ease-in-out) na 200–230; ostalo konstantno. Rezovi = markeri s kamerom na 097 i 147, kao u EP13 i EP14. Visinu stropa i najvišu točku luka koja stane u kadar A izmjeriti u koraku 01 (sprint V-07-01); ako luk ne stane, kamera A se spušta ili se luk snižava, žarišna ostaje.

## Zašto ovako

- Široki kadar s tosterom u sredini daje stanke „sat pa kim - ništa“ i cijeli let u istoj slici: oko ne mora tražiti tost nakon reza.
- Namig je potpis lika 100 i mora biti u krupnijem planu. Kadar preko ramena lika 903 je ujedno njegov pogled: 100 se hvali njemu, a toster je iza leđa (gledatelj ga vidi, 100 ne).
- Rez natrag je prije skoka tosta (147 prema oko 150), ne usred leta.
- 903 je u prednjem planu, pa su mu uši dovoljno velike i u širokom kadru. Prilaz na kraju povećava lice lika 100 za iznenađenje i razočaranje.

## Provjera na slici

- Sličica 060: toster, 100 i 903 svi čitljivi; lice lika 903 izvan donjih 15 %.
- Sličica 125: zatvoreno oko lika 100 vidi se na 540 piksela širine; toster vidljiv iza njega.
- Sličica na vrhu luka (oko 165): kriška u gornjoj trećini, ispod gornjih 15 %, ne ispred lica.
- Sličica 185: uši lika 903 jasno vidljive; sličica 225: lice lika 100 dovoljno veliko za F06.

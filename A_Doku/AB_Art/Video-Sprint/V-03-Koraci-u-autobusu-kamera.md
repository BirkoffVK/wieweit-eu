# V-03 kamera – Koraci u autobusu (EP03)

**Uz sprint:** `V-03-Koraci-u-autobusu.md`
**Stanje:** prijedlog 19. 12. 2026., čeka Kresimira
**Format:** 9:16, 24 sličice/s, 10 s = 001–240. Vremena po jezgri sprinta (sprint još nije izveden); sličice namiga, sjedanja i vađenja mobitela su prijedlog, točne iz izvještaja.

## Načelo

Sprint traži kadar po dubini hodnika (100 uz stup sprijeda, slobodno sjedalo u srednjem planu). Ali 100 gleda prema sjedalu, pa bi u tom kadru bio leđima i namig se ne bi vidio. Prijedlog: dva kadra. Prvi gleda lika 100 sprijeda preko slobodnog sjedala: vide se lice, gesta, namig i ljuljanje, a prazno sjedalo je u prednjem planu. Rez na 145 na kadar po dubini hodnika iz suprotnog smjera: sjedalo gleda prema kameri (prvi red na x = -2,0 okrenut je prema +x), pa lik 104 sjedne licem prema nama. Na kraju spori prilaz na lik 104 za spori treptaj.

## Kadrovi

| # | Vrijeme | Sličice | Kadar | Položaj kamere | Žarišna | Pokret | Prijelaz na sljedeći |
|---|---|---|---|---|---|---|---|
| 1 | 0–3 s | 001–072 | srednji plan: 100 od pasa gore uz stup, lice prema kameri; naslon slobodnog sjedala u donjem rubu (vidi se da je prazno) | KAM_A: iza i malo iznad slobodnog sjedala prvog reda, oko 1,3 m od lika 100 (stup x = -1,0, sjedalo x = -2,0 u jedinicama modela, × MJ; izmjeriti u koraku 01), 1,2 m visoko, pomaknut 0,2 m prema hodniku | 40 mm | mirno; gesta (A178) prema kameri i namig (oko 060) usred kadra | bez reza |
| 1a | 3–3,8 s | 073–090 | od srednjeg do srednje širokog: cijeli lik 100 sa stopalima, da se vidi iskorak | KAM_A | 40 → 32 mm | zum unazad, ease-in-out; završava kad počne jači zamah | bez reza |
| 1b | 3,8–6 s | 091–144 | srednje široki: zamah (6–8°), 100 se zaljulja, iskorači pola koraka, vrati ruku na stup (A180); viseće ručke se njišu | KAM_A | 32 mm | nagib kamere 1,5° u smjeru zamaha i natrag (091–110), zatim mirno | rez na 145 |
| 2 | 6–8,3 s | 145–200 | po dubini hodnika: 100 u prednjem planu uz desni rub (tričetvrt s leđa), slobodno sjedalo u srednjem planu licem prema kameri; 104 ulazi pokraj kamere, u dva koraka do sjedala, sjedne | KAM_B: na strani lika 100 suprotnoj od sjedala (oko 1 m iza njega u smjeru +x), 1,3 m visoko, pomaknut 0,3 m prema strani hodnika suprotnoj od stupa; gleda niz hodnik prema -x kao `CAM_9x16_SC02_Hodnik` | 35 mm | mirno | bez reza |
| 2a | 8,3–9,6 s | 201–230 | od srednjeg do srednje krupnog: 104 sjedi, izvadi mobitel (oko 215), spori treptaj (oko 228); 100 ostaje u rubu i okreće glavu (A174, F06) | KAM_B | 35 → 45 mm, cilj klizi s pola puta lika 100 - sjedalo na glavu lika 104 | zum naprijed, ease-in-out | bez reza |
| 2b | 9,6–10 s | 231–240 | srednje krupni: 104 zadovoljan (F03), profil lika 100 u rubu | KAM_B | 45 mm | mirno | kraj |

## Ključne sličice kamere (za skriptu)

| Sličica | Kamera | Žarišna | Cilj |
|---|---|---|---|
| 001 | KAM_A (iza slobodnog sjedala) | 40 mm | glava lika 100 |
| 072 | KAM_A | 40 mm | isto |
| 090 | KAM_A | 32 mm | prsa lika 100 (cijeli lik u kadru) |
| 091 | KAM_A, nagib 0° | 32 mm | isto |
| 098 | KAM_A, nagib 1,5° u smjeru zamaha | 32 mm | isto |
| 110 | KAM_A, nagib 0° | 32 mm | isto |
| 144 | KAM_A | 32 mm | isto |
| 145 | KAM_B (iza lika 100, niz hodnik) | 35 mm | sredina između glave lika 100 i slobodnog sjedala |
| 200 | KAM_B | 35 mm | isto |
| 230 | KAM_B | 45 mm | glava lika 104 sjedećeg |
| 240 | KAM_B | 45 mm | isto |

Interpolacija: Bézier s ravnim krajevima (ease-in-out) na 073–090, 091–110 i 200–230; ostalo konstantno. Rez = marker s kamerom na 145, kao u EP13 i EP14. Sličica 098 = vrh zamaha vozila; uskladiti s parametrom njihanja.

## Zašto ovako

- Namig (oko 060) i gesta slobodnom rukom su potpis i procjena lika 100: lice mora biti sprijeda. Prazno sjedalo u prednjem planu govori što gleda.
- Odmak prije zamaha uvodi stopala u kadar: iskorak pola koraka je jedini znak da je izgubio ravnotežu (pad se ne radi).
- Nagib kamere od 1,5° prati zamah vozila; sprint kaže da je sadašnje njihanje preslabo, a kamera „u autobusu“ pojačava osjećaj bez pada lika.
- Drugi kadar postavlja oba lika u istu sliku: 100 se još drži, 104 prolazi pokraj njega u mirnoj fazi i sjedne licem prema kameri.
- Prilaz na kraju daje sporom treptaju i zadovoljnom izrazu dovoljno veliko lice.

## Provjera na slici

- Sličica 060: zatvoreno oko lika 100 vidi se na 540 piksela širine; lice izvan gornjih 15 %.
- Sličica 098: lik 100 u zamahu i stopalo u iskoraku u kadru, viseće ručke nagnute.
- Sličica oko 170: glave lika 100 i 104 se ne dodiruju dok 104 prolazi; 104 nije zaklonjen likom 100.
- Sličica 228: lice lika 104 dovoljno veliko za spori treptaj; glava lika 100 nije u donjih 15 % ni preko lica lika 104.

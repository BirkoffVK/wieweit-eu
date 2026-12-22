# V-04 kamera – Nestanak iza monitora (EP04)

**Uz sprint:** `V-04-Nestanak-iza-monitora.md`
**Stanje:** prijedlog 19. 12. 2026., čeka Kresimira
**Format:** 9:16, 24 sličice/s, 10 s = 001–240. Vremena po jezgri sprinta (sprint još nije izveden); sličice pomaka na polici, ustajanja i ušiju su prijedlog, točne iz izvještaja.

## Načelo

Sprint propisuje dva kadra: sa strane (0–3 s) i sprijeda preko monitora (3–10 s). Kamera sprijeda je glavni alat priče: njezina visina odlučuje vide li se oči sjedećeg lika iznad monitora i nestaje li lik kad stoji. Zato je niska, tik iznad vrha monitora, i ne smije se dizati. Bočni kadar je miran i pokazuje policu i lika istodobno. U stanci prije ušiju spori prilaz, da gledatelj čeka zajedno s kamerom i da uši budu veće.

## Kadrovi

| # | Vrijeme | Sličice | Kadar | Položaj kamere | Žarišna | Pokret | Prijelaz na sljedeći |
|---|---|---|---|---|---|---|---|
| 1 | 0–3 s | 001–072 | srednje široki sa strane: 903 na stolici u donjoj polovici (noge vise), monitor, zidna polica `UR_PolicaZid` u gornjoj trećini | KAM_A: bočno od radnog mjesta, oko 1,8 m od lika, 1,1 m visoko, gleda vodoravno prema stolu; cilj između glave lika i police (izmjeriti u koraku 01) | 28 mm | mirno; pomak predmeta na polici (oko 020–030, 0,4 s) i pogled gore (oko 040–050) | rez na 073 |
| 2 | 3–6 s | 073–144 | srednji plan sprijeda preko monitora: vrh monitora vodoravno u sredini slike, iznad njega glava lika 903 do nosa ili očiju; stolica iza lika | KAM_B: s druge strane monitora (strana zida), oko 1,2 m od lika, visina = vrh monitora + 5 cm (oko 0,92 m, izmjeriti), gleda vodoravno | 40 mm | mirno | bez reza |
| 2a | 6–7,7 s | 145–184 | ista slika, lik je nestao; prazan rub monitora | KAM_B | 40 → 50 mm, cilj na vrh monitora gdje je bila glava | spori zum naprijed, ease-in-out | bez reza |
| 2b | 7,7–10 s | 185–240 | srednje krupni: rub monitora, iznad ili uz bočni rub vire uši i mrdaju (A175) | KAM_B | 50 mm | mirno | kraj |

## Ključne sličice kamere (za skriptu)

| Sličica | Kamera | Žarišna | Cilj |
|---|---|---|---|
| 001 | KAM_A (bočno, 1,1 m visoko) | 28 mm | između glave lika 903 i police |
| 072 | KAM_A | 28 mm | isto |
| 073 | KAM_B (preko monitora, vrh monitora + 5 cm) | 40 mm | glava lika 903 sjedećeg, na visini kamere |
| 144 | KAM_B | 40 mm | isto |
| 184 | KAM_B | 50 mm | sredina vrha monitora (ili bočni rub, ako uši vire sa strane) |
| 240 | KAM_B | 50 mm | isto |

Interpolacija: Bézier s ravnim krajevima (ease-in-out) na 145–184; ostalo konstantno. Rez = marker s kamerom na 073, kao u EP13 i EP14. Kamera B se ne diže ni ne spušta: visina je dio gega.

## Zašto ovako

- Kadar sa strane mora istodobno pokazati policu (uzrok) i lika (reakcija); sprint kaže da je polica u kadru sprijeda iza kamere.
- Kamera B na visini vrha monitora pretvara rub monitora u „zid“: iznad je lice, ispod ništa. Ako bi bila viša, vidjela bi preko monitora i lika koji stoji, i geg ne radi.
- Spori prilaz u stanci (najmanje 1 s po sprintu) gradi čekanje i povećava uši prije nego se pojave; za vrijeme ušiju kamera miruje.
- Ako korak 01 pokaže da uši vire uz bočni rub monitora, cilj na 184 ide na taj rub, ne na vrh.

## Provjera na slici

- Sličica 025: predmet na polici u pomaku čitljiv na 540 piksela širine.
- Sličica 073: oči lika 903 vide se iznad monitora (sprint V-04-01; ako ne, odluka Kresimira o visini monitora ili kamere).
- Sličica 144: od lika se iza monitora ne vidi ništa ili samo vrh kose; naslon stolice ne viri iznad monitora tako da izgleda kao lik.
- Sličica s ušima (oko 200): obje uši jasno vidljive, izvan gornjih i donjih 15 %.

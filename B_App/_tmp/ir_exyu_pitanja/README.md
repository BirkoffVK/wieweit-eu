# IR-EXYU – pitanja za Interrail Ex-Yu (87-12)

Dogovor Kresimira 13. 12. 2026: pitanja IR-DACH kao osnova – opća se prevode, DACH pitanja služe kao predložak, ostalo nova pitanja za regiju;
liste **nove za Ex-Yu**, otvorene, **bez granice broja odgovora**; cijela regija (HR, SI, BA, RS, ME, MK, XK); pitanja ne smiju biti vezana uz jedan jezik
(ista na hr, sr, bs, sl, mk, sq). Haiku 5.5 Batch, pregled Claude.

## Razvrstavanje (`predlosci.py`)
178 DACH pitanja: **A 106** opća (prijevod + nova lista) · **B 54** predložak (hrvatski tekst napisao Claude) · **VAN 18** otpada
(S-Bahn, ICE, tramvaj, kanali, Tatort, Hollywood, Rennstrecke, pasmine i zoo – male skupine, Bundesbehörde, riječi / izreke – vezano uz jezik)
→ za 15 tih podgrupa Haiku slaže nova pitanja (C).

## Alat
`exyu.py posalji [--da] | stanje | preuzmi` (koristi `../ir_dach_pitanja/ir.py`), upute `upute/liste.md` (A + B) i `upute/nova.md` (C).
Izvor: `izvor/dach_de.json` (IR-DACH final), `izvor/osnova.json` (grupe, postojeća pitanja).

## Stanje
| Batch | Što | Stanje |
|---|---|---|
| msgbatch_01Bwg4MwVgzUbJAsUD4Exapg | 40 paketa lista (A + B) + 15 podgrupa nova pitanja (C), procjena 0,09 $ | poslano 13. 12. |

Otvoreno za igru: u tablici `jezici` nema sl, mk, sq (izvori sl-SI, mk-MK, sq-XK postoje) – potrebno prije IR-EXYU igre.
| msgbatch_01Bwg4MwVgzUbJAsUD4Exapg | (gore) | 0,156 $ – 181 pitanja (159 lista + 24 nova; 05.02.01 nije vraćeno) |
| msgbatch_01SLGBnmMLZ63KMa33XSprU2 | prijevod sr, bs, sl, mk, sq (140 zahtjeva) | 0,242 $ (mk: 5 pitanja nedostajalo) |
| msgbatch_019jcozv5v96FrFThzczjJYQ | mk dopuna 5 pitanja | 0,0006 $ |

## Pregled (Claude, `odabir.py`)
181 → **167 pitanja, 3.067 odgovora** (≈ 28 dana): izbačeno 14 novih pitanja o Njemačkoj / Europi (Haiku zbunjen njemačkim postojećim pitanjima) i „-grad“;
**dopuna Claude** kratkih regionalnih lista (namještaj, čokolade, kvizovi, kultne serije, instrumenti, slatkiši, dječje pjesme, karnevali, praznici, Nova godina);
05.02.01 (zemlje za odmor) lista Claude; izbačeno burek / kroasan (kolači), Marija Terezija; pitanje o tenisačima bez nabrajanja zemalja. Rakete 2 po pitanju.
Prijevod: počeci ujednačeni (mk „Наведи“, sq „Përmend“).

## U BAZI (13. 12. 2026) ✅
`migrations/Done/20261213210000_ir_exyu_pitanja_00_izvor.sql … _12.sql`: izvor **hr-EXYU** (hr + sr, bs; gebiet IR-EXYU), izdanje 02, 167 pitanja (`ir:IR-EXYU`, offen,
freigabe = false), 3.067 odgovora × hr / sr / bs / sl / mk / sq (sq 3.066), 334 rakete. **Ukupni trošak 0,40 $.**
**Otvoreno:** sl, mk, sq nisu u tablici `jezici` → izvor zasad ima dodatne samo sr, bs (baza: `izvor:dodatni_jezik`). Kad se jezici upišu (admin › Novi jezik
sučelja / jezici), dodati ih izvoru (`admin_izvor_dodatni_setzen`) – tekstovi su već u bazi.

Šifre ispravljene 13. 12.: IR pitanja 70+ (DACH 70–71), Ex-Yu opća = šifre DACH-a, ostala 85+ – vidi A_Doku/AA_Strategija/wie-weit-ir-pitanja-uputa.md.

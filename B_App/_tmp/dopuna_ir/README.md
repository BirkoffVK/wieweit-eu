# Dopuna IR lista (Gemini / ChatGPT) – sve IR lige

Kresimir 14. 12. 2026: IR i kontinentalne liste **zaključane su kod objave** (`lista_zakljucana`) – kako ih sada napravimo, tako ostaju.
Zato prije objave dugi rep preko Gemini / ChatGPT, isto kao `_tmp/dopuna_152_en/`. Nacionalne liste ne idu ovuda (njih dopunjuju igrači).

- `izvoz.py` – samo čita bazu (izvor de-DACH / hr-EXYU, izdanje 02, `razina = ir:IR-<regija>`), slaže pakete po 5 pitanja.
  Pokretanje iz B_App: `py -X utf8 _tmp/dopuna_ir/izvoz.py [DACH|EXYU]`.
- `uputa_dach.md` – odgovori na **njemačkom**, cijela regija DE/AT/CH/LI, austrijske i švicarske riječi kao alias.
- `uputa_exyu.md` – odgovori na **hrvatskom** (latinica), cijela regija HR/RS/BA/SI/ME/MK/XK, srpski/bosanski oblici (ekavica) kao alias.
- `<regija>/paketi/paket_NN.md` – svaki se cijeli kopira u chat; **jedno pitanje po odgovoru modela**, nakon svakog „continue“.
- `<regija>/izvoz.json` – pitanja + postojeći odgovori iz baze (za spajanje).
- `<regija>/odgovori/<model>/paket_NN.txt` – ovdje se spremaju odgovori modela (Claude ih sprema kad se zalijepe u chat).

| Regija | Pitanja | Postojeći odgovori | Paketa |
|---|---|---|---|
| DACH | 178 | 3.613 | 36 |
| EXYU | 167 | 3.083 | 34 |
| BRIT (en) | 173 | 13.373 | 35 |
| FR (fr) | 177 | 11.577 | 36 |
| APEN (it) | 162 | 9.620 | 33 |
| IBER (es) | 154 | 10.338 | 31 |
| BENELUX (nl) | 174 | 9.090 | 35 |
| V4 (pl) | 167 | 7.736 | 34 |
| NORD (sv) | 170 | 9.058 | 34 |
| JIE (ro) | 171 | 7.903 | 35 |
| ISTOK (uk) | 161 | 6.223 | 33 |
| SIMPLON (tr) | 161 | 8.909 | 33 |

**14. 12. 2026: ostale lige** – mape `brit/ fr/ apen/ iber/ benelux/ v4/ nord/ jie/ istok/ simplon/`, zajednička uputa `uputa_ir.md`
(podaci regije u `izvoz.py` › `REGIJE`; odgovori na jeziku izvora lige). `py -X utf8 _tmp/dopuna_ir/izvoz.py` bez argumenta slaže
samo ove lige (DACH / EXYU samo po imenu, da se ne pregaze već poslani paketi).

Nakon odgovora: spajanje (kao `dopuna_152_en/spoji.py`), pregled + procjena poznatosti (Sonnet agenti), upis u izvor regije SQL-om,
prijevod novih odgovora na ostale jezike regije (Haiku Batch po metodi – procjena i „da“).

## Zamjena 24.05.85 (14. 12. 2026) ✅ U BAZI
IR-EXYU 24.05.85 „Navedi slavenski jezik.“ bilo je isto pitanje kao zajedničko 24.05.03 → obrisano; novo pitanje **24.05.86 „Navedi pismo kojim se piše
ili se nekad pisalo.“** (33 odgovora × hr/bs/sr/sl/mk/sq, rakete Brajevo i Runsko pismo, bez odobrenja). Alat `zamjena_24_05_85.py`,
SQL `supabase/migrations/Done/20261214200000_ir_exyu_24_05_85_zamjena.sql`. Paketi EXYU složeni nanovo.

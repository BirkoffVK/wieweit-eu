# Prvi val: 152 zajednička pitanja na tr, nl, ro, bg, el – 14. 12. 2026 ✅ U BAZI

Kresimir 14. 12.: „prijevod novih 152 odgovora na sve jezike … bez duela“; Haiku agenti iz pretplate (ne Batch API); granice se ne prevode
(u pravilu ih izbaciti – zbunjuju); latinski samo sučelje (Lernen možda kasnije). Prvi val = Simplon (tr, nl) + IR-JIE (ro, bg, el).

| Korak | Što |
|---|---|
| `izvor/en.json` | en-GB ed_02, razina `zajednicko`: 152 pitanja, 36.473 aktivna odgovora (neaktivni se ne prevode) + 168 naziva grupa |
| `prevedi.py pripremi` | 33 paketa po ~1.200 odgovora (`ulaz/`), `uputa.md` |
| Haiku agenti | 33 agenta × 5 jezika u jednom retku (`izlaz/NNN_*.jsonl`), nazivi grupa 1 agent (`izlaz_grupe/`) |
| `prevedi.py provjeri` | `spojeno.json` – 0 nedostaje |
| `pregled.py [popravi]` | miješana pisma bg/el (15 popravljeno), hrvatska slova u tr/nl/ro (Haiku ostaci → `rucno.json`), test pomaka (čist) |
| dorada bg/el | 2.221 naziv ostao latinicom (osim marki/aplikacija/serija) → 4 Haiku agenta (`uputa_dorada.md`, `dorada_izlaz/`): domaći naziv naprijed, latinica alias; „=“ ostaje |
| `rucno.json` | 31 Claudeov ispravak |
| `sql_bauen.py` | skupine tr-TR, nl-NL, ro-RO, bg-BG, el-GR; struktura i pv iz en-GB; dvostruki naziv u pitanju van; bg/el latinični zapis i tr „ı→i“ kao alias; 57 datoteka → `migrations/Done/20261214250000_val1_*` |

## U bazi (14. 12.)
| Skupina | Pitanja | Odgovora | Grupe |
|---|---|---|---|
| tr-TR | 152 | 36.297 | 168 |
| nl-NL | 152 | 36.343 | 168 |
| ro-RO | 152 | 36.327 | 168 |
| bg-BG | 152 | 36.324 | 168 |
| el-GR | 152 | 36.330 | 168 |

freigabe = false, qa = '00'. Nema nacionalnih (ed_03) ni IR pitanja, nema duela. Greška u izvoru en-GB: 05.01.08_165 „Digital行李 tag“.
Sljedeći val: es, pt (+ varijante bef, brp, mxs, ars, cls, cos, pes, ves), zatim ostalih 15 jezika.

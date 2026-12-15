# Ex-YU: sl-SI, mk-MK, sq-XK iz hr-HR (Vožnja, Duel, nazivi grupa) – 12. 12. 2026

Kresimir 12. 12.: nastaviti prijevode po popisu jezika – Ex-YU (sl, mk, sq) da se zatvori Interrail regija IR-EXYU.
Haiku radi kao **agent unutar pretplate** (ne Batch API, bez procjene troška). Vožnja: **152 zajednička pitanja 1:1** (isti odgovori, iste šifre).
Irski (ga) nije rađen: u `87-01a_Interrail_popis_regija.md` je manjinski jezik (IR-BRIT igra na en).

## Odluke (Claude, po metodi)
- Skupine: **sl-SI** (sl, SI), **mk-MK** (mk, MK, ćirilica), **sq-XK** (sq, XK – Kosovo jer zatvara Ex-YU; Albanija kasnije kao varijanta).
- Izvor: hr-HR ed_02 (Vožnja 164 pitanja / 11.737 aktivnih odgovora; Duel 11.841; nazivi grupa 168).
- Izostavljeno (pravilo 11): hrvatska geografija 01.02.12, 01.02.13, 01.03.18, 01.04.13, 01.05.19 (+ Duel s tim katalog_code);
  01.01.14 (Sava/Drava) ostaje samo za Sloveniju. Na tim šiframa su Claudeova lokalna pitanja (`lokal_exyu.py`, kao `lokal_frit.py`).
- Pitanja koja spominju DE/CH (02.02.10, 05.06.08, 18.03.03, 03.03.10) prevedena 1:1 kao u hr-HR.
- mk: latinični zapis naziva i aliasa dodaje skripta (`voznja_final.py`, ѓ→gj, ќ→kj, ж→zh, ш→sh, ч→ch, џ→dzh …).

## Tijek
| Korak | Što |
|---|---|
| `izvor/` | read-only izvoz hr-HR: voznja.json, duel.json, grupe.json, pv.json |
| `prevedi.py pripremi` | `ulaz/<vrsta>/<jezik>/NNN.txt` + `upute/<vrsta>_<jezik>.md` (Vožnja ~900 odgovora po paketu = 14 po jeziku; Duel 80 pitanja = ~145 po jeziku) |
| Haiku agenti | jedan agent po paketu → `izlaz/<vrsta>/<jezik>/NNN[b,c…].txt` (~140–190 tisuća tokena po agentu) |
| `prevedi.py spoji <vrsta>` | `final/<vrsta>_<jezik>.tsv` + izvještaj (paketi za ponovo) |
| `voznja_final.py` | `final/voznja_<skupina>.json` (lokalna pitanja, pv iz hr-HR, dvostruki nazivi van, aliasi bez dvoznačnosti, mk latinica) |
| `sql_bauen.py` | `supabase/migrations/20261212200000_exyu_*.sql` (struktura iz hr-HR, freigabe false, qa 00) |

## Stanje
- Pilot 12. 12.: Vožnja mk paket 003 (10 pitanja, 839 odgovora) i Duel sq paket 001 (80/80) – točno.
- Ispravak uputa nakon prvog vala: primjeri riječi za mk/sl napisani kao „pravilni oblici“ (bili su dvosmisleni).
- 12. 12.: Vožnja i nazivi grupa U BAZI (sl/mk/sq).
- 12. 12. navečer: **Duel U BAZI** – sl-SI 10.246, mk-MK 9.897, sq-XK 9.663 pitanja (po 4 odgovora; SQL `exyu_<j>_5NN_duel` u migrations/Done/).
  Haiku izbacio (`?`): sl 1.242, mk 1.588, sq 1.782; oko 1 % nedostaje (nije ponavljano). Popravci: razdjelnici sl 034/078, mk 068;
  `ocisti_duel.py` izbacio neprevedena pitanja (sl 4, mk 7, sq 11) + 1 ćirilično slovo u sl; ručno mk 135 (Боздоган, Витешки двобој).
  `pregled_duel.py` = provjera pisama i ostataka (puno lažnih uzbuna: sl „kako“, „Kitajska“, marke u mk). Stanje po pitanju: `final/duel_<j>_izvjestaj.tsv`.

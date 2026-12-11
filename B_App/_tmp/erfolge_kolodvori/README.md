# Prijevod Erfolga i tekstova kolodvora (10. 12. 2026)

Zadatak (Kresimir 10. 12.): Erfolgi na sve jezike, tekstovi postojećih kolodvora na sve pripremljene jezike sadržaja.
Samo na disk; upis kad baza bude slobodna (rekonstrukcija u tijeku). Metoda: `A_Doku/AA_Strategija/wie-weit-metoda-prijevod-sadrzaja.md`.

| Korak | Stanje |
|---|---|
| izvoz iz baze (read-only) → `izvor/` | ✅ erfolg_familien 45 (njemačka osnova), erfolg_texte 90 (en-GB, hr-HR), netz_texte 765 (DE 81, GB 91, HR 83 × de/en/hr), ui_sprachen 49 |
| Erfolgi – opseg | njemački već postoji kao osnova u `erfolg_familien`; de-CH skriptom (ß → ss); Haiku: 30 punih jezika sučelja bez de/en/hr + bs-BA = 31 |
| kolodvori – opseg | jezici sadržaja bez tekstova: sr, bs (de-AT/de-CH = de, en varijante = en); izvor hr tekst; pozdrav (gruss) se ne prevodi |
| Haiku batch 1 (10. 12.) | 37 zahtjeva · **0,034 $** stvarno |
| kolodvori sr/bs → `final/netz_texte.json` | ✅ 510 redaka (255 × sr, bs), pregledano: 3 ćirilična slova u sr, kroatizmi u bs (sveučilište, tko, tjedan, nogomet, tvornica, kolodvor, Europa …) → `ispravci_kolodvori.json` (19, primjenjuje `spoji`); nazivi: 5 egzonima (Frankfurt na Majni …) |
| Erfolgi, krug 1 | ❌ u ~20 jezika Haiku je pisao njemački (izvor njemački, uputa „German is the master“) – neupotrebljivo |
| Erfolgi, krug 2 (`posalji --erfolge`) | **0,020 $**; 22 jezika dobro; ro, sk, sl, fi iz kruga 1 (krug 2 prekinut); 18 ispravaka u `ispravci_erfolge.json` (prvi redak „Fahrten“ prepisan njemački u 10 jezika, nb, sr, uk, lv, mk, cs) |
| Erfolgi, krug 3 (`posalji --treci`) | bg, da, hu, lt, el – u oba kruga prepisan njemački; samo engleski, šifre kao brojevi; **0,003 $**; svih 5 jezika dobro; Claudeov pregled: 15 ispravaka (vozio → putovao u bg/hu/el, „Журнеи“, izreke da/lt) izravno u `izlaz/e3__*.tsv` (sirovo: `*.sirovo.tsv`) |
| pregled Erfolga + `spoji` → `final/erfolg_texte.json` | nakon kruga 2 |
| SQL / upis | nakon rekonstrukcije baze |

`py -X utf8 prijevod.py posalji [--da] | stanje | preuzmi | spoji`


## Stanje 11. 12. 2026

Svih 31 jezik + de-CH gotovo (ukupno Haiku 0,057 $). SQL: `supabase/migrations/20261211100400_erfolg_texte_prijevodi.sql` i `…100500_netz_texte_sr_bs.sql` (generira `_tmp/sql_upis_2026-12-11.py`).

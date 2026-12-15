# Varijante 152 zajednička pitanja – es-MX/AR/CL/CO/PE/VE i fr-BE (14. 12. 2026)

Izvor: es-ES / fr-FR iz baze (`izvor/*.json`, samo čitanje). Haiku 5.5 Batch, samo prilagodba (`upute/<oznaka>.md`): regionalni aliasi (A),
najviše 5 novih odgovora (N), tekst pitanja (T), rijetko isključenje (X). Format izlaza kao `voznja_varijante`.

| Oznaka | Skupina | Izvor |
|---|---|---|
| mxs | es-MX | es-ES |
| ars | es-AR | es-ES |
| cls | es-CL | es-ES |
| cos | es-CO | es-ES |
| pes | es-PE | es-ES |
| ves | es-VE | es-ES |
| bef | fr-BE | fr-FR |

Batch `msgbatch_01JC4Cme64tJz1g9ZtQ7mVyk` poslan 14. 12. (266 zahtjeva, procjena 0,27 $ / stvarno ≈ 0,80 $) – „da“ Kresimira.
Sljedeće: `py -X utf8 var.py preuzmi` → Claudeov pregled prijedloga → SQL (kopija skupine u bazi + izmjene) → izvesti → Done/.

## ✅ U BAZI 14. 12. 2026
Batch: 0,57 $ (4 zahtjeva prekinuta na max_tokens – njihov djelomični izlaz iskorišten). `spoji.py` (alias samo ako je nov u pitanju, najviše 5 novih
odgovora, šifre `_900+`) → Claudeov pregled (izbačeno: ars Paraguay, Dendy; „Nombrá“ → „Nombra“) → `sql_bauen.py` → `migrations/Done/20261214284000_var152_*`.

| Skupina | Pitanja | Odgovora (aktivno) | Grupe | Novi aliasi | Novi odgovori |
|---|---|---|---|---|---|
| es-MX (mxs) | 152 | 36.410 | 168 | 934 | 95 |
| es-AR (ars) | 152 | 36.387 | 168 | 771 | 73 |
| es-CL (cls) | 152 | 36.391 | 168 | 548 | 76 |
| es-CO (cos) | 152 | 36.405 | 168 | 457 | 90 |
| es-PE (pes) | 152 | 36.404 | 168 | 538 | 89 |
| es-VE (ves) | 152 | 36.391 | 168 | 472 | 76 |
| fr-BE (bef) | 152 | 35.661 | 168 | 114 | 100 |

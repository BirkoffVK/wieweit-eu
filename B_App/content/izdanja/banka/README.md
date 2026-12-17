# Banka tema 97-04 (17. 12. 2026)

Teme za izdanja ed_04 … ed_06. Pišu Sonnet agenti po razini i području (`ulaz/` → `izlaz/`), pregledava drugi val (`pregled/`:
ok / fix / drop prema postojećim temama iz `../registar/`), spaja Claude.

- `banka_ko.tsv` – kontinentalna igra (Europa + obje Amerike), bez zamjene.
- `banka_ir.tsv` – predlošci za IR lige, `{REGION}` = naziv regije.
- `banka_nac.tsv` – predlošci za nacionalne igre, `{COUNTRY}` = zemlja.

Stupci: podrucje, podgrupa (šifra grupe ed_04), tema (engleski), granice, tezina (L/M/S – procjena, mjeri se tek poznatošću), status (ok / fix).
Iz banke `izdanje.py … pisanje` uzima teme za korak „pisanje“ (Haiku piše pitanje i listu na jeziku igre).

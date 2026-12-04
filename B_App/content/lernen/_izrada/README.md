# Izrada popisa riječi (Sprint 52, 1. 12. 2026)

Kopija radne mape iz scratchpada sesije `bdb28de7` (spremljeno 1. 12. 2026 da ne nestane). Gotovi popisi su mapu više:
`begriffe.tsv`, `wortliste_hr.tsv`, `wortliste_de.tsv`. Opis i odluke: `A_Doku/AC_Sprint/Done/52_Sprint_Mod_Ucenja_Jezika.md` › 4.5.

## Skripte

- `spoji_popis.py [ciljna mapa]` – spaja dijelove agenata `hr_01…10.tsv` / `de_01…10.tsv` (10 područja po jeziku) u
  `wortliste_hr.tsv` / `wortliste_de.tsv`; provjerava vrstu riječi, oblik (rod / vid), razinu A1–B2 i izbacuje brojeve i boje.
- `sifre.py <mapa s wortliste> [--upis]` – iz `kod/<skupina>_izlaz.tsv` slaže zajedničke šifre `W-PP-NNNN` (`begriffe.tsv`) i upisuje
  šifru uz svaku riječ. Bez `--upis` samo javlja što bi napravila.

## Upute za agente

- `UPUTE.md` – popis najčešćih riječi za jedno područje.
- `UPUTE_EN.md` – engleski prijevod (`en/<jezik>_NN_ulaz.tsv` → `en/<jezik>_NN_en.tsv`).
- `UPUTE_KOD.md` – spajanje hr i de riječi u šifre (`kod/<skupina>_hr.tsv` + `_de.tsv` → `_izlaz.tsv`).

## Ostalo

Međurezultati agenata (`_de02`, `skripte04`, `rad09`, `gen/` …) – samo za trag, ne trebaju za ponovno pokretanje.

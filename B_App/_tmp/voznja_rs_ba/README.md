# Vožnja ed_02 → sr-RS, bs-BA (10. 12. 2026)

Stanje: **U BAZI od 10. 12. 2026** – `supabase/migrations/Done/20261210500000_voznja_ed02_<grupa>_01…21.sql` (`sql_bauen.py`), bez odobrenja (freigabe = false), skupine neaktivne. Po 165 pitanja; sr-RS 12.289 odgovora (11.804 aktivnih), bs-BA 12.277 (11.792). Odobrenje: admin Editor › Katalog, zatim Inhalte › Izdanja.

Metoda: `A_Doku/AA_Strategija/wie-weit-metoda-prijevod-sadrzaja.md` (bliski jezik). Izvor: hr-HR ed_02. Uzorak: `_tmp/voznja_varijante/`.

| Korak | Što | Rezultat |
|---|---|---|
| izvor/ | read-only izvoz hr-HR ed_02 (4 tablice) | 165 pitanja · 12.334 odgovora · 36.579 tekstova odgovora (hr/de/en) |
| kopija/<grupa>/ | `voznja.py kopiraj`: zielgruppe, `kat_srrs_`/`kat_bsba_`, qa `00`, novi redak sr/bs = kopija hr; 5 pitanja hrvatske geografije izostavljeno (01.02.12, 01.02.13, 01.03.18, 01.04.13, 01.05.19); 01.01.14 bez Drave (14 odgovora neaktivno), tekst: sr „Savi, Drini ili Moravi“, bs „Savi, Drini, Bosni, Vrbasu, Uni ili Neretvi“ | po skupini 160 pitanja · 12.097 odgovora (11.612 aktivnih); aktivni: 0 duplikata, 0 bez teksta (`izvjestaj_kopija.txt`; duplikati/rupe samo kod neaktivnih, kao u izvoru) |
| upute/ | sr-RS (latinica, ekavica, strana imena fonetski), bs-BA (ijekavica, strana imena izvorno); Haiku piše samo razlike od hr | |
| Haiku batch | `voznja.py posalji --da` → `preuzmi` → `spoji`; 144 zahtjeva, `msgbatch_01TieU3ELCgeVWCCN4iGbDpA` | **0,171 $** (483k ulaz, 586k izlaz) |
| prijedlozi/<grupa>.tsv | T tekst pitanja · R novi naziv · A alias · N novi odgovor | sr-RS: 98 T · 2.065 R · 210 A · 19 N; bs-BA: 29 T · 143 R · 110 A · 12 N (06.04.01 preskočen) |

## Pregled (Claude, 10. 12. 2026) → final/
`primijeni.py`: `IZBACI` (krivo/sumnjivo: sr 44, bs 17), `ISPRAVI` (redak s ispravljenom vrijednošću), `DODATNO` (bs 06.04.01),
`rucno.py` (hrvatski oblici koje Haiku nije preveo, nađeni s `provjeri_hr.py`: sr ≈ 150, bs ≈ 140). Kod R hrvatski naziv ostaje alias.

| | tekst pitanja | novi nazivi | aliasi | novi odgovori | odgovora (aktivnih) |
|---|---|---|---|---|---|
| sr-RS | 101 | 2.164 | 197 | 15 | 12.112 (11.627) |
| bs-BA | 46 | 270 | 107 | 11 | 12.108 (11.623) |

Provjere final/: 0 aktivnih bez teksta, 0 dvoznačnih naziva/aliasa, `provjeri_hr.py` – ostatak su ispravni oblici (mikrovlakna, navlake, hladnjak kao rashladni dio, vlastita imena).
Novi odgovori: samo sr/bs tekst, `pv_quelle = 'llm'` (pv i hr/de/en u dopuni).

## Dopuna (Claude, 10. 12. 2026) → `dodaj.py` + `lokal_podaci.py`
- 26 novih odgovora (Haiku N): razina 1–5 → pv = percentil (90/70/50/25/10) postojećih pv pitanja, `pv_quelle = 'schaetzung'`; dobili hr/de/en redak.
- 01.01.14: sr +14 (Drina, Morava), bs +27 (Bosna, Vrbas, Una, Neretva, Drina) gradova, pv kao gore.
- Lokalna pitanja (pv 40.000 / 12.000 / 4.000 / 1.200 / 300; 2 jackpota; tekst sr|bs/hr/de/en):
  - sr-RS: 01.02.19 Vojvodina (42) · 01.02.20 Šumadija i Pomoravlje (18) · 01.05.23 banja (26) · 01.05.24 planina (36) · 01.05.25 reka (41)
  - bs-BA: 01.02.21 Hercegovina (26) · 01.05.26 banja/lječilište (14) · 01.05.27 planina (37) · 01.05.28 rijeka (43) · 01.05.29 jezero (22)
- Provjere: 0 duplikata, svi aktivni odgovori imaju sr/bs, hr i de tekst i pv; 85 bez en (isto kao u hr-HR izvoru). Brojke u bazi = final/.

Redoslijed ponavljanja: `voznja.py kopiraj` → `primijeni.py` → `dodaj.py` → `sql_bauen.py`.

# Vožnja ed_02 → de-AT, de-CH (10. 12. 2026)

Stanje: **U BAZI od 10. 12. 2026** – `supabase/migrations/Done/20261210400000_voznja_ed02_<grupa>_01…17.sql` (`sql_bauen.py`), bez odobrenja (freigabe = false), skupine de-AT/de-CH neaktivne. Po 168 pitanja; de-AT 12.672 odgovora (12.484 aktivnih), de-CH 12.702 (12.513). Odobrenje: admin Editor › Katalog, zatim Inhalte › Izdanja.

| Korak | Što | Rezultat |
|---|---|---|
| izvor/ | read-only izvoz de-DE ed_02 iz baze (4 tablice) | 168 pitanja · 12.910 odgovora · 38.218 tekstova odgovora |
| kopija/<grupa>/ | `voznja.py kopiraj`: zielgruppe, kat_id `kat_deat_/kat_dech_`, qa `00`; 5 pitanja njemačke geografije izostavljeno; de-CH ß → ss (stari oblik ostaje alias) | po skupini 163 pitanja · 12.399 odgovora (12.212 aktivnih); provjere 0 grešaka (`izvjestaj_kopija.txt`) |
| oznake.tsv | izostavljena (5) i za preformulaciju (2) | |
| Haiku batch | `voznja.py posalji --da` → `preuzmi` → `spoji`; 82 zahtjeva | **0,081 $** (407k ulaz, 243k izlaz) |
| prijedlozi/<grupa>.tsv | vrsta T (tekst pitanja), A (novi alias), N (novi odgovor), X (isključiti) | de-AT: 2 T · 180 A · 84 N · 2 X; de-CH: 2 T · 178 A · 75 N · 2 X |

## Pregled (Claude, 10. 12. 2026) → final/
`primijeni.py`: brojevi redaka koji se izbacuju (krivo ili sumnjivo) su u `IZBACI`; ostalo se primjenjuje na kopiju → `final/<grupa>/` + `primijenjeno.txt`.
Alias koji već postoji kod bilo kojeg odgovora istog pitanja se preskače (nema dvoznačnosti). Novi odgovori: šifra = sljedeći broj, `pv_quelle = 'llm'`,
samo de tekst (hr/en = rupa). hr/en tekst dvaju preformuliranih pitanja ručno prilagođen.

| | izbačeno | aliasi | novi odgovori | tekst pitanja | isključeno | odgovora (aktivnih) |
|---|---|---|---|---|---|---|
| de-AT | 66 | 148 | 51 | 2 | 1 | 12.450 (12.262) |
| de-CH | 68 | 136 | 48 | 2 | 2 | 12.447 (12.258) |

## Procjena i lokalna pitanja (Claude, 10. 12. 2026) → `dodaj.py` + `lokal_podaci.py`
- 99 novih odgovora: razina 1–5 → pv_monat = percentil (90/70/50/25/10) postojećih pv istog pitanja; `pv_quelle = 'schaetzung'`; dobili i hr/en redak.
- Lokalna pitanja (razina → pv 40.000 / 12.000 / 4.000 / 1.200 / 300; 2 jackpota po pitanju; hr/en tekst pitanja, egzonimi Wien/Genf …):
  - de-AT: 01.03.20 Landeshauptstadt (9, komplett + kurzliste) · 01.02.15 Tirol (55) · 01.02.16 Steiermark (51) · 01.04.14 Salzkammergut (36) · 01.05.20 Skiort (71)
  - de-CH: 01.03.21 Kantonshauptort (26, komplett) · 01.02.17 Tessin (40) · 01.02.18 Wallis (45) · 01.05.21 Skiort (73) · 01.05.22 grosser Schweizer See (71)
- Ukupno: po 168 pitanja; de-AT 12.672 odgovora (12.484 aktivnih), de-CH 12.702 (12.513). Provjere: 0 duplikata, svi odgovori imaju de tekst i pv
  (248 bez hr/en – isto kao u de-DE izvoru).

Redoslijed ponavljanja: `voznja.py kopiraj` → `primijeni.py` → `dodaj.py`. Sljedeće: odobrenje u adminu, karte AT/CH.

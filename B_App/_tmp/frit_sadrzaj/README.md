# fr-FR i it-IT iz švicarskih chf/chi (11. 12. 2026)
Kresimir: „radi ti francuski i talijanski, pazi na tokene“ – samo Haiku batch (nikad Sonnet), sve ostalo dogovor.
Skupine fr-FR / it-IT još ne postoje u bazi (zielgruppen) → sadržaj na disku dok ih Kresimir ne napravi; karte FR/IT radi Kresimir (čarobnjak).

## Izvor (izvor/, read-only izvoz 11. 12.)
- Vožnja de-CH ed 02: 161 pitanje (chd/chf/chi) – voznja_fragen.json
- Duel de-CH: 12.035 pitanja, 11.185 aktivnih (chf/chi tekstovi samo za aktivne) – duel_chd/chf/chi.json, duel_struktura.json

## Analiza
- Vožnja: 8 švicarskih pitanja za zamjenu (01.03.21, 01.05.21, 01.05.22, 02.02.10, 04.06.02, 05.06.08, 18.03.03; 18.02.06 provjeriti za IT); ostalih 153 općenito.
- Duel: 453 pitanja sa švicarskim ključnim riječima (kandidati – dio stvarno ovisi o CH); švicarizmi u tekstu: natel 419, bancomat 47, foehn 54, cornet, syndic, gymnase, votation; chi: azione, cantone, FFS, franchi …

## Stanje 11. 12. – NA DISKU (final/), čeka skupine fr-FR / it-IT u bazi
- Duel: Haiku batch (duel_ch.py, 92 zahtjeva, **0,025 $**) za 453 švicarska kandidata × 2 jezika → Claude pregled (pregled_A.txt, PRIHVACENO u duel_final.py:
  ~245 točnih prilagodbi; netočne → izbačeno; 7 K→D švicarska perspektiva) + švicarizmi skriptom (natel, foehn, syndic, gymnase, maturité, franchi, FFS, licenza di condurre).
  → final/duel_fr-FR.json **11.108**, final/duel_it-IT.json **11.086** pitanja (šifre FR-/IT- + izvorna CH šifra).
- Vožnja: 161 pitanje; 5 lokalnih zamijenjeno (lokal_frit.py: prefekture/capoluoghi, skijališta, Mediteran/jezera, znamenitosti, pritoke Loire/Poa),
  hotelski lanci + nacionalni, stadioni bez vlastite zemlje, ispravci odgovora (ISPRAVCI u voznja_final.py); pv iz chd (prepisan) / procjena za nove.
  → final/voznja_fr-FR.json (11.787 odgovora, 326 novih), final/voznja_it-IT.json (11.799, 333 nova).
- Nazivi grupa: final/gruppen_namen.json (168 × 2).
- Sljedeće: Kresimir napravi skupine fr-FR / it-IT (jezik fr / it) → SQL (kopija meta iz de-CH + tekstovi iz final/) → kolodvori kad budu karte FR/IT.

## U BAZI 12. 12. 2026
`sql_bauen.py` → `supabase/migrations/Done/20261212100000_frit_*` (izvedeno). Skupine fr-FR (fr, FR) i it-IT (it, IT) upisane u istom koraku.
Provjereno: fr-FR 161 pitanje / 11.787 odgovora / duel 11.108 (44.432 opcije, 55.540 tekstova) / 168 grupa; it-IT 161 / 11.799 / 11.086 (44.344, 55.430) / 168.
Struktura (status, aktiv, paket, težina) kopirana iz de-CH; geltung land:CH / region:DACH → land:FR / land:IT. Izdanja nisu označena gotovima (admin).

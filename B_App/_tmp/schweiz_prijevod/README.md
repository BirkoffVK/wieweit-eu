# Švicarska: chd → chf, chi (Duel + Vožnja), 11. 12. 2026

Jedna igra na tri jezika: ista pitanja, iste šifre, isti odgovori (duel: isti redoslijed 1–4). Haiku samo prevodi; „?“ = ne može se vjerno
prevesti → izbaciti iz sva tri jezika. Bazu i aplikaciju za chf/chi radi Kresimir s drugim Claudeom (Sprint 81).

| Korak | Što | Stanje |
|---|---|---|
| izvor/ | read-only izvoz iz baze: aktivni CH duel (11.233, nakon pregleda `migrations/Done/20261211500000_schweiz_chd_duel_pregled.sql`), Vožnja de-CH sprache chd (165) | gotovo |
| upute/ | `duel.md`, `voznja.md` (predlošci, jezik iz `prevedi_ch.py` › JEZICI) | ispravljeno nakon pilota |
| pilot | duel 200 + Vožnja 8 pitanja × chf, chi | **0,050 $** (130k ulaz, 173k izlaz); duel 98 % T/P, 4 „?“ po jeziku; Vožnja potpuna |
| cijeli batch | `py prevedi_ch.py posalji duel|voznja --da` | čeka „da“ – procjena duel 1,14 $ + Vožnja 0,23 $ |

Pouke pilota (upisane u upute): nazivi ne ostaju njemački (Emmentaler, Böhmerwald); alias ne smije biti opća riječ (burro, montagna);
bez aliasa koji se razlikuju samo naglaskom; jedan glagol pitanja (Cite / Cita); oznaka */- se ne ponavlja; Haiku je preoprezan s „?“ (Schwalbe).

## Cijeli batch (11. 12. 2026)
- Trošak: duel **1,59 $** (5,0 M ulaz, 5,4 M izlaz), Vožnja **0,49 $** (1,0 M, 1,7 M) = **2,08 $** (+ pilot 0,05 $).
- Vožnja: 165/165 pitanja po jeziku, svi odgovori prevedeni.
- Duel: nakon `posalji duel --ponovo` (0,013 $) SVE prevedeno – chf 11.206 i chi 11.203 (T/P), ostalo „?“. Ukupno batch 2,14 $.
- „?“: 48 pitanja (unija chf/chi) → `final/duel_izbaciti_sva_tri.tsv` – Claude pregledao, sva izbaciti (njemački nazivi biljaka/pila,
  primjeri rime/aliteracije, „heisst auf Italienisch Porcini“ …).
- Automatska provjera: odgovori koji su ostali njemački su gotovo svi vlastita imena (Säntis, Rorschach, Kitzbühel) – ispravno.
  Uzorak 18 pitanja: točno; sitnica „marca svizzera … svedese“ (chi). Prije SQL-a: veliko početno slovo odgovora ujednačiti skriptom.

## Tekstovi kolodvora karte CH (11. 12. 2026)
- Izvor: `netz_texte` karta CH, sprache chd – 45 kolodvora (1–2 rečenice, bez pozdrava). Batch 2 zahtjeva, ~0,003 $.
- `final/kolodvori_chf.tsv`, `kolodvori_chi.tsv` (ort, naziv – prazno = izvorni, tekst): 45/45; Claude pregledao svih 90, 10 ispravaka
  ručno u final/ (nespretni izrazi, Zugo, Sarina, Aar, parapendisti). Upis: `netz_texte` (karta CH, sprache chf/chi, `name` = naziv).

## U BAZI (11. 12. 2026) – `sql_bauen_ch.py` → `migrations/Done/20261211600000_schweiz_chf_chi_*.sql` (24 datoteke)
| | chf | chi |
|---|---|---|
| Duel `duell_texte` (pitanja / odgovori) | 11.185 / 44.740 | 11.185 / 44.740 |
| Vožnja `katalog_fragen_text` / `katalog_antworten_text` (zielgruppe de-CH, qa 00, pv iz chd) | 165 / 12.024 | 165 / 12.031 |
| Kolodvori `netz_texte` karta CH (qa ki; s nazivom) | 45 (21) | 45 (17) |
- CH duel: aktivno 11.185 (+48 „?“ isključeno: pruefung.schweiz.kategorija = 'prijevod'), ukupno isključeno 850.
- Vožnja: 347 odgovora (chf+chi) dobilo bi isti naziv kao drugi odgovor istog pitanja (Metzger/Fleischer → Boucher) – bez chf/chi retka,
  ostaju samo na chd (`final/voznja_isti_naziv.tsv`). Aliasi koji pripadaju drugom odgovoru istog pitanja izbačeni.
- Duel: veliko početno slovo odgovora ujednačeno prema chd izvoru.

## 4 Vožnja pitanja obrisana (11. 12. 2026)
01.02.17, 01.02.18, 02.01.01, 04.01.04 obrisani iz de-CH u svim jezicima (kaskadno 262 odgovora); kopija `_tmp/schweiz_pregled/voznja_4_obrisano_kopija.json`. Vožnja CH sada 161 pitanje u chd/chf/chi/de/en/hr.

# Lernen na 31 jezik (14. 12. 2026)

Prijevod Lernena (riječi, rečenice, jednostavni opisi) s njemačkog na 31 jezik:
es pt ca nl pl cs sk sl hu ro bg mk el tr uk ru da sv nb is fi et lv lt ga mt lb sq az hy ka.
Svaki jezik ima iste brojke kao de: 5.804 riječi - 11.602 rečenice - 5.507 opisa.

## Tijek
1. `lern.py` – Batch (Haiku; hy/ka Sonnet) + dvije dopune; `fopisi.py` – opisi iz NOVIH de/en opisa (`izvor/fragen_novo.json`).
   Trošak Batcha ukupno oko 34,6 $.
2. `sastavi.py` – slaže `final/<jez>_*.json`:
   - njemački/krivo pismo u distraktoru → preveden naziv te šifre; nedostaje → riječ iste vrste;
   - opis koji sadrži traženu riječ → riječ zamijenjena s `___` (`maskiraj`);
   - ručni ispravci pregaze sve: `rucno.tsv` (Claude) + `rucno/ispravak_*.tsv` (Claudeovi podagenti u chatu, bez Batcha).
3. `sastavi.py sql` → `supabase/migrations/20261214287000_lernen_svi_*` (upsert) → izvedeno, u `Done/`.

## Ručni krug (14. 12., na zahtjev Kresimira „nema više batcha“)
- ~2.700 riječi kojima je naziv ostao njemački (rečenice prevedene) – `rucno/zadatak_<jez>.txt` → `ispravak_<jez>.tsv`
- ~380 stavki cijelih na njemačkom (W+S+F), 553 ostatka (da/is/lv/ga/mt/sq/az/hy/ka), 1.141 njemačka rečenica/opis
  (`ispravak_ostaci2_*`), 238 zadnjih riječi (`ispravak_ostaci3`).
- Krivi zapisi (falsch) za ispravljene riječi dijelom složeni pravilima (naglasci, udvojena slova) – poneki su neprirodni.
- Završna provjera: 0 njemačkih rečenica/opisa (nordijski „man/dem“ su prave riječi), 0 opisa s traženom riječi.

## Stanje
✅ U BAZI svih 31 jezika (5.804 / 11.602 / 5.507). Vidljivost: admin › Jezici › stupac „Lernen“ (Kresimir uključuje).
Najmanje pouzdani: irski (ga) i malteški (mt) – oblici glagola u distraktorima.

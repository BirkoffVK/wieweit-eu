# Dorada hy-AM / ka-GE – 14. 12. 2026

Odgovori koji su nakon Haiku prijevoda (val 3D) ostali na engleskom: hy 4.203, ka 4.172 (`izvor/stavke.json`, izvoz iz baze).
Sonnet 5.5 Batch (`dorada.py`, Kresimir „pusti u batch“): naziv na jeziku i pismu igrača ili `=` (marka/kratica ostaje latinicom).
Batch `msgbatch_01121YZ78yp5TFpQWADxJoJo`, 89 zahtjeva, procjena 2,85 $.
Sljedeće: `py -X utf8 dorada.py preuzmi` → Claudeov pregled (pismo, šifre) → SQL update naziva (stari latinični naziv ostaje alias samo kad je i ruski
isti, tj. vlastito ime/marka; latinični zapis novog naziva kao alias) → Done/.

## ✅ U BAZI 14. 12. 2026 (stvarno 0,77 $)
Prevedeno: hy 973, ka 854 (latinični zapis novog naziva kao alias; engleski ostaje alias kad je ruski = engleski). Sonnet je za ~2.900 (hy) / ~3.300 (ka)
napisao `=`: marke, aplikacije, mjuzikli, bendovi, ali i nesiguran dugi rep (Veery, Latewood, Brewer's spruce) – ostaju engleski.
SQL `migrations/Done/20261214285000_dorada_hyka_*`. U bazi latinicom: hy-AM 3.273, ka-GE 3.329.

## ✅ Druga dorada – U BAZI 15. 12. 2026 (Claude ručno u chatu, bez Batcha, 0 $)
Kresimir: „engleski ne smije biti nigdje; što ne znaš – lista sa strane“. Svih 6.610 preostalih latiničnih naziva (152 pitanja) prošlo je kroz Claudea:
prevedeno hy 3.166, ka 3.205 (marke i vlastita imena preneseni u armensko / gruzijsko pismo; stari latinični naziv ostaje alias + latinični zapis novog).
Uz to 49 latiničnih naziva iz nacionalnih pitanja ed_03 (AM / GE).
Alati: `claude_pripremi.py` → `claude/ulaz/` (paketi), `claude/izlaz/` (prijevod), `claude_sql.py` → SQL `migrations/Done/20261215100000_dorada2_hyka_*`
i `…100500_…_03_nacionalno.sql`.
**Ostalo latinicom: `claude/nepoznato.md`** – hy 126 + ka 113 naziva (najviše ptice: hy 99, ka 92; zatim životinje u zoo-vrtu, morska bića, kratice)
+ 4 web adrese (news.am, panorama.am, 168.am, my.gov.ge). Čeka odluku Kresimira.
**15. 12.: svih 243 iz `nepoznato.md` ISKLJUČENO** (aktiv = false, odluka Kresimira) – `Done/20261215101000_dorada2_hyka_04_iskljuci.sql`.
U hy-AM i ka-GE više nema aktivnog odgovora na latinici.

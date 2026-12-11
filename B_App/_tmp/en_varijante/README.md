# Engleske varijante en-US, en-CA, en-AU iz en-GB (10. 12. 2026)

Metoda: `A_Doku/AA_Strategija/wie-weit-metoda-prijevod-sadrzaja.md` (kao de-AT/de-CH, sr-RS/bs-BA).
**Baza se rekonstruira (Sprint 77) – ništa se ne upisuje.** Rezultat ostaje na disku (`voznja/final/`, `duell/final/`); SQL se slaže tek
kad nova shema bude gotova (šifre i stupci se mogu promijeniti).

Sučelje: en-US/en-CA/en-AU već postoje (nasljeđuju en-GB) – ovdje se radi samo sadržaj.

## Datoteke
- `pravopis.py` – rječnik GB → US / CA (200 / 84 riječi, iz stvarnih riječi sadržaja), zaštićena vlastita imena; AU bez izmjena
- `voznja.py` – Vožnja (Katalog) ed_02: `kopiraj`, `posalji [--da]`, `stanje`, `preuzmi`, `spoji`
- `duel.py` – duel ed_02: isti koraci
- `upute/voznja.md`, `upute/duel.md` – upute za Haiku (jedan zahtjev obrađuje sve tri skupine)

## Stanje
| Korak | Vožnja | Duel |
|---|---|---|
| izvor/ (read-only izvoz en-GB) | 168 pitanja · 14.542 odgovora · 41.196 tekstova | 13.468 pitanja · 53.872 opcija · 67.340 tekstova |
| izostavljeno (britanska geografija: 01.01.15 Thames, 01.02.14 Scotland, 01.03.19 cathedral, 04.01.12 lake, 04.06.12 river) | 5 pitanja | 308 pitanja |
| kopija/ (skripta, pravopis) | po 163 pitanja · 14.234 odgovora; US: 112 naziva + 44 aliasa, CA: 45 + 13, AU 0; provjere 0 grešaka | po 13.160 pitanja; US 917 tekstova + 1.354 objašnjenja, CA 250 + 305, AU 0; 0 grešaka |
| Haiku batch – procjena | 41 zahtjev ≈ 0,03 $ | 329 zahtjeva ≈ 0,23 $ |
| Haiku batch – poslano 10. 12. | 41 zahtjev · **0,075 $** stvarno | 329 zahtjeva · **0,58 $** stvarno; 13 paketa prekinuto (max_tokens) → 583 pitanja bez odgovora; ponovno poslano 10. 12. (`posalji --ponovo`, 39 × 15 pitanja) · **0,076 $** → ostalo 5 pitanja bez odgovora (ostaju kopija s pravopisom). **Ukupno Haiku: 0,73 $** |
| prijedlozi (spoji) | US 677 · CA 660 · AU 171 redaka | US 4.585 · CA 4.466 · AU 1.000 redaka (T/E/X); X uz T/E = Haikuov komentar → ne isključuje |
| pregled (Claude) → final/ | ✅ 793 jedinstvena prijedloga, 38 izbačeno (`primijeni.py`, `IZBACI_VOZNJA_ZAJEDNO`) → US 14.403 odgovora (169 novih), CA 14.383 (149), AU 14.309 (75) | ✅ pregledano sve (T i X, obje runde; E prati odbijeni T) – 96 prijedloga odbijeno (`odbijeno_kljucevi.json`: objašnjenje upisano kao opcija, distraktor = točan odgovor, krivo za zemlju, otkriva odgovor, X kao komentar) → `final/<g>.json`: po 13.160 pitanja; US 2.084 prilagođenih, 216 neaktivnih; CA 2.040 / 206; AU 524 / 160; provjera: 0 duplih opcija, 1 točan po pitanju |
| dopuna (Claude, `dodaj.py` + `lokal_podaci.py`, samo en redak) | nova pitanja US: Mississippi, California, državni glavni gradovi (50), jezera, rijeke · CA: St. Lawrence, BC, glavni gradovi provincija (13), jezera, rijeke · AU: Murray, Queensland, glavni gradovi (8), jezera, rijeke; po 2 jackpota; pv procjena za sve nove odgovore (US 169, CA 149, AU 75) | → njemačka geografija izbačena 10. 12. (Rhine, Danube, North Sea, Baltic Sea – `IZBACI` u dodaj.py) → po 164 pitanja; odgovora US 14.114 · CA 14.047 · AU 13.974 |
| SQL | nakon reorganizacije baze | nakon reorganizacije baze |

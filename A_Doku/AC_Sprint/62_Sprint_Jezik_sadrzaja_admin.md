# 62 — Sprint: Jezik sadržaja u adminu i u podacima

> **Stanje:** dogovor i izvedba 4. 12. 2026 (Kresimir). Veza: cilj „sve iz admina, svi podaci u bazi“ (Sprint 61).

## Dogovor (Kresimir 4. 12. 2026)

- **Pitanja su vezana uz jezik, ne uz igru:** njemački = master, ostali jezici = prijevodi (isto značenje, isti elementi).
  Do sada jezik nigdje nije bio razdvojen (duel-pitanja uopće bez jezika; admin sve po igri).
- **Admin pregledniji** (previše kartica u Bestandu): Inhalte = Antworten · **Fragen** · **Spielplan** · Bestand.
- **Prikaz po jeziku i po grupama** za duel-pitanja, Katalog **i Lernen**.

## 62-01 ✅ (izvedeno i objavljeno 4. 12.)

- SQL `20261204230000_sprint62_01_inhalt_sprachen.sql`: `duell_fragen.sprache` (postojeća = de) i `master_id` (prijevod → master);
  `admin_inhalt_sprachen` (jezici s brojem pitanja), `admin_fragen_uebersicht(jezik)` (duel i Katalog po grupi 01–24, Lernen po liniji).
- Admin **Inhalte › Fragen**: izbor jezika (Deutsch · Master, Hrvatski, English …), tri pločice, tablice po grupi / liniji;
  za jezik koji nije master: koliko je prevedeno od mastera.
- Admin **Inhalte › Spielplan**: generator (Sprint 61) izdvojen iz Bestanda. **Bestand** = kratak sažetak.

## Otvoreno

- Izbor duel-pitanja u igri po jeziku igre (`duell_fragen.sprache`) – kad stignu prvi prijevodi (sada su sva pitanja de).
- Uvoz prijevoda duel-pitanja (hr/en) s `master_id`; isto pravilo pregleda kao za master.

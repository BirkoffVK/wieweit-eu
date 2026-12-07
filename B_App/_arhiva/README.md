# Arhiva (B_App)

Premješteno 5. 12. 2026 (Kresimir: pospremanje `content/`) – ništa se ne koristi u igri, adminu ni skriptama; ništa nije obrisano.

| Mapa | Što je bilo |
|---|---|
| `content/routen/bahnhof_medien.yaml` | slike i činjenice kolodvora do 64-04a (252 mjesta) – sada baza `netz_orte` + Storage `bahnhof`, admin Inhalte › Netz |
| `content/routen/texte_de.yaml` | tekstovi gradova do 64-03a (252 mjesta, uklj. bivše Regio) – sada baza `netz_texte`, admin Inhalte › Netz |
| `content/routen/orte.yaml`, `content/routen/netz_de.yaml` | mreža glavne igre do 64-02c (5. 12. 2026) – sada baza `netz_orte` / `netz_kanten`, uređivanje u adminu Inhalte › Netz |
| `content/regeln.yaml` | pravila igre do 64-01a (5. 12. 2026) – sada baza `spiel_regeln`, uređivanje u adminu Betrieb › Regeln |
| `content/duell-generator/` | alat kojim je napravljen `content/duell-master/` (paketi, prompti, sastavljanje) |
| `content/duell/` | stari duel tijek iz Sprinta 19 (Excel od ChatGPT-a → YAML, testna pitanja) |
| `content/editor-scripts/duell.mjs` | editorova naredba `npm run duell` (uvoz i provjera starog tijeka) |
| `content/routenfragen/` | lokalna pitanja s rute (ukinuta u Sprintu 60) |
| `content/_tmp/` | kopije Regio sadržaja i korekture od 20. 11. 2026 |
| `content/source-liste/DE-R1 … DE-R5` | izvorne liste Regio liga (Regio uklonjen u Sprintu 60) |
| `content/routen/_tmp/` | kandidati za Regio postaje |
| `content/PRUEFEN.md`, `content/ideen.md` | bilješke o kategorijama iz 16. 11. 2026 |
| `content/kategorien/` | stara igra po kategorijama (prije Kataloga); build ih je čitao samo za lokalne dane iz `content/plan/` (63-08) |
| `tools/wikidata_kategorie.py` | generator tih kategorija iz Wikidate |
| `content/routen/` (64-00) | `orte_at.yaml`, `orte_ch.yaml`, `orte_regio.yaml` (nisu se koristile), stare fiksne rute `de_*.yaml` iz Koncepta 1 |
| `web-data/` (64-00) | `supabase-tage.json`, `trassen-de.json` – izlazi već arhiviranih skripti |
| `kod_2026-12-05/` | verzije prije 63-08: `build-data.mjs` (Katalog, kategorije, plan, lernen.json pri buildu), admin `vorbereiten.mjs` i `Bestand.tsx` (rezerva iz datoteke), generirane `bestand.json` i `lernen.json` |
| `kod_2026-12-07/supabase-katalog.mjs` | stari uvoz Kataloga iz YAML-a (`content/katalog/`) u Supabase, Sprint 59-04 (`npm run supabase:katalog`) – zastario jer je Supabase jedini izvor istine; nakon 71-01b (ključ sa skupinom) ne bi ni radio |

# 42 – Dnevnik zatvorenog testa (test.wieweit.com)

> Od 27. 11. 2026. Jedan redak po nalazu. Koraci iz `41_Testplan_Zatvoreni_test.md`. Težina: 🔴 blokira · 🟡 smeta · ⚪ sitnica.
> Stanje: otvoren → u radu (Claude) → deployano → provjereno ✓. Ovaj dnevnik je ulaz za Sprint 49 (prije 34) (završna korekcija).

| Datum | Tko | Uređaj | Korak | Što se dogodilo | Težina | Stanje |
|---|---|---|---|---|---|---|
| 27. 11. 16:54 | Kresimir | Android Chrome | 7.5 | Tekst pitanja u odgovorima člana izlazi iz kartice (lijevo/desno odrezan) | 🟡 | ✓ CSS `.lt-frage min-width: 0` (17:28) |
| 27. 11. 17:31 | Kresimir | Android PWA | 15.1 | Testni redak nevidljiv na mobitelu (CSS skrivao redak) + stari build (redoslijed build→deploy) | 🟡 | ✓ Claude Code, Sprint 40 (auto-osvježavanje verzije) |
| 27. 11. 17:50 | Kresimir | Android | 2.2 | „von/nach gehören nicht zum Tagesdreieck“ – dan 12 u bazi stari plan (imao vožnje, upsert odbio) | 🔴 | provjeriti nakon ponovnog `supabase:tage` |
| 27. 11. 18:34 | Kresimir | PC | 14.1 | Reisen/Bahnhof (Worker) imaju staru navigaciju – 5 emojija, drugačiji raspored od igre | 🟡 | ✓ SVG ikone kao u igri (`patch_worker_navi.py`, 18:38) – deploy Workera |
| | | | | | | |
| | | | | | | |
| | | | | | | |

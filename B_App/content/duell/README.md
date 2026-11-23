# Duel-pitanja (Sprint 19)

Odluke Kresimira 22. 11. 2026: `A_Doku/AC_Sprint/19_Sprint_Duell.md` (odjeljak 5).
**Dva prolaza (Kresimir, 23. 11. 2026):** Gemini pravi prvi popis po `A_Doku/AC_Sprint/19a_Prompt_V9_1_prvi_prolaz.md`,
ChatGPT ga neovisno provjerava po `A_Doku/AC_Sprint/19a_Prompt_V9_2_QA_kontrola.md` → `duell_<liga>_<gruppe>_QA.xlsx`
(listovi `Fragen`, `Protokoll`, `QA_Protokoll`). U `eingang/` ide **samo QA-datoteka** (ista `paket` kao prvi prolaz).
Kad Kresimir javi da su pitanja u Excelu, ona su odobrena → uvoz s `--freigabe`. Stari prompt: `A_Doku/AC_Sprint/_tmp/19a-vorher-2026-11-23/`.

- **Smjer od pojma prema pitanju:** svaki pojam s naših popisa (Katalog DE i Regio, pv ≥ 1000) je točan odgovor jednog
  duel-pitanja; jedno pitanje po pojmu po svakom popisu; tipovi `dazu` / `nicht_dazu` podjednako; uz svaki od 4 odgovora
  jedna rečenica objašnjenja.
- **ChatGPT** pravi pakete od 500 pojmova po ligi (`de`, `de-regio-nord` …) kao Excel `duell_<paket>.xlsx`.

## Mape
| Mapa | Što |
|---|---|
| `eingang/` | ovamo ide Excel od ChatGPT-a; nakon uvoza seli u `eingang/importiert/` |
| `<liga>/<paket>.yaml` | uvezena pitanja po paketu (npr. `de/de-001.yaml`) – ovdje se ispravlja |
| `test/test-001.yaml` | 50 testnih pitanja (Claude) za test duela – ne za objavu |
| `pruefbericht.md` | izvještaj zadnjeg uvoza / provjere |

## Naredbe (iz `B_App/editor`)
```
npm run duell                      # uvoz svih .xlsx iz eingang/ + provjera → pruefbericht.md
npm run duell -- --pruefen         # samo provjera svih paketa i testnih pitanja
npm run duell -- --ueberschreiben  # paket koji već postoji prepisati (samo ako još ništa nije odobreno)
npm run duell -- --freigabe        # QA-Excel: status ok i bez pogreške (F) → odmah freigabe: true
```
Postoji li paket već, uvoz piše `<paket>.neu.yaml` (ispravljeno se ne pregazi).

## Provjere
- **Pogreška (F)** – pitanje ne ide u igru dok se ne ispravi: liga, typ, status; točno 4 različita odgovora; točno jedan
  točan, i to pojam; svaki odgovor ima objašnjenje; nedostaju stupci.
- **Upozorenje (W)** – pogledati: pitanje ili objašnjenje predugo; pitanje sadrži pojam; `nicht_dazu` bez „nicht/kein“;
  odgovori vrlo različite duljine; nema izvora; `unsicher`; kod pojma nije u našem katalogu ili tamo ima drugo ime.

U igru (baza, Sprint 19b) idu samo pitanja sa `status: ok`, bez pogrešaka i s `freigabe: true`:
```
cd web && npm run supabase:duell -- --trocken   # pregled (data/supabase-duell.json)
cd web && npm run supabase:duell                # u bazu (duell_fragen); pitanja kojih više nema → neaktivna
cd web && npm run supabase:duell -- --ohne-test # bez testnih pitanja (prije objave)
```
Područje: Regio liga → `regional`; inače grupa Kataloga (`katalog_code` ili naziv grupe) → `gruppen.yaml`; polje
`bereich` u pitanju ima prednost (testna pitanja).

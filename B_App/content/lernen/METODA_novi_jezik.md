# Metoda: novi jezik za „Lernen“ (i ostali sadržaj) – Master 0 + Haiku

> Utvrđeno 2. 12. 2026 (pilot europski španjolski, 2 × 100 pojmova). Pravilo „Master 0“: `A_Doku/AC_Sprint/Done/52_Sprint_Mod_Ucenja_Jezika.md` › 10.15.

## Načela
- **Izvor = njemački master + hrvatski i engleski** (isti sadržaj, iste šifre). Tri izvora uklanjaju dvosmislenost, pa prijevod može raditi
  **Haiku** (≈ 20 × jeftiniji od Sonneta). de/hr/en su master jer ih obitelj može provjeriti (hr Kresimir, de/en djeca) – ostale jezike ne.
- Prevodi se **po šifri**: riječ (prikaz + 3 kriva zapisa), 2 rečenice s prazninom (`<šifra>-S1/-S2`, distraktori = šifre pojmova),
  opis pojma (`F-<šifra>-1`). Isto značenje, isti gradivni elementi, ništa dodano.
- **Jezične varijante** (es-MX, es-AR, pt-BR, fr-CA …) se ne prevode iznova: prvo glavna varijanta (es-ES), zatim mala razlika (vokabular, voseo …).

## Koraci (po jeziku)
1. **Paket** (100 pojmova, linija × zona): `python -I editor/scripts/prijevod_paket.py <jezik> <paket…> [--max 100]` (iz `B_App`)
   → `_tmp/lernen_<jezik>/<ime>/paket.txt` + `lex.txt`.
2. **Prijevod – Haiku**, uputa `content/lernen/PROMPT_prijevod_jezika.md` (zamijeniti `{JEZIK}`, `{OPIS_RIJECI}`, `{TIPICNE_GRESKE}`, `{ULAZ}`,
   `{IZLAZ}`) → `<jezik>.tsv`. Trajanje ~20 min, ~230–270 tisuća Haiku tokena po paketu; ~10 paketa paralelno.
3. **Provjera skriptom:** `python -I editor/scripts/prijevod_pruefen.py _tmp/lernen_<jezik>/<ime>/<jezik>.tsv` – potpunost, točno jedna praznina
   ≤ 3 riječi, 3 distraktora, distraktor ≠ točan, šifre (zamjena samo uz oznaku `ablenker`), krivi zapisi ≠ točna riječ, opis bez tražene riječi
   → `<jezik>_nalazi.tsv`.
4. **Ispravci:** nalaze ispravlja Claude ručno (malo) ili isti paket ponovno na Haiku (puno); popis ispravaka uz paket.
5. **Provjera značenja (jezici koje obitelj ne zna):** povratni prijevod uzorka na njemački/engleski (Sonnet) i usporedba s masterom; obitelj čita
   samo označene razlike. Uz to uzorak jačim modelom i, nakon objave, prijave igrača („prijavi grešku“).
6. **Spajanje u `content/lernen/`** (`schreibweise_<jezik>.tsv`, `saetze_<jezik>.tsv`, `fragen_<jezik>.tsv`) → `npm run lernen` →
   **`npm run supabase:lernen`** (baza: `lern_woerter`, `lern_saetze`, `lern_fragen_text`; kod iz `scripts/supabase-lernen.mjs` dodati jezik u `SPRACHEN`).
7. Igra: jezik u `LERN_SPRACHEN` (`web/lib/lernen.ts`), tekstovi sučelja `lernen.*` u `web/texte/<jezik>.json`.

## Naučeno iz pilota es-ES (2. 12. 2026)
| Krug | Uputa | Rezultat |
| --- | --- | --- |
| 1 (linija 6 A1, imenice) | osnovna | formalno čisto, ali **27/200 praznina predugih** (Haiku je zbog roda u prazninu stavljao pridjeve / pola rečenice) – ručno ispravljeno |
| 2 (linije 2 + 4 A1, glagoli i pridjevi) | + pravila 4–8 (praznina samo pojam ≤ 3 riječi, član/posvojna smiju; distraktor istog roda uz oznaku; samoprovjera) | **0 predugih praznina, 1 sitnica / 200**; konjugacija, vrijeme, lice ispravni |

- Romanski jezici: **član ili posvojna zamjenica smiju biti u praznini** (`{la cama}`), distraktori nose svoj član – inače bi rod bio pogrešan.
- Slabi krivi zapisi (nasumično ispušteno slovo) i doslovni njemački „einmal“ u opisima → dopunjena pravila 3 i 7.
- Ponavljanje istih distraktora dolazi iz njemačkog mastera (ne od prijevoda).
- Datoteke pilota: `B_App/_tmp/lernen_es/pilot1/` (ispravljeno, `pilot_es_ispravci.tsv`), `B_App/_tmp/lernen_es/S_02_A1_1_S_04_A1_1_100/`.

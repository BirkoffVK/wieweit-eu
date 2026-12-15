# 77-03 – Ostaci razvoja: odbačene tablice i funkcije

Dio Sprinta 77. Povod – Kresimir 10. 12.: „Probali smo različite stvari i neke su odbačene, ali su možda podaci ostali. To trebamo pospremiti.“

## Što se pregledava

1. **Tablice** (110 u `public`): za svaku – tko je koristi (kod igre, admina, Edgea, Workera **i funkcije u bazi** – `pg_proc.prosrc`),
   broj redaka, sprint u kojem je nastala. Kandidati već 10. 12. (prazne, kod ih ne čita): `erfolge_erreicht`, `bahnhof_land`,
   `bahnpunkte_tausch`, `fortschritt_gezaehlt`, `fortschritt_fehler`, `erstattungen`, `einladung_fehlversuche`, `liga_direkt_einladungen`,
   `spieler_sperre`, `moderation_events`, `gruppen_*`, `erfolge`, `fahrt_favoriten`.
2. **Funkcije** (442): bez poziva iz koda i iz drugih funkcija; dvostruke inačice (`pakete_erzeugen` ×2, `admin_pakete_ersetzen` ×2);
   ostaci Regija (`regio_offen` …), starog plana (`upsert_day`, `test_heute_loeschen` …).
3. **Noćni poslovi** (`cron.job`): koji još postoje i što pokreću.
4. **Stupci** koji su ostali iza odbačenih ideja (npr. `spiele.laender`, Regio polja) – popis, brisanje uz 77-06.

## Koraci

1. Alat `B_App/tools/baza_popis.mjs` → `A_Doku/AC_Sprint/Sprint-77/77-03_popis.md`: tablica | redaka | čita (kod) | čita (funkcije) | prijedlog
   (ostaje / ide u novi model / briše se).
2. Claude sam odluči očite slučajeve (prazno + nitko ne čita → briše se); sumnjive označi i kratko navede Kresimiru.
3. SQL u malim koracima: `drop function`, `drop table`, `cron.unschedule`. Izvedeno → `migrations/Done/`.

## Izvedeno 10. 12. 2026 ✅

- Popis: `B_App/tools/baza_popis.mjs` → `77-03_popis.md` / `77-03_popis.json` (110 tablica, funkcije s inačicama; tko ih čita u kodu, funkcijama, pogledima, okidačima, cronu).
- **Tablice:** nijedna nije potpuno napuštena – svaku čita barem jedna funkcija. Prazne tablice postojećih mogućnosti (pozivnice, grupni izazovi,
  sperre, erstattungen, favoriti …) ostaju. Tablice starog modela idu u 77-05/77-06: `spiele`, `zielgruppen`, `spiel_zielgruppen`, `tag_trassen`,
  `tag_pakete`, `daily_offer_gruppe(_content)`; ostatak Regija `bahnhof_land` (+ `heimat_regio`, `regio_offen` u `liga_tabelle`, `mein_status`,
  `recht`, `fs_alle_fahrten`, `fs_fahrten_fenster`; `web/lib/server.ts` zove `heimat_regio`).
- **Funkcije:** obrisano 25 (`Done/20261210190000_sprint77_03_mrtve_funkcije.sql`): `admin_einstellung_setzen`, `admin_fortschritt_neu`, `admin_lustig`,
  `admin_pakete_ersetzen` ×2, `admin_pakete_erzeugen` ×2, `admin_sponsoren`, `admin_statistik_nachholen`, `admin_tage_gruppe_erzeugen`,
  `admin_zielgruppe_izdanja_setzen`, `admin_zielgruppe_stand`, `admin_zielgruppen_uebersicht`, `complete_rueck`, `duell_skupina_laden`,
  `entdecker_anzahl`, `fahrscheine_anzahl`, `fs_duell_heute`, `fs_konfig`, `fs_trg_journeys`, `fs_trg_review`, `hat_recht`, `statistik_nachholen`,
  `statistik_tag_berechnen`, `testdaten_trigger`.
  Ostaju (popis ih nije vidio): okidači `handle_new_user` (auth.users) i `rls_auto_enable` (event trigger), `archiv_offen` (RLS na `journey_answers`, `journey_events`).
- **Dvostruke inačice** (stara s `p_spiel` / nova sa skupinom): `pakete_erzeugen`, `sponsoren`, `fs_frei_bestand`, `game_date_open`, `game_today`,
  `reisen_offen` – rješavaju se u 77-05/77-06 (prelaze na šifru igre).
- Noćni poslovi: svih 7 pauzirano u 77-02; u 77-06/77-10 prelaze na igre (`tage_erzeugen` čita `spiele.art = 'haupt'`).
- Pouka za alat: provjeravati i RLS pravila (`pg_policies`) i okidače na `auth.*`.

## Gotovo kad

- Svaka tablica i funkcija u bazi ima razlog postojanja (popis u `77-03_popis.md`).
- Odbačeno obrisano; ono što prelazi u novi model označeno za 77-04 … 77-06.

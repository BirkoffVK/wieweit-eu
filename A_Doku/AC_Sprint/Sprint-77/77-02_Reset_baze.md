# 77-02 – Reset baze: računi, igranje, plan igre, statistike

Dio Sprinta 77. Odluka Kresimira 10. 12.: sve od igranja je razvoj i smije se obrisati, **i naši računi**. **Admin račun ostaje** (`admins`, kontakt@wieweit.com).

## Stanje (10. 12. 2026)

680 računa (`auth.users`; 476 anonimnih gostiju, 300 testnih igrača, 5 s pravim vožnjama, 1 admin), 3.911 vožnji (sve na karti de),
150 dana, 800 ruta, 186 paketa.

## Razvrstavanje tablica

**A – čuva se (sadržaj i postavke):**
katalog (`katalog_fragen`, `katalog_fragen_text`, `katalog_antworten`, `katalog_antworten_text`, `katalog_gruppen`, `katalog_editionen`),
duel ed_02 (`duell_fragen`, `duell_optionen`, `duell_texte`, `duell_izdanje_status`), šifre (`inhalt_codes`, `inhalt_gruppen`),
Lernen (`lern_*`), mreža i kolodvori (`netz_orte`, `netz_kanten`, `netz_texte`), tekstovi (`ui_texte`, `ui_sprachen`, `erfolg_texte`, `gruppen_namen`),
Erfolgi (`erfolg_familien`), trajne odluke moderacije (`answer_rules`), postavke (`spiel_regeln`, `spiel_felder`, `fahrschein_einstellungen`,
`fortschritt_konfig`, `sponsor_konfig`), `admins`, `server_geheimnisse`.
`spiele`, `zielgruppen`, `spiel_zielgruppen`, `katalog_izdanje_status` ostaju do 77-04/77-06 (prelaze u karte, jezike i igre).

**B – plan igre i izračuni (ponovno se slažu kroz admin):**
`tag_trassen`, `tag_pakete`, `daily_offers`, `daily_offer_content`, `daily_offer_gruppe`, `daily_offer_gruppe_content`, `katalog_objave`,
`answer_daily_stats`, `answer_reviews`, `answer_entries`, `daily_summary`, `statistik_tag`, `statistik_fahrzeug_tag`, `statistik_start_tag`,
`fahrt_histogramm`, `frage_zaehler`, `frage_zaehler_sprache`, `bahnhof_tag`, `aktiv_tag`, `aktiv_erst`, `fortschritt_tag_fertig`,
`wissen_tag_fertig`, `details_geloescht`, `recalc_jobs`, `moderation_events`, `testdaten_spieler`, `cron_log`, `admin_protokoll`.
`katalog_stufen` (težina pitanja) – provjeriti prije brisanja može li se ponovno izračunati iz admina; ako ne, ostaje.

**C – igrači i igranje:**
svi `auth.users` osim admina → kaskadno `profiles` i sve što visi o igraču: `journeys`, `journey_answers`, `journey_events`, `fahrt_merkmale`,
`duelle`, `duell_runden`, `duell_antworten`, `duell_wertung`, `duell_gesehen`, `duell_suche`, `ligen`, `liga_mitglieder`, `einladungen`,
`liga_direkt_einladungen`, `einladung_fehlversuche`, `blockiert`, `punkte_buchungen`, `punkte_stand`, `punkte_monat`, `fahrscheine`,
`fahrschein_buchungen`, `erfolg_stufen_erreicht`, `erfolge_erreicht`, `fortschritt_stand`, `fortschritt_gezaehlt`, `fortschritt_fehler`,
`spieler_wissen`, `spieler_sperre`, `partner_spieler`, `partner_start`, `entitlements`, `paddle_events`, `erstattungen`, `bahnpunkte_tausch`,
`fahrt_favoriten`, `gruppen_duelle`, `gruppen_teilnehmer`, `gruppen_antworten`, `sponsor_klicks`,
`sponsor_buchungen` (Kresimir 10. 12.: briše se – sponzori se prodaju po novoj definiciji igre).

## Koraci

1. Prije brisanja: zapis brojeva svih tablica (`_tmp/reset_2026-12-xx/prije.json`) – kontrola.
2. SQL `…sprint77_02_reset.sql`: `truncate … restart identity cascade` za B i C (bez A), zatim `delete from auth.users where id not in (select user_id from public.admins)`.
   Admin profil (`profiles` admina) ostaje, njegove vožnje, bodovi i karte se brišu.
3. Noćni poslovi (`cron`) koji slažu dane ili statistiku – pauzirati do 77-10 (`cron.unschedule` ili `aktiv = false`), zapis što je pauzirano.
4. Kontrola nakon: B i C prazne, A isti brojevi kao prije, admin se prijavljuje u admin.

## Izvedeno 10. 12. 2026 ✅

- `Done/20261210180000_sprint77_02_reset.sql`: `truncate … restart identity` za 68 tablica (B + C, bez CASCADE), `delete from auth.users` osim admina,
  `cron.alter_job(…, active := false)` za svih 7 poslova `wieweit-*` (satni, duel-ablauf, fortschritt/statistik/wissen noću, details-loeschen, tage-erzeugen).
- `answer_rules` → `answer_reviews`: veza (`answer_rules_review_id_fkey`) privremeno skinuta, `review_id` ispražnjen, veza vraćena; 440 pravila ostaje.
- `katalog_stufen` **ostaje** (računa se iz kataloga, 1.998 redaka) – premješteno u A.
- Kontrola (`A_Doku/AC_Sprint/_tmp/reset_2026-12-10/prije.json` → `poslije.json`): svih 68 tablica prazno; izvan B/C promijenjeni samo
  `auth.users` 680 → 1 i `profiles` 680 → 1 (kontakt@wieweit.com). Sadržaj netaknut.

## Gotovo kad

- U bazi samo admin račun; nema dana, ruta, paketa, vožnji, duela, liga ni statistika.
- Sadržaj (A) netaknut – brojevi prije = poslije.

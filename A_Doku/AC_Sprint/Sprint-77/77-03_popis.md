# 77-03 – popis tablica i funkcija (stanje 2026-12-10, nakon reseta 77-02)

Alat: `B_App/tools/baza_popis.mjs`. „Kod“ = igra, admin, Edge, Worker, alati (bez `_tmp`, `_arhiva`). „Funkcije“ = tijela funkcija u bazi.
**Nitko** = ni kod, ni funkcija, ni pogled, ni okidač, ni cron.

## Tablice (110)

| Tablica | Redaka | KB | Kod | Funkcije | Nitko |
|---|---:|---:|---|---|---|
| `admin_protokoll` | 0 | 24 | admin-app/components/Namen.tsx, supabase/functions/fahrt/index.ts | admin_netz, admin_protokoll_liste, admin_protokoll_schreiben (+2) |  |
| `admins` | 1 | 32 | supabase/functions/fahrt/index.ts | admin_ich, admin_loeschen_info, admin_pending_count (+5) |  |
| `aktiv_erst` | 0 | 24 | – | admin_statistik, statistik_aktiv_melden, statistik_tag_aktivzahlen |  |
| `aktiv_tag` | 0 | 24 | – | admin_heute, admin_spieler, admin_spieler_suche (+2) |  |
| `answer_daily_stats` | 0 | 24 | supabase/functions/fahrt/index.ts | admin_antworten_tag, antwort_zaehler_fahrt, apply_recalc (+6) |  |
| `answer_entries` | 0 | 32 | supabase/functions/fahrt/index.ts | admin_ki_paket, admin_ki_pakete, admin_queue (+11) |  |
| `answer_reviews` | 0 | 40 | supabase/functions/fahrt/index.ts, supabase/functions/_shared/lib/erkennen.ts (+1) | admin_decide, admin_frage, admin_heute (+20) |  |
| `answer_rules` | 440 | 224 | supabase/functions/fahrt/index.ts, supabase/functions/_shared/lib/erkennen.ts (+2) | admin_bestand, admin_frage, kandidat_eintragen (+4) |  |
| `bahnhof_land` | 0 | 40 | – | heimat_regio, regio_offen |  |
| `bahnhof_tag` | 0 | 24 | – | bahnhof_fahrt, bahnhof_seite |  |
| `bahnpunkte_tausch` | 0 | 24 | – | bahnpunkte_tauschen, daten_export_fortschritt, fs_getauscht (+1) |  |
| `blockiert` | 0 | 16 | admin-app/components/Spieler.tsx, web/components/Ligen.tsx (+2) | admin_spieler, daten_export, duell_blockiert (+7) |  |
| `cron_log` | 0 | 16 | supabase/functions/fahrt/index.ts | – |  |
| `daily_offer_content` | 0 | 16 | supabase/functions/fahrt/index.ts, supabase/functions/fahrt/testdaten.ts | admin_antworten_tag, admin_frage, admin_spiel_speichern (+6) |  |
| `daily_offer_gruppe` | 0 | 24 | supabase/functions/fahrt/index.ts | admin_gruppen_luecken, admin_plan_anwenden, admin_plan_stand (+9) |  |
| `daily_offer_gruppe_content` | 0 | 16 | supabase/functions/fahrt/index.ts | admin_antworten_tag, admin_frage, reisen_fragen (+1) |  |
| `daily_offers` | 0 | 40 | supabase/functions/fahrt/index.ts, supabase/functions/fahrt/testdaten.ts (+3) | admin_antworten_tag, admin_bestand, admin_frage (+75) |  |
| `daily_summary` | 0 | 16 | supabase/functions/fahrt/index.ts | antwort_zaehler_fahrt, apply_recalc, meine_statistik (+5) |  |
| `details_geloescht` | 0 | 8 | – | admin_system, details_loeschen |  |
| `duell_antworten` | 0 | 32 | supabase/functions/fahrt/testdaten.ts, web/lib/server.ts | daten_export, duell_antwort_intern, duell_anzahl (+12) |  |
| `duell_fragen` | 85324 | 108336 | supabase/functions/fahrt/testdaten.ts, tools/duell_ed01_export.mjs (+1) | admin_bestand, admin_duell_izdanje_status_setzen, admin_fragen_uebersicht (+21) |  |
| `duell_gesehen` | 0 | 16 | – | duell_frage, duell_frei, duell_merge (+2) |  |
| `duell_izdanje_status` | 4 | 32 | – | admin_duell_izdanje_status_setzen, admin_izdanja_pregled |  |
| `duell_optionen` | 341296 | 125720 | tools/duell_ed01_export.mjs, web/scripts/supabase-duell.mjs | admin_code_info, admin_uebersetzen_offen, admin_uebersetzung_speichern (+3) |  |
| `duell_runden` | 0 | 16 | supabase/functions/fahrt/testdaten.ts | duell_antwort_intern, duell_detail, duell_frage (+6) |  |
| `duell_suche` | 0 | 16 | – | duell_ablauf, duell_bestaetigen, duell_merge (+6) |  |
| `duell_texte` | 426620 | 274072 | tools/duell_ed01_export.mjs, web/scripts/supabase-duell.mjs | admin_code_info, admin_duell_izdanje_status_setzen, admin_fragen_uebersicht (+9) |  |
| `duell_wertung` | 0 | 16 | supabase/functions/fahrt/testdaten.ts | admin_spieler, admin_spieler_export, daten_export (+9) |  |
| `duelle` | 0 | 64 | admin-app/components/Heute.tsx, admin-app/components/Spieler.tsx (+12) | admin_heute, admin_spieler, admin_spieler_export (+43) |  |
| `einladung_fehlversuche` | 0 | 8 | – | einladung_info |  |
| `einladungen` | 0 | 24 | – | einladung_code, einladung_info, liga_beitreten (+5) |  |
| `entitlements` | 0 | 40 | supabase/functions/fahrt/index.ts, supabase/functions/paddle/index.ts | admin_loeschen_info, admin_spieler, admin_spieler_export (+11) |  |
| `erfolg_familien` | 45 | 72 | – | abzeichen_info, abzeichen_setzen, admin_erfolg_setzen (+13) |  |
| `erfolg_stufen_erreicht` | 0 | 24 | – | abzeichen_info, abzeichen_setzen, admin_erfolge (+8) |  |
| `erfolg_texte` | 90 | 64 | admin-app/components/RegelnErfolge.tsx | admin_erfolg_setzen, admin_erfolge, admin_sprachen_stand (+4) |  |
| `erfolge` | 0 | 16 | admin-app/components/Regeln.tsx, admin-app/components/RegelnErfolge.tsx (+15) | admin_spieler_export, admin_sprachen_stand, admin_ui_offen (+3) |  |
| `erfolge_erreicht` | 0 | 16 | – | daten_export_fortschritt, test_heute_loeschen |  |
| `erstattungen` | 0 | 16 | – | admin_erstattung_erledigen, admin_erstattungen, admin_spieler_loeschen (+1) |  |
| `fahrschein_buchungen` | 0 | 32 | – | admin_fahrscheine, fahrschein_abbuchen, fahrschein_buchung_rueck (+4) |  |
| `fahrschein_einstellungen` | 34 | 32 | – | admin_einstellungen, admin_einstellungen_setzen, fs_text (+3) |  |
| `fahrscheine` | 0 | 64 | admin-app/components/Protokoll.tsx, admin-app/components/Spieler.tsx (+6) | admin_fahrscheine, admin_fahrscheine_geben, admin_loeschen_info (+13) |  |
| `fahrt_favoriten` | 0 | 16 | – | favorit_setzen, meine_favoriten |  |
| `fahrt_histogramm` | 0 | 16 | – | apply_recalc, fahrt_hist_aendern, meine_statistik (+5) |  |
| `fahrt_merkmale` | 0 | 8 | – | fahrt_merkmale_setzen, fortschritt_berechnen |  |
| `fortschritt_fehler` | 0 | 16 | – | admin_system, fortschritt_sicher, fortschritt_teil (+1) |  |
| `fortschritt_gezaehlt` | 0 | 16 | – | fortschritt_nacht, fortschritt_zustand_neu |  |
| `fortschritt_konfig` | 1 | 32 | admin-app/components/Regeln.tsx | admin_bp_setzen, admin_erfolge, bahnpunkte_tauschen (+10) |  |
| `fortschritt_stand` | 0 | 16 | – | admin_erfolge, admin_spieler, erfolge_oeffentlich (+10) |  |
| `fortschritt_tag_fertig` | 0 | 8 | – | admin_system, fortschritt_nacht |  |
| `frage_zaehler` | 0 | 16 | – | admin_heute, antwort_zaehler_fahrt, apply_recalc (+5) |  |
| `frage_zaehler_sprache` | 0 | 16 | – | admin_antworten_tag, antwort_zaehler_fahrt, apply_recalc (+3) |  |
| `gruppen_antworten` | 0 | 16 | – | fortschritt_berechnen, fortschritt_gruppe_spieler, gruppe_antwort_intern (+4) |  |
| `gruppen_duelle` | 0 | 24 | – | admin_fahrscheine, fortschritt_berechnen, fortschritt_gruppe_spieler (+10) |  |
| `gruppen_namen` | 504 | 128 | admin-app/components/Gruppen.tsx, admin-app/components/ZielgruppenBereit.tsx (+2) | admin_ed_optionen, admin_gruppe_name_setzen, admin_gruppen_namen (+1) |  |
| `gruppen_teilnehmer` | 0 | 24 | – | admin_fahrscheine, fortschritt_berechnen, fortschritt_gruppe_ende (+14) |  |
| `inhalt_codes` | 580246 | 127304 | – | admin_code_info, inhalt_code_registrieren |  |
| `inhalt_gruppen` | 168 | 32 | – | admin_ed_optionen, admin_gruppen_namen, admin_zielgruppen_bereit |  |
| `journey_answers` | 0 | 16 | supabase/functions/fahrt/index.ts, supabase/functions/fahrt/testdaten.ts (+3) | admin_antworten_tag, admin_ed_entfernen, admin_spieler_export (+22) |  |
| `journey_events` | 0 | 24 | supabase/functions/fahrt/index.ts | apply_recalc, complete_hin, daten_export (+3) |  |
| `journeys` | 0 | 48 | supabase/functions/fahrt/index.ts, supabase/functions/fahrt/testdaten.ts (+5) | admin_antworten_tag, admin_ki_paket, admin_partner (+56) |  |
| `katalog_antworten` | 178512 | 47520 | – | admin_code_info, admin_ed_antwort_aktiv, admin_ed_antwort_neu (+14) |  |
| `katalog_antworten_text` | 527899 | 242280 | – | admin_code_info, admin_ed_antwort_neu, admin_ed_antwort_speichern (+15) |  |
| `katalog_editionen` | 2 | 32 | – | admin_ed_optionen, admin_ed_umziehen, admin_izdanja_pregled (+2) |  |
| `katalog_fragen` | 2334 | 1296 | – | admin_bestand, admin_ed_antwort_neu, admin_ed_entfernen (+23) |  |
| `katalog_fragen_text` | 6997 | 2576 | – | admin_code_info, admin_ed_frage, admin_ed_frage_speichern (+12) |  |
| `katalog_gruppen` | 336 | 104 | supabase/functions/_shared/lib/typen.ts, web/components/DuellProfil.tsx (+2) | admin_fragen_uebersicht, spiel_daten_lesen, tag_fragen_bauen |  |
| `katalog_izdanje_status` | 4 | 32 | – | admin_izdanja_pregled, admin_izdanje_status_setzen, admin_plan_stand (+2) |  |
| `katalog_objave` | 0 | 16 | admin-app/components/Izdanja.tsx | admin_ed_entfernen, admin_plan_anwenden, admin_plan_stand (+2) |  |
| `katalog_stufen` | 1998 | 488 | – | admin_bestand, admin_ed_frage, admin_ed_fragen (+3) |  |
| `lern_begriffe` | 5814 | 2608 | web/scripts/supabase-lernen.mjs | admin_fragen_uebersicht, admin_lernen_offen, admin_lernen_speichern (+3) |  |
| `lern_fragen` | 5507 | 1168 | web/scripts/supabase-lernen.mjs | admin_code_info, admin_fragen_uebersicht, admin_lernen_offen (+5) |  |
| `lern_fragen_text` | 16521 | 3048 | web/scripts/supabase-lernen.mjs | admin_code_info, admin_fragen_uebersicht, admin_lernen_offen (+5) |  |
| `lern_saetze` | 34806 | 22200 | web/lib/lernenDaten.ts, web/lib/server.ts (+1) | admin_code_info, admin_fragen_uebersicht, admin_lernen_offen (+5) |  |
| `lern_stationen` | 308 | 336 | web/scripts/supabase-lernen.mjs | lern_saetze, lern_struktur, lern_version |  |
| `lern_woerter` | 17412 | 6880 | web/scripts/supabase-lernen.mjs | admin_code_info, admin_fragen_uebersicht, admin_inhalt_sprachen (+8) |  |
| `liga_direkt_einladungen` | 0 | 32 | – | duell_einladbare_ligen, duell_liga_einladen, duell_merge (+2) |  |
| `liga_mitglieder` | 0 | 24 | admin-app/components/Zahlen.tsx, supabase/functions/fahrt/testdaten.ts | admin_namen, admin_spieler, admin_spieler_export (+32) |  |
| `ligen` | 0 | 24 | admin-app/components/Antworten.tsx, admin-app/components/KiPruefung.tsx (+24) | admin_liga_umbenennen, admin_namen, admin_spieler (+33) |  |
| `moderation_events` | 0 | 24 | – | review_entscheiden |  |
| `netz_kanten` | 350 | 120 | admin-app/components/Netz.tsx, admin-app/components/Rute.tsx (+4) | admin_generator_stand, admin_netz, admin_netz_kante_speichern (+1) |  |
| `netz_orte` | 255 | 160 | admin-app/components/Netz.tsx, admin-app/components/Rute.tsx (+8) | admin_generator_stand, admin_netz, admin_netz_kante_speichern (+10) |  |
| `netz_texte` | 765 | 216 | web/lib/liga.ts, web/scripts/build-data.mjs | admin_netz, admin_netz_namen_speichern, admin_netz_offen (+6) |  |
| `paddle_events` | 0 | 16 | – | paddle_ereignis |  |
| `partner_spieler` | 0 | 16 | – | partner_bericht, partner_fahrt |  |
| `partner_start` | 0 | 16 | – | admin_partner, partner_bericht, startseite_gesehen (+1) |  |
| `profiles` | 1 | 304 | supabase/functions/fahrt/index.ts, supabase/functions/fahrt/testdaten.ts (+4) | abzeichen_info, abzeichen_setzen, admin_fahrscheine_geben (+45) |  |
| `punkte_buchungen` | 0 | 24 | – | admin_spieler_export, daten_export_fortschritt, fahrt_punkte (+9) |  |
| `punkte_monat` | 0 | 8 | – | liga_monat, meine_ligen_heute, punkte_zaehler_aendern |  |
| `punkte_stand` | 0 | 8 | – | admin_spieler, fs_summe, punkte_zaehler_aendern |  |
| `recalc_jobs` | 0 | 32 | supabase/functions/fahrt/index.ts | admin_system, apply_recalc, claim_recalc_jobs (+3) |  |
| `server_geheimnisse` | 1 | 32 | worker/src/index.ts | admin_system, zeitzone_melden |  |
| `spiel_felder` | 191 | 72 | – | erfolge_laden, fortschritt_berechnen, fortschritt_fahrt (+1) |  |
| `spiel_regeln` | 1 | 32 | admin-app/components/RegelnSpiel.tsx, supabase/functions/fahrt/index.ts (+6) | admin_regeln, admin_regeln_speichern, spiel_regeln_lesen |  |
| `spiel_zielgruppen` | 0 | 32 | – | admin_gruppen_luecken, admin_netz, admin_plan_anwenden (+2) |  |
| `spiele` | 3 | 32 | admin-app/components/AdminApp.tsx, admin-app/components/Antworten.tsx (+50) | admin_antworten_tag, admin_bestand, admin_generator_stand (+57) |  |
| `spieler_sperre` | 0 | 16 | – | admin_sperre, admin_sperre_aufheben, admin_sperre_setzen (+3) |  |
| `spieler_wissen` | 0 | 16 | – | admin_spieler, admin_spieler_export, katalog_kat_id_umschreiben (+3) |  |
| `sponsor_buchungen` | 0 | 24 | – | admin_heute, admin_partner, admin_partner_speichern (+7) |  |
| `sponsor_klicks` | 0 | 16 | – | partner_bericht, sponsor_klick |  |
| `sponsor_konfig` | 1 | 32 | – | admin_partner, admin_partner_konfig, sponsoren (+1) |  |
| `statistik_fahrzeug_tag` | 0 | 16 | – | admin_partner, partner_bericht, statistik_fahrzeuge_berechnen |  |
| `statistik_start_tag` | 0 | 16 | – | admin_partner, partner_bericht, statistik_fahrzeuge_berechnen |  |
| `statistik_tag` | 0 | 16 | – | admin_heute, admin_statistik, admin_system (+4) |  |
| `tag_pakete` | 0 | 16 | – | admin_bestand, admin_ed_entfernen, admin_generator_stand (+7) |  |
| `tag_trassen` | 0 | 16 | supabase/functions/fahrt/index.ts | admin_generator_stand, admin_plan_anwenden, admin_plan_pruefen (+6) |  |
| `testdaten_spieler` | 0 | 24 | supabase/functions/fahrt/testdaten.ts | admin_testdaten_stand, testdaten_fahrschein |  |
| `ui_sprachen` | 49 | 64 | – | admin_sprache_menue_setzen, admin_sprachen_stand, admin_ui_stand (+7) |  |
| `ui_texte` | 55436 | 11904 | web/scripts/texte-sync.mjs | admin_sprachen_stand, admin_ui_offen, admin_ui_stand (+7) |  |
| `wissen_tag_fertig` | 0 | 8 | – | admin_system, wissen_nacht |  |
| `zielgruppen` | 12 | 32 | admin-app/components/EditorKatalog.tsx, admin-app/components/Gruppen.tsx (+7) | admin_duell_izdanje_status_setzen, admin_ed_antwort_neu, admin_ed_antwort_speichern (+25) |  |

## Funkcije (411; dvostruke inačice: fs_frei_bestand, game_date_open, game_today, pakete_erzeugen, reisen_offen, sponsoren)

| Funkcija | Inačica | Kod | Funkcije | Okidač / cron | Nitko |
|---|---:|---|---|---|---|
| `abzeichen_info` | 1 | – | spieler_info, spieler_karte | – |  |
| `abzeichen_setzen` | 1 | web/lib/server.ts | – | – |  |
| `admin_antworten_tag` | 1 | admin-app/components/TagesAntworten.tsx | – | – |  |
| `admin_bestand` | 1 | admin-app/components/Bestand.tsx, admin-app/components/Heute.tsx | – | – |  |
| `admin_bp_setzen` | 1 | admin-app/components/Regeln.tsx | – | – |  |
| `admin_code_info` | 1 | admin-app/components/Fragen.tsx | – | – |  |
| `admin_decide` | 1 | admin-app/components/Antworten.tsx | – | – |  |
| `admin_duell_izdanje_status_setzen` | 1 | admin-app/components/Izdanja.tsx | – | – |  |
| `admin_ed_antwort_aktiv` | 1 | admin-app/components/EditorKatalog.tsx, admin-app/components/EditorKi.tsx | – | – |  |
| `admin_ed_antwort_neu` | 1 | admin-app/components/EditorKatalog.tsx, admin-app/components/EditorKi.tsx | – | – |  |
| `admin_ed_antwort_speichern` | 1 | admin-app/components/EditorKatalog.tsx, admin-app/components/EditorKi.tsx | – | – |  |
| `admin_ed_entfernen` | 1 | admin-app/components/EditorKatalog.tsx | – | – |  |
| `admin_ed_frage` | 1 | admin-app/components/EditorKatalog.tsx | – | – |  |
| `admin_ed_frage_speichern` | 1 | admin-app/components/EditorKatalog.tsx | – | – |  |
| `admin_ed_fragen` | 1 | admin-app/components/EditorKatalog.tsx | – | – |  |
| `admin_ed_freigabe` | 1 | admin-app/components/EditorKatalog.tsx | – | – |  |
| `admin_ed_kopieren` | 1 | admin-app/components/EditorKatalog.tsx | – | – |  |
| `admin_ed_optionen` | 1 | admin-app/components/EditorKatalog.tsx, admin-app/components/Gruppen.tsx (+3) | – | – |  |
| `admin_ed_umziehen` | 1 | admin-app/components/EditorKatalog.tsx | – | – |  |
| `admin_einstellungen` | 1 | admin-app/components/Regeln.tsx, admin-app/components/Testdaten.tsx | admin_einstellungen_setzen | – |  |
| `admin_einstellungen_setzen` | 1 | admin-app/components/Regeln.tsx, admin-app/components/Testdaten.tsx | – | – |  |
| `admin_erfolg_setzen` | 1 | admin-app/components/RegelnErfolge.tsx | – | – |  |
| `admin_erfolge` | 1 | admin-app/components/Regeln.tsx, admin-app/components/RegelnErfolge.tsx | admin_bp_setzen, admin_erfolg_setzen | – |  |
| `admin_erstattung_erledigen` | 1 | admin-app/components/Erstattungen.tsx | – | – |  |
| `admin_erstattungen` | 1 | admin-app/components/Erstattungen.tsx | – | – |  |
| `admin_fahrscheine` | 1 | admin-app/components/Zahlen.tsx | – | – |  |
| `admin_fahrscheine_geben` | 1 | admin-app/components/Spieler.tsx | – | – |  |
| `admin_frage` | 1 | admin-app/components/Antworten.tsx, admin-app/lib/antworten.ts | admin_vorschlaege | – |  |
| `admin_fragen_uebersicht` | 1 | admin-app/components/Fragen.tsx | – | – |  |
| `admin_generator_stand` | 1 | admin-app/components/Generator.tsx, admin-app/components/Rute.tsx | – | – |  |
| `admin_gruppe_name_setzen` | 1 | admin-app/components/Gruppen.tsx | – | – |  |
| `admin_gruppen_luecken` | 1 | admin-app/components/Generator.tsx | – | – |  |
| `admin_gruppen_namen` | 1 | admin-app/components/Gruppen.tsx | – | – |  |
| `admin_heute` | 1 | admin-app/components/Heute.tsx | – | – |  |
| `admin_ich` | 1 | admin-app/components/AdminApp.tsx | – | – |  |
| `admin_inhalt_sprachen` | 1 | admin-app/components/Fragen.tsx | – | – |  |
| `admin_izdanja_pregled` | 1 | admin-app/components/Izdanja.tsx | – | – |  |
| `admin_izdanje_status_setzen` | 1 | admin-app/components/Izdanja.tsx | – | – |  |
| `admin_ki_paket` | 1 | admin-app/components/KiPruefung.tsx, admin-app/lib/antworten.ts | – | – |  |
| `admin_ki_pakete` | 1 | admin-app/components/KiPruefung.tsx | – | – |  |
| `admin_lernen_offen` | 1 | admin-app/components/UebersetzungBatch.tsx | – | – |  |
| `admin_lernen_speichern` | 1 | admin-app/components/UebersetzungBatch.tsx, admin-app/lib/uebersetzung.ts | – | – |  |
| `admin_liga_umbenennen` | 1 | admin-app/components/Namen.tsx | – | – |  |
| `admin_ligen` | 1 | admin-app/components/Antworten.tsx | – | – |  |
| `admin_loeschen_info` | 1 | admin-app/components/Spieler.tsx | – | – |  |
| `admin_namen` | 1 | admin-app/components/Namen.tsx | – | – |  |
| `admin_netz` | 1 | admin-app/components/Netz.tsx, admin-app/components/RutenKarte.tsx (+1) | admin_netz_kante_speichern, admin_netz_namen_speichern, admin_netz_ort_speichern (+2) | – |  |
| `admin_netz_kante_speichern` | 1 | admin-app/components/Netz.tsx | – | – |  |
| `admin_netz_namen_speichern` | 1 | admin-app/components/Netz.tsx, admin-app/components/NetzNamen.tsx | – | – |  |
| `admin_netz_offen` | 1 | admin-app/components/UebersetzungBatch.tsx, admin-app/lib/uebersetzung.ts | – | – |  |
| `admin_netz_ort_speichern` | 1 | admin-app/components/Netz.tsx | – | – |  |
| `admin_netz_text_speichern` | 1 | admin-app/components/Netz.tsx | – | – |  |
| `admin_netz_uebersetzung_speichern` | 1 | admin-app/components/UebersetzungBatch.tsx | – | – |  |
| `admin_partner` | 1 | admin-app/components/Partner.tsx, admin-app/components/PartnerBericht.tsx (+1) | – | – |  |
| `admin_partner_bericht` | 1 | admin-app/components/PartnerBericht.tsx, admin-app/lib/partner.ts | – | – |  |
| `admin_partner_konfig` | 1 | admin-app/components/Partner.tsx | – | – |  |
| `admin_partner_speichern` | 1 | admin-app/components/Partner.tsx, admin-app/lib/partner.ts | – | – |  |
| `admin_partner_storno` | 1 | admin-app/components/Partner.tsx | – | – |  |
| `admin_pending_count` | 1 | admin-app/components/AdminApp.tsx | – | – |  |
| `admin_plan_anwenden` | 1 | admin-app/components/PlanPitanja.tsx | – | – |  |
| `admin_plan_pruefen` | 1 | admin-app/components/Generator.tsx, admin-app/components/Rute.tsx | – | – |  |
| `admin_plan_stand` | 1 | admin-app/components/PlanPitanja.tsx | – | – |  |
| `admin_plan_tage` | 1 | admin-app/components/PlanPitanja.tsx | admin_plan_anwenden | – |  |
| `admin_plan_vorschau` | 1 | admin-app/components/PlanPitanja.tsx | – | – |  |
| `admin_protokoll_liste` | 1 | admin-app/components/Protokoll.tsx | – | – |  |
| `admin_protokoll_schreiben` | 1 | – | admin_duell_izdanje_status_setzen, admin_ed_antwort_aktiv, admin_ed_antwort_neu (+32) | – |  |
| `admin_queue` | 1 | admin-app/components/Antworten.tsx, admin-app/lib/antworten.ts | – | – |  |
| `admin_regeln` | 1 | admin-app/components/RegelnSpiel.tsx | admin_regeln_speichern | – |  |
| `admin_regeln_speichern` | 1 | admin-app/components/RegelnSpiel.tsx | – | – |  |
| `admin_review_erlaubt` | 1 | – | admin_decide, admin_frage, admin_vorschlaege | – |  |
| `admin_sperre` | 1 | admin-app/components/Spieler.tsx | – | – |  |
| `admin_sperre_aufheben` | 1 | admin-app/components/Spieler.tsx | – | – |  |
| `admin_sperre_setzen` | 1 | admin-app/components/Spieler.tsx | – | – |  |
| `admin_spiel_erlaubt` | 1 | admin-app/lib/admin.tsx | admin_bestand, admin_generator_stand, admin_gruppen_luecken (+16) | – |  |
| `admin_spiel_neu` | 1 | admin-app/components/SpielNeu.tsx | – | – |  |
| `admin_spiel_speichern` | 1 | admin-app/components/Netz.tsx | – | – |  |
| `admin_spieler` | 1 | admin-app/components/Spieler.tsx | – | – |  |
| `admin_spieler_export` | 1 | admin-app/components/Spieler.tsx | – | – |  |
| `admin_spieler_loeschen` | 1 | admin-app/components/Spieler.tsx | – | – |  |
| `admin_spieler_suche` | 1 | admin-app/components/Spieler.tsx | – | – |  |
| `admin_spitzname_entfernen` | 1 | admin-app/components/Namen.tsx, admin-app/components/Spieler.tsx | – | – |  |
| `admin_sprache_menue_setzen` | 1 | admin-app/components/SprachenImSpiel.tsx | – | – |  |
| `admin_sprachen_stand` | 1 | admin-app/components/SprachenImSpiel.tsx | – | – |  |
| `admin_statistik` | 1 | admin-app/components/Zahlen.tsx | – | – |  |
| `admin_statistik_spiele` | 1 | admin-app/components/Zahlen.tsx | – | – |  |
| `admin_system` | 1 | admin-app/components/System.tsx | – | – |  |
| `admin_tage_erzeugen` | 1 | admin-app/components/Generator.tsx | – | – |  |
| `admin_tage_loeschen` | 1 | admin-app/components/Generator.tsx | – | – |  |
| `admin_tage_loeschen_info` | 1 | admin-app/components/Generator.tsx | – | – |  |
| `admin_testdaten_stand` | 1 | admin-app/components/Testdaten.tsx | – | – |  |
| `admin_trassen_liste` | 1 | admin-app/components/Rute.tsx | – | – |  |
| `admin_uebersetzen_offen` | 1 | admin-app/components/Uebersetzen.tsx, admin-app/components/UebersetzungBatch.tsx | – | – |  |
| `admin_uebersetzen_stand` | 1 | admin-app/components/Uebersetzen.tsx | – | – |  |
| `admin_uebersetzung_speichern` | 1 | admin-app/components/Uebersetzen.tsx, admin-app/components/UebersetzungBatch.tsx | – | – |  |
| `admin_ui_offen` | 1 | admin-app/components/UebersetzungBatch.tsx, admin-app/lib/uebersetzung.ts | – | – |  |
| `admin_ui_sprache_setzen` | 1 | admin-app/components/Shell.tsx | – | – |  |
| `admin_ui_stand` | 1 | admin-app/components/UiTexte.tsx | – | – |  |
| `admin_ui_text_speichern` | 1 | admin-app/components/UiTexte.tsx | – | – |  |
| `admin_ui_texte` | 1 | admin-app/components/UiTexte.tsx | – | – |  |
| `admin_ui_uebersetzung_speichern` | 1 | admin-app/components/UebersetzungBatch.tsx | – | – |  |
| `admin_vorschlaege` | 1 | admin-app/components/KiPruefung.tsx | – | – |  |
| `admin_zielgruppen_bereit` | 1 | admin-app/components/ZielgruppenBereit.tsx | – | – |  |
| `andenken_anzahl` | 1 | – | fortschritt_berechnen, fs_stufen, mein_fortschritt | – |  |
| `answer_daily_stats_kod` | 1 | – | – | answer_daily_stats |  |
| `answer_entries_from_answer` | 1 | – | – | journey_answers |  |
| `antwort_zaehler_fahrt` | 1 | – | fs_trg_answers, stats_berechnen | – |  |
| `anzeige_name` | 1 | – | admin_fahrscheine_geben, admin_namen, admin_sperre_aufheben (+25) | – |  |
| `anzeige_sprache` | 1 | web/lib/server.ts | duell_antwort_intern, duell_detail, duell_frage (+6) | – |  |
| `apply_recalc` | 1 | supabase/functions/fahrt/index.ts | – | – |  |
| `archiv_offen` | 1 | – | – | – | **da** |
| `bahnhof_fahrt` | 1 | – | fs_trg_answers | – |  |
| `bahnhof_fahrt_werte` | 1 | – | bahnhof_fahrt | – |  |
| `bahnhof_liste` | 1 | worker/src/index.ts | – | – |  |
| `bahnhof_seite` | 1 | worker/src/index.ts | – | – |  |
| `bahnpunkte_tauschen` | 1 | web/lib/server.ts | – | – |  |
| `bin_tester` | 1 | web/components/spiel/allgemein.ts, web/lib/server.ts (+1) | – | – |  |
| `claim_recalc_jobs` | 1 | supabase/functions/fahrt/index.ts | – | – |  |
| `complete_hin` | 1 | supabase/functions/fahrt/index.ts | – | – |  |
| `daten_export` | 1 | web/lib/server.ts | – | – |  |
| `daten_export_fortschritt` | 1 | web/lib/server.ts | – | – |  |
| `details_loeschen` | 1 | – | – | cron |  |
| `duell_ablauf` | 1 | – | duell_annehmen, duell_bestaetigen, duell_detail (+9) | cron |  |
| `duell_ablehnen` | 1 | web/lib/server.ts | – | – |  |
| `duell_abschliessen` | 1 | – | duell_antwort_intern | – |  |
| `duell_aktive` | 1 | – | duell_grenzen, duell_suchen | – |  |
| `duell_annehmen` | 1 | web/lib/server.ts | – | – |  |
| `duell_antwort_intern` | 1 | – | duell_antworten, duell_frage | – |  |
| `duell_antworten` | 1 | supabase/functions/fahrt/testdaten.ts, web/lib/server.ts | daten_export, duell_antwort_intern, duell_anzahl (+12) | – |  |
| `duell_anzahl` | 1 | – | duell_antwort_intern, duell_detail, duell_schritt | – |  |
| `duell_beendete` | 1 | – | duell_profil, spieler_karte | – |  |
| `duell_bestaetigen` | 1 | web/lib/server.ts | – | – |  |
| `duell_blockiert` | 1 | – | duell_herausfordern, duell_liga_einladen, duell_link_annehmen (+2) | – |  |
| `duell_detail` | 1 | web/lib/server.ts | duell_annehmen, duell_frage | – |  |
| `duell_dran` | 1 | web/lib/server.ts | – | – |  |
| `duell_einladbare_ligen` | 1 | web/lib/server.ts | – | – |  |
| `duell_eroeffner` | 1 | – | duell_detail | – |  |
| `duell_fahrtenbuch` | 1 | web/lib/server.ts | – | – |  |
| `duell_frage` | 1 | web/lib/server.ts | admin_code_info, duell_runde_waehlen | – |  |
| `duell_frage_passt` | 1 | – | duell_frei, duell_runde_vorbereiten, gruppe_angebot (+1) | – |  |
| `duell_fragen_nur_quelle` | 1 | web/scripts/supabase-duell.mjs | – | – |  |
| `duell_frei` | 1 | – | duell_runde_vorbereiten, duell_runde_waehlen | – |  |
| `duell_gegner` | 1 | – | duell_antwort_intern, duell_beendete, duell_detail (+6) | – |  |
| `duell_grenze_pruefen` | 1 | – | duell_annehmen, duell_herausfordern, duell_link_annehmen (+4) | – |  |
| `duell_grenzen` | 1 | – | duell_grenze_pruefen, duell_suchen, meine_duelle | – |  |
| `duell_herausfordern` | 1 | web/lib/server.ts | – | – |  |
| `duell_inhalt` | 1 | – | duell_antwort_intern, duell_detail, duell_frage (+3) | – |  |
| `duell_konst` | 1 | supabase/functions/_shared/lib/testdaten.ts, web/components/Duell.tsx (+1) | duell_abschliessen, duell_annehmen, duell_antwort_intern (+20) | – |  |
| `duell_liga_einladen` | 1 | web/lib/server.ts | – | – |  |
| `duell_link_annehmen` | 1 | web/lib/server.ts | – | – |  |
| `duell_link_code` | 1 | web/lib/server.ts | – | – |  |
| `duell_link_erstellen` | 1 | web/lib/server.ts | – | – |  |
| `duell_master_laden` | 1 | web/scripts/supabase-duell.mjs | – | – |  |
| `duell_merge` | 1 | – | ligen_merge | – |  |
| `duell_offen_erstellen` | 1 | web/components/Duell.tsx, web/lib/server.ts | – | – |  |
| `duell_profil` | 1 | web/components/DuellProfil.tsx, web/lib/server.ts | – | – |  |
| `duell_rangliste` | 1 | web/components/DuellProfil.tsx, web/lib/server.ts | – | – |  |
| `duell_revanche` | 1 | web/lib/server.ts | – | – |  |
| `duell_runde_vorbereiten` | 1 | – | duell_antwort_intern, duell_bestaetigen, duell_detail (+6) | – |  |
| `duell_runde_waehlen` | 1 | web/lib/server.ts | – | – |  |
| `duell_schritt` | 1 | – | duell_antworten, duell_detail, duell_frage (+2) | – |  |
| `duell_suche_beenden` | 1 | web/lib/server.ts | duell_link_erstellen, duell_offen_erstellen | – |  |
| `duell_suchen` | 1 | web/lib/server.ts | – | – |  |
| `duell_themen_stat` | 1 | – | duell_profil, spieler_karte | – |  |
| `duell_uid` | 1 | – | duell_ablehnen, duell_annehmen, duell_antworten (+23) | – |  |
| `duell_zielgruppe_pruefen` | 1 | – | – | duelle |  |
| `einladung_code` | 1 | – | liga_erstellen, liga_verwalten | – |  |
| `einladung_info` | 1 | web/lib/server.ts | liga_beitreten | – |  |
| `entitlements_merge` | 1 | supabase/functions/fahrt/index.ts | – | – |  |
| `erfolg_basis_sprache` | 1 | – | admin_erfolg_setzen, erfolge_oeffentlich, ui_sprache_von | – |  |
| `erfolg_text` | 1 | – | abzeichen_info, admin_erfolg_setzen, erfolge_neu (+3) | – |  |
| `erfolge_gefeiert` | 1 | web/components/Proslava.tsx, web/lib/server.ts | – | – |  |
| `erfolge_laden` | 1 | web/scripts/supabase-erfolge.mjs | – | – |  |
| `erfolge_neu` | 1 | web/components/Proslava.tsx, web/lib/server.ts | – | – |  |
| `erfolge_oeffentlich` | 1 | worker/src/erfolge.ts, worker/src/index.ts | – | – |  |
| `erstattung_trg_abo` | 1 | – | – | entitlements |  |
| `erstattung_vorschlag` | 1 | – | admin_loeschen_info, admin_spieler_loeschen, erstattung_trg_abo | – |  |
| `fahrschein_abbuchen` | 1 | – | fs_duell_neu, fs_suche_neu | – |  |
| `fahrschein_buchung_rueck` | 1 | – | fahrschein_rueck, fs_suche_ende | – |  |
| `fahrschein_rueck` | 1 | web/components/Duell.tsx | fs_duell_aenderung | – |  |
| `fahrscheine_auffuellen` | 1 | – | bahnpunkte_tauschen, fahrschein_abbuchen, fahrscheine_stand (+4) | – |  |
| `fahrscheine_stand` | 1 | web/components/Fahrscheine.tsx, web/lib/server.ts | – | – |  |
| `fahrt_hist_aendern` | 1 | – | apply_recalc, fahrt_hist_fahrt | – |  |
| `fahrt_hist_fahrt` | 1 | – | fs_trg_answers | – |  |
| `fahrt_merkmale_setzen` | 1 | – | fs_trg_answers | – |  |
| `fahrt_punkte` | 1 | web/lib/server.ts | – | – |  |
| `fahrt_sprache` | 1 | – | admin_antworten_tag, antwort_zaehler_fahrt, apply_recalc (+3) | – |  |
| `favorit_setzen` | 1 | web/lib/server.ts | – | – |  |
| `fortschritt_alle` | 1 | web/scripts/supabase-erfolge.mjs | – | – |  |
| `fortschritt_berechnen` | 1 | supabase/functions/fahrt/testdaten.ts, web/components/Erfolge.tsx (+1) | fortschritt_sicher, test_heute_loeschen | – |  |
| `fortschritt_duell` | 1 | – | fs_trg_duelle | – |  |
| `fortschritt_fahrt` | 1 | – | fs_trg_answers | – |  |
| `fortschritt_gruppe_ende` | 1 | – | fs_trg_gruppe | – |  |
| `fortschritt_gruppe_spieler` | 1 | – | fs_trg_gruppe | – |  |
| `fortschritt_nacht` | 1 | – | – | cron |  |
| `fortschritt_sicher` | 1 | supabase/functions/fahrt/index.ts | fortschritt_alle, fortschritt_teil | – |  |
| `fortschritt_teil` | 1 | web/scripts/supabase-erfolge.mjs | – | – |  |
| `fortschritt_zustand_neu` | 1 | – | fortschritt_sicher | – |  |
| `frage_aus_tag` | 1 | – | reisen_fragen | – |  |
| `fragen_texte` | 1 | web/lib/server.ts | admin_frage, tag_sprache_texte | – |  |
| `fs_abo` | 1 | admin-app/components/Zahlen.tsx | fahrscheine_stand | – |  |
| `fs_alle_fahrten` | 1 | – | fahrscheine_auffuellen | – |  |
| `fs_duell_aenderung` | 1 | – | – | duelle |  |
| `fs_duell_fenster` | 1 | – | fahrscheine_auffuellen | – |  |
| `fs_duell_neu` | 1 | supabase/functions/fahrt/testdaten.ts | – | duelle |  |
| `fs_fahrten_fenster` | 1 | – | fahrscheine_auffuellen | – |  |
| `fs_fehler` | 1 | – | erstattung_trg_abo, fortschritt_gruppe_ende, fortschritt_nacht (+10) | – |  |
| `fs_frei_bestand` | 2 | – | bahnpunkte_tauschen, fahrscheine_auffuellen, mein_fortschritt | – |  |
| `fs_getauscht` | 1 | – | fs_guthaben, mein_fortschritt | – |  |
| `fs_gruppe_abbuchen` | 1 | – | gruppe_erstellen | – |  |
| `fs_guthaben` | 1 | – | admin_spieler, bahnpunkte_tauschen, mein_fortschritt | – |  |
| `fs_im_fenster` | 1 | – | fs_duell_fenster, fs_fahrten_fenster | – |  |
| `fs_liga_werte` | 1 | – | fortschritt_fahrt, fs_trg_liga | – |  |
| `fs_nach_antwort` | 1 | – | – | duell_antworten |  |
| `fs_nach_fahrt` | 1 | – | – | journeys |  |
| `fs_nach_gruppe` | 1 | – | – | gruppen_teilnehmer |  |
| `fs_plus` | 1 | – | fortschritt_duell, fortschritt_fahrt, fortschritt_gruppe_ende (+2) | – |  |
| `fs_reservierung_nutzen` | 1 | – | fs_duell_neu | – |  |
| `fs_stufe` | 1 | – | admin_spieler, fahrt_punkte, liga_monat (+3) | – |  |
| `fs_stufe_ab` | 1 | – | admin_erfolge, fs_stufe | – |  |
| `fs_stufen` | 1 | – | fortschritt_duell, fortschritt_fahrt, fortschritt_gruppe_ende (+4) | – |  |
| `fs_suche_ende` | 1 | – | – | duell_suche |  |
| `fs_suche_neu` | 1 | – | – | duell_suche |  |
| `fs_summe` | 1 | – | admin_spieler, fahrt_punkte, fs_guthaben (+4) | – |  |
| `fs_text` | 1 | – | admin_einstellungen_setzen, fahrscheine_stand, fs_im_fenster (+1) | – |  |
| `fs_trg_answers` | 1 | – | – | journey_answers |  |
| `fs_trg_duelle` | 1 | – | – | duelle |  |
| `fs_trg_fenster` | 1 | – | – | fahrscheine |  |
| `fs_trg_gruppe` | 1 | – | – | gruppen_teilnehmer, gruppen_duelle |  |
| `fs_trg_liga` | 1 | – | – | liga_mitglieder |  |
| `fs_wert` | 1 | – | admin_fahrscheine_geben, bahnpunkte_tauschen, erstattung_vorschlag (+10) | – |  |
| `fs_zone` | 1 | – | duell_fahrtenbuch, fahrscheine_auffuellen, fahrscheine_stand (+3) | – |  |
| `game_date_open` | 2 | – | complete_hin, reisen_offen | – |  |
| `game_today` | 2 | – | admin_bestand, admin_gruppen_luecken, admin_heute (+51) | – |  |
| `gruppe_ablauf` | 1 | – | gruppe_dran, gruppe_frage, liga_gruppen | – |  |
| `gruppe_ablehnen` | 1 | web/lib/server.ts | – | – |  |
| `gruppe_angebot` | 1 | web/lib/server.ts | – | – |  |
| `gruppe_antwort_intern` | 1 | – | gruppe_antworten, gruppe_frage | – |  |
| `gruppe_antworten` | 1 | web/lib/server.ts | – | – |  |
| `gruppe_detail` | 1 | web/lib/server.ts | gruppe_frage | – |  |
| `gruppe_dran` | 1 | web/lib/server.ts | – | – |  |
| `gruppe_ende_pruefen` | 1 | – | gruppe_ablauf, gruppe_ablehnen, gruppe_antwort_intern | – |  |
| `gruppe_erstellen` | 1 | web/lib/server.ts | – | – |  |
| `gruppe_frage` | 1 | web/lib/server.ts | – | – |  |
| `gruppe_merge` | 1 | – | ligen_merge | – |  |
| `handle_new_user` | 1 | – | – | – | **da** |
| `haupt_zielgruppe` | 1 | – | admin_duell_izdanje_status_setzen, admin_izdanja_pregled, admin_partner (+5) | – |  |
| `heimat_regio` | 1 | tools/ux_pregled.py, web/lib/server.ts | mein_status | – |  |
| `inhalt_code_registrieren` | 1 | – | – | katalog_fragen, katalog_antworten, duell_fragen, duell_optionen, lern_begriffe, lern_fragen, lern_saetze |  |
| `inhalt_sprache_setzen` | 1 | web/lib/server.ts | – | – |  |
| `is_admin` | 1 | admin-app/components/AdminApp.tsx, admin-app/lib/admin.tsx (+1) | admin_antworten_tag, admin_bestand, admin_bp_setzen (+95) | – |  |
| `ist_angemeldet` | 1 | – | bahnpunkte_tauschen, duell_dran, duell_einladbare_ligen (+23) | – |  |
| `ist_tester` | 1 | supabase/functions/fahrt/index.ts | admin_spieler, bin_tester | – |  |
| `journey_answers_kandidat` | 1 | – | – | journey_answers |  |
| `journey_answers_kod` | 1 | – | – | journey_answers |  |
| `journey_answers_start_werte` | 1 | – | – | journey_answers |  |
| `journey_events_immutable` | 1 | – | – | journey_events |  |
| `journeys_start_werte` | 1 | – | – | journeys |  |
| `jsonb_plus` | 1 | – | meine_statistik, wissen_fahrt, wissen_nacht_fahrt | – |  |
| `kandidat_eintragen` | 1 | – | answer_entries_from_answer, kandidat_waehlen | – |  |
| `kandidat_waehlen` | 1 | supabase/functions/fahrt/index.ts, web/lib/server.ts | – | – |  |
| `katalog_antwort_kod` | 1 | – | answer_daily_stats_kod, journey_answers_kod, katalog_antwort_neu (+1) | – |  |
| `katalog_antwort_neu` | 1 | – | regel_kod | – |  |
| `katalog_antwort_text` | 1 | – | admin_frage, liga_antworten, meine_meldungen (+2) | – |  |
| `katalog_frage_text` | 1 | – | meine_meldungen, wissen_eintrag_sprache | – |  |
| `katalog_izdanja_zahlen` | 1 | – | admin_izdanja_pregled, admin_izdanje_status_setzen | – |  |
| `katalog_kat_id_umschreiben` | 1 | – | admin_ed_umziehen | – |  |
| `katalog_kod_der_frage` | 1 | – | regel_kod | – |  |
| `katalog_stufen_aktualisieren` | 1 | – | admin_ed_entfernen, admin_ed_umziehen, admin_plan_anwenden (+3) | – |  |
| `katalog_zielgruppe_setzen` | 1 | – | – | katalog_antworten, katalog_antworten_text, katalog_fragen_text, katalog_objave |  |
| `lern_paket` | 1 | web/lib/server.ts | – | – |  |
| `lern_paket_basis` | 1 | web/lib/lernenDaten.ts, web/lib/server.ts | – | – |  |
| `lern_saetze` | 1 | web/lib/lernenDaten.ts, web/lib/server.ts (+1) | admin_code_info, admin_fragen_uebersicht, admin_lernen_offen (+4) | – |  |
| `lern_struktur` | 1 | web/lib/lernenDaten.ts, web/lib/server.ts | – | – |  |
| `lern_version` | 1 | web/lib/lernenDaten.ts, web/lib/server.ts | – | – |  |
| `liga_antworten` | 1 | web/lib/server.ts | – | – |  |
| `liga_beitreten` | 1 | web/lib/server.ts | liga_einladung_antworten | – |  |
| `liga_besitzer_nachfolge` | 1 | – | – | liga_mitglieder |  |
| `liga_einladung_antworten` | 1 | web/lib/server.ts | – | – |  |
| `liga_erstellen` | 1 | web/lib/server.ts | – | – |  |
| `liga_grenzen` | 1 | – | einladung_info, liga_beitreten, liga_erstellen (+1) | – |  |
| `liga_gruppen` | 1 | web/components/Gruppe.tsx, web/lib/server.ts | – | – |  |
| `liga_gruppen_statistik` | 1 | web/lib/server.ts | – | – |  |
| `liga_monat` | 1 | web/components/Erfolge.tsx, web/lib/server.ts | – | – |  |
| `liga_spiel` | 1 | – | fortschritt_berechnen, fortschritt_nacht | – |  |
| `liga_statistik` | 1 | web/lib/server.ts | – | – |  |
| `liga_tabelle` | 1 | web/lib/server.ts | – | – |  |
| `liga_verlassen` | 1 | web/lib/server.ts | – | – |  |
| `liga_verwalten` | 1 | web/lib/server.ts | – | – |  |
| `ligen_merge` | 1 | supabase/functions/fahrt/index.ts | – | – |  |
| `mein_archiv` | 1 | tools/ux_pregled.py, web/lib/server.ts | – | – |  |
| `mein_fortschritt` | 1 | web/components/Erfolge.tsx, web/components/Proslava.tsx (+1) | – | – |  |
| `mein_status` | 1 | tools/ux_pregled.py, web/components/Abo.tsx (+2) | gruppe_detail, liga_gruppen, probe_starten | – |  |
| `meine_duelle` | 1 | web/components/Duell.tsx, web/components/spiel/HeuteDuell.tsx (+1) | – | – |  |
| `meine_fahrt_gleich` | 1 | web/lib/server.ts | – | – |  |
| `meine_favoriten` | 1 | web/lib/server.ts | – | – |  |
| `meine_liga_einladungen` | 1 | web/lib/server.ts | – | – |  |
| `meine_ligen` | 1 | tools/ux_pregled.py, web/components/Ligen.tsx (+1) | – | – |  |
| `meine_ligen_heute` | 1 | web/lib/server.ts | – | – |  |
| `meine_meldungen` | 1 | web/lib/server.ts | – | – |  |
| `meine_mitspieler` | 1 | web/components/Ligen.tsx, web/lib/server.ts | – | – |  |
| `meine_sperre` | 1 | web/components/Sperre.tsx, web/lib/server.ts | – | – |  |
| `meine_spiele` | 1 | web/components/Fahrgast.tsx | fs_alle_fahrten, fs_fahrten_fenster, mein_fortschritt (+2) | – |  |
| `meine_statistik` | 1 | web/components/Statistik.tsx, web/lib/server.ts | wissen_fahrt | – |  |
| `merge_accounts` | 1 | supabase/functions/fahrt/index.ts, web/lib/server.ts | – | – |  |
| `moderation_grund_ok` | 1 | admin-app/components/Antworten.tsx | admin_decide, admin_vorschlaege | – |  |
| `neue_fahrgast_nr` | 1 | – | handle_new_user | – |  |
| `online_einstellen` | 1 | web/lib/server.ts | – | – |  |
| `online_melden` | 1 | web/lib/server.ts | – | – |  |
| `paddle_ereignis` | 1 | supabase/functions/paddle/index.ts | – | – |  |
| `pakete_ersetzen` | 1 | – | admin_plan_anwenden | – |  |
| `pakete_erzeugen` | 2 | – | admin_plan_anwenden, pakete_ersetzen, tag_erstellen (+1) | – |  |
| `partner_abschliessen` | 1 | – | statistik_nacht | – |  |
| `partner_bericht` | 1 | admin-app/components/PartnerBericht.tsx | admin_partner_bericht, partner_abschliessen | – |  |
| `partner_fahrt` | 1 | – | fs_trg_answers | – |  |
| `partner_zaehlt` | 1 | – | admin_partner, partner_fahrt, startseite_gesehen (+1) | – |  |
| `plan_rechnen` | 1 | – | admin_plan_anwenden, admin_plan_vorschau | – |  |
| `probe_starten` | 1 | web/lib/server.ts | – | – |  |
| `punkte_trg_zaehler` | 1 | – | – | punkte_buchungen |  |
| `punkte_zaehler_aendern` | 1 | – | punkte_trg_zaehler | – |  |
| `recalc_enqueue` | 1 | supabase/functions/fahrt/index.ts | review_entscheiden | – |  |
| `recalc_impact` | 1 | – | admin_queue | – |  |
| `recalc_tag` | 1 | supabase/functions/fahrt/index.ts | – | – |  |
| `recht` | 1 | supabase/functions/fahrt/index.ts, web/app/datenschutz/page.tsx (+6) | admin_spieler, archiv_offen, duell_grenzen (+14) | – |  |
| `rechte_aktiv` | 1 | – | fahrscheine_auffuellen, fs_abo, recht | – |  |
| `regel_kod` | 1 | – | – | answer_rules, answer_reviews |  |
| `regio_offen` | 1 | – | fs_alle_fahrten, fs_fahrten_fenster, liga_tabelle (+2) | – |  |
| `reisen_archiv` | 1 | worker/src/index.ts, worker/src/seiten.ts | reisen_uebersicht | – |  |
| `reisen_fahrten` | 1 | – | bahnhof_seite, reisen_archiv, reisen_tag (+1) | – |  |
| `reisen_fragen` | 1 | – | bahnhof_seite, reisen_tag | – |  |
| `reisen_histogramm` | 1 | – | reisen_tag, tagesstand | – |  |
| `reisen_konst` | 1 | – | bahnhof_seite, reisen_archiv, reisen_fragen (+5) | – |  |
| `reisen_offen` | 2 | – | bahnhof_liste, bahnhof_seite, reisen_archiv (+2) | – |  |
| `reisen_schwerste` | 1 | – | reisen_tag | – |  |
| `reisen_tag` | 1 | worker/src/index.ts, worker/src/seiten.ts | reisen_uebersicht | – |  |
| `reisen_uebersicht` | 1 | worker/src/index.ts, worker/src/seiten.ts | – | – |  |
| `reisen_vergleich` | 1 | – | tagesstand | – |  |
| `reisen_zelle` | 1 | – | bahnhof_seite, reisen_tag | – |  |
| `review_entscheiden` | 1 | – | admin_decide, admin_vorschlaege | – |  |
| `review_trg_ohne_eintrag` | 1 | – | – | answer_entries |  |
| `rls_auto_enable` | 1 | – | – | – | **da** |
| `row_immutable` | 1 | – | – | moderation_events |  |
| `sperre_stufe` | 1 | – | anzeige_name, duell_blockiert, kandidat_eintragen (+6) | – |  |
| `sperre_trg_duell` | 1 | – | – | duelle |  |
| `sperre_trg_fahrt` | 1 | – | – | journeys |  |
| `sperre_trg_gruppe` | 1 | – | – | gruppen_duelle |  |
| `spiel_daten_lesen` | 1 | web/scripts/build-data.mjs | – | – |  |
| `spiel_haupt` | 1 | – | admin_bestand, admin_heute, admin_queue (+10) | – |  |
| `spiel_regeln_lesen` | 1 | – | spiel_daten_lesen | – |  |
| `spiel_sprache` | 1 | – | admin_frage, admin_spiel_neu, admin_spiel_speichern (+8) | – |  |
| `spiel_zone` | 1 | – | fortschritt_berechnen, fortschritt_fahrt, fortschritt_nacht (+5) | – |  |
| `spieler_blockieren` | 1 | web/lib/server.ts | – | – |  |
| `spieler_entblocken` | 1 | web/lib/server.ts | – | – |  |
| `spieler_info` | 1 | web/lib/server.ts | – | – |  |
| `spieler_karte` | 1 | web/components/SpielerKarte.tsx, web/lib/server.ts | – | – |  |
| `spieler_zielgruppe` | 1 | – | duell_suchen, duell_zielgruppe_pruefen, gruppe_angebot (+1) | – |  |
| `sponsor_klick` | 1 | web/lib/server.ts, worker/src/klient.ts | – | – |  |
| `sponsoren` | 2 | web/components/Ansichten.tsx, web/components/FahrzeugBild.tsx (+8) | sponsoren_laden | – |  |
| `sponsoren_laden` | 1 | web/scripts/supabase-sponsoren.mjs | – | – |  |
| `sprachen_einstellen` | 1 | web/lib/server.ts | – | – |  |
| `st_trg_duell_antwort` | 1 | – | – | duell_antworten |  |
| `st_trg_duelle` | 1 | – | – | duelle, duelle |  |
| `standard_spiel` | 1 | – | admin_heute, complete_hin, haupt_zielgruppe (+9) | – |  |
| `standard_zone` | 1 | – | admin_fahrscheine, admin_heute, fs_zone (+9) | – |  |
| `startseite_gesehen` | 1 | web/lib/server.ts | – | – |  |
| `statistik_aktiv` | 1 | – | statistik_tag_werte | – |  |
| `statistik_aktiv_melden` | 1 | – | st_trg_duell_antwort, statistik_fahrt | – |  |
| `statistik_fahrt` | 1 | – | fs_trg_answers | – |  |
| `statistik_fahrzeuge_berechnen` | 1 | – | statistik_nacht | – |  |
| `statistik_fahrzeuge_werte` | 1 | – | partner_bericht, statistik_fahrzeuge_berechnen | – |  |
| `statistik_nacht` | 1 | – | – | cron |  |
| `statistik_plus` | 1 | – | st_trg_duelle, statistik_aktiv_melden, statistik_fahrt | – |  |
| `statistik_privat_einstellen` | 1 | web/lib/server.ts | – | – |  |
| `statistik_start_werte` | 1 | – | partner_bericht, statistik_fahrzeuge_berechnen | – |  |
| `statistik_tag_aktivzahlen` | 1 | – | statistik_tag_schliessen | – |  |
| `statistik_tag_schliessen` | 1 | – | statistik_nacht | – |  |
| `statistik_tag_werte` | 1 | – | statistik_tag_schliessen | – |  |
| `statistik_tagesbeginn` | 1 | – | statistik_aktiv, statistik_tag_schliessen, statistik_tag_werte | – |  |
| `stats_berechnen` | 1 | supabase/functions/fahrt/index.ts, supabase/functions/fahrt/testdaten.ts | – | – |  |
| `summary_fahrt` | 1 | – | fs_trg_answers, stats_berechnen | – |  |
| `tag_erstellen` | 1 | supabase/functions/fahrt/index.ts, web/scripts/build-data.mjs | admin_plan_tage, tage_erzeugen | – |  |
| `tag_fragen_bauen` | 1 | – | tag_erstellen, tag_gruppe_erstellen | – |  |
| `tag_fragen_oeffentlich` | 1 | – | tag_erstellen, tag_gruppe_speichern | – |  |
| `tag_gruppe_erstellen` | 1 | – | admin_plan_tage, tag_erstellen | – |  |
| `tag_gruppe_speichern` | 1 | – | tag_erstellen, tag_gruppe_erstellen | – |  |
| `tag_gruppe_waehlen` | 1 | supabase/functions/fahrt/index.ts | tage_gruppe | – |  |
| `tag_sprache_texte` | 1 | supabase/functions/fahrt/index.ts, supabase/functions/fahrt/testdaten.ts | – | – |  |
| `tage_erzeugen` | 1 | – | admin_plan_tage, admin_tage_erzeugen | cron |  |
| `tage_gruppe` | 1 | supabase/functions/fahrt/index.ts | – | – |  |
| `tage_gruppe_zg` | 1 | web/lib/server.ts | – | – |  |
| `tagesstand` | 1 | supabase/functions/fahrt/index.ts, web/components/Vergleich.tsx (+1) | – | – |  |
| `test_heute_loeschen` | 1 | supabase/functions/fahrt/index.ts | – | – |  |
| `testdaten_als_gast` | 1 | supabase/functions/fahrt/testdaten.ts | – | – |  |
| `testdaten_aufraeumen` | 1 | supabase/functions/fahrt/testdaten.ts | – | – |  |
| `testdaten_duell_fragen` | 1 | supabase/functions/fahrt/testdaten.ts | – | – |  |
| `testdaten_fahrschein` | 1 | supabase/functions/fahrt/testdaten.ts | – | – |  |
| `tester_email` | 1 | – | ist_tester | – |  |
| `tester_konten` | 1 | supabase/functions/fahrt/testdaten.ts | – | – |  |
| `ui_sprache_von` | 1 | – | abzeichen_info, anzeige_sprache, erfolge_neu (+2) | – |  |
| `ui_texte_export` | 1 | web/scripts/texte-sync.mjs | – | – |  |
| `ui_texte_import` | 1 | web/scripts/texte-sync.mjs | – | – |  |
| `ui_texte_sync` | 1 | web/scripts/texte-sync.mjs | – | – |  |
| `upsert_day` | 1 | – | tag_erstellen | – |  |
| `wissen_eintrag_sprache` | 1 | – | wissen_sprache | – |  |
| `wissen_fahrt` | 1 | – | fs_trg_answers | – |  |
| `wissen_nacht` | 1 | – | – | cron |  |
| `wissen_nacht_fahrt` | 1 | – | wissen_nacht | – |  |
| `wissen_sprache` | 1 | – | meine_statistik | – |  |
| `zaehler_neu_aus_fahrten` | 1 | supabase/functions/fahrt/testdaten.ts | – | – |  |
| `zeitzone_melden` | 1 | worker/src/index.ts | – | – |  |
| `zielgruppe_merken` | 1 | web/lib/server.ts | – | – |  |
| `zielgruppe_waehlen` | 1 | web/lib/server.ts | reisen_fragen | – |  |

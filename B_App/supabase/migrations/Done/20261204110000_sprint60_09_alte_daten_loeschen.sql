-- Sprint 60-09 (odluka Kresimira 3. i 4. 12. 2026): brisanje starih podataka igre prije novog oblika dana („Vozi od“) i novih testnih podataka.
-- !!! NEPOVRATNO – pokrenuti tek nakon Kresimirove potvrde popisa (dokument 60, odj. 60-09). !!!
-- Briše: dane, vožnje, odgovore, statistiku i brojače, duele i grupne duele, lige, Erfolge i bodove igrača.
-- Ostaje: računi i profili (auth.users, profiles), Abo i plaćanja (entitlements, paddle_events, erstattungen, fahrscheine …),
--         admin, blokade, sav sadržaj (katalog_*, lern_*, duell_fragen, erfolge/erfolg_familien/erfolg_texte, sponsor_konfig …),
--         odluke moderacije o odgovorima (answer_rules – vrijede po šifri pitanja), postavke.
-- Sve u jednoj transakciji: ako nešto ne uspije, ništa se ne briše.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run.

begin;

-- 4. 12. 2026: DELETE umjesto TRUNCATE – answer_rules.review_id → answer_reviews (on delete set null): odluke moderacije ostaju,
-- samo izgube vezu na obrisani pregled. Redoslijed: ovisne tablice prije glavnih (journeys prije daily_offers).
delete from public.answer_reviews;
delete from public.moderation_events;
delete from public.recalc_jobs;
delete from public.answer_entries;
delete from public.journey_answers;
delete from public.journey_events;
delete from public.fahrt_merkmale;
delete from public.details_geloescht;
delete from public.journeys;
delete from public.answer_daily_stats;
delete from public.daily_summary;
delete from public.fahrt_histogramm;
delete from public.fahrt_favoriten;
delete from public.frage_zaehler;
delete from public.statistik_tag;
delete from public.statistik_start_tag;
delete from public.statistik_fahrzeug_tag;
delete from public.bahnhof_tag;
delete from public.bahnhof_land;
delete from public.aktiv_tag;
delete from public.aktiv_erst;
delete from public.spieler_wissen;
delete from public.wissen_tag_fertig;
delete from public.daily_offer_content;
delete from public.daily_offers;
delete from public.duell_antworten;
delete from public.duell_runden;
delete from public.duell_wertung;
delete from public.duell_gesehen;
delete from public.duell_suche;
delete from public.duelle;
delete from public.gruppen_antworten;
delete from public.gruppen_teilnehmer;
delete from public.gruppen_duelle;
delete from public.liga_direkt_einladungen;
delete from public.liga_mitglieder;
delete from public.einladungen;
delete from public.einladung_fehlversuche;
delete from public.ligen;
delete from public.erfolge_erreicht;
delete from public.erfolg_stufen_erreicht;
delete from public.fortschritt_stand;
delete from public.fortschritt_gezaehlt;
delete from public.fortschritt_tag_fertig;
delete from public.fortschritt_fehler;
delete from public.punkte_buchungen;
delete from public.punkte_monat;
delete from public.punkte_stand;
delete from public.bahnpunkte_tausch;
delete from public.partner_spieler;
delete from public.partner_start;
delete from public.sponsor_klicks;

commit;

-- provjera: sve 0
-- select (select count(*) from journeys) j, (select count(*) from daily_offers) d, (select count(*) from duelle) du, (select count(*) from ligen) l;

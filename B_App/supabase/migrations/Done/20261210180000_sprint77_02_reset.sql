-- Sprint 77-02 (10. 12. 2026, A_Doku/AC_Sprint/Sprint-77/77-02_Reset_baze.md): čista baza.
-- Kresimir 10. 12.: sve od igranja je razvoj – brišu se svi računi osim admina (kontakt@wieweit.com), igranje, plan igre i statistike.
-- Sadržaj (katalog, duel ed_02, Lernen, mreža i kolodvori, tekstovi, postavke, answer_rules, katalog_stufen) ostaje.
-- Brojevi prije: A_Doku/AC_Sprint/_tmp/reset_2026-12-10/prije.json
begin;

-- answer_rules (ostaje) pokazuje na answer_reviews (briše se): ON DELETE SET NULL ne vrijedi za truncate
update public.answer_rules set review_id = null where review_id is not null;
alter table public.answer_rules drop constraint answer_rules_review_id_fkey;

-- B (plan igre i izračuni) + C (igranje) – bez CASCADE: vanjska veza bi prekinula naredbu umjesto da tiho briše
truncate public.tag_trassen, public.tag_pakete, public.daily_offers, public.daily_offer_content, public.daily_offer_gruppe, public.daily_offer_gruppe_content, public.katalog_objave, public.answer_daily_stats, public.answer_reviews, public.answer_entries, public.daily_summary, public.statistik_tag, public.statistik_fahrzeug_tag, public.statistik_start_tag, public.fahrt_histogramm, public.frage_zaehler, public.frage_zaehler_sprache, public.bahnhof_tag, public.aktiv_tag, public.aktiv_erst, public.fortschritt_tag_fertig, public.wissen_tag_fertig, public.details_geloescht, public.recalc_jobs, public.moderation_events, public.testdaten_spieler, public.cron_log, public.admin_protokoll, public.journeys, public.journey_answers, public.journey_events, public.fahrt_merkmale, public.duelle, public.duell_runden, public.duell_antworten, public.duell_wertung, public.duell_gesehen, public.duell_suche, public.ligen, public.liga_mitglieder, public.einladungen, public.liga_direkt_einladungen, public.einladung_fehlversuche, public.blockiert, public.punkte_buchungen, public.punkte_stand, public.punkte_monat, public.fahrscheine, public.fahrschein_buchungen, public.erfolg_stufen_erreicht, public.erfolge_erreicht, public.fortschritt_stand, public.fortschritt_gezaehlt, public.fortschritt_fehler, public.spieler_wissen, public.spieler_sperre, public.partner_spieler, public.partner_start, public.entitlements, public.paddle_events, public.erstattungen, public.bahnpunkte_tausch, public.fahrt_favoriten, public.gruppen_duelle, public.gruppen_teilnehmer, public.gruppen_antworten, public.sponsor_klicks, public.sponsor_buchungen restart identity;
alter table public.answer_rules add constraint answer_rules_review_id_fkey foreign key (review_id) references public.answer_reviews (id) on delete set null;

-- svi računi osim admina (profiles kaskadno; admin profil ostaje)
delete from auth.users where id not in (select user_id from public.admins);

-- noćni poslovi pauzirani do 77-10
select cron.alter_job(jobid, active := false) from cron.job where jobname like 'wieweit-%';

commit;

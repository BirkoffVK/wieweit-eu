-- Sprint 77-03 (10. 12. 2026): funkcije koje nitko ne poziva (kod, druge funkcije, okidači, cron) – popis 77-03_popis.md.
-- Ostaju okidači: handle_new_user (auth.users), rls_auto_enable (event trigger ensure_rls), neue_fahrgast_nr; archiv_offen (RLS: journey_answers, journey_events).
begin;
drop function if exists public.admin_einstellung_setzen(p_schluessel text, p_wert text);
drop function if exists public.admin_fortschritt_neu(p_ab integer, p_anzahl integer);
drop function if exists public.admin_lustig(p_review bigint, p_lustig boolean, p_reason text);
drop function if exists public.admin_pakete_ersetzen(p_spiel text, p_zielgruppe text);
drop function if exists public.admin_pakete_ersetzen(p_spiel text);
drop function if exists public.admin_pakete_erzeugen(p_spiel text, p_zielgruppe text);
drop function if exists public.admin_pakete_erzeugen(p_spiel text);
drop function if exists public.admin_sponsoren(p_von date, p_bis date);
drop function if exists public.admin_statistik_nachholen(p_von date, p_bis date);
drop function if exists public.admin_tage_gruppe_erzeugen(p_spiel text, p_zielgruppe text, p_ab date, p_bis date, p_ersetzen boolean);
drop function if exists public.admin_zielgruppe_izdanja_setzen(p_zielgruppe text, p_izdanja text[]);
drop function if exists public.admin_zielgruppe_stand(p_spiel text);
drop function if exists public.admin_zielgruppen_uebersicht(p_spiel text);
drop function if exists public.complete_rueck(p_owner uuid, p jsonb);
drop function if exists public.duell_skupina_laden(p_zielgruppe text, p_edition text, p_fragen jsonb);
drop function if exists public.entdecker_anzahl(p_owner uuid);
drop function if exists public.fahrscheine_anzahl(p_user uuid);
drop function if exists public.fs_duell_heute(p_user uuid, p_datum date);
drop function if exists public.fs_konfig();
drop function if exists public.fs_trg_journeys();
drop function if exists public.fs_trg_review();
drop function if exists public.hat_recht(p_user uuid, p_key text);
drop function if exists public.statistik_nachholen(p_von date, p_bis date);
drop function if exists public.statistik_tag_berechnen(p_d date);
drop function if exists public.testdaten_trigger(p_an boolean);
commit;

-- Sprint 105-03 (24. 12. 2026): potpun izvoz podataka, brisanje računa bez ostataka, Skretnica i favoriti prelaze na račun, Family „Gast“ s brojem.
-- Smije se pokrenuti više puta. Ne briše nikakve postojeće podatke.

-- 1) Sve što se o igraču čuva, na jednom mjestu: preuzimanje u igri i izvoz u adminu
create or replace function public.spieler_daten(p_user uuid)
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
declare
  v_abos text[] := array(select distinct e.external_subscription_id from public.entitlements e where e.user_id = p_user and e.external_subscription_id is not null);
  -- izjave bez prijave nose samo e-poštu: vrijedi jedino potvrđena adresa računa
  v_email text := (select lower(u.email) from auth.users u where u.id = p_user and u.email_confirmed_at is not null);
begin
  return jsonb_build_object(
    'erstellt', now(),
    'konto', (select jsonb_build_object('id', u.id, 'email', u.email, 'anonym', u.is_anonymous, 'erstellt', u.created_at, 'letzte_anmeldung', u.last_sign_in_at) from auth.users u where u.id = p_user),
    'anmeldung_ueber', coalesce((select jsonb_agg(jsonb_build_object('anbieter', i.provider, 'daten', i.identity_data, 'seit', i.created_at, 'zuletzt', i.last_sign_in_at) order by i.created_at) from auth.identities i where i.user_id = p_user), '[]'::jsonb),
    'sitzungen', coalesce((select jsonb_agg(jsonb_build_object('seit', s.created_at, 'zuletzt', coalesce(s.refreshed_at::timestamptz, s.updated_at), 'browser', s.user_agent, 'ip', s.ip::text) order by s.created_at) from auth.sessions s where s.user_id = p_user), '[]'::jsonb),
    'profil', (select to_jsonb(p) from public.profiles p where p.id = p_user),
    'fahrten', coalesce((select jsonb_agg(to_jsonb(j) - 'owner_id' - 'hin_request_id' - 'rueck_request_id' || jsonb_build_object('datum', o.game_date) order by j.hin_completed_at) from public.journeys j left join public.daily_offers o on o.id = j.daily_offer_id where j.owner_id = p_user), '[]'::jsonb),
    'antworten', coalesce((select jsonb_agg(to_jsonb(a) order by a.journey_id, a.direction, a.position) from public.journey_answers a join public.journeys j on j.id = a.journey_id where j.owner_id = p_user), '[]'::jsonb),
    'vorgeschlagene_antworten', coalesce((select jsonb_agg(jsonb_build_object('text', e.raw_text, 'am', coalesce(e.entered_at, e.created_at), 'fahrt', e.journey_id, 'frage', r.question_id, 'status', r.status, 'antwort', r.canonical) order by e.id) from public.answer_entries e join public.journeys j on j.id = e.journey_id left join public.answer_reviews r on r.id = e.review_id where j.owner_id = p_user), '[]'::jsonb),
    'ereignisse', coalesce((select jsonb_agg(to_jsonb(e) - 'owner_id' order by e.created_at) from public.journey_events e where e.owner_id = p_user), '[]'::jsonb),
    'favoriten', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.created_at) from public.fahrt_favoriten x where x.user_id = p_user), '[]'::jsonb))
  || jsonb_build_object(
    'freundesligen', coalesce((select jsonb_agg(jsonb_build_object('liga', l.name, 'rolle', m.rolle, 'beigetreten', m.beigetreten_at) order by m.beigetreten_at) from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id where m.user_id = p_user), '[]'::jsonb),
    'einladungen', coalesce((select jsonb_agg(jsonb_build_object('art', i.art, 'code', i.code, 'liga', (select l.name from public.ligen l where l.id = i.liga_id), 'erstellt', i.created_at, 'genutzt', i.genutzt, 'aktiv', i.aktiv) order by i.created_at) from public.einladungen i where i.erstellt_von = p_user), '[]'::jsonb),
    'liga_einladungen', coalesce((select jsonb_agg(jsonb_build_object('richtung', case when i.von = p_user then 'gesendet' else 'erhalten' end, 'spieler', public.anzeige_name(case when i.von = p_user then i.an else i.von end), 'liga', (select l.name from public.ligen l where l.id = i.liga_id), 'status', i.status, 'erstellt', i.erstellt) order by i.erstellt) from public.liga_direkt_einladungen i where i.von = p_user or i.an = p_user), '[]'::jsonb),
    'blockiert', coalesce((select jsonb_agg(jsonb_build_object('name', public.anzeige_name(b.blockiert), 'seit', b.erstellt) order by b.erstellt) from public.blockiert b where b.user_id = p_user), '[]'::jsonb),
    'duelle', coalesce((
      select jsonb_agg(jsonb_build_object(
               'gegner', public.anzeige_name(case when d.spieler_a = p_user then d.spieler_b else d.spieler_a end),
               'variante', d.variante, 'art', d.art, 'status', d.status, 'erstellt', d.erstellt, 'beendet', d.beendet,
               'punkte_ich', case when d.spieler_a = p_user then d.punkte_a else d.punkte_b end,
               'punkte_gegner', case when d.spieler_a = p_user then d.punkte_b else d.punkte_a end,
               'wertung_vorher', case when d.spieler_a = p_user then d.elo_a_vorher else d.elo_b_vorher end,
               'wertung_nachher', case when d.spieler_a = p_user then d.elo_a_nachher else d.elo_b_nachher end,
               'antworten', (select coalesce(jsonb_agg(to_jsonb(x) - 'user_id' - 'duell_id' order by x.runde, x.pos), '[]'::jsonb)
                               from public.duell_antworten x where x.duell_id = d.id and x.user_id = p_user),
               'weiche', (select to_jsonb(w) - 'user_id' - 'duell_id' from public.weiche_spiel w where w.duell_id = d.id and w.user_id = p_user),
               'weiche_antworten', (select coalesce(jsonb_agg(to_jsonb(x) - 'user_id' - 'duell_id' order by x.pos), '[]'::jsonb)
                                      from public.weiche_antworten x where x.duell_id = d.id and x.user_id = p_user)
             ) order by d.erstellt)
      from public.duelle d where d.spieler_a = p_user or d.spieler_b = p_user), '[]'::jsonb),
    'duell_wertung', (select to_jsonb(w) - 'user_id' from public.duell_wertung w where w.user_id = p_user),
    'weiche_wertung', (select to_jsonb(w) - 'user_id' from public.weiche_wertung w where w.user_id = p_user),
    'duell_fragen_gesehen', coalesce((select jsonb_agg(jsonb_build_object('frage', x.frage_id, 'am', x.am) order by x.am) from public.duell_gesehen x where x.user_id = p_user), '[]'::jsonb),
    'gruppen_duelle', coalesce((select jsonb_agg(jsonb_build_object('liga', (select l.name from public.ligen l where l.id = g.liga_id), 'herausforderer', public.anzeige_name(g.herausforderer), 'erstellt', g.erstellt, 'beendet', g.beendet, 'ich', to_jsonb(t) - 'user_id' - 'gruppe_id',
             'antworten', (select coalesce(jsonb_agg(to_jsonb(a) - 'user_id' - 'gruppe_id' order by a.pos), '[]'::jsonb) from public.gruppen_antworten a where a.gruppe_id = t.gruppe_id and a.user_id = p_user)) order by g.erstellt) from public.gruppen_teilnehmer t join public.gruppen_duelle g on g.id = t.gruppe_id where t.user_id = p_user), '[]'::jsonb))
  || jsonb_build_object(
    'bahnpunkte', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.am) from public.punkte_buchungen x where x.user_id = p_user), '[]'::jsonb),
    'bahnpunkte_monat', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.monat) from public.punkte_monat x where x.user_id = p_user), '[]'::jsonb),
    'tausch', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.am) from public.bahnpunkte_tausch x where x.user_id = p_user), '[]'::jsonb),
    'erfolge', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.am) from public.erfolg_stufen_erreicht x where x.user_id = p_user), '[]'::jsonb),
    'erfolge_alt', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.am) from public.erfolge_erreicht x where x.user_id = p_user), '[]'::jsonb),
    'statistik', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.spiel) from public.spieler_wissen x where x.user_id = p_user), '[]'::jsonb),
    'fortschritt', coalesce((select jsonb_agg(jsonb_build_object('spiel', x.spiel, 'werte', x.werte, 'aktualisiert', x.aktualisiert) order by x.spiel) from public.fortschritt_stand x where x.user_id = p_user), '[]'::jsonb),
    'fahrscheine', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.erstellt) from public.fahrscheine x where x.user_id = p_user), '[]'::jsonb),
    'fahrschein_buchungen', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.am) from public.fahrschein_buchungen x where x.user_id = p_user), '[]'::jsonb))
  || jsonb_build_object(
    'spieltage', coalesce((select jsonb_agg(jsonb_build_object('datum', x.datum, 'spiel', x.spiel) order by x.datum) from public.aktiv_tag x where x.user_id = p_user), '[]'::jsonb),
    'spiel_begonnen', coalesce((select jsonb_agg(jsonb_build_object('datum', x.datum, 'spiel', x.spiel) order by x.datum) from public.aktiv_erst x where x.user_id = p_user), '[]'::jsonb),
    'erster_start_am_tag', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.datum) from public.partner_start x where x.user_id = p_user), '[]'::jsonb),
    'sponsoren_gezaehlt', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.erst) from public.partner_spieler x where x.user_id = p_user), '[]'::jsonb),
    'familie', public.familie_info(p_user),
    'rechte', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.created_at) from public.entitlements x where x.user_id = p_user), '[]'::jsonb),
    'zahlungen', coalesce((select jsonb_agg(to_jsonb(z) order by z.am) from public.paddle_zahlungen z where z.subscription_id = any (v_abos)), '[]'::jsonb),
    'zahlungen_erstattet', coalesce((select jsonb_agg(to_jsonb(z) order by z.am) from public.paddle_anpassungen z where z.subscription_id = any (v_abos)), '[]'::jsonb),
    'erstattungen', coalesce((select jsonb_agg(to_jsonb(r) - 'erledigt_von' - 'notiz' order by r.am) from public.erstattungen r where r.paddle_abo = any (v_abos)), '[]'::jsonb),
    'kuendigung_widerruf', coalesce((select jsonb_agg(to_jsonb(v) - 'erledigt_von' - 'notiz' - 'abos' order by v.am) from public.vertrag_erklaerungen v where v.paddle_abo = any (v_abos) or lower(v.email) = v_email), '[]'::jsonb),
    'sperre', (select jsonb_build_object('stufe', s.stufe, 'grund', s.grund, 'seit', s.seit, 'bis', s.bis) from public.spieler_sperre s where s.user_id = p_user),
    'massnahmen', coalesce((select jsonb_agg(jsonb_build_object('am', a.am, 'aktion', a.aktion) order by a.am) from public.admin_protokoll a where a.ziel_user = p_user), '[]'::jsonb));
end;
$function$;
revoke all on function public.spieler_daten(uuid) from public, anon, authenticated;

create or replace function public.daten_export()
 returns jsonb
 language sql
 stable security definer
 set search_path to ''
as $function$ select case when (select auth.uid()) is not null then public.spieler_daten((select auth.uid())) end $function$;
revoke all on function public.daten_export() from public, anon;
grant execute on function public.daten_export() to authenticated;

CREATE OR REPLACE FUNCTION public.admin_spieler_export(p_user uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.profiles p where p.id = p_user) then raise exception 'admin:unbekannt'; end if;

  -- 105-03: isti sadržaj kao preuzimanje u igri; ovdje još interna bilješka uz ograničenje
  v := public.spieler_daten(p_user)
       || jsonb_build_object('sperre', (select to_jsonb(s) - 'user_id' - 'admin_id' from public.spieler_sperre s where s.user_id = p_user));

  perform public.admin_protokoll_schreiben('export', p_user, public.anzeige_name(p_user), '{}'::jsonb);
  return v;
end;
$function$;

-- 2) Brisanje računa: Skretnica je dosad ostajala jer tablice nisu bile vezane na profil
do $do$
declare t text;
begin
  foreach t in array array['weiche_spiel', 'weiche_antworten', 'weiche_wertung'] loop
    if not exists (select 1 from pg_constraint where conname = t || '_user_id_fkey' and conrelid = ('public.' || t)::regclass) then
      execute format('alter table public.%I add constraint %I foreign key (user_id) references public.profiles(id) on delete cascade', t, t || '_user_id_fkey');
    end if;
  end loop;
end
$do$;

-- vrijedi za svaki put brisanja (igrač sam, admin, kasnije rok za goste)
create or replace function public.profil_vor_loeschen()
 returns trigger
 language plpgsql
 security definer
 set search_path to ''
as $function$
begin
  -- dueli u tijeku istječu odmah: suparnik ne čeka i dobiva svoju voznu kartu natrag (na potezu je onaj tko odlazi)
  update public.duelle set am_zug = old.id
   where (spieler_a = old.id or spieler_b = old.id) and status in ('angefragt', 'angebot', 'offen', 'laeuft');
  update public.duelle set status = 'abgelaufen', am_zug = null, beendet = now()
   where (spieler_a = old.id or spieler_b = old.id) and status in ('angefragt', 'angebot', 'offen', 'laeuft');
  update public.duell_runden set gewaehlt_von = null where gewaehlt_von = old.id;
  -- dnevnik ostaje bez osobnih podataka (kada, tko, koja radnja)
  update public.admin_protokoll a set ziel_user = null, ziel = 'gelöscht', daten = a.daten - 'alt' - 'neu' where a.ziel_user = old.id;
  delete from public.fortschritt_fehler where user_id = old.id;
  delete from public.einladung_fehlversuche where user_id = old.id;
  return old;
end;
$function$;
revoke all on function public.profil_vor_loeschen() from public, anon, authenticated;
drop trigger if exists profil_vor_loeschen on public.profiles;
create trigger profil_vor_loeschen before delete on public.profiles for each row execute function public.profil_vor_loeschen();

-- 3) Gost se prijavi na postojeći račun
CREATE OR REPLACE FUNCTION public.duell_merge(p_alt uuid, p_neu uuid)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  n integer;
begin
  if p_alt is null or p_neu is null or p_alt = p_neu then return 0; end if;
  -- duel između starog i novog identiteta (isti igrač) nema smisla → prekinut
  update public.duelle set status = 'abgebrochen', am_zug = null, beendet = now()
   where status in ('angefragt', 'angebot', 'offen', 'laeuft')
     and ((spieler_a = p_alt and spieler_b = p_neu) or (spieler_a = p_neu and spieler_b = p_alt));
  -- isti protivnik aktivan na oba identiteta (u paru smije biti samo jedan aktivan duel) → stari se prekida
  update public.duelle d set status = 'abgebrochen', am_zug = null, beendet = now()
   where d.status in ('angefragt', 'angebot', 'laeuft') and (d.spieler_a = p_alt or d.spieler_b = p_alt)
     and exists (select 1 from public.duelle x
                  where x.status in ('angefragt', 'angebot', 'laeuft') and (x.spieler_a = p_neu or x.spieler_b = p_neu)
                    and public.duell_gegner(x, p_neu) = public.duell_gegner(d, p_alt));
  update public.duelle set spieler_a = p_neu where spieler_a = p_alt;
  get diagnostics n = row_count;
  update public.duelle set spieler_b = p_neu where spieler_b = p_alt;
  update public.duelle set am_zug = p_neu where am_zug = p_alt;
  update public.duell_runden set gewaehlt_von = p_neu where gewaehlt_von = p_alt;
  update public.duell_antworten set user_id = p_neu where user_id = p_alt;
  insert into public.duell_gesehen (user_id, frage_id, am)
    select p_neu, frage_id, am from public.duell_gesehen where user_id = p_alt
    on conflict (user_id, frage_id) do update set am = greatest(public.duell_gesehen.am, excluded.am);
  delete from public.duell_gesehen where user_id = p_alt;
  -- rang: ako račun još nema rang, preuzima rang gosta; inače ostaje rang računa
  if not exists (select 1 from public.duell_wertung where user_id = p_neu) then
    update public.duell_wertung set user_id = p_neu where user_id = p_alt;
  else
    delete from public.duell_wertung where user_id = p_alt;
  end if;
  -- 105-03: Skretnica (igra, odgovori, rang) – isto pravilo kao klasični duel
  update public.weiche_spiel w set user_id = p_neu
   where w.user_id = p_alt and not exists (select 1 from public.weiche_spiel x where x.duell_id = w.duell_id and x.user_id = p_neu);
  update public.weiche_antworten w set user_id = p_neu
   where w.user_id = p_alt and not exists (select 1 from public.weiche_antworten x where x.duell_id = w.duell_id and x.user_id = p_neu and x.pos = w.pos);
  delete from public.weiche_spiel where user_id = p_alt;
  delete from public.weiche_antworten where user_id = p_alt;
  if not exists (select 1 from public.weiche_wertung where user_id = p_neu) then
    update public.weiche_wertung set user_id = p_neu where user_id = p_alt;
  else
    delete from public.weiche_wertung where user_id = p_alt;
  end if;
  -- Sprint 19c (nakon duela): izravne pozivnice u Freundesligu idu na račun
  update public.liga_direkt_einladungen set an = p_neu
   where an = p_alt and not exists (select 1 from public.liga_direkt_einladungen x where x.liga_id = liga_direkt_einladungen.liga_id and x.an = p_neu and x.status = 'offen');
  update public.liga_direkt_einladungen set von = p_neu where von = p_alt;
  delete from public.liga_direkt_einladungen where an = p_alt;
  return n;
end;
$function$;

CREATE OR REPLACE FUNCTION public.ligen_merge(p_alt uuid, p_neu uuid)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  n integer;
begin
  update public.ligen set besitzer = p_neu where besitzer = p_alt;
  update public.liga_mitglieder m set user_id = p_neu
  where m.user_id = p_alt
    and not exists (select 1 from public.liga_mitglieder x where x.liga_id = m.liga_id and x.user_id = p_neu);
  get diagnostics n = row_count;
  update public.liga_mitglieder set rolle = 'mitglied' where user_id = p_alt;
  delete from public.liga_mitglieder where user_id = p_alt;
  update public.liga_mitglieder x set rolle = 'besitzer'
  where x.user_id = p_neu and exists (select 1 from public.ligen l where l.id = x.liga_id and l.besitzer = p_neu);
  insert into public.blockiert (user_id, blockiert, erstellt)
    select p_neu, b.blockiert, b.erstellt from public.blockiert b where b.user_id = p_alt and b.blockiert <> p_neu
    on conflict do nothing;
  insert into public.blockiert (user_id, blockiert, erstellt)
    select b.user_id, p_neu, b.erstellt from public.blockiert b where b.blockiert = p_alt and b.user_id <> p_neu
    on conflict do nothing;
  delete from public.blockiert where user_id = p_alt or blockiert = p_alt;
  -- 105-03: favoriti (srce uz vožnju) idu na račun
  insert into public.fahrt_favoriten (user_id, spiel, d, created_at)
    select p_neu, f.spiel, f.d, f.created_at from public.fahrt_favoriten f where f.user_id = p_alt
    on conflict do nothing;
  delete from public.fahrt_favoriten where user_id = p_alt;
  perform public.duell_merge(p_alt, p_neu);
  perform public.gruppe_merge(p_alt, p_neu);   -- Sprint 37-05
  return n;
end;
$function$;

-- 4) Family: bez nadimka „Gast“ s brojem, kao svugdje drugdje
CREATE OR REPLACE FUNCTION public.familie_info(p_user uuid)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select jsonb_build_object(
    'id', f.id,
    'ja_platitelj', f.platitelj is not distinct from p_user,
    'kod', case when f.platitelj = p_user then f.kod end,
    'platitelj', public.anzeige_name(f.platitelj),
    'aktiv', public.familie_aktivna(f.id),
    'plan', e.plan, 'bis', e.ends_at, 'gekuendigt_zum', e.cancel_at, 'status', e.status,
    'max', 4,
    'clanovi', coalesce((select jsonb_agg(jsonb_build_object('nr', c.nr, 'ime', public.anzeige_name(c.user_id), 'platitelj', c.user_id = f.platitelj, 'ja', c.user_id = p_user) order by c.seit)
                           from public.familie_clanovi c where c.familie = f.id), '[]'::jsonb))
  from public.familie_clanovi me
  join public.familien f on f.id = me.familie
  left join public.entitlements e on e.id = f.pretplata
  where me.user_id = p_user;
$function$;

CREATE OR REPLACE FUNCTION public.familie_einladung_info(p_kod text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select coalesce((
    select jsonb_build_object(
      'platitelj', public.anzeige_name(f.platitelj),
      'clanova', (select count(*) from public.familie_clanovi c where c.familie = f.id),
      'max', 4,
      'aktiv', public.familie_aktivna(f.id),
      'vec_clan', exists (select 1 from public.familie_clanovi c where c.familie = f.id and c.user_id = (select auth.uid())),
      'druga', exists (select 1 from public.familie_clanovi c where c.familie <> f.id and c.user_id = (select auth.uid())))
    from public.familien f where f.kod = upper(btrim(p_kod))), jsonb_build_object('fehler', 'familie:kod'));
$function$;

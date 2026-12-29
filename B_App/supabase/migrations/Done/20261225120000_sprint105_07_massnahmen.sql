-- Sprint 105-07 (25. 12. 2026): igrač saznaje za svaku mjeru – uklonjen nadimak, preimenovana liga, ograničenje (i gost).
-- Uvjeti, točka 5: „U igri ti javljamo što smo učinili, zašto i na koliko dugo.“ Smije se pokrenuti više puta; postojeći podaci se ne mijenjaju.
begin;

create table if not exists public.massnahmen (
  id bigint generated always as identity primary key,
  user_id uuid not null references public.profiles(id) on delete cascade,
  art text not null check (art in ('spitzname', 'liga')),
  alt text not null,
  neu text,
  am timestamptz not null default now(),
  gelesen_am timestamptz
);
create index if not exists massnahmen_user_idx on public.massnahmen (user_id);
alter table public.massnahmen enable row level security;   -- bez pravila: samo preko funkcija
revoke all on table public.massnahmen from public, anon, authenticated;

-- ograničenje vidi i gost (do sada samo prijavljeni)
create or replace function public.meine_sperre()
 returns jsonb language sql stable security definer set search_path to ''
as $function$
  select jsonb_build_object('stufe', s.stufe, 'grund', s.grund, 'bis', s.bis)
    from public.spieler_sperre s
   where s.user_id = (select auth.uid())
     and (s.bis is null or s.bis > now());
$function$;

-- jedan poziv za sve: ograničenje i nepročitane mjere
create or replace function public.meine_massnahmen()
 returns jsonb language sql stable security definer set search_path to ''
as $function$
  select jsonb_build_object(
    'sperre', public.meine_sperre(),
    'neu', coalesce((select jsonb_agg(jsonb_build_object('id', m.id, 'art', m.art, 'alt', m.alt, 'neu', m.neu) order by m.id)
                       from public.massnahmen m where m.user_id = (select auth.uid()) and m.gelesen_am is null), '[]'::jsonb));
$function$;

create or replace function public.massnahmen_gelesen(p_ids bigint[])
 returns void language sql security definer set search_path to ''
as $function$
  update public.massnahmen set gelesen_am = now()
   where user_id = (select auth.uid()) and id = any (p_ids) and gelesen_am is null;
$function$;

revoke all on function public.meine_massnahmen(), public.massnahmen_gelesen(bigint[]) from public, anon, authenticated;
grant execute on function public.meine_massnahmen(), public.massnahmen_gelesen(bigint[]) to authenticated;

create or replace function public.admin_spitzname_entfernen(p_user uuid, p_notiz text)
 returns jsonb language plpgsql security definer set search_path to ''
as $function$
declare
  v_alt text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select p.spitzname into v_alt from public.profiles p where p.id = p_user for update;
  if not found then raise exception 'admin:unbekannt'; end if;
  if v_alt is null then raise exception 'admin:kein_name'; end if;

  update public.profiles set spitzname = null where id = p_user;
  insert into public.massnahmen (user_id, art, alt) values (p_user, 'spitzname', v_alt);   -- 105-07: poruka igraču
  perform public.admin_protokoll_schreiben('spitzname_entfernt', p_user, v_alt,
    jsonb_build_object('alt', v_alt, 'neu', public.anzeige_name(p_user), 'notiz', nullif(btrim(coalesce(p_notiz, '')), '')));
  return jsonb_build_object('alt', v_alt, 'neu', public.anzeige_name(p_user));
end;
$function$;

create or replace function public.admin_liga_umbenennen(p_liga uuid, p_name text, p_notiz text)
 returns jsonb language plpgsql security definer set search_path to ''
as $function$
declare
  v_alt text;
  v_neu text := btrim(coalesce(p_name, ''));
  v_besitzer uuid;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if char_length(v_neu) < 3 or char_length(v_neu) > 40 then raise exception 'admin:name'; end if;
  select l.name, l.besitzer into v_alt, v_besitzer from public.ligen l where l.id = p_liga for update;
  if not found then raise exception 'admin:unbekannt'; end if;

  update public.ligen set name = v_neu where id = p_liga;
  if v_besitzer is not null and v_neu <> v_alt then   -- 105-07: poruka organizatoru
    insert into public.massnahmen (user_id, art, alt, neu) values (v_besitzer, 'liga', v_alt, v_neu);
  end if;
  perform public.admin_protokoll_schreiben('liga_umbenannt', v_besitzer, v_alt,
    jsonb_build_object('liga', p_liga, 'alt', v_alt, 'neu', v_neu, 'notiz', nullif(btrim(coalesce(p_notiz, '')), '')));
  return jsonb_build_object('alt', v_alt, 'neu', v_neu);
end;
$function$;

-- gost → račun
create or replace function public.recht_merge(p_alt uuid, p_neu uuid)
returns void
language sql security definer set search_path = '' as $$
  insert into public.recht_bestaetigung (user_id, art, verzija, jezik, am)
    select p_neu, b.art, b.verzija, b.jezik, b.am from public.recht_bestaetigung b
     where b.user_id = p_alt and not (b.art in ('zustimmung', 'ablehnung') and exists (
             select 1 from public.recht_bestaetigung x where x.user_id = p_neu and x.verzija = b.verzija and x.art in ('zustimmung', 'ablehnung')))
    on conflict do nothing;
  delete from public.recht_bestaetigung where user_id = p_alt;
  update public.massnahmen set user_id = p_neu where user_id = p_alt;   -- 105-07
$$;

-- izvoz podataka
CREATE OR REPLACE FUNCTION public.spieler_daten(p_user uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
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
    'lernen', coalesce((select jsonb_agg(jsonb_build_object('sprache', x.sprache, 'stand', x.stand, 'geraete', x.geraete, 'aktualisiert', x.aktualisiert) order by x.sprache) from public.lern_fortschritt x where x.user_id = p_user), '[]'::jsonb),
    'bedingungen_und_alter', coalesce((select jsonb_agg(jsonb_build_object('art', x.art, 'version', nullif(x.verzija, 0), 'sprache', x.jezik, 'am', x.am) order by x.am) from public.recht_bestaetigung x where x.user_id = p_user), '[]'::jsonb),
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
    'mitteilungen', coalesce((select jsonb_agg(jsonb_build_object('art', x.art, 'alt', x.alt, 'neu', x.neu, 'am', x.am, 'gelesen', x.gelesen_am) order by x.am) from public.massnahmen x where x.user_id = p_user), '[]'::jsonb),
    'massnahmen', coalesce((select jsonb_agg(jsonb_build_object('am', a.am, 'aktion', a.aktion) order by a.am) from public.admin_protokoll a where a.ziel_user = p_user), '[]'::jsonb));
end;
$function$;

-- rok brisanja: 12 mjeseci, s ograničenjima (105-05; i dalje isključeno)
create or replace function public.loeschfrist_liste(p_art text)
 returns table (tabelle text, id text, gruppe text, name text, ende timestamptz)
 language plpgsql stable security definer set search_path to ''
as $function$
begin
  if p_art = 'gast' then
    return query
      select 'profiles'::text, u.id::text, u.id::text, coalesce(public.anzeige_name(u.id), '–'), public.gast_letzte_nutzung(u.id)
        from auth.users u
       where u.is_anonymous
         and not exists (select 1 from public.admins a where a.user_id = u.id)
         and not exists (select 1 from public.entitlements e where e.user_id = u.id and e.source = 'abo' and e.status in ('active', 'grace') and e.ends_at > now());
  elsif p_art = 'sperre' then
    return query
      select 'spieler_sperre'::text, s.user_id::text, s.user_id::text, coalesce(public.anzeige_name(s.user_id), '–'), s.bis
        from public.spieler_sperre s where s.bis is not null
      union all
      -- zapis u dnevniku: vrijedi do sljedeće radnje istom igraču, inače do kraja ograničenja; trajno ograničenje koje još stoji nema kraj
      select 'admin_protokoll', a.id::text, coalesce(a.ziel_user::text, 'p' || a.id), coalesce(public.anzeige_name(a.ziel_user), a.ziel, '–'),
             coalesce((select max(s.bis) from public.spieler_sperre s where s.user_id = a.ziel_user),
                      (select min(n.am) from public.admin_protokoll n
                        where n.ziel_user = a.ziel_user and n.aktion in ('sperre', 'sperre_aufgehoben') and n.id > a.id),
                      (a.daten ->> 'bis')::timestamptz, a.am)
        from public.admin_protokoll a
       where a.aktion in ('sperre', 'sperre_aufgehoben')
         and not exists (select 1 from public.spieler_sperre s where s.user_id = a.ziel_user and s.bis is null)
      union all
      -- 105-07: uklonjen nadimak ili naziv lige (poruka igraču i zapis u dnevniku) – bez trajanja, rok teče od dana mjere
      select 'massnahmen', m.id::text, 'm' || m.id, coalesce(public.anzeige_name(m.user_id), '–'), m.am from public.massnahmen m
      union all
      select 'admin_protokoll', a.id::text, 'p' || a.id, coalesce(public.anzeige_name(a.ziel_user), '–'), a.am
        from public.admin_protokoll a where a.aktion in ('spitzname_entfernt', 'liga_umbenannt');
  elsif p_art = 'zahlung' then
    return query
      with roh as (
        select 'paddle_zahlungen'::text t, z.transaction_id i, z.subscription_id s, public.abo_ende(z.subscription_id) e, greatest(z.bis, z.am) am
          from public.paddle_zahlungen z
        union all
        select 'paddle_anpassungen', x.adjustment_id, x.subscription_id, public.abo_ende(x.subscription_id), x.am from public.paddle_anpassungen x
        union all
        select 'erstattungen', r.id::text, r.paddle_abo, coalesce(public.abo_ende(r.paddle_abo), r.periode_bis), r.am
          from public.erstattungen r where r.status <> 'offen'
        union all
        select 'vertrag_erklaerungen', v.id::text, v.paddle_abo,
               coalesce((select max(public.abo_ende(b.s)) from (select v.paddle_abo s union select jsonb_array_elements_text(
                           case when jsonb_typeof(v.abos) = 'array' then v.abos else '[]'::jsonb end)) b), v.ende), v.am
          from public.vertrag_erklaerungen v where v.status <> 'offen'
        union all
        select 'paddle_events', p.event_id, p.subscription_id, public.abo_ende(p.subscription_id), p.occurred_at from public.paddle_events p
      )
      select roh.t, roh.i, coalesce(roh.s, roh.t || ':' || roh.i),
             coalesce((select public.anzeige_name(n.user_id) from public.entitlements n where n.external_subscription_id = roh.s limit 1), '–'),
             coalesce(roh.e, roh.am)
        from roh;
  end if;
end;
$function$;

create or replace function public.loeschfristen_lauf(p_max integer default 50)
 returns integer
 language plpgsql security definer set search_path to ''
as $function$
declare
  f public.loesch_fristen;
  r record;
  v_max integer := least(greatest(coalesce(p_max, 0), 0), 500);
  v_n integer;
  v_weg integer;
  v_fehler integer;
  v_summe integer := 0;
  v_grenze timestamptz;
begin
  if not pg_try_advisory_xact_lock(hashtext('loeschfristen_lauf')) then return 0; end if;
  for f in select * from public.loesch_fristen where aktiv and fertig_am is distinct from (now() at time zone 'UTC')::date order by art loop
    v_n := 0;
    v_fehler := 0;
    if f.art = 'gast' then
      v_grenze := now() - make_interval(months => f.wert);
      for r in
        select u.id from auth.users u
         where u.is_anonymous and u.created_at < v_grenze and (u.last_sign_in_at is null or u.last_sign_in_at < v_grenze)
           and not exists (select 1 from public.admins a where a.user_id = u.id)
           and not exists (select 1 from public.entitlements e where e.user_id = u.id and e.source = 'abo' and e.status in ('active', 'grace') and e.ends_at > now())
           and public.gast_letzte_nutzung(u.id) < v_grenze
      loop
        exit when v_n >= v_max or v_fehler >= 20;
        begin
          -- ponovna provjera u trenutku brisanja: gost se mogao vratiti ili prijaviti
          delete from auth.users u where u.id = r.id and u.is_anonymous and public.gast_letzte_nutzung(u.id) < v_grenze;   -- kaskadno sve igračevo
          get diagnostics v_weg = row_count;
          v_n := v_n + v_weg;
        exception when others then
          v_fehler := v_fehler + 1;
          perform public.fs_fehler(null, 'loeschfrist', 'gast: ' || sqlerrm);
        end;
      end loop;
    else
      begin
        -- cijela pretplata zajedno, Paddleove obavijesti zadnje: iz njih se čita kraj pretplate
        for r in
          select l.tabelle, l.id from public.loeschfrist_liste(f.art) l
           where public.loeschfrist_tag(f.art, l.ende, f.wert) <= now()
           order by l.gruppe, l.tabelle in ('paddle_events', 'spieler_sperre'), l.id
           limit v_max * 10
        loop
          case r.tabelle
            when 'spieler_sperre' then delete from public.spieler_sperre s where s.user_id = r.id::uuid and s.bis < now();
            when 'admin_protokoll' then delete from public.admin_protokoll a where a.id = r.id::bigint;
            when 'massnahmen' then delete from public.massnahmen m where m.id = r.id::bigint;
            when 'paddle_zahlungen' then delete from public.paddle_zahlungen z where z.transaction_id = r.id;
            when 'paddle_anpassungen' then delete from public.paddle_anpassungen x where x.adjustment_id = r.id;
            when 'erstattungen' then delete from public.erstattungen e where e.id = r.id::bigint;
            when 'vertrag_erklaerungen' then delete from public.vertrag_erklaerungen v where v.id = r.id::bigint;
            when 'paddle_events' then delete from public.paddle_events p where p.event_id = r.id;
          end case;
          get diagnostics v_weg = row_count;
          v_n := v_n + v_weg;
        end loop;
      exception when others then
        v_n := 0;
        perform public.fs_fehler(null, 'loeschfrist', f.art || ': ' || sqlerrm);
      end;
    end if;
    update public.loesch_fristen set
      letzte_anzahl = case when letzter_lauf >= date_trunc('day', now(), 'UTC') then letzte_anzahl else 0 end + v_n,
      letzter_lauf = now(), gesamt = gesamt + v_n,
      fertig_am = case when v_n < v_max then (now() at time zone 'UTC')::date end
     where art = f.art;
    v_summe := v_summe + v_n;
  end loop;
  return v_summe;
end;
$function$;
commit;

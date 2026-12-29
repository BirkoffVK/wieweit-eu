-- Sprint 105-04 (24. 12. 2026): napredak u Učenju na računu (i gost ima svoj ID). Jedan upis po vožnji, samo promijenjene riječi.
-- Smije se pokrenuti više puta. Ne mijenja postojeće podatke.
-- Spajanje: riječ i broj – vrijedi zapis s više odgovora (jednako → viši stupanj); pečat i položaj vlaka – veći;
-- dani i broj vožnji – svaki uređaj ima svoj ukupni broj, zbraja se tek pri čitanju, pa se isti upis poslan dvaput ne broji dvaput.

create table if not exists public.lern_fortschritt (
  user_id uuid not null references public.profiles(id) on delete cascade,
  sprache text not null,
  v integer not null default 0,
  stand jsonb not null default '{}'::jsonb,     -- w (riječi), z (brojevi), k (pečati), zug (položaj vlaka)
  geraete jsonb not null default '{}'::jsonb,   -- oznaka uređaja → { tage, fahrten }
  aktualisiert timestamptz not null default now(),
  primary key (user_id, sprache)
);
alter table public.lern_fortschritt enable row level security;   -- bez pravila: samo preko lern_sync
revoke all on table public.lern_fortschritt from public, anon, authenticated;

-- brojčani objekti { ključ: broj }: veći broj
create or replace function public.lern_max(a jsonb, b jsonb)
 returns jsonb language sql immutable set search_path to ''
as $function$
  select coalesce(a, '{}'::jsonb) || coalesce((
    select jsonb_object_agg(e.key, e.value) from jsonb_each(coalesce(b, '{}'::jsonb)) e
     where not coalesce(a, '{}'::jsonb) ? e.key or (e.value)::numeric > (a -> e.key)::numeric), '{}'::jsonb)
$function$;

-- riječi { k, f, r, x } i brojevi { r, x }: više odgovora
create or replace function public.lern_mehr(a jsonb, b jsonb)
 returns jsonb language sql immutable set search_path to ''
as $function$
  select coalesce(a, '{}'::jsonb) || coalesce((
    select jsonb_object_agg(e.key, e.value) from jsonb_each(coalesce(b, '{}'::jsonb)) e
      left join lateral (select a -> e.key as alt) o on true
     where o.alt is null
        or (e.value ->> 'r')::int + (e.value ->> 'x')::int > (o.alt ->> 'r')::int + (o.alt ->> 'x')::int
        or ((e.value ->> 'r')::int + (e.value ->> 'x')::int = (o.alt ->> 'r')::int + (o.alt ->> 'x')::int
            and coalesce((e.value ->> 'k')::int, 0) > coalesce((o.alt ->> 'k')::int, 0))), '{}'::jsonb)
$function$;

create or replace function public.lern_stand_spojiti(a jsonb, b jsonb)
 returns jsonb language sql immutable set search_path to ''
as $function$
  select jsonb_build_object('w', public.lern_mehr(a -> 'w', b -> 'w'), 'z', public.lern_mehr(a -> 'z', b -> 'z'),
                            'k', public.lern_max(a -> 'k', b -> 'k'), 'zug', public.lern_max(a -> 'zug', b -> 'zug'))
$function$;

create or replace function public.lern_geraete_spojiti(a jsonb, b jsonb)
 returns jsonb language sql immutable set search_path to ''
as $function$
  select coalesce(a, '{}'::jsonb) || coalesce((
    select jsonb_object_agg(e.key, jsonb_build_object('tage', public.lern_max(a -> e.key -> 'tage', e.value -> 'tage'),
             'fahrten', greatest(coalesce((a -> e.key ->> 'fahrten')::int, 0), coalesce((e.value ->> 'fahrten')::int, 0))))
      from jsonb_each(coalesce(b, '{}'::jsonb)) e), '{}'::jsonb)
$function$;

-- što dolazi iz preglednika: samo očekivana polja i razumni brojevi, ostalo se preskače
create or replace function public.lern_brojevi(a jsonb, p_kljuc text, p_max integer)
 returns jsonb language sql immutable set search_path to ''
as $function$
  select coalesce(jsonb_object_agg(e.key, least(p_max, greatest(0, floor((e.value)::numeric)))::int), '{}'::jsonb)
    from jsonb_each(case when jsonb_typeof(a) = 'object' then a else '{}'::jsonb end) e
   where case when jsonb_typeof(e.value) = 'number' then e.key ~ p_kljuc else false end
$function$;

create or replace function public.lern_cisto(p jsonb)
 returns jsonb language sql immutable set search_path to ''
as $function$
  select jsonb_build_object(
    'w', (select coalesce(jsonb_object_agg(e.key, jsonb_build_object('k', least(5, greatest(0, (e.value ->> 'k')::numeric))::int, 'f', e.value ->> 'f',
                   'r', least(100000, greatest(0, (e.value ->> 'r')::numeric))::int, 'x', least(100000, greatest(0, (e.value ->> 'x')::numeric))::int)), '{}'::jsonb)
            from jsonb_each(case when jsonb_typeof(p -> 'w') = 'object' then p -> 'w' else '{}'::jsonb end) e
           where case when jsonb_typeof(e.value -> 'k') = 'number' and jsonb_typeof(e.value -> 'r') = 'number' and jsonb_typeof(e.value -> 'x') = 'number'
                      then length(e.key) <= 80 and e.value ->> 'f' ~ '^\d{4}-\d{2}-\d{2}$' else false end),
    'z', (select coalesce(jsonb_object_agg(e.key, jsonb_build_object('r', least(100000, greatest(0, (e.value ->> 'r')::numeric))::int,
                   'x', least(100000, greatest(0, (e.value ->> 'x')::numeric))::int)), '{}'::jsonb)
            from jsonb_each(case when jsonb_typeof(p -> 'z') = 'object' then p -> 'z' else '{}'::jsonb end) e
           where case when jsonb_typeof(e.value -> 'r') = 'number' and jsonb_typeof(e.value -> 'x') = 'number' then length(e.key) <= 80 else false end),
    'k', public.lern_brojevi(p -> 'k', '^.{1,80}$', 100),
    'zug', public.lern_brojevi(p -> 'zug', '^.{1,80}$', 10000))
$function$;

-- p_daten null = samo čitanje. Cijelo stanje vraća se samo kad ga je promijenio netko drugi (drugi uređaj, spajanje računa).
create or replace function public.lern_sync(p_sprache text, p_geraet text, p_v integer, p_daten jsonb default null)
 returns jsonb
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_uid uuid := (select auth.uid());
  r public.lern_fortschritt;
  v_alt integer;
begin
  if v_uid is null then raise exception 'lernen:anmeldung' using errcode = 'P0001'; end if;
  if p_daten is not null then
    if p_geraet is null or p_geraet !~ '^[a-z0-9-]{8,40}$' or length(p_daten::text) > 1500000
       or not exists (select 1 from public.jezici j where j.kod = p_sprache) then
      raise exception 'lernen:daten' using errcode = 'P0001';
    end if;
    insert into public.lern_fortschritt (user_id, sprache) values (v_uid, p_sprache) on conflict do nothing;
  end if;
  select * into r from public.lern_fortschritt x where x.user_id = v_uid and x.sprache = p_sprache for update;
  if not found then return jsonb_build_object('v', 0); end if;
  v_alt := r.v;
  if p_daten is not null then
    r.stand := public.lern_stand_spojiti(r.stand, public.lern_cisto(p_daten));
    r.geraete := public.lern_geraete_spojiti(r.geraete, jsonb_build_object(p_geraet, jsonb_build_object(
      'tage', public.lern_brojevi(p_daten -> 'tage', '^\d{4}-\d{2}-\d{2}$', 100000),
      'fahrten', case when jsonb_typeof(p_daten -> 'fahrten') = 'number' then least(1000000, greatest(0, (p_daten ->> 'fahrten')::numeric))::int else 0 end)));
    r.v := r.v + 1;
    update public.lern_fortschritt x set stand = r.stand, geraete = r.geraete, v = r.v, aktualisiert = now()
     where x.user_id = v_uid and x.sprache = p_sprache;
  end if;
  if v_alt = coalesce(p_v, 0) then return jsonb_build_object('v', r.v); end if;
  return jsonb_build_object('v', r.v, 'stand', r.stand || jsonb_build_object(
    'tage', (select coalesce(jsonb_object_agg(q.tag, q.n), '{}'::jsonb)
               from (select t.key as tag, sum((t.value)::int) as n from jsonb_each(r.geraete) g, jsonb_each(g.value -> 'tage') t group by t.key) q),
    'fahrten', (select coalesce(sum((g.value ->> 'fahrten')::int), 0) from jsonb_each(r.geraete) g)));
end;
$function$;

-- gost se prijavi na postojeći račun: isto pravilo; uređaji se samo dodaju
create or replace function public.lern_merge(p_alt uuid, p_neu uuid)
 returns void
 language plpgsql
 security definer
 set search_path to ''
as $function$
begin
  if p_alt is null or p_neu is null or p_alt = p_neu then return; end if;
  insert into public.lern_fortschritt as n (user_id, sprache, v, stand, geraete, aktualisiert)
    select p_neu, a.sprache, a.v + 1, a.stand, a.geraete, now() from public.lern_fortschritt a where a.user_id = p_alt
    on conflict (user_id, sprache) do update
      set stand = public.lern_stand_spojiti(n.stand, excluded.stand), geraete = public.lern_geraete_spojiti(n.geraete, excluded.geraete),
          v = greatest(n.v, excluded.v) + 1, aktualisiert = now();
  delete from public.lern_fortschritt where user_id = p_alt;
end;
$function$;

revoke all on function public.lern_max(jsonb, jsonb), public.lern_mehr(jsonb, jsonb), public.lern_stand_spojiti(jsonb, jsonb), public.lern_geraete_spojiti(jsonb, jsonb),
  public.lern_brojevi(jsonb, text, integer), public.lern_cisto(jsonb), public.lern_merge(uuid, uuid), public.lern_sync(text, text, integer, jsonb) from public, anon, authenticated;
grant execute on function public.lern_sync(text, text, integer, jsonb) to authenticated;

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
  perform public.lern_merge(p_alt, p_neu);   -- 105-04: napredak u Učenju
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

-- izvoz podataka (105-03) dobiva i Učenje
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

-- Sprint 06b (dopuna 20. 11. 2026): domaća Regio liga i iz Heimatbahnhofa, ne samo iz mjesta.
-- Odluka Kresimira 20. 11. 2026: domaća liga se određuje iz Fahrgast → Heimat (kolodvor ili mjesto).
-- Redoslijed: mjesto (Ort, točnije) → inače Heimatbahnhof. Kolodvori glavne igre i njihova savezna zemlja iz
-- content/routen/orte.yaml (polje land); kod novih kolodvora dopuniti ovaj popis.
-- Pokretanje: SQL Editor, nakon 20261120220000_sprint06b_abo.sql. Idempotentno.

create table if not exists public.bahnhof_land (
  id text primary key,          -- = profiles.heimat_station (id iz orte.yaml)
  land text not null            -- DE savezna zemlja (BW, BY, …)
);
alter table public.bahnhof_land enable row level security;  -- bez politika: čitaju samo funkcije baze
revoke all on public.bahnhof_land from anon, authenticated;
grant all on public.bahnhof_land to service_role;

insert into public.bahnhof_land (id, land) values
  ('muenchen', 'BY'),
  ('nuernberg', 'BY'),
  ('augsburg', 'BY'),
  ('regensburg', 'BY'),
  ('wuerzburg', 'BY'),
  ('ingolstadt', 'BY'),
  ('bamberg', 'BY'),
  ('bayreuth', 'BY'),
  ('passau', 'BY'),
  ('bad_fuessing', 'BY'),
  ('berchtesgaden', 'BY'),
  ('garmisch', 'BY'),
  ('fuessen', 'BY'),
  ('lindau', 'BY'),
  ('stuttgart', 'BW'),
  ('mannheim', 'BW'),
  ('karlsruhe', 'BW'),
  ('freiburg', 'BW'),
  ('heidelberg', 'BW'),
  ('heilbronn', 'BW'),
  ('ulm', 'BW'),
  ('tuebingen', 'BW'),
  ('konstanz', 'BW'),
  ('goeppingen', 'BW'),
  ('baden_baden', 'BW'),
  ('koeln', 'NW'),
  ('duesseldorf', 'NW'),
  ('dortmund', 'NW'),
  ('essen', 'NW'),
  ('bonn', 'NW'),
  ('bielefeld', 'NW'),
  ('muenster', 'NW'),
  ('aachen', 'NW'),
  ('paderborn', 'NW'),
  ('siegen', 'NW'),
  ('hannover', 'NI'),
  ('braunschweig', 'NI'),
  ('oldenburg', 'NI'),
  ('osnabrueck', 'NI'),
  ('goettingen', 'NI'),
  ('lueneburg', 'NI'),
  ('emden', 'NI'),
  ('goslar', 'NI'),
  ('frankfurt', 'HE'),
  ('wiesbaden', 'HE'),
  ('kassel', 'HE'),
  ('marburg', 'HE'),
  ('fulda', 'HE'),
  ('leipzig', 'SN'),
  ('dresden', 'SN'),
  ('chemnitz', 'SN'),
  ('zwickau', 'SN'),
  ('goerlitz', 'SN'),
  ('mainz', 'RP'),
  ('koblenz', 'RP'),
  ('trier', 'RP'),
  ('kaiserslautern', 'RP'),
  ('kiel', 'SH'),
  ('luebeck', 'SH'),
  ('flensburg', 'SH'),
  ('sylt', 'SH'),
  ('rostock', 'MV'),
  ('schwerin', 'MV'),
  ('neubrandenburg', 'MV'),
  ('ruegen', 'MV'),
  ('potsdam', 'BB'),
  ('cottbus', 'BB'),
  ('frankfurt_oder', 'BB'),
  ('neuruppin', 'BB'),
  ('magdeburg', 'ST'),
  ('halle', 'ST'),
  ('wittenberg', 'ST'),
  ('wernigerode', 'ST'),
  ('erfurt', 'TH'),
  ('jena', 'TH'),
  ('eisenach', 'TH'),
  ('berlin', 'BE'),
  ('hamburg', 'HH'),
  ('bremen', 'HB'),
  ('bremerhaven', 'HB'),
  ('saarbruecken', 'SL')
on conflict (id) do update set land = excluded.land;

-- domaća Regio liga: Ort (DE|BW) ili, ako mjesta nema, savezna zemlja Heimatbahnhofa
create or replace function public.heimat_regio(p_user uuid)
returns text
language sql stable security definer set search_path = public
as $$
  select s.id
  from public.profiles p
  left join public.bahnhof_land b on b.id = p.heimat_station
  join public.spiele s on s.art = 'regio' and (
    case when p.heimat_region is not null
      then split_part(p.heimat_region, '|', 1) = 'DE' and split_part(p.heimat_region, '|', 2) = any (s.laender)
      else b.land = any (s.laender)
    end)
  where p.id = p_user
  limit 1;
$$;
revoke all on function public.heimat_regio(uuid) from public, anon, authenticated;
grant execute on function public.heimat_regio(uuid) to service_role;

-- proba: Heimat = mjesto ILI kolodvor
create or replace function public.probe_starten(p_regio text)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_heimat text;
  v_ok boolean;
begin
  select coalesce(not au.is_anonymous and au.email is not null, false) into v_ok from auth.users au where au.id = v_uid;
  if not coalesce(v_ok, false) then
    raise exception 'Für die Probe brauchst du ein Konto mit E-Mail.' using errcode = 'P0001';
  end if;
  if exists (select 1 from public.entitlements where user_id = v_uid and entitlement_key = 'probe') then
    raise exception 'Die Probe hast du schon genutzt.' using errcode = 'P0001';
  end if;
  if public.recht(v_uid, 'premium') then
    raise exception 'Du hast schon ein Abo.' using errcode = 'P0001';
  end if;
  if not exists (select 1 from public.spiele where id = p_regio and art = 'regio') then
    raise exception 'Diese Regio-Liga gibt es nicht.' using errcode = 'P0001';
  end if;
  if (select coalesce(heimat_region, heimat_station) from public.profiles where id = v_uid) is null then
    raise exception 'Bitte trage zuerst deine Heimat ein (Fahrgast → Heimat).' using errcode = 'P0001';
  end if;
  v_heimat := public.heimat_regio(v_uid);
  if v_heimat = p_regio then
    raise exception 'Deine Heimat-Liga gibt es mit dem Abo – wähle für die Probe eine andere Regio-Liga.' using errcode = 'P0001';
  end if;
  insert into public.entitlements (user_id, entitlement_key, status, starts_at, ends_at, source, regio, note)
  values (v_uid, 'probe', 'active', now(), now() + interval '14 days', 'promo', p_regio, 'Probe 14 Tage');
  return public.mein_status();
exception when unique_violation then
  raise exception 'Die Probe hast du schon genutzt.' using errcode = 'P0001';
end;
$$;
revoke all on function public.probe_starten(text) from public, anon;
grant execute on function public.probe_starten(text) to authenticated;

-- stanje za igru: Heimat = mjesto ili kolodvor (inače isto kao u 06b)
create or replace function public.mein_status()
returns jsonb
language sql stable security definer set search_path = public
as $$
  with u as (select (select auth.uid()) as id),
  konto as (
    select coalesce(not au.is_anonymous and au.email is not null, false) as angemeldet
    from u left join auth.users au on au.id = u.id
  ),
  abo as (
    select e.* from public.entitlements e, u
    where e.user_id = u.id and e.entitlement_key = 'abo'
    order by (e.status in ('active', 'grace') and (e.ends_at is null or e.ends_at > now())) desc, e.updated_at desc
    limit 1
  ),
  probe as (select e.* from public.entitlements e, u where e.user_id = u.id and e.entitlement_key = 'probe' limit 1),
  premium as (select s.id from public.spiele s where s.premium order by s.reihenfolge)
  select jsonb_build_object(
    'angemeldet', (select angemeldet from konto),
    'abo', (select jsonb_build_object(
              'status', a.status, 'plan', a.plan, 'bis', a.ends_at, 'gekuendigt_zum', a.cancel_at,
              'aktiv', a.status in ('active', 'grace') and (a.ends_at is null or a.ends_at > now()),
              'quelle', a.source)
            from abo a),
    'probe', (select jsonb_build_object(
                'regio', p.regio, 'seit', p.starts_at, 'bis', p.ends_at,
                'aktiv', p.status in ('active', 'grace') and (p.ends_at is null or p.ends_at > now()))
              from probe p),
    'probe_moeglich', (select angemeldet from konto)
                      and not exists (select 1 from probe)
                      and not public.recht((select id from u), 'premium'),
    'heimat', (select coalesce(heimat_region, heimat_station) from public.profiles, u where profiles.id = u.id),
    'heimat_regio', public.heimat_regio((select id from u)),
    'fahrtenbuch', public.recht((select id from u), 'fahrtenbuch'),
    'premium', public.recht((select id from u), 'premium'),
    'spiele', coalesce((select jsonb_agg(p.id) from premium p
                        where public.recht((select id from u), 'spiel', p.id)), '[]'::jsonb)
  );
$$;
revoke all on function public.mein_status() from public, anon;
grant execute on function public.mein_status() to authenticated;

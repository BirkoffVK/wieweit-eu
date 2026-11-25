-- Wie weit? – Regio lige otvorene samo na dan svog trokuta (odluka Kresimira 24. 11. 2026).
-- Regio liga je otvorena na dan kad je barem jedan od tri kolodvora dnevnog trokuta Bundeslige (daily_offers, country 'de')
-- u njezinoj regiji (spiele.laender ↔ bahnhof_land). Ostale Regio lige su taj dan zatvorene za sve (i uz Abo/probu).
-- Otvorene i dalje traže Konto (odluka F1, 23. 11. 2026). Isto pravilo u igri: web/lib/liga.ts → regioOffen().
-- Mijenja: public.recht ('spiel'), public.mein_status (+ 'regio_offen'); novo: public.regio_offen(date).
-- Pokretanje: SQL Editor → Run (nakon 20261124170000_test_heute_loeschen.sql). Idempotentno.

create or replace function public.regio_offen(p_datum date default null)
returns text[]
language sql stable security definer set search_path = public
as $$
  select coalesce(array_agg(distinct s.id order by s.id), '{}')
  from public.daily_offers o
  cross join lateral unnest(o.stations) as st(id)
  join public.bahnhof_land b on b.id = st.id
  join public.spiele s on s.art = 'regio' and b.land = any (s.laender)   -- bez s.aktiv: to je zastavica objave (kao dosad u recht)
  where o.country = 'de'
    and o.status <> 'draft'
    and o.game_date = coalesce(p_datum, (now() at time zone 'Europe/Berlin')::date);
$$;
revoke all on function public.regio_offen(date) from public, anon;
grant execute on function public.regio_offen(date) to authenticated, service_role;

create or replace function public.recht(p_user uuid, p_was text, p_spiel text default null)
returns boolean
language sql stable security definer set search_path = public
as $$
  select case p_was
    when 'fahrtenbuch' then exists (
      select 1 from public.rechte_aktiv(p_user) r where r.entitlement_key in ('abo', 'probe', 'fahrtenbuch_archive'))
    when 'spiel' then
      not exists (select 1 from public.spiele s where s.id = coalesce(p_spiel, 'de') and s.premium)
      or (public.ist_angemeldet(p_user)                              -- 23. 11. 2026: Regio besplatno uz prijavu
          and coalesce(p_spiel, 'de') = any (public.regio_offen()))  -- 24. 11. 2026: samo danas otvorene
    when 'premium' then exists (
      select 1 from public.rechte_aktiv(p_user) r where r.entitlement_key in ('abo', 'probe'))
    else false
  end;
$$;
revoke all on function public.recht(uuid, text, text) from public, anon, authenticated;
grant execute on function public.recht(uuid, text, text) to service_role;

-- stanje za igru: kao 06b (Heimat), + popis danas otvorenih Regio liga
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
                        where public.recht((select id from u), 'spiel', p.id)), '[]'::jsonb),
    'regio_offen', to_jsonb(public.regio_offen())   -- 24. 11. 2026: Regio lige otvorene danas (trokut Bundeslige)
  );
$$;
revoke all on function public.mein_status() from public, anon;
grant execute on function public.mein_status() to authenticated;

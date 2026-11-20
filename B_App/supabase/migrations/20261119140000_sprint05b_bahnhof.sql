-- Wie weit? – Sprint 05b: javni podaci za stranice stanica (/de/bahnhof/…)
-- Pokretanje: Supabase → SQL Editor → zalijepiti cijelu datoteku → Run (jednom, nakon 04c).
--
-- Odluke Kresimira (19. 11. 2026, A_Doku/AC_Sprint/05_…):
-- - stranicu ima svih 81 stanica; indeksira se tek kad je stanica bila u dnevnom trokutu (zatvoren dan) → 'index'
-- - statistika iz igre, odvojeno: u trokutu · polazište · cilj · „durchfahren“ (vlak ušao u polje, a nije polazište/cilj)
--   · Endstation Hinfahrta (bez geblitzt); samo službene vožnje zatvorenih dana; ispod 5 → "<5" (reisen_zelle)
-- - Heimatbahnhof: broj fahrgasta s tom stanicom kao Heimat (zbirno, ispod 5 → "<5")
-- - lokalna pitanja: samo ona koja su se već pojavila na zatvorenom danu (s 5 najčešćih kao na stranici dana)
-- - „Heute im Tagesdreieck“: samo da/ne, bez pitanja
-- Stanice (imena, tekstovi, karta) su u podacima igre (Worker); baza zna samo ID.

-- ───────────────────────── stranica stanice ─────────────────────────
create or replace function public.bahnhof_seite(p_id text)
returns jsonb
language plpgsql
stable
security definer
set search_path = ''
as $$
declare
  v_min integer := (public.reisen_konst() ->> 'min_tag')::int;
  v_tage jsonb;
  v_heute boolean;
  v_stat jsonb;
  v_heimat bigint;
  v_fragen jsonb := '[]'::jsonb;
  r record;
begin
  if p_id is null or p_id !~ '^[a-z0-9_]{2,40}$' then return null; end if;

  -- dani u trokutu (samo zatvoreni)
  select coalesce(jsonb_agg(jsonb_build_object('datum', o.game_date, 'tag', o.day_no, 'stationen', to_jsonb(o.stations))
                            order by o.game_date desc), '[]'::jsonb)
    into v_tage
    from public.daily_offers o
   where o.country = 'de' and o.status = 'published' and p_id = any (o.stations) and public.reisen_offen(o.game_date);

  select exists (select 1 from public.daily_offers o
                  where o.country = 'de' and o.status = 'published' and o.game_date = public.game_today()
                    and p_id = any (o.stations))
    into v_heute;

  -- službene vožnje zatvorenih dana
  select jsonb_build_object(
           'start', public.reisen_zelle(count(*) filter (where j.origin = p_id)),
           'ziel', public.reisen_zelle(count(*) filter (where j.destination = p_id)),
           'durch', public.reisen_zelle(count(*) filter (
              where j.origin <> p_id and j.destination <> p_id
                and (coalesce(j.hin_result -> 'ids', '[]'::jsonb) ? p_id or coalesce(j.rueck_result -> 'ids', '[]'::jsonb) ? p_id))),
           'endstation', public.reisen_zelle(count(*) filter (
              where j.hin_result ->> 'station' = p_id and not coalesce((j.hin_result ->> 'radar')::boolean, false))))
    into v_stat
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
   where j.superseded_at is null and o.country = 'de' and public.reisen_offen(o.game_date);

  select count(*) into v_heimat from public.profiles where heimat_station = p_id;

  -- lokalna pitanja ove stanice koja su se već pojavila (zadnjih 30 dana s takvim pitanjem)
  for r in
    select distinct o.id, o.game_date, public.reisen_fahrten(o.id) >= v_min as ok,
           o.public_day -> 'routenfrage' -> 'je_ort' -> p_id as codes
      from public.daily_offers o
      join public.journeys j on j.daily_offer_id = o.id and j.superseded_at is null
      join public.journey_answers a on a.journey_id = j.id
     where o.country = 'de' and o.status = 'published' and public.reisen_offen(o.game_date)
       and a.question_id in (
         select lower(replace(x, '-', '_'))
           from jsonb_array_elements_text(coalesce(o.public_day -> 'routenfrage' -> 'je_ort' -> p_id, '[]'::jsonb)) x)
     order by o.game_date desc
     limit 30
  loop
    v_fragen := v_fragen || (
      select coalesce(jsonb_agg(f || jsonb_build_object('datum', r.game_date)), '[]'::jsonb)
        from jsonb_array_elements(public.reisen_fragen(r.id, r.ok)) f
       where (f ->> 'lokal')::boolean
         and f ->> 'id' in (select lower(replace(x, '-', '_')) from jsonb_array_elements_text(coalesce(r.codes, '[]'::jsonb)) x));
  end loop;

  return jsonb_build_object(
    'id', p_id,
    'heute', v_heute,
    'tage', v_tage,
    'trokut', jsonb_array_length(v_tage),
    'statistik', v_stat,
    'heimat', public.reisen_zelle(v_heimat),
    'fragen', v_fragen,
    'index', jsonb_array_length(v_tage) > 0,
    'stand', now(),
    'konst', public.reisen_konst()
  );
end;
$$;

-- ───────────────────────── popis: koliko puta u trokutu, zadnji dan, današnje stanice ─────────────────────────
-- za /de/bahnhof/, sitemap (index = barem jednom u trokutu na zatvorenom danu) i oznaku „heute“
create or replace function public.bahnhof_liste()
returns jsonb
language sql
stable
security definer
set search_path = ''
as $$
  select jsonb_build_object(
    'stationen', coalesce((
      select jsonb_object_agg(x.s, jsonb_build_object('trokut', x.n, 'zuletzt', x.z))
        from (select unnest(o.stations) as s, count(*) as n, max(o.game_date) as z
                from public.daily_offers o
               where o.country = 'de' and o.status = 'published' and public.reisen_offen(o.game_date)
               group by 1) x), '{}'::jsonb),
    'heute', coalesce((
      select to_jsonb(o.stations) from public.daily_offers o
       where o.country = 'de' and o.status = 'published' and o.game_date = public.game_today()), '[]'::jsonb),
    'stand', now()
  )
$$;

-- ───────────────────────── prava: javno (anon ključ, Worker) ─────────────────────────
grant execute on function public.bahnhof_seite(text), public.bahnhof_liste() to anon, authenticated, service_role;

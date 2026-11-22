-- Wie weit? – Sprint 16: stranice kolodvora (dovršetak). Odluke Kresimira 21. 11. 2026 (A_Doku/AC_Sprint/16_Sprint_Bahnhoefe.md):
--   O5: javno samo 3 najčešća odgovora po pitanju (isto kao dnevne stranice) → reisen_konst.top = 3
--   O6: brojke na stranici kolodvora samo ako je kolodvor vožen → bahnhof_seite vraća 'befahren';
--       uz svaki dan u trokutu broj polazaka / dolazaka ('start', 'ziel', ispod 5 „<5“)
-- Logika ostalog nepromijenjena (kopija bahnhof_seite iz 10a + dopune). Idempotentno (create or replace).
-- Pokretanje: Supabase → SQL Editor → zalijepiti cijelu datoteku → Run (nakon 10a).

-- ───────────────────────── konstante: top 5 → 3 (O5) ─────────────────────────
create or replace function public.reisen_konst()
returns jsonb
language sql
immutable
set search_path = ''
as $$ select '{"min_tag": 20, "min_zelle": 5, "min_spieler": 3, "min_prozent": 50, "top": 3, "bin": 5}'::jsonb $$;

-- ───────────────────────── stranica stanice ─────────────────────────
create or replace function public.bahnhof_seite(p_id text, p_spiel text default 'de')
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
  v_befahren boolean;
  v_heimat bigint;
  v_fragen jsonb := '[]'::jsonb;
  r record;
begin
  if p_id is null or p_id !~ '^[a-z0-9_]{2,40}$' then return null; end if;

  -- dani u trokutu (samo zatvoreni) + Sprint 16: polasci / dolasci toga dana
  select coalesce(jsonb_agg(jsonb_build_object(
           'datum', o.game_date, 'tag', o.day_no, 'stationen', to_jsonb(o.stations),
           'start', public.reisen_zelle((select count(*) from public.journeys j
                                          where j.daily_offer_id = o.id and j.superseded_at is null and j.origin = p_id)),
           'ziel', public.reisen_zelle((select count(*) from public.journeys j
                                         where j.daily_offer_id = o.id and j.superseded_at is null and j.destination = p_id)))
                            order by o.game_date desc), '[]'::jsonb)
    into v_tage
    from public.daily_offers o
   where o.country = p_spiel and o.status = 'published' and p_id = any (o.stations) and public.reisen_offen(o.game_date);

  select exists (select 1 from public.daily_offers o
                  where o.country = p_spiel and o.status = 'published' and o.game_date = public.game_today()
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
              where j.hin_result ->> 'station' = p_id and not coalesce((j.hin_result ->> 'radar')::boolean, false)))),
         -- Sprint 16 (O6): je li ijedna službena vožnja krenula, stigla, prošla ili stala ovdje
         count(*) filter (
              where j.origin = p_id or j.destination = p_id or j.hin_result ->> 'station' = p_id
                 or coalesce(j.hin_result -> 'ids', '[]'::jsonb) ? p_id or coalesce(j.rueck_result -> 'ids', '[]'::jsonb) ? p_id) > 0
    into v_stat, v_befahren
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
   where j.superseded_at is null and o.country = p_spiel and public.reisen_offen(o.game_date);

  select count(*) into v_heimat from public.profiles where heimat_station = p_id;

  -- lokalna pitanja ove stanice koja su se već pojavila (zadnjih 30 dana s takvim pitanjem)
  for r in
    select distinct o.id, o.game_date, public.reisen_fahrten(o.id) >= v_min as ok,
           o.public_day -> 'routenfrage' -> 'je_ort' -> p_id as codes
      from public.daily_offers o
      join public.journeys j on j.daily_offer_id = o.id and j.superseded_at is null
      join public.journey_answers a on a.journey_id = j.id
     where o.country = p_spiel and o.status = 'published' and public.reisen_offen(o.game_date)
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
    'befahren', coalesce(v_befahren, false),
    'heimat', public.reisen_zelle(v_heimat),
    'fragen', v_fragen,
    'index', jsonb_array_length(v_tage) > 0,
    'stand', now(),
    'konst', public.reisen_konst()
  );
end;
$$;

grant execute on function public.bahnhof_seite(text, text) to anon, authenticated, service_role;

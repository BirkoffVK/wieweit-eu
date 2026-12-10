-- Sprint 73-04b (8. 12. 2026): javne stranice kolodvora (Worker: /de/bahnhof/, /de/bahnhof/<id>/) nisu smjele otkriti današnji CILJ.
-- Od Sprinta 60 daily_offers.stations = [Von, Ziel]; bahnhof_liste.heute i bahnhof_seite.heute označavali su oba kao „danas na ruti
-- dana“ – cilj, koji je u igri skriven do kraja vožnje, vidio se na popisu kolodvora (🎫) i na stranici cilja. Sada za DANAS samo
-- polazište (stations[1]); zatvoreni dani (reisen_offen) ostaju kao prije. Ostatak funkcija nepromijenjen (prijepis zadnje verzije).

create or replace function public.bahnhof_liste(p_spiel text default 'de')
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
               where o.country = p_spiel and o.status = 'published' and public.reisen_offen(o.game_date)
               group by 1) x), '{}'::jsonb),
    'heute', coalesce((
      -- 73-04b: danas samo polazište (cilj je skriven do kraja vožnje)
      select to_jsonb(o.stations[1:1]) from public.daily_offers o
       where o.country = p_spiel and o.status = 'published' and o.game_date = public.game_today()), '[]'::jsonb),
    'stand', now()
  )
$$;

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
           -- 45-K6c: iz brojača po danu i kolodvoru (bahnhof_tag, K6b)
           'start', public.reisen_zelle(coalesce((select b.start from public.bahnhof_tag b
                                                   where b.daily_offer_id = o.id and b.station = p_id), 0)::bigint),
           'ziel', public.reisen_zelle(coalesce((select b.ziel from public.bahnhof_tag b
                                                  where b.daily_offer_id = o.id and b.station = p_id), 0)::bigint))
                            order by o.game_date desc), '[]'::jsonb)
    into v_tage
    from public.daily_offers o
   where o.country = p_spiel and o.status = 'published' and p_id = any (o.stations) and public.reisen_offen(o.game_date);

  select exists (select 1 from public.daily_offers o
                  where o.country = p_spiel and o.status = 'published' and o.game_date = public.game_today()
                    and p_id = o.stations[1])  -- 73-04b: danas samo polazište (cilj je skriven do kraja vožnje)
    into v_heute;

  -- službene vožnje zatvorenih dana
  -- 45-K6c: zbroj brojača zatvorenih dana (jedan redak po danu u kojem je kolodvor dotaknut) – vožnje se ne čitaju
  select jsonb_build_object(
           'start', public.reisen_zelle(coalesce(sum(b.start), 0)::bigint),
           'ziel', public.reisen_zelle(coalesce(sum(b.ziel), 0)::bigint),
           'durch', public.reisen_zelle(coalesce(sum(b.durch), 0)::bigint),
           'endstation', public.reisen_zelle(coalesce(sum(b.endstation), 0)::bigint)),
         -- Sprint 16 (O6): je li ijedna službena vožnja krenula, stigla, prošla ili stala ovdje (redak u brojaču postoji)
         count(*) > 0
    into v_stat, v_befahren
    from public.bahnhof_tag b
    join public.daily_offers o on o.id = b.daily_offer_id
   where b.station = p_id and o.country = p_spiel and public.reisen_offen(o.game_date);

  select count(*) into v_heimat from public.profiles where heimat_station = p_id;

  -- lokalna pitanja ove stanice koja su se već pojavila (zadnjih 30 dana s takvim pitanjem)
  for r in
    select distinct o.id, o.game_date, public.reisen_fahrten(o.id) >= v_min as ok,
           o.public_day -> 'routenfrage' -> 'je_ort' -> p_id as codes
      from public.daily_offers o
     where o.country = p_spiel and o.status = 'published' and public.reisen_offen(o.game_date)
       -- 45-K6c: pitanje se taj dan pojavilo = ima redak u brojaču pitanja (frage_zaehler, K5a) – odgovori se ne čitaju
       and exists (
         select 1 from public.frage_zaehler z
          where z.daily_offer_id = o.id and z.n_total > 0
            and z.question_id in (
              select lower(replace(x, '-', '_'))
                from jsonb_array_elements_text(coalesce(o.public_day -> 'routenfrage' -> 'je_ort' -> p_id, '[]'::jsonb)) x))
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

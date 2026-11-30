-- Sprint 45-K6a (odluka Kresimira 29. 11. 2026: brojači): javna stranica dana (Reisen) bez čitanja vožnji i odgovora.
-- Do sada: reisen_tag čita sve vožnje dana (geblitzt, smjerovi), reisen_fragen sve odgovore dana (pogoci po pitanju, lokalna pitanja koja su se
-- pojavila) – po stranici dana i ligi; reisen_fragen zove i stranica kolodvora (do 30 dana po stranici).
-- Sada: sve iz brojača dana – fahrt_histogramm (K2), daily_summary s brojačem smjerova (K5b), frage_zaehler (K5a).
-- frage_zaehler dobiva stupac pos (najmanje mjesto pitanja u vožnji) – treba ga popis lokalnih pitanja; kraj vožnje ga održava.
-- Oblik odgovora isti → Worker bez izmjena, bez deploya.
-- Svjesno: brojke dana uključuju i vožnje koje su naknadno nestale (kao K2 / K5); Streckenmeister iz dnevnog sažetka (stari dani).
-- Preduvjet: K2, K5a, K5b izvedeni.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

alter table public.frage_zaehler add column if not exists pos smallint;   -- najmanje mjesto pitanja u vožnji (lokalna pitanja: gdje se pojavilo)

-- prijelaz (jednom): mjesto pitanja za sve dosadašnje dane
update public.frage_zaehler z set pos = x.pos
  from (select j.daily_offer_id, a.direction, a.question_id, min(a.position)::smallint as pos
          from public.journey_answers a
          join public.journeys j on j.id = a.journey_id
         where j.superseded_at is null
         group by 1, 2, 3) x
 where x.daily_offer_id = z.daily_offer_id and x.direction = z.direction and x.question_id = z.question_id
   and z.pos is distinct from x.pos;

-- Izvor: 20261129235000_sprint45_k5a_antwort_zaehler.sql (antwort_zaehler_fahrt) – doslovna kopija + pos.
create or replace function public.antwort_zaehler_fahrt(p_journey uuid)
returns void
language plpgsql security definer set search_path = public
as $$
begin
  insert into public.frage_zaehler as z (daily_offer_id, direction, question_id, n_total, treffer, pos)
  select j.daily_offer_id, a.direction, a.question_id, count(*)::integer, count(a.canonical)::integer, min(a.position)::smallint
    from public.journey_answers a
    join public.journeys j on j.id = a.journey_id
   where a.journey_id = p_journey and a.direction = 'hin' and j.superseded_at is null
   group by j.daily_offer_id, a.direction, a.question_id
   order by a.question_id
  on conflict (daily_offer_id, direction, question_id) do update set
    n_total = z.n_total + excluded.n_total,
    treffer = z.treffer + excluded.treffer,
    pos = least(z.pos, excluded.pos); -- 45-K6a

  insert into public.answer_daily_stats as s (daily_offer_id, direction, question_id, canonical, n, n_total, share, seltenheit, final)
  select j.daily_offer_id, a.direction, a.question_id, a.canonical, 1, z.n_total,
         least(1, round(1::numeric / greatest(z.n_total, 1), 5)), null,
         coalesce((select ds.final from public.daily_summary ds where ds.daily_offer_id = j.daily_offer_id), false)
    from public.journey_answers a
    join public.journeys j on j.id = a.journey_id
    join public.frage_zaehler z
      on z.daily_offer_id = j.daily_offer_id and z.direction = a.direction and z.question_id = a.question_id
   where a.journey_id = p_journey and a.direction = 'hin' and a.canonical is not null and j.superseded_at is null
   order by a.question_id, a.canonical
  on conflict (daily_offer_id, direction, question_id, canonical) do update set
    n = s.n + 1,
    n_total = excluded.n_total,
    share = least(1, round((s.n + 1)::numeric / greatest(excluded.n_total, 1), 5)),
    computed_at = now();
end;
$$;

-- Izvor: 20261119120000_sprint04c_reisen.sql (reisen_fragen) – doslovna kopija; CTE „lokal“ i „quote“ čitaju frage_zaehler.
create or replace function public.reisen_fragen(p_offer bigint, p_mit_stat boolean)
returns jsonb
language sql
stable
security definer
set search_path = ''
as $$
  with k as (select public.reisen_konst() as c),
  tag as (select c.full_day as d from public.daily_offer_content c where c.daily_offer_id = p_offer),
  basis as (
    select 'hin'::text as dir, t.ord::int as pos, t.q, false as lokal
      from tag, jsonb_array_elements(coalesce(tag.d -> 'hin', '[]'::jsonb)) with ordinality as t(q, ord)
    union all
    select 'rueck', t.ord::int, t.q, false
      from tag, jsonb_array_elements(coalesce(tag.d -> 'rueck', '[]'::jsonb)) with ordinality as t(q, ord)
  ),
  -- 45-K6a: lokalna pitanja koja su se pojavila = pitanja u brojaču dana koja nisu u osnovnom setu (bez čitanja odgovora)
  lokal as (
    select z.direction::text as dir, z.pos::int as pos,
           public.frage_aus_tag(p_offer, z.question_id) as q, true as lokal
      from public.frage_zaehler z
     where z.daily_offer_id = p_offer and z.n_total > 0
       and not exists (select 1 from basis b where b.dir = z.direction::text and b.q ->> 'id' = z.question_id)
  ),
  alle as (select * from basis union all select * from lokal where q is not null),
  -- 45-K6a: vožnje i pogoci po pitanju iz brojača (frage_zaehler, K5a)
  quote as (
    select z.direction::text as dir, z.question_id, z.n_total, z.treffer
      from public.frage_zaehler z
     where z.daily_offer_id = p_offer
  )
  select coalesce(jsonb_agg(
    jsonb_build_object(
      'richtung', al.dir,
      'position', al.pos,
      'lokal', al.lokal,
      'id', al.q ->> 'id',
      'frage', al.q ->> 'frage',
      'grenzen', al.q ->> 'grenzen',
      'bereich', al.q ->> 'bereich',
      'schwierigkeit', al.q ->> 'schwierigkeit',
      'ort', al.q ->> 'ort',
      'anzahl_antworten', jsonb_array_length(coalesce(al.q -> 'antworten', '[]'::jsonb)),
      'fahrten', coalesce(qu.n_total, 0),
      'treffer', case when p_mit_stat then qu.treffer end,
      'treffer_prozent', case when p_mit_stat and qu.n_total >= (k.c ->> 'min_prozent')::int
                              then round(100.0 * qu.treffer / qu.n_total, 1) end,
      'top', case when p_mit_stat then (
        select coalesce(jsonb_agg(jsonb_build_object(
                 'antwort', s.canonical,
                 'prozent', case when s.n_total >= (k.c ->> 'min_prozent')::int then round(100 * s.share, 1) end)
               order by s.n desc, s.canonical), '[]'::jsonb)
          from (
            select st.*
              from public.answer_daily_stats st
             where st.daily_offer_id = p_offer
               and st.direction::text = al.dir
               and st.question_id = al.q ->> 'id'
               and (
                 exists (select 1 from jsonb_array_elements(coalesce(al.q -> 'antworten', '[]'::jsonb)) x
                          where x ->> 'n' = st.canonical)
                 or exists (select 1 from public.answer_rules ru
                             where ru.question_id = st.question_id and ru.kind = 'dauerhaft' and ru.canonical = st.canonical)
                 or st.n >= (k.c ->> 'min_spieler')::int)
             order by st.n desc, st.canonical
             limit (k.c ->> 'top')::int
          ) s) end)
    order by (al.dir = 'rueck'), al.pos, al.lokal), '[]'::jsonb)
    from alle al
    cross join k
    left join quote qu on qu.dir = al.dir and qu.question_id = al.q ->> 'id'
$$;

-- Izvor: 20261120090000_sprint10a_regio.sql (reisen_tag) – doslovna kopija; statistika dana iz brojača.
create or replace function public.reisen_tag(p_datum date, p_spiel text default 'de')
returns jsonb
language plpgsql
stable
security definer
set search_path = ''
as $$
declare
  v_o public.daily_offers;
  v_n integer;
  v_ok boolean;
  v_fragen jsonb;
  v_stat jsonb;
  v_stand timestamptz;
begin
  if not public.reisen_offen(p_datum) then return null; end if;
  select * into v_o from public.daily_offers
   where country = p_spiel and game_date = p_datum and status = 'published';
  if not found then return null; end if;

  v_n := public.reisen_fahrten(v_o.id);
  v_ok := v_n >= (public.reisen_konst() ->> 'min_tag')::int;
  v_fragen := public.reisen_fragen(v_o.id, v_ok);
  select computed_at into v_stand from public.daily_summary where daily_offer_id = v_o.id;

  if v_ok then
    -- 45-K6a: iz brojača dana (fahrt_histogramm K2, daily_summary K5b) – vožnje dana se ne čitaju
    select jsonb_build_object(
             'rueck', coalesce(hr.n, 0),
             'meister', public.reisen_zelle(coalesce(ds.meister, 0)::bigint),
             'radar_hin', public.reisen_zelle(coalesce(hh.radar, 0)::bigint),
             'radar_rueck', public.reisen_zelle(coalesce(hr.radar, 0)::bigint),
             'richtungen', (select coalesce(jsonb_object_agg(x.key, public.reisen_zelle((x.value #>> '{}')::bigint)), '{}'::jsonb)
                              from jsonb_each(coalesce(ds.richtungen, '{}'::jsonb)) x),
             'hin', public.reisen_histogramm(v_o.id, 'hin'),
             'rueck_hist', case when coalesce(hr.n, 0) >= (public.reisen_konst() ->> 'min_tag')::int
                                then public.reisen_histogramm(v_o.id, 'rueck') end)
      into v_stat
      from (select 1) e
      left join public.fahrt_histogramm hh on hh.daily_offer_id = v_o.id and hh.dir = 'hin'
      left join public.fahrt_histogramm hr on hr.daily_offer_id = v_o.id and hr.dir = 'rueck'
      left join public.daily_summary ds on ds.daily_offer_id = v_o.id;
  end if;

  return jsonb_build_object(
    'datum', p_datum,
    'tag', v_o.day_no,
    'stationen', to_jsonb(v_o.stations),
    'trassen', v_o.public_day -> 'trassen',
    'endgueltig', p_datum < public.game_today() - 1,  -- od dana +2 se više ništa ne preračunava
    'stand', coalesce(v_stand, now()),
    'fahrten', v_n,
    'statistik_ok', v_ok,
    'statistik', v_stat,
    'fragen', v_fragen,
    'schwerste', case when v_ok then public.reisen_schwerste(v_fragen) end,
    'vortag', (select max(o2.game_date) from public.daily_offers o2
                where o2.country = p_spiel and o2.status = 'published' and o2.game_date < p_datum),
    'folgetag', (select min(o2.game_date) from public.daily_offers o2
                  where o2.country = p_spiel and o2.status = 'published' and o2.game_date > p_datum
                    and public.reisen_offen(o2.game_date)),
    'konst', public.reisen_konst()
  );
end;
$$;

-- provjera:
-- 1. (mora dati 0 redaka) mjesto pitanja u brojaču = izračun iz odgovora
--   select z.daily_offer_id, z.question_id, z.pos, x.pos as soll
--     from public.frage_zaehler z
--     join (select j.daily_offer_id, a.direction, a.question_id, min(a.position)::smallint as pos
--             from public.journey_answers a join public.journeys j on j.id = a.journey_id
--            where j.superseded_at is null group by 1, 2, 3) x
--       on x.daily_offer_id = z.daily_offer_id and x.direction = z.direction and x.question_id = z.question_id
--    where z.pos is distinct from x.pos;
-- 2. stranica jučerašnjeg dana:  select jsonb_pretty(public.reisen_tag(public.game_today() - 1, 'de'));
--    i u pregledniku /de/reisen/<jučer>/ (nakon isteka predmemorije Workera) – pitanja, „Top 3“, postoci, smjerovi, histogram kao prije.

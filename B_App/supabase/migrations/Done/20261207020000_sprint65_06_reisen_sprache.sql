-- Sprint 65-06 (Kresimir 5. 12. 2026: sav sadržaj na jeziku igrača): Reisen na jeziku zahtjeva.
--   reisen_fragen(…, p_sprache) – pitanje, granice i najčešći odgovori na jeziku zahtjeva (po šifri; nema prijevoda → tekst dana)
--   reisen_tag(…, p_sprache)    – prosljeđuje jezik (Worker šalje jezik stranice)
-- bahnhof_seite ostaje (zove reisen_fragen bez jezika; lokalnih pitanja od Sprinta 60 nema).
-- Izvori (doslovne kopije, promijenjeni samo označeni redci): reisen_fragen 20261205170000_sprint63_03d_anzeige_kod.sql,
--   reisen_tag 20261204210000_sprint61_05_funktionen_neuer_tag.sql.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno). Zatim deploy Workera.

drop function if exists public.reisen_fragen(bigint, boolean);
drop function if exists public.reisen_tag(date, text);

create or replace function public.reisen_fragen(p_offer bigint, p_mit_stat boolean, p_sprache text default null)
returns jsonb
language sql
stable
security definer
set search_path = ''
as $$
  with k as (select public.reisen_konst() as c),
  -- 65-06: jezik prikaza – jezik zahtjeva (Worker), inače jezik igre dana; z = jezik zahtjeva ako nije jezik igre (inače tekst dana)
  sp as (
    select x.basis, case when left(p_sprache, 2) ~ '^[a-z]{2}$' and left(p_sprache, 2) <> x.basis then left(p_sprache, 2) end as z
      from (select public.spiel_sprache((select o.country from public.daily_offers o where o.id = p_offer)) as basis) x
  ),
  tag as (select c.full_day as d from public.daily_offer_content c where c.daily_offer_id = p_offer),
  basis as (
    select 'hin'::text as dir, t.ord::int as pos, t.q, false as lokal
      from tag, jsonb_array_elements(coalesce(tag.d -> 'fragen', tag.d -> 'hin', '[]'::jsonb)) with ordinality as t(q, ord)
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
      'frage', coalesce(tx.t ->> 'frage', al.q ->> 'frage'),                                      -- 65-06: na jeziku zahtjeva
      'grenzen', case when tx.t ? 'frage' then tx.t ->> 'grenzen' else al.q ->> 'grenzen' end,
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
                 -- 63-03d: tekst odgovora po šifri; 65-06: na jeziku zahtjeva, inače jeziku igre dana (nema prijevoda / šifre → spremljeni tekst)
                 'antwort', coalesce(public.katalog_antwort_text(s.antwort_kod, coalesce(sp.z, sp.basis)), public.katalog_antwort_text(s.antwort_kod, sp.basis), s.canonical),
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
    cross join sp
    cross join lateral (select case when sp.z is not null then public.fragen_texte(array[al.q ->> 'id'], sp.z) -> (al.q ->> 'id') end as t) tx
    left join quote qu on qu.dir = al.dir and qu.question_id = al.q ->> 'id'
$$;

create or replace function public.reisen_tag(p_datum date, p_spiel text default 'de', p_sprache text default null)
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
  v_fragen := public.reisen_fragen(v_o.id, v_ok, p_sprache); -- 65-06: pitanja i odgovori na jeziku zahtjeva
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
    -- 61-05: trasa dana (format 3: von, ziel, trasse); Worker i dalje dobiva mapu "von>ziel"
    'trassen', coalesce(v_o.public_day -> 'trassen',
                        jsonb_build_object((v_o.public_day ->> 'von') || '>' || (v_o.public_day ->> 'ziel'), v_o.public_day -> 'trasse')),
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

revoke all on function public.reisen_fragen(bigint, boolean, text) from public, anon, authenticated;
grant execute on function public.reisen_fragen(bigint, boolean, text) to service_role;
revoke all on function public.reisen_tag(date, text, text) from public;
grant execute on function public.reisen_tag(date, text, text) to anon, authenticated, service_role;

-- provjera: /de/reisen/<datum>/ s jezikom hr (izbornik jezika) → pitanja na hrvatskom ako postoji prijevod.

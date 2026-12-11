-- Sprint 81-04 (Kresimir 11. 12. 2026): stranice dana (Worker Reisen) za igru s više jezika – pitanje na jeziku zahtjeva (l iz 81-02,
-- igra_jezik_za), najčešći odgovori svih jezika igre zajedno, naziv odgovora na jeziku sadržaja. Igra s jednim jezikom: isti upit kao prije.
create or replace function public.reisen_fragen(p_offer bigint, p_mit_stat boolean, p_sprache text default null)
returns jsonb
language sql stable security definer set search_path = ''
as $$
  with k as (select public.reisen_konst() as c),
  -- 77-06c: dan igre ima jedan set pitanja (full_day, već na jeziku igre).
  -- Najčešći odgovori među igračima jezika igre (jezik sučelja igre, 2 slova: at → de-AT → de).
  -- 81-04: igra s više jezika – kod = jezik sadržaja za p_sprache, mehr = statistika svih jezika zajedno
  zg as (
    select left(coalesce(j.ui_sprache, i.jezik), 2) as sprache,
           public.igra_jezik_za(i.kod, coalesce(p_sprache, j.ui_sprache)) as kod,
           coalesce(array_length(public.igra_jezici(i.kod), 1), 1) > 1 as mehr
      from public.daily_offers o
      join public.igre i on i.kod = o.igra
      join public.jezici j on j.kod = i.jezik
     where o.id = p_offer
  ),
  tag as (
    select coalesce(c.full_day -> 'fragen', c.full_day -> 'hin', '[]'::jsonb) as fr
      from public.daily_offer_content c
     where c.daily_offer_id = p_offer
  ),
  basis as (
    select 'hin'::text as dir, t.ord::int as pos, t.q, false as lokal
      from tag, jsonb_array_elements(tag.fr) with ordinality as t(q, ord)
  ),
  -- 45-K6a: lokalna pitanja koja su se pojavila = pitanja u brojaču dana koja nisu u osnovnom setu
  lokal as (
    select z.direction::text as dir, z.pos::int as pos,
           public.frage_aus_tag(p_offer, z.question_id) as q, true as lokal
      from public.frage_zaehler z
     where z.daily_offer_id = p_offer and z.n_total > 0
       and not exists (select 1 from basis b where b.dir = z.direction::text and b.q ->> 'id' = z.question_id)
  ),
  alle as (select * from basis union all select * from lokal where q is not null),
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
      'frage', coalesce(al.q -> 'l' -> zg.kod ->> 'frage', al.q ->> 'frage'),
      'grenzen', case when al.q -> 'l' -> zg.kod ? 'frage' then al.q -> 'l' -> zg.kod ->> 'grenzen' else al.q ->> 'grenzen' end,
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
                 'antwort', coalesce(public.katalog_antwort_text(s.antwort_kod, case when zg.mehr then zg.kod else zg.sprache end, al.q ->> 'id'), s.canonical),
                 'prozent', case when s.n_total >= (k.c ->> 'min_prozent')::int then round(100 * s.share, 1) end)
               order by s.n desc, s.canonical), '[]'::jsonb)
          from (
            select x.canonical, x.antwort_kod, x.n, x.n_total, x.share
              from (
                -- jedan jezik: kao do sada
                select st.canonical, st.antwort_kod, st.n, st.n_total, st.share
                  from public.answer_daily_stats st
                 where not zg.mehr
                   and st.daily_offer_id = p_offer and st.direction::text = al.dir and st.question_id = al.q ->> 'id'
                   and st.sprache = zg.sprache
                union all
                -- 81-04: više jezika – zbroj odgovora ÷ zbroj vožnji svih jezika
                select a.canonical, a.antwort_kod, a.n, g.n_total, a.n::numeric / nullif(g.n_total, 0)
                  from (select st.canonical, min(st.antwort_kod) as antwort_kod, sum(st.n)::int as n
                          from public.answer_daily_stats st
                         where zg.mehr and st.daily_offer_id = p_offer and st.direction::text = al.dir and st.question_id = al.q ->> 'id'
                         group by st.canonical) a
                  cross join (select coalesce(sum(m.nt), 0)::int as n_total
                                from (select max(st.n_total) as nt
                                        from public.answer_daily_stats st
                                       where zg.mehr and st.daily_offer_id = p_offer and st.direction::text = al.dir and st.question_id = al.q ->> 'id'
                                       group by st.sprache) m) g
              ) x
             where exists (select 1 from jsonb_array_elements(coalesce(al.q -> 'antworten', '[]'::jsonb)) y
                            where y ->> 'n' = x.canonical)
                or exists (select 1 from public.answer_rules ru
                            where ru.question_id = al.q ->> 'id' and ru.kind = 'dauerhaft' and ru.canonical = x.canonical)
                or x.n >= (k.c ->> 'min_spieler')::int
             order by x.n desc, x.canonical
             limit (k.c ->> 'top')::int
          ) s) end)
    order by (al.dir = 'rueck'), al.pos, al.lokal), '[]'::jsonb)
    from alle al
    cross join k
    cross join zg
    left join quote qu on qu.dir = al.dir and qu.question_id = al.q ->> 'id'
$$;

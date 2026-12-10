-- Sprint 73-02b (odluka Kresimira 8. 12. 2026): postotak vožnje = % prijeđene trase po km (prije: površina osvojenih polja / moguća površina).
-- Kod (lib/fahrt.ts, RECHEN_VERSION 3) od deploya Edge funkcije `fahrt` sprema novi postotak; ova datoteka jednokratno preračuna
-- spremljene vožnje i brojače izvedene iz njih. Polja, km² i km vožnje se ne mijenjaju.
-- Erfolgi i Bahnpunkte se NE preračunavaju (osvojeno ostaje – 45-P2). „Njemačka osvojena“ (flaeche_proz) ostaje površina.
--
-- Redoslijed: PRVO deploy Edge funkcije `fahrt` (nove vožnje već po km), ZATIM ova datoteka.
-- Ponovno pokretanje je bezopasno: vožnje s calc_version 3 se ne diraju, brojači se slažu iznova iz vožnji.
-- Duljina trase: daily_offer_content.full_day->'trasse'->>'km' (postoji za sve vožnje od 6. 11. 2026, provjereno 8. 12.).

begin;

-- 1) vožnje: proz po km (radar ostaje 0); isto za rezultat pri dolasku (hin_result_start)
update public.journeys j
   set hin_result = j.hin_result || jsonb_build_object('proz', round(least(100, 100 * coalesce((j.hin_result->>'km')::numeric, 0) / t.km), 2)),
       hin_result_start = case
         when j.hin_result_start is null or coalesce((j.hin_result_start->>'radar')::boolean, false) then j.hin_result_start
         else j.hin_result_start || jsonb_build_object('proz', round(least(100, 100 * coalesce((j.hin_result_start->>'km')::numeric, 0) / t.km), 2))
       end,
       calc_version = 3
  from (select c.daily_offer_id, nullif((c.full_day->'trasse'->>'km')::numeric, 0) as km from public.daily_offer_content c) t
 where t.daily_offer_id = j.daily_offer_id
   and t.km is not null
   and j.calc_version < 3
   and j.hin_result is not null
   and not coalesce((j.hin_result->>'radar')::boolean, false);

-- 2) histogram dana (smjer 'hin') iznova iz vožnji – „Im Vergleich“, Reisen, stranice kolodvora
with v as (
  select j.daily_offer_id as o,
         coalesce((j.hin_result->>'radar')::boolean, false) as r,
         (j.hin_result->>'proz')::numeric as p
    from public.journeys j
   where j.superseded_at is null and j.hin_result is not null
),
a as (
  select o,
         count(*)::int as n,
         (count(*) filter (where r))::int as radar,
         (count(*) filter (where not r and p is not null))::int as wertung,
         coalesce(sum(p) filter (where not r and p is not null), 0) as summe,
         max(p) filter (where not r and p is not null) as mx
    from v group by o
),
b as (
  select a.o,
         array(select count(v.o)::int
                 from generate_series(0, 120) k
                 left join v on v.o = a.o and not v.r and v.p is not null and least(120, greatest(0, floor(v.p)))::int = k
                group by k order by k) as bins
    from a
)
update public.fahrt_histogramm h
   set n = a.n, radar = a.radar, wertung = a.wertung, summe = a.summe, max = a.mx, bins = b.bins
  from a join b using (o)
 where h.daily_offer_id = a.o and h.dir = 'hin';

-- 3) prosjek dana (daily_summary) iz histograma
update public.daily_summary d
   set hin_proz_avg = round(h.summe / nullif(h.wertung, 0), 2)
  from public.fahrt_histogramm h
 where h.daily_offer_id = d.daily_offer_id and h.dir = 'hin';

-- 4) admin statistika po danu (statistik_tag): proz_schnitt (+ proz_summe gdje ga redak ima) za ligu i 'alle'
with s as (
  select o.game_date as d, x.spiel, sum((j.hin_result->>'proz')::numeric) as su, count(*) as n
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
    cross join lateral (values ('alle'), (o.country)) as x(spiel)
   where j.superseded_at is null and j.hin_result is not null
     and not coalesce((j.hin_result->>'radar')::boolean, false)
   group by 1, 2
)
update public.statistik_tag st
   set werte = st.werte
               || jsonb_build_object('proz_schnitt', round(s.su / nullif(s.n, 0), 1))
               || case when st.werte ? 'proz_summe' then jsonb_build_object('proz_summe', s.su) else '{}'::jsonb end
  from s
 where st.datum = s.d and st.spiel = s.spiel;

commit;

-- provjera (očekivano 8. 12.: ~3.911 vožnji, Ø oko 76–77 % umjesto 81 %; stare = 0):
--   select calc_version, count(*), round(avg((hin_result->>'proz')::numeric) filter (where not coalesce((hin_result->>'radar')::boolean, false)), 1)
--     from public.journeys group by 1;
--   select o.game_date, h.wertung, round(h.summe / nullif(h.wertung, 0), 1) as avg, h.max, (select sum(x) from unnest(h.bins) x) as bins_n
--     from public.fahrt_histogramm h join public.daily_offers o on o.id = h.daily_offer_id where h.dir = 'hin' order by 1 desc limit 5;

-- Sprint 109-03 (Krešimir 28. 12. 2026): jedan upit za sve igre umjesto dva po igri. Worker je za mapu stranica slao ~186 upita, a Cloudflare
-- na besplatnom planu dopušta 50 po zahtjevu; ostali su tiho vraćali prazno (mapa bez kolodvora i pravnih stranica).
-- Samo čita. Ista pravila kao bahnhof_liste i reisen_archiv: samo završeni dani, danas samo polazište (cilj je skriven do kraja vožnje).
-- p_datum = null: sve; p_datum = dan: samo igre koje su taj dan imale vožnju („isti dan u ostalim ligama“).
create or replace function public.reisen_alle_igre(p_datum date default null)
 returns jsonb
 language sql
 stable security definer
 set search_path to ''
as $function$
  with ig as materialized (
    -- zadnji završeni dan jednom po igri: jučer, a dok je jučer još otvoren (do 00:30) prekjučer
    select x.kod, x.danas, x.danas - case when public.reisen_offen(x.danas - 1, x.kod) then 1 else 2 end as zadnji
      from (select i.kod, public.game_today(i.kod) as danas from public.igre i) x
  ), o as materialized (
    select d.id, d.igra, d.game_date, d.stations
      from ig join public.daily_offers d on d.igra = ig.kod and d.status = 'published' and d.game_date <= ig.zadnji
     where p_datum is null or d.game_date = p_datum
  ), st as (
    select x.igra, jsonb_object_agg(x.s, jsonb_build_object('trokut', x.n, 'zuletzt', x.z)) as j
      from (select o.igra, unnest(o.stations) as s, count(*) as n, max(o.game_date) as z from o group by 1, 2) x
     group by x.igra
  ), tg as (
    -- samo dani koji idu u tražilice (najmanje min_tag vožnji)
    select o.igra, jsonb_agg(o.game_date order by o.game_date desc) as j
      from o join public.fahrt_histogramm h on h.daily_offer_id = o.id and h.dir = 'hin'
     where h.n >= (public.reisen_konst() ->> 'min_tag')::int
     group by o.igra
  ), he as (
    select ig.kod as igra, to_jsonb(d.stations[1:1]) as j
      from ig join public.daily_offers d on d.igra = ig.kod and d.status = 'published' and d.game_date = ig.danas
     where p_datum is null
  )
  select coalesce(jsonb_object_agg(k.igra, jsonb_build_object(
           'stationen', coalesce(st.j, '{}'::jsonb),
           'heute', coalesce(he.j, '[]'::jsonb),
           'tage', coalesce(tg.j, '[]'::jsonb))), '{}'::jsonb)
    from (select st.igra from st union select he.igra from he) k
    left join st on st.igra = k.igra
    left join tg on tg.igra = k.igra
    left join he on he.igra = k.igra;
$function$;

revoke all on function public.reisen_alle_igre(date) from public;
grant execute on function public.reisen_alle_igre(date) to anon, authenticated, service_role;

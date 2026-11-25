-- Sprint 37-02 – dopuna 4 (odluka Kresimira 25. 11. 2026): redak lige na popisu Freundesligen informativniji bez veće visine.
-- meine_ligen_heute dodatno vraća: tvoj % danas, tvoje mjesto jučer (strelica), mjesto u mjesecu (Bahnpunkte), tko vodi danas
-- i Regio lige koje su članovi danas vozili. Potpis isti.
create or replace function public.meine_ligen_heute()
returns jsonb
language sql stable security definer set search_path = public
as $$
  with ich as (select (select auth.uid()) as uid, public.game_today() as heute),
  meine as (
    select l.id, l.basis_spiel from public.ligen l
      join public.liga_mitglieder m on m.liga_id = l.id
     where m.user_id = (select uid from ich) and l.archiviert_at is null),
  tage as (select (select heute from ich) as tag union all select (select heute from ich) - 1),
  f as (
    select me.id as liga_id, m.user_id, t.tag, j.id is not null as gefahren,
           case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else coalesce((j.hin_result->>'proz')::numeric, 0) end as proz
      from meine me
      join public.liga_mitglieder m on m.liga_id = me.id
      cross join tage t
      left join public.daily_offers o on o.country = me.basis_spiel and o.game_date = t.tag
      left join public.journeys j on j.daily_offer_id = o.id and j.owner_id = m.user_id and j.superseded_at is null),
  r as (select f.*, rank() over (partition by f.liga_id, f.tag order by f.proz desc)::int as platz from f where f.gefahren),
  a as (
    select f.liga_id, (count(*) filter (where f.gefahren))::int as gefahren, count(*)::int as mitglieder,
           coalesce(bool_or(f.gefahren and f.user_id = (select uid from ich)), false) as ich_gefahren
      from f where f.tag = (select heute from ich) group by f.liga_id),
  mon as (
    select me.id as liga_id, m.user_id,
           coalesce((select sum(b.punkte) from public.punkte_buchungen b
                      where b.user_id = m.user_id
                        and (b.am at time zone 'Europe/Berlin')::date >= date_trunc('month', (select heute from ich))::date), 0) as p
      from meine me join public.liga_mitglieder m on m.liga_id = me.id),
  monr as (select mon.*, rank() over (partition by mon.liga_id order by mon.p desc)::int as platz from mon where mon.p > 0),
  regio as (
    select me.id as liga_id, jsonb_agg(distinct o.country) as spiele
      from meine me
      join public.liga_mitglieder m on m.liga_id = me.id
      join public.journeys j on j.owner_id = m.user_id and j.superseded_at is null
      join public.daily_offers o on o.id = j.daily_offer_id and o.game_date = (select heute from ich) and o.country like 'de-regio-%'
     where me.basis_spiel = 'de'
     group by me.id)
  select coalesce(jsonb_object_agg(a.liga_id, jsonb_build_object(
           'gefahren', a.gefahren, 'mitglieder', a.mitglieder, 'ich_gefahren', a.ich_gefahren,
           'ich_platz', (select r.platz from r where r.liga_id = a.liga_id and r.tag = (select heute from ich) and r.user_id = (select uid from ich)),
           'ich_proz', (select r.proz from r where r.liga_id = a.liga_id and r.tag = (select heute from ich) and r.user_id = (select uid from ich)),
           'platz_gestern', (select r.platz from r where r.liga_id = a.liga_id and r.tag = (select heute from ich) - 1 and r.user_id = (select uid from ich)),
           'monat_platz', (select monr.platz from monr where monr.liga_id = a.liga_id and monr.user_id = (select uid from ich)),
           'vorne', (select jsonb_build_object('name', public.anzeige_name(r.user_id), 'proz', r.proz, 'ich', r.user_id = (select uid from ich))
                       from r where r.liga_id = a.liga_id and r.tag = (select heute from ich) and r.platz = 1
                      order by (r.user_id = (select uid from ich)) desc limit 1),
           'regio', coalesce((select regio.spiele from regio where regio.liga_id = a.liga_id), '[]'::jsonb))), '{}'::jsonb)
    from a;
$$;

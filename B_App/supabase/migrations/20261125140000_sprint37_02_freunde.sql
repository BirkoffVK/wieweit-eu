-- Sprint 37-02 (odluka Kresimira 25. 11. 2026): Freunde – stanje dana na popisu liga i statistika lige po razini.
-- Nema novih tablica ni stupaca (journeys + daily_offers + liga_mitglieder). Dokument: A_Doku/AC_Sprint/37-02_Sprint_Freunde_Karte_Statistik.md

-- po ligi: koliko je članova danas vozilo, je li igrač vozio i njegovo mjesto danas (po %, radar = 0; jednaki % = isto mjesto)
create or replace function public.meine_ligen_heute()
returns jsonb
language sql stable security definer set search_path = public
as $$
  with ich as (select (select auth.uid()) as uid),
  meine as (
    select l.id, l.basis_spiel from public.ligen l
      join public.liga_mitglieder m on m.liga_id = l.id
     where m.user_id = (select uid from ich) and l.archiviert_at is null),
  f as (
    select me.id as liga_id, m.user_id, j.id is not null as gefahren,
           case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else coalesce((j.hin_result->>'proz')::numeric, 0) end as proz
      from meine me
      join public.liga_mitglieder m on m.liga_id = me.id
      left join public.daily_offers o on o.country = me.basis_spiel and o.game_date = public.game_today()
      left join public.journeys j on j.daily_offer_id = o.id and j.owner_id = m.user_id and j.superseded_at is null),
  r as (select f.liga_id, f.user_id, rank() over (partition by f.liga_id order by f.proz desc)::int as platz from f where f.gefahren),
  a as (
    select f.liga_id, (count(*) filter (where f.gefahren))::int as gefahren, count(*)::int as mitglieder,
           coalesce(bool_or(f.gefahren and f.user_id = (select uid from ich)), false) as ich_gefahren
      from f group by f.liga_id)
  select coalesce(jsonb_object_agg(a.liga_id, jsonb_build_object(
           'gefahren', a.gefahren, 'mitglieder', a.mitglieder, 'ich_gefahren', a.ich_gefahren,
           'ich_platz', (select r.platz from r where r.liga_id = a.liga_id and r.user_id = (select uid from ich)))), '{}'::jsonb)
    from a;
$$;
revoke all on function public.meine_ligen_heute() from public, anon;
grant execute on function public.meine_ligen_heute() to authenticated;

-- statistika lige: Gast/Konto tekući mjesec, Abo cijela povijest (server reže po razini)
create or replace function public.liga_statistik(p_liga uuid)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_heute date := public.game_today();
  v_abo boolean;
  v_von date;
  l public.ligen;
begin
  select * into l from public.ligen where id = p_liga and archiviert_at is null;
  if l.id is null or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'liga_kein_mitglied' using errcode = 'P0001';
  end if;
  v_abo := public.recht(v_uid, 'premium');
  v_von := case when v_abo then date '2000-01-01' else date_trunc('month', v_heute)::date end;
  return (
    with f as (
      select m.user_id, o.game_date as tag,
             case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else coalesce((j.hin_result->>'proz')::numeric, 0) end as proz
        from public.liga_mitglieder m
        join public.journeys j on j.owner_id = m.user_id and j.superseded_at is null
        join public.daily_offers o on o.id = j.daily_offer_id and o.country = l.basis_spiel and o.game_date between v_von and v_heute
       where m.liga_id = p_liga),
    s as (select f.*, (f.proz > 0 and f.proz = max(f.proz) over (partition by f.tag)) as sieg from f),
    g as (select f.user_id, f.tag, f.tag - (row_number() over (partition by f.user_id order by f.tag))::int as grp from f),
    sl as (select g.user_id, count(*)::int as laenge, max(g.tag) as bis from g group by g.user_id, g.grp),
    p as (select s.user_id, count(*)::int as tage, round(avg(s.proz), 1) as schnitt, max(s.proz) as beste,
                 (count(*) filter (where s.sieg))::int as siege
            from s group by s.user_id)
    select jsonb_build_object(
      'zeitraum', case when v_abo then 'alle' else 'monat' end,
      'von', case when v_abo then null else v_von end,
      'tage', (select count(distinct f.tag) from f),
      'mitglieder', coalesce((
        select jsonb_agg(jsonb_build_object(
                 'user', m.user_id, 'name', public.anzeige_name(m.user_id), 'ich', m.user_id = v_uid,
                 'tage', coalesce(p.tage, 0), 'schnitt', p.schnitt, 'beste', p.beste, 'siege', coalesce(p.siege, 0),
                 'serie_max', coalesce((select max(sl.laenge) from sl where sl.user_id = m.user_id), 0),
                 'serie', coalesce((select sl.laenge from sl where sl.user_id = m.user_id and sl.bis >= v_heute - 1
                                     order by sl.bis desc limit 1), 0))
               order by coalesce(p.siege, 0) desc, p.schnitt desc nulls last, m.user_id)
          from public.liga_mitglieder m left join p on p.user_id = m.user_id
         where m.liga_id = p_liga), '[]'::jsonb),
      'rekord', (select jsonb_build_object('name', public.anzeige_name(s.user_id), 'proz', s.proz, 'tag', s.tag)
                   from s order by s.proz desc, s.tag limit 1))
  );
end;
$$;
revoke all on function public.liga_statistik(uuid) from public, anon;
grant execute on function public.liga_statistik(uuid) to authenticated;

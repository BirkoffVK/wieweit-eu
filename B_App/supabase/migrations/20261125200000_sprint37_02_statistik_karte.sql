-- Sprint 37-02 – dopuna 3 (odluka Kresimira 25. 11. 2026): Statistik lige dobiva šarenu kartu osvojenog u razdoblju
-- (po polju boja člana koji ga je najčešće osvojio). liga_statistik vraća i 'heute' i 'fahrten'; potpis isti kao u dopuni 2.
create or replace function public.liga_statistik(p_liga uuid, p_spiel text default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_heute date := public.game_today();
  v_abo boolean;
  v_von date;
  v_spiel text;
  l public.ligen;
begin
  select * into l from public.ligen where id = p_liga and archiviert_at is null;
  if l.id is null or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'liga_kein_mitglied' using errcode = 'P0001';
  end if;
  v_abo := public.recht(v_uid, 'premium');
  v_von := case when v_abo then date '2000-01-01' else date_trunc('month', v_heute)::date end;
  -- dopuna 37-02 (odluka Kresimira 25. 11. 2026): statistika i po Regio ligama (bez p_spiel: osnovna igra lige = Bundesliga)
  v_spiel := coalesce(nullif(p_spiel, ''), l.basis_spiel);
  if v_spiel <> l.basis_spiel and not (l.basis_spiel = 'de' and v_spiel like 'de-regio-%') then
    raise exception 'liga_spiel_unbekannt' using errcode = 'P0001';
  end if;
  return (
    with f as (
      select m.user_id, o.game_date as tag,
             case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else coalesce((j.hin_result->>'proz')::numeric, 0) end as proz,
             j.origin as von, j.destination as nach, (j.hin_result->>'km')::numeric as km,
             coalesce((j.hin_result->>'radar')::boolean, false) as radar
        from public.liga_mitglieder m
        join public.journeys j on j.owner_id = m.user_id and j.superseded_at is null
        join public.daily_offers o on o.id = j.daily_offer_id and o.country = v_spiel and o.game_date between v_von and v_heute
       where m.liga_id = p_liga),
    s as (select f.*, (f.proz > 0 and f.proz = max(f.proz) over (partition by f.tag)) as sieg from f),
    g as (select f.user_id, f.tag, f.tag - (row_number() over (partition by f.user_id order by f.tag))::int as grp from f),
    sl as (select g.user_id, count(*)::int as laenge, max(g.tag) as bis from g group by g.user_id, g.grp),
    p as (select s.user_id, count(*)::int as tage, round(avg(s.proz), 1) as schnitt, max(s.proz) as beste,
                 (count(*) filter (where s.sieg))::int as siege
            from s group by s.user_id)
    select jsonb_build_object(
      'zeitraum', case when v_abo then 'alle' else 'monat' end,
      'spiel', v_spiel,
      'heute', v_heute,
      -- dopuna 3: vožnje razdoblja za kartu lige (trase i polja računa igra): [igrač, dan, od, do, km], bez radara
      'fahrten', coalesce((select jsonb_agg(jsonb_build_array(f.user_id, f.tag, f.von, f.nach, f.km) order by f.tag)
                             from f where not f.radar and f.von is not null and f.nach is not null and f.km is not null), '[]'::jsonb),
      -- igre u kojima su članovi vozili u razdoblju: prvo osnovna (Bundesliga), zatim Regio lige
      'spiele', (select coalesce(jsonb_agg(x.c order by x.c <> l.basis_spiel, x.c), jsonb_build_array(l.basis_spiel))
                   from (select distinct o2.country as c
                           from public.liga_mitglieder m2
                           join public.journeys j2 on j2.owner_id = m2.user_id and j2.superseded_at is null
                           join public.daily_offers o2 on o2.id = j2.daily_offer_id and o2.game_date between v_von and v_heute
                          where m2.liga_id = p_liga
                            and (o2.country = l.basis_spiel or (l.basis_spiel = 'de' and o2.country like 'de-regio-%'))
                         union select l.basis_spiel) x),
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

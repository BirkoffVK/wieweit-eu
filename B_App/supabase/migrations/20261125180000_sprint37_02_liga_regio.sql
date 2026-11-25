-- Sprint 37-02 – dopuna (odluka Kresimira 25. 11. 2026): Freundesliga po danima pokazuje Bundesligu i Regio lige otvorene taj dan.
-- Regio liga je otvorena isti dan za sve igrače (regio_offen, odluka 24. 11.); rezultati su već po ligi (journeys ↔ daily_offers.country).
-- liga_tabelle dobiva p_spiel (bez njega Bundesliga kao prije) i vraća 'spiel' i 'spiele' (Bundesliga + Regio toga dana).
-- Stara verzija s dva argumenta se zamjenjuje (dvije verzije zbunile bi PostgREST).
drop function if exists public.liga_tabelle(uuid, date);

create or replace function public.liga_tabelle(p_liga uuid, p_datum date default null, p_spiel text default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_heute date := public.game_today();
  v_datum date := coalesce(p_datum, public.game_today());
  l public.ligen;
  v_spiel text;
  v_spiele text[];
begin
  select * into l from public.ligen where id = p_liga and archiviert_at is null;
  if l.id is null or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'Diese Liga gibt es nicht oder du bist kein Mitglied.' using errcode = 'P0001';
  end if;
  if v_datum > v_heute then raise exception 'Dieser Tag kommt erst noch.' using errcode = 'P0001'; end if;
  if v_datum < v_heute - 1 and not public.recht(v_uid, 'premium') then
    raise exception 'Ältere Tage der Freundesliga gibt es mit dem Abo.' using errcode = 'P0001';
  end if;
  -- Sprint 37-02 (dopuna, odluka Kresimira 25. 11. 2026): uz Bundesligu i Regio lige otvorene taj dan (iste za sve igrače)
  v_spiele := array[l.basis_spiel] || case when l.basis_spiel = 'de' then public.regio_offen(v_datum) else '{}'::text[] end;
  v_spiel := coalesce(nullif(p_spiel, ''), l.basis_spiel);
  if not (v_spiel = any (v_spiele)) then
    raise exception 'liga_spiel_nicht_offen' using errcode = 'P0001';
  end if;
  return jsonb_build_object(
    'liga', jsonb_build_object('id', l.id, 'name', l.name, 'basis', l.basis_spiel),
    'spiel', v_spiel,
    'spiele', to_jsonb(v_spiele),
    'datum', v_datum,
    'heute', v_heute,
    'premium', public.recht(v_uid, 'premium'),
    'ich_besitzer', l.besitzer = v_uid,
    'zeilen', coalesce((
      select jsonb_agg(z order by (z->>'gefahren')::boolean desc, (z->>'radar')::boolean, (z->>'proz')::numeric desc nulls last,
                       (z->>'km2')::numeric desc nulls last, z->>'name')
      from (
        select jsonb_build_object(
          'user', m.user_id,
          'name', public.anzeige_name(m.user_id),
          'ich', m.user_id = v_uid,
          'besitzer', m.rolle = 'besitzer',
          'gast', not public.ist_angemeldet(m.user_id),
          'gefahren', j.id is not null,
          'radar', coalesce((j.hin_result->>'radar')::boolean, false),
          'proz', case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else (j.hin_result->>'proz')::numeric end,
          'km2', (j.hin_result->>'km2')::numeric,
          'km', (j.hin_result->>'km')::numeric,
          'station', j.hin_result->>'station',
          'von', j.origin,
          'nach', j.destination
        ) as z
        from public.liga_mitglieder m
        left join public.daily_offers o on o.country = v_spiel and o.game_date = v_datum
        left join public.journeys j on j.daily_offer_id = o.id and j.owner_id = m.user_id and j.superseded_at is null
        where m.liga_id = p_liga
      ) t
    ), '[]'::jsonb)
  );
end;
$$;
revoke all on function public.liga_tabelle(uuid, date, text) from public, anon;
grant execute on function public.liga_tabelle(uuid, date, text) to authenticated;

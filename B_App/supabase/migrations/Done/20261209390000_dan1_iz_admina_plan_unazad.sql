-- Kresimir 9. 12. 2026: Dan 1 igre bira se u adminu (Mreža › igra); plan pitanja i za prošle dane („ja biram datum, ništa nije hardkodirano“).
--   admin_spiel_speichern: prima p.start; pri promjeni prenumerira rute i dane, briše one prije novog Dana 1; zabranjeno kad igra već ima vožnji
--   plan_rechnen / admin_plan_tage: bez zabrane prošlih datuma (dani s vožnjama i dalje ostaju – tag_erstellen „gesperrt“, erster_bleibt)
begin;

create or replace function public.admin_spiel_speichern(p_spiel text, p jsonb)
returns jsonb
language plpgsql security definer set search_path to 'public' as $function$
declare
  alt public.spiele;
  neu public.spiele;
  v_tr jsonb := p -> 'trasse';
  v_zg text;
  v_land text;
  v_aktiv boolean;
  v_start date;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into alt from public.spiele where id = p_spiel for update;
  if alt.id is null then raise exception 'admin:netz_spiel'; end if;
  if length(btrim(coalesce(p ->> 'name', ''))) not between 1 and 60 or length(btrim(coalesce(p ->> 'kurz', ''))) not between 1 and 30 then
    raise exception 'admin:spiel_name';
  end if;
  if coalesce(p ->> 'sprache', '') !~ '^[a-z]{2}-[A-Z]{2}$' then raise exception 'admin:spiel_sprache'; end if;
  if not exists (select 1 from pg_timezone_names where name = p ->> 'zeitzone') then raise exception 'admin:spiel_zeitzone'; end if;
  if nullif(btrim(coalesce(p ->> 'einstieg', '')), '') !~ '^[a-z0-9-]{2,40}$' then raise exception 'admin:spiel_einstieg'; end if;
  if jsonb_typeof(v_tr -> 'min_km') is distinct from 'number' or jsonb_typeof(v_tr -> 'max_km') is distinct from 'number'
     or jsonb_typeof(v_tr -> 'min_luft') is distinct from 'number'
     or (v_tr ->> 'min_km')::numeric < 50 or (v_tr ->> 'max_km')::numeric > 5000
     or (v_tr ->> 'min_km')::numeric >= (v_tr ->> 'max_km')::numeric
     or (v_tr ->> 'min_luft')::numeric <= 0 or (v_tr ->> 'min_luft')::numeric > (v_tr ->> 'max_km')::numeric then
    raise exception 'admin:spiel_trasse';
  end if;
  v_land := coalesce(nullif(p ->> 'land', ''), alt.land);
  if v_land is not null and v_land !~ '^[A-Z]{2}$' then raise exception 'admin:spiel_land'; end if;
  v_zg := coalesce(nullif(p ->> 'zielgruppe', ''), alt.zielgruppe);
  if v_zg is not null and not exists (select 1 from public.zielgruppen where id = v_zg) then raise exception 'admin:spiel_zielgruppe'; end if;
  v_aktiv := coalesce((p ->> 'aktiv')::boolean, alt.aktiv);
  -- aktivna glavna igra treba mrežu i glavnu skupinu (inače dani ne mogu nastati)
  if v_aktiv and alt.art = 'haupt' and (v_zg is null or not exists (select 1 from public.netz_orte o where o.spiel = p_spiel and o.aktiv)) then
    raise exception 'admin:spiel_nicht_bereit';
  end if;

  -- Kresimir 9. 12. 2026: Dan 1 bira admin (bilo koji datum). Ne kad igra već ima vožnji – broj dana bi se promijenio igračima.
  v_start := coalesce(nullif(p ->> 'start', '')::date, alt.start);
  if v_start is distinct from alt.start then
    if exists (select 1 from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id where o.country = p_spiel) then
      raise exception 'admin:spiel_start_gesperrt';
    end if;
    delete from public.daily_offers where country = p_spiel and game_date < v_start;
    delete from public.tag_trassen where spiel = p_spiel and datum < v_start;
    update public.tag_trassen set tag = (datum - v_start) + 1 where spiel = p_spiel;
    update public.daily_offers set day_no = (game_date - v_start) + 1,
           public_day = jsonb_set(public_day, '{tag}', to_jsonb((game_date - v_start) + 1)),
           full_day = jsonb_set(full_day, '{tag}', to_jsonb((game_date - v_start) + 1))
     where country = p_spiel;
  end if;

  update public.spiele set
    name = btrim(p ->> 'name'), kurz = btrim(p ->> 'kurz'), sprache = p ->> 'sprache', zeitzone = p ->> 'zeitzone',
    einstieg = nullif(btrim(coalesce(p ->> 'einstieg', '')), ''),
    trasse = jsonb_build_object('min_km', (v_tr ->> 'min_km')::numeric, 'max_km', (v_tr ->> 'max_km')::numeric, 'min_luft', (v_tr ->> 'min_luft')::numeric),
    land = v_land, zielgruppe = v_zg, aktiv = v_aktiv, start = v_start
  where id = p_spiel
  returning * into neu;

  if p ? 'gruppen' and jsonb_typeof(p -> 'gruppen') = 'array' then
    delete from public.spiel_zielgruppen sz
     where sz.spiel = p_spiel and not (sz.zielgruppe in (select jsonb_array_elements_text(p -> 'gruppen')));
    insert into public.spiel_zielgruppen (spiel, zielgruppe)
    select p_spiel, g from jsonb_array_elements_text(p -> 'gruppen') g
     where g is distinct from v_zg and exists (select 1 from public.zielgruppen z where z.id = g)
    on conflict do nothing;
  end if;

  perform public.admin_protokoll_schreiben('spiel', null, p_spiel, jsonb_build_object('spiel', p_spiel,
    'alt', jsonb_build_object('name', alt.name, 'kurz', alt.kurz, 'sprache', alt.sprache, 'zeitzone', alt.zeitzone, 'einstieg', alt.einstieg, 'trasse', alt.trasse,
                              'land', alt.land, 'zielgruppe', alt.zielgruppe, 'aktiv', alt.aktiv, 'start', alt.start),
    'neu', jsonb_build_object('name', neu.name, 'kurz', neu.kurz, 'sprache', neu.sprache, 'zeitzone', neu.zeitzone, 'einstieg', neu.einstieg, 'trasse', neu.trasse,
                              'land', neu.land, 'zielgruppe', neu.zielgruppe, 'aktiv', neu.aktiv, 'start', neu.start, 'gruppen', p -> 'gruppen')));
  return public.admin_netz(p_spiel);
end;
$function$;

create or replace function public.plan_rechnen(p_spiel text, p_zielgruppe text, p_izdanja text[], p_ab date, p_tage int)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare
  v_heute date := public.game_today();
  v_haupt boolean;
  v_ab date;
  v_bis date;
  v_heute_bleibt boolean := false;
  v_fragen int;
  v_letzter date;
begin
  if p_ab is null then raise exception 'plan:ab_vergangen'; end if; -- 9. 12.: i prošli dani (Kresimir)
  if p_tage is null or p_tage < 1 or p_tage > 400 then raise exception 'plan:tage'; end if;
  if coalesce(cardinality(p_izdanja), 0) = 0 then raise exception 'plan:izdanja'; end if;
  if not exists (select 1 from public.zielgruppen where id = p_zielgruppe) then raise exception 'plan:skupina'; end if;
  if exists (select 1 from unnest(p_izdanja) e(ed)
              where not exists (select 1 from public.katalog_izdanje_status s
                                 where s.zielgruppe = p_zielgruppe and s.edition = e.ed and s.status = 'fertig')) then
    raise exception 'plan:nicht_fertig';
  end if;
  v_haupt := exists (select 1 from public.spiele where id = p_spiel and zielgruppe = p_zielgruppe);

  -- prvi dan ostaje ako već ima vožnji (glavna skupina: bilo koje vožnje dana; ostale: vožnje te skupine)
  v_ab := p_ab;
  if exists (select 1 from public.daily_offers o join public.journeys j on j.daily_offer_id = o.id
              where o.country = p_spiel and o.game_date = p_ab
                and (v_haupt or j.zielgruppe = p_zielgruppe)) then
    v_heute_bleibt := true;
    v_ab := p_ab + 1;
  end if;
  v_bis := v_ab + p_tage - 1;

  -- zadnji postojeći dan skupine iza plana (ostaje nepromijenjen)
  select max(o.game_date) into v_letzter
    from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
   where o.country = p_spiel and g.zielgruppe = p_zielgruppe;

  select count(*) into v_fragen from public.katalog_fragen_spiel k
   where k.zielgruppe = p_zielgruppe and k.edition = any (p_izdanja) and k.stufe in ('leicht', 'mittel', 'schwer');

  return jsonb_build_object(
    'haupt', v_haupt,
    'ab', v_ab,
    'bis', v_bis,
    'tage', p_tage,
    'erster_bleibt', v_heute_bleibt,
    'danach_bis', case when v_letzter > v_bis then v_letzter end,
    'ersetzt', (select count(*) from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
                 where o.country = p_spiel and g.zielgruppe = p_zielgruppe and o.game_date between v_ab and v_bis),
    'neu', (select count(*) from generate_series(v_ab, v_bis, interval '1 day') d(x)
             where not exists (select 1 from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
                                where o.country = p_spiel and o.game_date = d.x::date and g.zielgruppe = p_zielgruppe)),
    'ohne_trasse', (select count(*) from generate_series(v_ab, v_bis, interval '1 day') d(x)
                     where not exists (select 1 from public.tag_trassen t where t.spiel = p_spiel and t.datum = d.x::date)),
    'fragen', v_fragen,
    'tage_ohne_wdh', v_fragen / 8);
end;
$$;

create or replace function public.admin_plan_tage(p_spiel text, p_zielgruppe text, p_von date, p_bis date)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v_d date;
  v_st text;
  v_erg jsonb := '{}'::jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  -- 9. 12.: i prošli dani (Kresimir)
  if p_von is null or p_bis is null or p_bis < p_von or p_bis - p_von > 13 then raise exception 'admin:zeitraum'; end if;
  if exists (select 1 from public.spiele where id = p_spiel and zielgruppe = p_zielgruppe) then
    return public.tage_erzeugen(p_spiel, p_von, p_bis, true);
  end if;
  v_d := p_von;
  while v_d <= p_bis loop
    if exists (select 1 from public.daily_offers o where o.country = p_spiel and o.game_date = v_d) then
      v_st := public.tag_gruppe_erstellen(p_spiel, v_d, p_zielgruppe, false);
    else
      v_st := public.tag_erstellen(p_spiel, v_d, false); -- novi dan igre (trasa + glavna skupina + aktivne skupine)
    end if;
    v_erg := jsonb_set(v_erg, array[v_st], to_jsonb(coalesce((v_erg ->> v_st)::int, 0) + 1));
    v_d := v_d + 1;
  end loop;
  return v_erg;
end;
$$;

commit;
notify pgrst, 'reload schema';

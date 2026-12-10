-- Ispravak …390000 (9. 12. 2026): admin_spiel_speichern – full_day je u daily_offer_content, ne u daily_offers
-- (greška u adminu pri spremanju igre: column "full_day" does not exist).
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
           public_day = jsonb_set(public_day, '{tag}', to_jsonb((game_date - v_start) + 1))
     where country = p_spiel;
    update public.daily_offer_content c set full_day = jsonb_set(c.full_day, '{tag}', to_jsonb((o.game_date - v_start) + 1))
      from public.daily_offers o
     where o.id = c.daily_offer_id and o.country = p_spiel;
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

commit;
notify pgrst, 'reload schema';

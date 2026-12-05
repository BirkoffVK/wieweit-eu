-- Sprint 64-02c (Kresimir 5. 12. 2026: „sve što app koristi u adminu, bez SQL-a“): Inhalte › Netz – mreža i postavke igre iz admina.
--   admin_netz(p_spiel)                       – igra (postavke) + sve stanice (i neaktivne) + veze
--   admin_netz_ort_speichern(p_spiel, p_ort)  – nova ili promijenjena stanica (naziv, vrsta, koordinate, savezna zemlja, stanovnici,
--                                               Wikipedia, smije biti Von / cilj, aktivna)
--   admin_netz_kante_speichern(p_spiel, p_a, p_b, p_km) – nova / promijenjena veza; p_km = null → veza se briše
--   admin_spiel_speichern(p_spiel, p)         – naziv, kratko ime, jezik, zona, poddomena, raspon trase dana
-- Svaka promjena ide u admin_protokoll (aktion 'netz' / 'spiel', staro → novo). Greške: admin:<kod> → admin.app_fehler_<kod>.
-- Generator trasa (Edge) vidi promjenu odmah; karta, polja i stranice kolodvora nakon sljedećeg builda igre i deploya Workera.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create or replace function public.admin_netz(p_spiel text)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.spiele where id = p_spiel) then raise exception 'admin:netz_spiel'; end if;
  return jsonb_build_object(
    'spiel', (select jsonb_build_object('id', s.id, 'name', s.name, 'kurz', coalesce(s.kurz, s.name), 'pfad', s.pfad, 'einstieg', s.einstieg,
                                        'domain', s.domain, 'start', s.start, 'sprache', s.sprache, 'zeitzone', s.zeitzone, 'trasse', s.trasse)
              from public.spiele s where s.id = p_spiel),
    'orte', coalesce((select jsonb_agg(jsonb_build_object('id', o.id, 'name', o.name, 'typ', o.typ, 'lat', o.lat, 'lon', o.lon, 'land', o.land,
                                         'einwohner_tsd', o.einwohner_tsd, 'wikipedia', o.wikipedia, 'endpunkt', o.endpunkt, 'aktiv', o.aktiv,
                                         'reihenfolge', o.reihenfolge, 'geaendert', o.geaendert)
                                       order by o.reihenfolge nulls last, o.id)
                      from public.netz_orte o where o.spiel = p_spiel), '[]'::jsonb),
    'kanten', coalesce((select jsonb_agg(jsonb_build_array(k.a, k.b, k.km) order by k.a, k.b)
                        from public.netz_kanten k where k.spiel = p_spiel), '[]'::jsonb),
    'verlauf', coalesce((select jsonb_agg(jsonb_build_object('am', p.am, 'wer', p.admin_email, 'aktion', p.aktion, 'ziel', p.ziel, 'daten', p.daten)
                                          order by p.id desc)
                         from (select * from public.admin_protokoll
                               where aktion in ('netz', 'spiel') and daten ->> 'spiel' = p_spiel order by id desc limit 30) p), '[]'::jsonb)
  );
end;
$$;
revoke all on function public.admin_netz(text) from public, anon;
grant execute on function public.admin_netz(text) to authenticated;

create or replace function public.admin_netz_ort_speichern(p_spiel text, p_ort jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_id text := lower(btrim(coalesce(p_ort ->> 'id', '')));
  alt public.netz_orte;
  neu public.netz_orte;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.spiele where id = p_spiel) then raise exception 'admin:netz_spiel'; end if;
  if v_id !~ '^[a-z][a-z0-9_]{1,40}$' then raise exception 'admin:netz_id'; end if;
  if length(btrim(coalesce(p_ort ->> 'name', ''))) not between 1 and 80 then raise exception 'admin:netz_name'; end if;
  if coalesce(p_ort ->> 'typ', '') not in ('metropole', 'grossstadt', 'stadt', 'natur') then raise exception 'admin:netz_typ'; end if;
  if jsonb_typeof(p_ort -> 'lat') is distinct from 'number' or jsonb_typeof(p_ort -> 'lon') is distinct from 'number'
     or (p_ort ->> 'lat')::float8 not between -90 and 90 or (p_ort ->> 'lon')::float8 not between -180 and 180 then
    raise exception 'admin:netz_koordinaten';
  end if;
  if jsonb_typeof(p_ort -> 'einwohner_tsd') not in ('number', 'null') and p_ort ? 'einwohner_tsd' then raise exception 'admin:netz_einwohner'; end if;

  select * into alt from public.netz_orte where spiel = p_spiel and id = v_id for update;
  insert into public.netz_orte as o (spiel, id, name, typ, lat, lon, land, einwohner_tsd, wikipedia, endpunkt, aktiv, reihenfolge, geaendert)
  values (p_spiel, v_id, btrim(p_ort ->> 'name'), p_ort ->> 'typ', (p_ort ->> 'lat')::float8, (p_ort ->> 'lon')::float8,
          nullif(btrim(coalesce(p_ort ->> 'land', '')), ''), (p_ort ->> 'einwohner_tsd')::numeric::int,
          nullif(btrim(coalesce(p_ort ->> 'wikipedia', '')), ''),
          coalesce((p_ort ->> 'endpunkt')::boolean, true), coalesce((p_ort ->> 'aktiv')::boolean, true),
          (select coalesce(max(reihenfolge), 0) + 1 from public.netz_orte where spiel = p_spiel), now())
  on conflict (spiel, id) do update set
    name = excluded.name, typ = excluded.typ, lat = excluded.lat, lon = excluded.lon, land = excluded.land,
    einwohner_tsd = excluded.einwohner_tsd, wikipedia = excluded.wikipedia, endpunkt = excluded.endpunkt, aktiv = excluded.aktiv,
    geaendert = now()                                   -- redoslijed postojeće stanice ostaje (boje polja)
  returning * into neu;

  perform public.admin_protokoll_schreiben('netz', null, neu.name, jsonb_build_object('spiel', p_spiel, 'ort', v_id,
    'alt', case when alt.id is null then null else to_jsonb(alt) - 'geaendert' - 'spiel' end, 'neu', to_jsonb(neu) - 'geaendert' - 'spiel'));
  return public.admin_netz(p_spiel);
end;
$$;
revoke all on function public.admin_netz_ort_speichern(text, jsonb) from public, anon;
grant execute on function public.admin_netz_ort_speichern(text, jsonb) to authenticated;

create or replace function public.admin_netz_kante_speichern(p_spiel text, p_a text, p_b text, p_km numeric)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_a text;
  v_b text;
  alt numeric;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_a is null or p_b is null or p_a = p_b then raise exception 'admin:netz_kante'; end if;
  if not exists (select 1 from public.netz_orte where spiel = p_spiel and id = p_a)
     or not exists (select 1 from public.netz_orte where spiel = p_spiel and id = p_b) then
    raise exception 'admin:netz_kante';
  end if;
  -- veza je neusmjerena: postojeća u bilo kojem smjeru se mijenja, nova se sprema kako je zadana
  select a, b, km into v_a, v_b, alt from public.netz_kanten
   where spiel = p_spiel and ((a = p_a and b = p_b) or (a = p_b and b = p_a)) for update;
  if p_km is null then
    if v_a is null then raise exception 'admin:netz_kante'; end if;
    delete from public.netz_kanten where spiel = p_spiel and a = v_a and b = v_b;
  else
    if p_km <= 0 or p_km > 2000 then raise exception 'admin:netz_km'; end if;
    if v_a is null then
      insert into public.netz_kanten (spiel, a, b, km) values (p_spiel, p_a, p_b, round(p_km));
    else
      update public.netz_kanten set km = round(p_km) where spiel = p_spiel and a = v_a and b = v_b;
    end if;
  end if;
  perform public.admin_protokoll_schreiben('netz', null, p_a || ' – ' || p_b,
    jsonb_build_object('spiel', p_spiel, 'kante', jsonb_build_array(p_a, p_b), 'alt', alt, 'neu', round(p_km)));
  return public.admin_netz(p_spiel);
end;
$$;
revoke all on function public.admin_netz_kante_speichern(text, text, text, numeric) from public, anon;
grant execute on function public.admin_netz_kante_speichern(text, text, text, numeric) to authenticated;

-- start (dan 1) se ovdje NE mijenja: o njemu ovisi broj svakog dana (tag_trassen, tag_pakete) – promjena bi pomaknula sve dane
create or replace function public.admin_spiel_speichern(p_spiel text, p jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  alt public.spiele;
  neu public.spiele;
  v_tr jsonb := p -> 'trasse';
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

  update public.spiele set
    name = btrim(p ->> 'name'), kurz = btrim(p ->> 'kurz'), sprache = p ->> 'sprache', zeitzone = p ->> 'zeitzone',
    einstieg = nullif(btrim(coalesce(p ->> 'einstieg', '')), ''),
    trasse = jsonb_build_object('min_km', (v_tr ->> 'min_km')::numeric, 'max_km', (v_tr ->> 'max_km')::numeric, 'min_luft', (v_tr ->> 'min_luft')::numeric)
  where id = p_spiel
  returning * into neu;
  perform public.admin_protokoll_schreiben('spiel', null, p_spiel, jsonb_build_object('spiel', p_spiel,
    'alt', jsonb_build_object('name', alt.name, 'kurz', alt.kurz, 'sprache', alt.sprache, 'zeitzone', alt.zeitzone, 'einstieg', alt.einstieg, 'trasse', alt.trasse),
    'neu', jsonb_build_object('name', neu.name, 'kurz', neu.kurz, 'sprache', neu.sprache, 'zeitzone', neu.zeitzone, 'einstieg', neu.einstieg, 'trasse', neu.trasse)));
  return public.admin_netz(p_spiel);
end;
$$;
revoke all on function public.admin_spiel_speichern(text, jsonb) from public, anon;
grant execute on function public.admin_spiel_speichern(text, jsonb) to authenticated;

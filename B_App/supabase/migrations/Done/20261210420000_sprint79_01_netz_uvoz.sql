-- Sprint 79-01 (Kresimir 10. 12. 2026: „ja radim sam“): prvo punjenje mreže nove karte iz admina (čarobnjak Nova karta, korak 3).
-- Admin slaže kolodvore (GeoNames + Wikidata) i veze (Gabrielov graf) i šalje ih odjednom. Postojeća mreža karte se zamjenjuje – samo dok
-- karta nema ruta (rute pokazuju na kolodvore). Tekstovi postojećih kolodvora s istom šifrom ostaju, ostali idu s kolodvorom (cascade).

create or replace function public.admin_netz_uvoz(p_karta text, p_orte jsonb, p_kanten jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  o jsonb;
  k jsonb;
  ids text[] := '{}';
  i int := 0;
  n_k int := 0;
  alt int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.karte where kod = p_karta) then raise exception 'admin:netz_spiel'; end if;
  if exists (select 1 from public.rute where karta = p_karta) then raise exception 'admin:netz_hat_rute'; end if;
  if jsonb_typeof(p_orte) is distinct from 'array' or jsonb_array_length(p_orte) < 2 or jsonb_array_length(p_orte) > 2000 then raise exception 'admin:netz_uvoz'; end if;
  if jsonb_typeof(p_kanten) is distinct from 'array' then raise exception 'admin:netz_uvoz'; end if;

  -- provjera kolodvora (ista pravila kao admin_netz_ort_speichern)
  for o in select * from jsonb_array_elements(p_orte) loop
    if coalesce(o ->> 'id', '') !~ '^[a-z][a-z0-9_]{1,40}$' then raise exception 'admin:netz_id'; end if;
    if (o ->> 'id') = any (ids) then raise exception 'admin:netz_id'; end if;
    ids := ids || (o ->> 'id');
    if length(btrim(coalesce(o ->> 'name', ''))) not between 1 and 80 then raise exception 'admin:netz_name'; end if;
    if coalesce(o ->> 'typ', '') not in ('metropole', 'grossstadt', 'stadt', 'natur') then raise exception 'admin:netz_typ'; end if;
    if jsonb_typeof(o -> 'lat') is distinct from 'number' or jsonb_typeof(o -> 'lon') is distinct from 'number'
       or (o ->> 'lat')::float8 not between -90 and 90 or (o ->> 'lon')::float8 not between -180 and 180 then
      raise exception 'admin:netz_koordinaten';
    end if;
    if nullif(btrim(coalesce(o ->> 'wikidata', '')), '') !~ '^Q[0-9]{1,12}$' then raise exception 'admin:netz_wikidata'; end if;
  end loop;
  for k in select * from jsonb_array_elements(p_kanten) loop
    if not ((k ->> 0) = any (ids)) or not ((k ->> 1) = any (ids)) or (k ->> 0) = (k ->> 1) then raise exception 'admin:netz_kante'; end if;
    if jsonb_typeof(k -> 2) is distinct from 'number' or (k ->> 2)::numeric <= 0 or (k ->> 2)::numeric > 2000 then raise exception 'admin:netz_km'; end if;
  end loop;

  select count(*) into alt from public.netz_orte where karta = p_karta;
  delete from public.netz_kanten where karta = p_karta;
  delete from public.netz_orte where karta = p_karta and not (id = any (ids));

  for o in select * from jsonb_array_elements(p_orte) loop
    i := i + 1;
    insert into public.netz_orte as x (karta, id, name, typ, lat, lon, land, einwohner_tsd, einwohner, wikipedia, wikidata, endpunkt, aktiv, reihenfolge, geaendert)
    values (p_karta, o ->> 'id', btrim(o ->> 'name'), o ->> 'typ', (o ->> 'lat')::float8, (o ->> 'lon')::float8,
            nullif(btrim(coalesce(o ->> 'land', '')), ''), round(coalesce((o ->> 'einwohner')::numeric, 0) / 1000)::int,
            (o ->> 'einwohner')::numeric::int, nullif(btrim(coalesce(o ->> 'wikipedia', '')), ''), nullif(btrim(coalesce(o ->> 'wikidata', '')), ''),
            coalesce((o ->> 'endpunkt')::boolean, true), true, i, now())
    on conflict (karta, id) do update set
      name = excluded.name, typ = excluded.typ, lat = excluded.lat, lon = excluded.lon, land = excluded.land, einwohner_tsd = excluded.einwohner_tsd,
      einwohner = excluded.einwohner, wikipedia = excluded.wikipedia, wikidata = excluded.wikidata, endpunkt = excluded.endpunkt, aktiv = true,
      reihenfolge = excluded.reihenfolge, geaendert = now();
  end loop;

  for k in select * from jsonb_array_elements(p_kanten) loop
    insert into public.netz_kanten (karta, a, b, km) values (p_karta, k ->> 0, k ->> 1, round((k ->> 2)::numeric))
    on conflict do nothing;
    n_k := n_k + 1;
  end loop;

  perform public.admin_protokoll_schreiben('netz', null, 'uvoz ' || p_karta,
    jsonb_build_object('spiel', p_karta, 'orte', i, 'kanten', n_k, 'vorher', alt));
  return jsonb_build_object('orte', i, 'kanten', n_k, 'vorher', alt);
end;
$$;
revoke all on function public.admin_netz_uvoz(text, jsonb, jsonb) from public, anon;
grant execute on function public.admin_netz_uvoz(text, jsonb, jsonb) to authenticated;

-- 16. 12. 2026 (Kresimir: „jednom zauvijek“): IR i KO karte sastoje se SAMO od kolodvora karata država.
-- 1 okidač: kolodvor na IR/KO karti mora postojati na karti države na istom mjestu (isti položaj) – vrijedi za svaki put upisa
--   (uvoz, dodavanje zemlje, Mreža › novi kolodvor, ručni SQL); položaj se ne smije pomaknuti s izvora.
-- 2 admin_netz_uvoz (i admin_netz_ir_uvoz koji ga zove): IR/KO karta s kolodvorima se ne puni ponovno.
create or replace function public.netz_orte_ir_izvor()
returns trigger
language plpgsql
set search_path to ''
as $function$
begin
  if new.karta ~ '^(IR|KO)-' and not exists (
       select 1 from public.netz_orte n
        where n.karta !~ '^(IR|KO)-' and abs(n.lat - new.lat) < 0.0005 and abs(n.lon - new.lon) < 0.0005) then
    raise exception 'admin:netz_ir_izvor' using errcode = 'P0001';
  end if;
  return new;
end;
$function$;

drop trigger if exists netz_orte_ir_izvor on public.netz_orte;
create trigger netz_orte_ir_izvor before insert or update of karta, lat, lon on public.netz_orte
  for each row when (new.karta ~ '^(IR|KO)-') execute function public.netz_orte_ir_izvor();

insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.app_fehler_netz_ir_izvor', 'de-DE', 'admin', to_jsonb('Auf Interrail- und Kontinentkarten gibt es nur Bahnhöfe der Länderkarten (gleiche Lage). Neue Bahnhöfe zuerst auf der Länderkarte anlegen.'::text), 'quelle'),
('admin.app_fehler_netz_ir_izvor', 'en-GB', 'admin', to_jsonb('Interrail and continent maps only use stations from the country maps (same position). Add new stations on the country map first.'::text), 'quelle'),
('admin.app_fehler_netz_ir_izvor', 'hr-HR', 'admin', to_jsonb('Na Interrail i kontinentalnim kartama su samo kolodvori karata država (isti položaj). Novi kolodvor najprije dodaj na kartu države.'::text), 'quelle'),
('admin.app_fehler_netz_ir_ponovno', 'de-DE', 'admin', to_jsonb('Diese Karte hat schon Bahnhöfe – sie wird nicht neu geladen. Ein Land kommt über „Land hinzufügen“ dazu.'::text), 'quelle'),
('admin.app_fehler_netz_ir_ponovno', 'en-GB', 'admin', to_jsonb('This map already has stations – it is not loaded again. Add a country with “Add country”.'::text), 'quelle'),
('admin.app_fehler_netz_ir_ponovno', 'hr-HR', 'admin', to_jsonb('Ova karta već ima kolodvore – ne učitava se ponovno. Zemlja se dodaje preko „Dodaj zemlju“.'::text), 'quelle'),
('admin.km_ir_zakljucano', 'de-DE', 'admin', to_jsonb('Die Bahnhöfe dieser Karte stammen aus den Länderkarten und werden nicht neu geladen. Ein weiteres Land kommt über „Land hinzufügen“ dazu; Verbindungen und einzelne Angaben im Netz.'::text), 'quelle'),
('admin.km_ir_zakljucano', 'en-GB', 'admin', to_jsonb('The stations of this map come from the country maps and are not loaded again. Add another country with “Add country”; connections and single details in the Network.'::text), 'quelle'),
('admin.km_ir_zakljucano', 'hr-HR', 'admin', to_jsonb('Kolodvori ove karte preuzeti su s karata država i ne učitavaju se ponovno. Druga zemlja dodaje se preko „Dodaj zemlju“; veze i pojedini podaci u Mreži.'::text), 'quelle')
on conflict do nothing;

CREATE OR REPLACE FUNCTION public.admin_netz_uvoz(p_karta text, p_orte jsonb, p_kanten jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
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
  -- 16. 12. 2026 (Kresimir): IR/KO karta se puni s karata država JEDNOM; ponovno učitavanje nije moguće (dodaje se samo zemlja – admin_netz_dodaj)
  if p_karta ~ '^(IR|KO)-' and exists (select 1 from public.netz_orte where karta = p_karta) then raise exception 'admin:netz_ir_ponovno'; end if;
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
$function$;

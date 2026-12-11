-- Sprint 79 (Kresimir 11. 12. 2026: AT stao na „time zone "Europe/Wienna" not recognized“): ispravak zone karte AT i provjera zone pri spremanju
-- (samo zone koje baza poznaje, pg_timezone_names); u adminu zona se bira s popisa, bez upisa teksta.
update public.karte set zeitzone = 'Europe/Vienna' where kod = 'AT' and zeitzone = 'Europe/Wienna';

CREATE OR REPLACE FUNCTION public.admin_karta_speichern(p_karta text, p jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v text := upper(btrim(p_karta));
  o jsonb := p -> 'obris';
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if o is not null and (
       jsonb_typeof(o -> 'w') <> 'number' or jsonb_typeof(o -> 'h') <> 'number'
       or jsonb_typeof(o -> 'proj') <> 'object' or not (o -> 'proj' ?& array['lon0', 'lat0', 'top', 'k'])
       or jsonb_typeof(o -> 'laender') <> 'array' or jsonb_array_length(o -> 'laender') = 0
       or jsonb_typeof(o -> 'laender' -> 0 -> 'd') <> 'string') then
    raise exception 'karta:obris_ungueltig';
  end if;
  if nullif(btrim(p ->> 'zeitzone'), '') is not null and not exists (select 1 from pg_catalog.pg_timezone_names where name = btrim(p ->> 'zeitzone')) then
    raise exception 'karta:zona_ungueltig';
  end if;
  if not exists (select 1 from public.karte where kod = v) then
    if nullif(btrim(p ->> 'jezik'), '') is null then raise exception 'karta:jezik_fehlt'; end if;
    insert into public.karte (kod, naziv, jezik) values (v, coalesce(nullif(btrim(p ->> 'naziv'), ''), v), lower(btrim(p ->> 'jezik')));
  end if;
  update public.karte set
    naziv        = coalesce(nullif(btrim(p ->> 'naziv'), ''), naziv),
    zeitzone     = coalesce(nullif(btrim(p ->> 'zeitzone'), ''), zeitzone),
    trasse       = coalesce(p -> 'trasse', trasse),
    jezik        = coalesce(nullif(lower(btrim(p ->> 'jezik')), ''), jezik),
    aktiv        = coalesce((p ->> 'aktiv')::boolean, aktiv),
    reihenfolge  = coalesce((p ->> 'reihenfolge')::int, reihenfolge),
    obris        = coalesce(o, obris),
    bahnhof_pfad = case when p ? 'bahnhof_pfad' then nullif(btrim(p ->> 'bahnhof_pfad'), '') else bahnhof_pfad end
  where kod = v;
  return (select to_jsonb(k) - 'obris' || jsonb_build_object('obris_da', k.obris is not null) from public.karte k where k.kod = v);
end;
$function$
;

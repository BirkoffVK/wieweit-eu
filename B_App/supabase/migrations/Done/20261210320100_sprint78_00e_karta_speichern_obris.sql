-- Sprint 78-00e (10. 12. 2026): admin_karta_speichern prima i obris karte i adresu stranica kolodvora (bez builda za novu kartu).
-- Provjera oblika obrisa: w, h (brojevi), proj { lon0, lat0, top, k }, laender (niz s barem jednim { d }).
begin;

create or replace function public.admin_karta_speichern(p_karta text, p jsonb)
returns jsonb
language plpgsql security definer set search_path = '' as $$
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
$$;

commit;

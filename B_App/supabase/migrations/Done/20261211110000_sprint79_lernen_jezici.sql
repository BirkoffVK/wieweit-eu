-- Sprint 79 (Kresimir 11. 12. 2026, nalaz druge sesije: sr i bs Lernen u bazi, ali igra ih ne nudi jer je popis jezika u kodu –
-- web/lib/lernen.ts LERN_SPRACHEN): jezici Lernena iz baze, uključuju se u adminu (Igre i karte › Jezici, stupac „Lernen“) kao „U izborniku“.
-- Zadano kao dosad: de, hr, en; sr i bs uključuje Kresimir. Igra čita lern_sprachen() (anon, bez builda za nove jezike).
alter table public.jezici add column if not exists lernen boolean not null default false;
update public.jezici set lernen = true where kod in ('de', 'hr', 'en');

create or replace function public.lern_sprachen()
returns text[]
language sql stable security definer set search_path = ''
as $$
  select coalesce(array_agg(kod order by reihenfolge, kod), '{}') from public.jezici where lernen;
$$;
revoke all on function public.lern_sprachen() from public;
grant execute on function public.lern_sprachen() to anon, authenticated;

CREATE OR REPLACE FUNCTION public.admin_jezik_speichern(p_jezik text, p jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v text := lower(btrim(p_jezik));
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  insert into public.jezici (kod, naziv) values (v, coalesce(nullif(btrim(p ->> 'naziv'), ''), v)) on conflict (kod) do nothing;
  update public.jezici set
    naziv       = coalesce(nullif(btrim(p ->> 'naziv'), ''), naziv),
    ui_sprache  = case when p ? 'ui_sprache' then nullif(btrim(p ->> 'ui_sprache'), '') else ui_sprache end,
    geraet      = case when p ? 'geraet' then coalesce(array(select x from jsonb_array_elements_text(p -> 'geraet') x), '{}') else geraet end,
    lernen      = case when p ? 'lernen' then coalesce((p ->> 'lernen')::boolean, false) else lernen end,
    reihenfolge = coalesce((p ->> 'reihenfolge')::int, reihenfolge)
  where kod = v;
  return (select to_jsonb(j) from public.jezici j where j.kod = v);
end;
$function$
;

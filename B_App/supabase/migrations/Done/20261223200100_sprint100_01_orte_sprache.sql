-- Sprint 100-01 (23. 12. 2026, nalaz NALAZ_2026-12-23_sporo-otvaranje): orte_sprache za KO-EU > 50 s (anon prekida nakon 3 s).
-- CTE j se ugrađivao u svaki od ~17.700 redaka pa su se igra_jezici / igra_jezik_za računali iznova; materialized = jednom.
begin;

CREATE OR REPLACE FUNCTION public.orte_sprache(p_igra text, p_jezik text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  with j as materialized (  -- Sprint 100-01: jezik igre jednom, ne za svaki redak (>50 s → 0,04 s)
    select case lower(p_jezik) when 'ca' then 'es' when 'lb' then 'de' when 'la' then 'it' else lower(p_jezik) end as roh,
           case when coalesce(array_length(public.igra_jezici(p_igra), 1), 1) > 1 then public.igra_jezik_za(p_igra, p_jezik) end as kod
  )
  select coalesce(jsonb_object_agg(y.ort, jsonb_strip_nulls(jsonb_build_object('n', y.name, 't', nullif(y.text, '')))), '{}'::jsonb)
    from (select distinct on (x.ort) x.ort, x.name, x.text
            from public.igre i
            cross join j
            join public.netz_texte x on x.karta = i.karta and x.sprache in (j.roh, j.kod)
            join public.netz_orte o on o.karta = x.karta and o.id = x.ort and o.aktiv
           where i.kod = p_igra and (x.name is not null or x.text <> '')
           order by x.ort, (x.sprache = j.roh) desc, (x.sprache = j.kod) desc) y;
$function$;

commit;

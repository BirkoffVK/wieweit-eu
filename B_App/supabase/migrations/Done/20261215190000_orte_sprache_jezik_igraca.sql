-- orte_sprache (15. 12. 2026): opis kolodvora na jeziku igrača.
-- 1. Prednost ima redak na jeziku igrača (roh); jezik igre (igra_jezik_za) samo kad njega nema.
--    Prije: na karti s više jezika (CH, IR) engleski igrač dobio chd jer igra_jezik_za za 'en' vraća jezik igre.
-- 2. Jezici samo za sučelje: ca → es (sav sadržaj na španjolskom, Kresimir 15. 12.), lb → de, la → it.
begin;
create or replace function public.orte_sprache(p_igra text, p_jezik text)
returns jsonb
language sql stable security definer set search_path = ''
as $$
  with j as (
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
$$;
commit;

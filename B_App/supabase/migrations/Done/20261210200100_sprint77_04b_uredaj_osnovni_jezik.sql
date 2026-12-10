-- Sprint 77-04b (10. 12. 2026): uređaj s varijantom bez igre (de-AT → at, nema igre `at`) dobiva igru osnovnog jezika (de),
-- a ne englesku. Redoslijed po oznaci uređaja: točan jezik (de-AT → at) → osnovni jezik (de) → sljedeća oznaka uređaja; na kraju engleski.
create or replace function public.igra_fuer_geraet(p_geraet text[])
returns text
language plpgsql stable security definer set search_path = '' as $$
declare
  v text;
  v_norm text;
  v_land text;
  v_jezik text;
  v_igra text;
  v_kand text[];
begin
  foreach v in array coalesce(p_geraet, '{}') loop
    v_norm := lower(replace(coalesce(v, ''), '_', '-'));
    v_land := upper(split_part(v_norm, '-', 2));
    -- kandidati: jezik čija oznaka uređaja točno odgovara, zatim jezik osnovne oznake (prvi dio)
    v_kand := array(
      select j.kod from public.jezici j, unnest(j.geraet) g where lower(g) = v_norm
      union all
      select j.kod from public.jezici j, unnest(j.geraet) g where lower(g) = split_part(v_norm, '-', 1));
    foreach v_jezik in array v_kand loop
      select i.kod into v_igra from public.igre i join public.karte k on k.kod = i.karta
       where i.aktiv and k.aktiv and i.jezik = v_jezik
       order by (i.karta = v_land) desc, i.reihenfolge, i.nr limit 1;
      if v_igra is not null then return v_igra; end if;
    end loop;
  end loop;
  select i.kod into v_igra from public.igre i join public.karte k on k.kod = i.karta
   where i.aktiv and k.aktiv and i.jezik = 'en' order by i.reihenfolge, i.nr limit 1;
  return coalesce(v_igra, (select kod from public.igre where aktiv order by reihenfolge, nr limit 1));
end;
$$;

-- 13. 12. 2026, 87-06c (Kresimir: „boja i krajolik zavisni od rute – ako se vozimo kroz Njemačku njemačka boja i krajolik, kroz Švicarsku švicarski“):
-- karta_pozadina za IR kartu dodatno vraća „laender“ = boje karata država regije. Igra uzima boju zemlje kolodvora na kojem je vlak (kao krajolik –
-- po kolodvoru, ne po većini trase, jer trasa i cilj ostaju skriveni do kraja vožnje); bez vožnje boje IR karte.

create or replace function public.karta_pozadina(p_karta text)
returns jsonb
language sql
stable
security definer
set search_path to ''
as $function$
  select jsonb_build_object(
    'farben', k.farben,
    'krajolik', exists (select 1 from storage.objects o where o.bucket_id = 'krajolici' and o.name = k.kod || '.svg'),
    -- 87-06c: IR karta – boje svake države regije (igra: boja zemlje kolodvora na kojem je vlak)
    'laender', case when k.kod like 'IR-%' then (select jsonb_object_agg(k2.kod, k2.farben) from public.karte k2
                                                    where k2.kod = any (public.karta_laender(k.kod)) and k2.farben is not null) end,
    'podrucja', case when k.kod like 'IR-%' then
      coalesce((
        select jsonb_agg(x.p order by x.r1, x.r2, x.r3)
          from (
            -- područja s karata država (redom države, pa redom područja)
            select jsonb_build_object('kod', p.karta || '-' || p.kod, 'ime', p.karta || '-' || p.kod, 'regije', to_jsonb(p.regije), 'karta', p.karta,
                     'krajolik', exists (select 1 from storage.objects o where o.bucket_id = 'krajolici' and o.name = p.karta || '-' || p.kod || '.svg')) as p,
                   l.nr as r1, 0 as r2, p.reihenfolge as r3
              from unnest(public.karta_laender(k.kod)) with ordinality l(land, nr)
              join public.karte_podrucja p on p.karta = l.land
            union all
            -- ostatak države: krajolik cijele države
            select jsonb_build_object('kod', l.land, 'ime', l.land, 'karta', l.land,
                     'regije', coalesce((select jsonb_agg(distinct e ->> 'iso') from jsonb_array_elements(k.obris -> 'laender') e
                                          where e ->> 'iso' = l.land or e ->> 'iso' like l.land || '-%'), '[]'::jsonb),
                     'krajolik', exists (select 1 from storage.objects o where o.bucket_id = 'krajolici' and o.name = l.land || '.svg')),
                   l.nr, 1, 0
              from unnest(public.karta_laender(k.kod)) with ordinality l(land, nr)
          ) x), '[]'::jsonb)
    else
      coalesce((select jsonb_agg(jsonb_build_object('kod', p.kod, 'regije', to_jsonb(p.regije),
                     'krajolik', exists (select 1 from storage.objects o where o.bucket_id = 'krajolici' and o.name = k.kod || '-' || p.kod || '.svg'))
                     order by p.reihenfolge) from public.karte_podrucja p where p.karta = k.kod), '[]'::jsonb)
    end)
    from public.karte k where k.kod = upper(p_karta);
$function$;

update public.inhalt_verzija set verzija = verzija + 1, geaendert = now() where bereich = 'karte';

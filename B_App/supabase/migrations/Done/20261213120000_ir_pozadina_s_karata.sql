-- 13. 12. 2026 (Kresimir: „imamo boje s karata zemalja i krajolike zemalja koje se nalaze u toj igri – zašto to ne koristimo?“):
-- pozadina IR karte bez novih datoteka. karta_pozadina za IR kartu vraća područja s karata država regije (DE-alpe, CH-tesin …) i, za ostatak
-- svake države, krajolik cijele države (DE, AT, CH, LI) – polje „ime“ = ime datoteke u spremniku „krajolici“ (igra: ime ?? <KARTA>-<kod>).
-- Regije države = dijelovi obrisa IR karte s tom oznakom države. Boje IR karte: admin ih preuzima s karte države (admin_karta_farben_setzen).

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

-- boje država regije (admin › Nova karta › Pozadina: „Boje kao …“)
create or replace function public.admin_karta_ir_farben(p_karta text)
returns jsonb
language sql
stable
security definer
set search_path to ''
as $function$
  select case when public.is_admin() then coalesce(jsonb_agg(jsonb_build_object('karta', k.kod, 'farben', k.farben) order by l.nr), '[]'::jsonb) end
    from unnest(public.karta_laender(p_karta)) with ordinality l(land, nr)
    join public.karte k on k.kod = l.land and k.farben is not null;
$function$;
grant execute on function public.admin_karta_ir_farben(text) to authenticated;

-- nova pozadina u predmemoriji Workera / igre
update public.inhalt_verzija set verzija = verzija + 1, geaendert = now() where bereich = 'karte';

insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.pz_ir_boje', 'de-DE', 'admin', to_jsonb('Farben wie {karta}'::text), 'quelle'),
('admin.pz_ir_boje', 'en-GB', 'admin', to_jsonb('Colours as {karta}'::text), 'import'),
('admin.pz_ir_boje', 'hr-HR', 'admin', to_jsonb('Boje kao {karta}'::text), 'import'),
('admin.pz_ir_h', 'de-DE', 'admin', to_jsonb('Interrail-Karte: Farben von einer Länderkarte übernehmen (danach Speichern). Landschaften kommen von den Länderkarten – je nach Bereich des Bahnhofs, sonst die des ganzen Landes; hochgeladen und geändert werden sie in der Karte des Landes.'::text), 'quelle'),
('admin.pz_ir_h', 'en-GB', 'admin', to_jsonb('Interrail map: take the colours from a country map (then Save). Landscapes come from the country maps – by the station''s area, otherwise the whole country''s; upload and change them in the country''s map.'::text), 'import'),
('admin.pz_ir_h', 'hr-HR', 'admin', to_jsonb('Interrail karta: boje preuzmi s karte države (zatim Spremi). Krajolici dolaze s karata država – po području kolodvora, inače krajolik cijele države; učitavaju se i mijenjaju na karti te države.'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

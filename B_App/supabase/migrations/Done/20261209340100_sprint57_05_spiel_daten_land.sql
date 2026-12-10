-- Sprint 57-05 (9. 12. 2026): spiel_daten_lesen – popis igara nosi i zemlju karte (spiele.land) za build (manja mjesta, regije).
begin;

CREATE OR REPLACE FUNCTION public.spiel_daten_lesen()
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select jsonb_build_object(
    'domain', coalesce((select s.domain from public.spiele s where s.art = 'haupt' order by s.reihenfolge, s.id limit 1), 'wieweit.com'),
    'spiele', coalesce((select jsonb_agg(jsonb_strip_nulls(jsonb_build_object(
                'id', s.id, 'name', s.name, 'kurz', coalesce(s.kurz, s.name), 'art', s.art, 'pfad', s.pfad, 'einstieg', s.einstieg,
                'start', coalesce(s.start, date '2026-11-01'), 'sprache', s.sprache, 'zeitzone', s.zeitzone, 'trasse', s.trasse,
                'land', s.land))  -- 57-05: zemlja karte (putokaz, regije)
              order by s.reihenfolge, s.id)
              from public.spiele s where s.art = 'haupt' and s.aktiv), '[]'::jsonb),
    'netz', coalesce((select jsonb_object_agg(s.id, jsonb_build_object(
                'orte', coalesce((select jsonb_agg(jsonb_strip_nulls(jsonb_build_object('id', o.id, 'name', o.name, 'typ', o.typ, 'lat', o.lat, 'lon', o.lon,
                                    'land', o.land, 'einwohner_tsd', o.einwohner_tsd, 'wikipedia', o.wikipedia, 'wikidata', o.wikidata,
                                    -- 64-04a: činjenice i slika (samo odobrena) za stranice kolodvora
                                    'einwohner', o.einwohner, 'einwohner_stand', o.einwohner_stand, 'hoehe_m', o.hoehe_m,
                                    'bild_datei', case when o.bild_freigabe then o.bild_datei end, 'bild_autor', case when o.bild_freigabe then o.bild_autor end,
                                    'bild_lizenz', case when o.bild_freigabe then o.bild_lizenz end, 'bild_lizenz_url', case when o.bild_freigabe then o.bild_lizenz_url end,
                                    'bild_seite', case when o.bild_freigabe then o.bild_seite end)) order by o.reihenfolge nulls last, o.id)
                                  from public.netz_orte o where o.spiel = s.id and o.aktiv), '[]'::jsonb),
                'kanten', coalesce((select jsonb_agg(jsonb_build_array(k.a, k.b, k.km) order by k.a, k.b)
                                    from public.netz_kanten k
                                    join public.netz_orte oa on oa.spiel = k.spiel and oa.id = k.a and oa.aktiv
                                    join public.netz_orte ob on ob.spiel = k.spiel and ob.id = k.b and ob.aktiv
                                    where k.spiel = s.id), '[]'::jsonb)))
              from public.spiele s where s.art = 'haupt' and s.aktiv), '{}'::jsonb),
    'gruppen', coalesce((select jsonb_object_agg(g.kod, g.bereich)
                from public.katalog_gruppen g
                where g.ober is null
                  and g.edition = (select max(e.edition) from public.katalog_editionen e where e.status = 'aktiv')), '{}'::jsonb),
    'regeln', public.spiel_regeln_lesen(),
    -- 64-03a: pozdrav i tekst po kolodvoru na jeziku igre (spiele.sprache de-DE → de)
    'texte', coalesce((select jsonb_object_agg(s.id, coalesce((select jsonb_object_agg(x.ort, jsonb_build_object('gruss', x.gruss, 'text', x.text))
                                   from public.netz_texte x
                                   join public.netz_orte o on o.spiel = x.spiel and o.id = x.ort and o.aktiv
                                   where x.spiel = s.id and x.sprache = left(s.sprache, 2) and (x.gruss <> '' or x.text <> '')), '{}'::jsonb))
              from public.spiele s where s.art = 'haupt' and s.aktiv), '{}'::jsonb),
    -- 64-03b: nazivi i tekstovi po jeziku za prikaz na jeziku igrača { "<igra>": { "<kolodvor>": { "<jezik>": { name?, text? } } } }
    'texte_i18n', coalesce((select jsonb_object_agg(s.id, coalesce((select jsonb_object_agg(t.ort, t.j) from (
                     select x.ort, jsonb_object_agg(x.sprache, jsonb_strip_nulls(jsonb_build_object('name', x.name, 'text', nullif(x.text, '')))) j
                     from public.netz_texte x
                     join public.netz_orte o on o.spiel = x.spiel and o.id = x.ort and o.aktiv
                     where x.spiel = s.id and x.sprache <> left(s.sprache, 2) and (x.name is not null or x.text <> '')
                     group by x.ort) t), '{}'::jsonb))
              from public.spiele s where s.art = 'haupt' and s.aktiv), '{}'::jsonb)
  );
$function$;

commit;

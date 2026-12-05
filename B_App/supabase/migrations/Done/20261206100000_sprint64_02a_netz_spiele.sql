-- Sprint 64-02a (Supabase = jedini izvor istine): mreža, igre i grupe za build igre i Worker iz baze.
--   netz_orte + land, einwohner_tsd, wikipedia      – dosad samo u content/routen/orte.yaml (Worker: stranice kolodvora)
--             + reihenfolge                         – redoslijed iz orte.yaml: o njemu ovise boje polja na karti (isti izgled kao dosad)
--   spiele    + kurz, einstieg, domain               – dosad samo u content/spiele.yaml (izbor igre, poddomene-ulazi)
--   spiel_daten_lesen()                              – javno: sve što build igre treba u jednom pozivu
--        { domain, spiele: [...], netz: { "<igra>": { orte: [...], kanten: [[a, b, km]] } },
--          gruppen: { "01": "geografie", … } (najnovije aktivno izdanje Kataloga), regeln: { "<igra>": {…} } }
-- Punjenje: vrijednosti iz orte.yaml / spiele.yaml (5. 12. 2026). Nakon ovoga se datoteke više ne čitaju (64-02b → arhiva).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

alter table public.netz_orte
  add column if not exists land text,
  add column if not exists einwohner_tsd integer,
  add column if not exists wikipedia text,        -- naslov članka na Wikipediji jezika igre, samo kad se razlikuje od imena
  add column if not exists reihenfolge integer;   -- redoslijed u mreži (boje polja); nova stanica na kraj
comment on column public.netz_orte.land is '64-02a: savezna zemlja / regija (BY, BE …) – stranice kolodvora (Worker)';

alter table public.spiele
  add column if not exists kurz text,
  add column if not exists einstieg text,         -- poddomena-ulaz (<einstieg>.<domain> → pfad), 44-04
  add column if not exists domain text not null default 'wieweit.com';

update public.netz_orte n set land = v.land, einwohner_tsd = v.ew, wikipedia = v.wiki, reihenfolge = v.nr
from (values
  ('muenchen', 'BY', 1510, null, 1),
  ('nuernberg', 'BY', 525, null, 2),
  ('augsburg', 'BY', 300, null, 3),
  ('regensburg', 'BY', 155, null, 4),
  ('wuerzburg', 'BY', 128, null, 5),
  ('ingolstadt', 'BY', 140, null, 6),
  ('bamberg', 'BY', 78, null, 7),
  ('bayreuth', 'BY', 74, null, 8),
  ('passau', 'BY', 53, null, 9),
  ('bad_fuessing', 'BY', 7, null, 10),
  ('berchtesgaden', 'BY', 8, null, 11),
  ('garmisch', 'BY', 27, null, 12),
  ('fuessen', 'BY', 15, null, 13),
  ('lindau', 'BY', 26, 'Lindau (Bodensee)', 14),
  ('stuttgart', 'BW', 630, null, 15),
  ('mannheim', 'BW', 315, null, 16),
  ('karlsruhe', 'BW', 305, null, 17),
  ('freiburg', 'BW', 235, null, 18),
  ('heidelberg', 'BW', 160, null, 19),
  ('heilbronn', 'BW', 128, null, 20),
  ('ulm', 'BW', 128, null, 21),
  ('tuebingen', 'BW', 92, null, 22),
  ('konstanz', 'BW', 85, null, 23),
  ('goeppingen', 'BW', 59, null, 24),
  ('baden_baden', 'BW', 57, null, 25),
  ('koeln', 'NW', 1080, null, 26),
  ('duesseldorf', 'NW', 630, null, 27),
  ('dortmund', 'NW', 590, null, 28),
  ('essen', 'NW', 580, null, 29),
  ('bonn', 'NW', 335, null, 30),
  ('bielefeld', 'NW', 335, null, 31),
  ('muenster', 'NW', 320, null, 32),
  ('aachen', 'NW', 250, null, 33),
  ('paderborn', 'NW', 155, null, 34),
  ('siegen', 'NW', 100, null, 35),
  ('hannover', 'NI', 545, null, 36),
  ('braunschweig', 'NI', 250, null, 37),
  ('oldenburg', 'NI', 170, 'Oldenburg (Oldb)', 38),
  ('osnabrueck', 'NI', 165, null, 39),
  ('goettingen', 'NI', 118, null, 40),
  ('lueneburg', 'NI', 78, null, 41),
  ('emden', 'NI', 50, null, 42),
  ('goslar', 'NI', 50, null, 43),
  ('frankfurt', 'HE', 775, null, 44),
  ('wiesbaden', 'HE', 285, null, 45),
  ('kassel', 'HE', 205, null, 46),
  ('marburg', 'HE', 77, null, 47),
  ('fulda', 'HE', 70, null, 48),
  ('leipzig', 'SN', 620, null, 49),
  ('dresden', 'SN', 565, null, 50),
  ('chemnitz', 'SN', 250, null, 51),
  ('zwickau', 'SN', 87, null, 52),
  ('goerlitz', 'SN', 56, null, 53),
  ('mainz', 'RP', 220, null, 54),
  ('koblenz', 'RP', 115, null, 55),
  ('trier', 'RP', 112, null, 56),
  ('kaiserslautern', 'RP', 100, null, 57),
  ('kiel', 'SH', 248, null, 58),
  ('luebeck', 'SH', 218, null, 59),
  ('flensburg', 'SH', 92, null, 60),
  ('sylt', 'SH', 9, null, 61),
  ('rostock', 'MV', 210, null, 62),
  ('schwerin', 'MV', 98, null, 63),
  ('neubrandenburg', 'MV', 63, null, 64),
  ('ruegen', 'MV', 60, null, 65),
  ('potsdam', 'BB', 185, null, 66),
  ('cottbus', 'BB', 99, null, 67),
  ('frankfurt_oder', 'BB', 57, null, 68),
  ('neuruppin', 'BB', 32, null, 69),
  ('magdeburg', 'ST', 240, null, 70),
  ('halle', 'ST', 240, null, 71),
  ('wittenberg', 'ST', 45, null, 72),
  ('wernigerode', 'ST', 32, null, 73),
  ('erfurt', 'TH', 215, null, 74),
  ('jena', 'TH', 110, null, 75),
  ('eisenach', 'TH', 42, null, 76),
  ('berlin', 'BE', 3700, null, 77),
  ('hamburg', 'HH', 1850, null, 78),
  ('bremen', 'HB', 570, null, 79),
  ('bremerhaven', 'HB', 115, null, 80),
  ('saarbruecken', 'SL', 180, null, 81)
) as v (id, land, ew, wiki, nr)
where n.spiel = 'de' and n.id = v.id;

update public.spiele set kurz = 'WieWeit?', einstieg = 'wieweit', domain = 'wieweit.com' where id = 'de';

create or replace function public.spiel_daten_lesen()
returns jsonb
language sql stable security definer set search_path = public
as $$
  select jsonb_build_object(
    'domain', coalesce((select s.domain from public.spiele s where s.art = 'haupt' order by s.reihenfolge, s.id limit 1), 'wieweit.com'),
    'spiele', coalesce((select jsonb_agg(jsonb_strip_nulls(jsonb_build_object(
                'id', s.id, 'name', s.name, 'kurz', coalesce(s.kurz, s.name), 'art', s.art, 'pfad', s.pfad, 'einstieg', s.einstieg,
                'start', coalesce(s.start, date '2026-11-01'), 'sprache', s.sprache, 'zeitzone', s.zeitzone, 'trasse', s.trasse))
              order by s.reihenfolge, s.id)
              from public.spiele s where s.art = 'haupt' and s.aktiv), '[]'::jsonb),
    'netz', coalesce((select jsonb_object_agg(s.id, jsonb_build_object(
                'orte', coalesce((select jsonb_agg(jsonb_strip_nulls(jsonb_build_object('id', o.id, 'name', o.name, 'typ', o.typ, 'lat', o.lat, 'lon', o.lon,
                                    'land', o.land, 'einwohner_tsd', o.einwohner_tsd, 'wikipedia', o.wikipedia)) order by o.reihenfolge nulls last, o.id)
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
    'regeln', public.spiel_regeln_lesen()
  );
$$;
revoke all on function public.spiel_daten_lesen() from public;
grant execute on function public.spiel_daten_lesen() to anon, authenticated, service_role;

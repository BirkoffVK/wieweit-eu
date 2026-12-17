-- 16. 12. 2026 (Kresimir): korak 1 čarobnjaka Nova karta za sve karte koje fale – 24 zemlje + 10 IR karata (neaktivne).
-- Postojeće karte ne dira (on conflict do nothing). Obris, kolodvori i ostalo: čarobnjak, korak 2 i dalje.
do $$
declare v text;
begin
  select string_agg(j, ',') into v from unnest(array['en','ro','nl','lb','pl','cs','sk','hu','uk','ka','hy','az','sv','nb','da','fi','is','et','lv','lt','au','cae','fr','es','it','tr']) j
  where not exists (select 1 from public.jezici x where x.kod = j);
  if v is not null then raise exception 'jezik ne postoji: %', v; end if;
end $$;

insert into public.karte (kod, naziv, zeitzone, jezik, bahnhof_pfad, aktiv) values
('IE', 'Ireland',      'Europe/Dublin',      'en',  '/ie/station/', false),
('MD', 'Moldova',      'Europe/Chisinau',    'ro',  '/md/gara/',    false),
('MT', 'Malta',        'Europe/Malta',       'en',  '/mt/station/', false),
('NL', 'Nederland',    'Europe/Amsterdam',   'nl',  '/nl/station/', false),
('BE', 'België',       'Europe/Brussels',    'nl',  '/be/station/', false),
('LU', 'Lëtzebuerg',   'Europe/Luxembourg',  'lb',  '/lu/gare/',    false),
('PL', 'Polska',       'Europe/Warsaw',      'pl',  '/pl/stacja/',  false),
('CZ', 'Česko',        'Europe/Prague',      'cs',  '/cz/nadrazi/', false),
('SK', 'Slovensko',    'Europe/Bratislava',  'sk',  '/sk/stanica/', false),
('HU', 'Magyarország', 'Europe/Budapest',    'hu',  '/hu/allomas/', false),
('UA', 'Ukraina',      'Europe/Kyiv',        'uk',  '/ua/vokzal/',  false),
('GE', 'Sakartvelo',   'Asia/Tbilisi',       'ka',  '/ge/sadguri/', false),
('AM', 'Hayastan',     'Asia/Yerevan',       'hy',  '/am/kayaran/', false),
('AZ', 'Azərbaycan',   'Asia/Baku',          'az',  '/az/stansiya/',false),
('SE', 'Sverige',      'Europe/Stockholm',   'sv',  '/se/station/', false),
('NO', 'Norge',        'Europe/Oslo',        'nb',  '/no/stasjon/', false),
('DK', 'Danmark',      'Europe/Copenhagen',  'da',  '/dk/station/', false),
('FI', 'Suomi',        'Europe/Helsinki',    'fi',  '/fi/asema/',   false),
('IS', 'Ísland',       'Atlantic/Reykjavik', 'is',  '/is/stod/',    false),
('EE', 'Eesti',        'Europe/Tallinn',     'et',  '/ee/jaam/',    false),
('LV', 'Latvija',      'Europe/Riga',        'lv',  '/lv/stacija/', false),
('LT', 'Lietuva',      'Europe/Vilnius',     'lt',  '/lt/stotis/',  false),
('AU', 'Australia',    'Australia/Sydney',   'au',  '/au/station/', false),
('CA', 'Canada',       'America/Toronto',    'cae', '/ca/station/', false)
on conflict (kod) do nothing;

-- IR karte: naziv iz regije na jeziku karte (kao čarobnjak: naziv[jezik] → en → de → šifra), bez adrese stranica kolodvora
insert into public.karte (kod, naziv, zeitzone, jezik, aktiv)
select r.sifra, coalesce(r.naziv ->> v.jezik, r.naziv ->> 'en', r.naziv ->> 'de', r.sifra), v.zona, v.jezik, false
from (values
  ('IR-FR', 'Europe/Paris', 'fr'), ('IR-IBER', 'Europe/Madrid', 'es'), ('IR-BRIT', 'Europe/London', 'en'),
  ('IR-JIE', 'Europe/Bucharest', 'ro'), ('IR-APEN', 'Europe/Rome', 'it'), ('IR-BENELUX', 'Europe/Brussels', 'nl'),
  ('IR-TR', 'Europe/Istanbul', 'tr'), ('IR-V4', 'Europe/Warsaw', 'pl'), ('IR-ISTOK', 'Europe/Kyiv', 'uk'),
  ('IR-NORD', 'Europe/Stockholm', 'sv')
) v(sifra, zona, jezik)
join public.ir_regije r on r.sifra = v.sifra
on conflict (kod) do nothing;

select string_agg(kod || ' ' || naziv || ' ' || zeitzone || ' ' || jezik || ' ' || coalesce(bahnhof_pfad, '-'), ' | ' order by kod) r
from public.karte where not aktiv;

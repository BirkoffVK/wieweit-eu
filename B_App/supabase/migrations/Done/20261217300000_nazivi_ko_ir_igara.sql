-- 17. 12. 2026 (Kresimir): KO i IR igre dobivaju pravi naziv umjesto naše šifre karte.
-- Naziv je isti na svim jezicima (ime marke, ne prevodi se). igre.naziv = igre.kurz.
update public.igre i
set naziv = n.naziv, kurz = n.naziv
from (values
  ('KO-EU',      'Europe'),
  ('IR-DACH',    'DACH'),
  ('IR-EXYU',    'Balkan'),
  ('IR-BENELUX', 'Benelux'),
  ('IR-BRIT',    'British Isles'),
  ('IR-FR',      'France'),
  ('IR-IBER',    'Iberia'),
  ('IR-APEN',    'Italia'),
  ('IR-NORD',    'Nordic'),
  ('IR-V4',      'Visegrád'),
  ('IR-JIE',     'Black Sea'),
  ('IR-ISTOK',   'Caucasus'),
  ('IR-TR',      'Simplon')
) as n(karta, naziv)
where i.karta = n.karta and i.razina::text in ('ko', 'ir');

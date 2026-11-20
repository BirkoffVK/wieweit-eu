-- Wie weit? – Sprint 10b: Regio igre u tablici public.spiele
-- Pokretanje: Supabase → SQL Editor → zalijepiti cijelu datoteku → Run (jednom, nakon 10a).
--
-- Odluke Kresimira (19./20. 11. 2026, A_Doku/AC_Sprint/10_Regio.md): 5 regija (Nord, Ost, West, Südwest, Bayern),
-- oznake de-regio-<ime>, URL /de/regio/<ime>/, paket pretplate (premium). Popis igara u sadržaju: content/spiele.yaml.
-- Regio igre ulaze NEaktivne (aktiv = false): ne vide se u javnom popisu (RLS), ali dani se već mogu učitati
-- (npm run supabase:tage -- --spiel nord) – strani ključ daily_offers.country → spiele.id to traži.
-- Uključivanje kod objave: update public.spiele set aktiv = true where id = 'de-regio-nord';
-- Za igrače glavne igre se ništa ne mijenja.

insert into public.spiele (id, name, art, premium, aktiv, reihenfolge, pfad) values
  ('de-regio-nord',     'Wie weit? Regio Nord',    'regio', true, false, 10, '/de/regio/nord/'),
  ('de-regio-ost',      'Wie weit? Regio Ost',     'regio', true, false, 20, '/de/regio/ost/'),
  ('de-regio-west',     'Wie weit? Regio West',    'regio', true, false, 30, '/de/regio/west/'),
  ('de-regio-suedwest', 'Wie weit? Regio Südwest', 'regio', true, false, 40, '/de/regio/suedwest/'),
  ('de-regio-bayern',   'Wie weit? Regio Bayern',  'regio', true, false, 50, '/de/regio/bayern/')
on conflict (id) do update set name = excluded.name, art = excluded.art, premium = excluded.premium,
  reihenfolge = excluded.reihenfolge, pfad = excluded.pfad;   -- aktiv se ne dira (uključuje se ručno)

-- 16. 12. 2026: „Dodaj zemlju“ na kontinentalnoj karti – svi gradovi od N stanovnika, izbor „Sve zemlje“ (KartaDodajZemlju.tsx)
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.km_dz_sve', 'de-DE', 'admin', to_jsonb('Alle Länder'::text), 'quelle'),
('admin.km_dz_sve', 'en-GB', 'admin', to_jsonb('All countries'::text), 'quelle'),
('admin.km_dz_sve', 'hr-HR', 'admin', to_jsonb('Sve zemlje'::text), 'quelle'),
('admin.km_dz_ko_h', 'de-DE', 'admin', to_jsonb('Kontinentkarte: alle Städte ab {n} Einwohnern, die noch nicht auf der Karte sind – auch in Ländern, die schon auf der Karte sind.'::text), 'quelle'),
('admin.km_dz_ko_h', 'en-GB', 'admin', to_jsonb('Continent map: all cities with at least {n} inhabitants that are not on the map yet – also in countries already on the map.'::text), 'quelle'),
('admin.km_dz_ko_h', 'hr-HR', 'admin', to_jsonb('Kontinentalna karta: svi gradovi s barem {n} stanovnika koji još nisu na karti – i u zemljama koje su već na karti.'::text), 'quelle')
on conflict do nothing;

-- 16. 12. 2026 (Kresimir): čarobnjak Nova karta – ispravak podataka postojeće karte
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.ka_uredi_titel', 'de-DE', 'admin', to_jsonb('Daten der Karte {kod}'::text), 'quelle'),
('admin.ka_uredi_titel', 'en-GB', 'admin', to_jsonb('Map data {kod}'::text), 'import'),
('admin.ka_uredi_titel', 'hr-HR', 'admin', to_jsonb('Podaci karte {kod}'::text), 'import'),
('admin.ka_uredi_ok', 'de-DE', 'admin', to_jsonb('Karte {kod} gespeichert.'::text), 'quelle'),
('admin.ka_uredi_ok', 'en-GB', 'admin', to_jsonb('Map {kod} saved.'::text), 'import'),
('admin.ka_uredi_ok', 'hr-HR', 'admin', to_jsonb('Karta {kod} spremljena.'::text), 'import')
on conflict do nothing;

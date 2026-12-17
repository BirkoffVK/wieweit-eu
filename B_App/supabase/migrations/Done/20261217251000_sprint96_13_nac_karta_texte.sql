-- Sprint 96-13: čarobnjak nacionalnih liga, korak Karta – vožnja na karti IR lige (MT, IS, LU) (de/en/hr)
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.lg_ka_voznja', 'de-DE', 'admin', to_jsonb('Fahrt auf der Karte'::text), 'quelle'),
('admin.lg_ka_voznja', 'en-GB', 'admin', to_jsonb('Drive on map'::text), 'quelle'),
('admin.lg_ka_voznja', 'hr-HR', 'admin', to_jsonb('Vožnja na karti'::text), 'quelle'),
('admin.lg_ka_vlastita', 'de-DE', 'admin', to_jsonb('eigene Karte ({karta})'::text), 'quelle'),
('admin.lg_ka_vlastita', 'en-GB', 'admin', to_jsonb('own map ({karta})'::text), 'quelle'),
('admin.lg_ka_vlastita', 'hr-HR', 'admin', to_jsonb('vlastita karta ({karta})'::text), 'quelle'),
('admin.lg_ka_voznja_tipp', 'de-DE', 'admin', to_jsonb('Für kleine Länder ohne genug Strecken (Malta, Island, Luxemburg): die nationale Liga fährt auf der Karte ihrer Interrail-Liga (Strecken, Bahnhöfe, Fahrplan), die Fragen bleiben national. Name, Adresse und Flagge bleiben das Land.'::text), 'quelle'),
('admin.lg_ka_voznja_tipp', 'en-GB', 'admin', to_jsonb('For small countries without enough routes (Malta, Iceland, Luxembourg): the national league drives on the map of its Interrail league (routes, stations, schedule), the questions stay national. Name, address and flag stay the country.'::text), 'quelle'),
('admin.lg_ka_voznja_tipp', 'hr-HR', 'admin', to_jsonb('Za male zemlje bez dovoljno trasa (Malta, Island, Luksemburg): nacionalna liga vozi na karti svoje Interrail lige (rute, kolodvori, raspored), pitanja ostaju nacionalna. Naziv, adresa i zastava ostaju zemlja.'::text), 'quelle')
on conflict do nothing;

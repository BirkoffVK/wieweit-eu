-- 87-14b (15. 12. 2026): tekstovi admina za čarobnjak Nova karta – kontinentalna karta; de-DE iz web/texte-admin/de-DE.json (build).
insert into public.ui_texte (bereich, schluessel, sprache, wert, qa) values
  ('admin', 'admin.ka_ko_neu_titel', 'hr-HR', to_jsonb('Nova kontinentalna karta'::text), 'import'),
  ('admin', 'admin.ka_ko_neu_titel', 'en-GB', to_jsonb('New continent map'::text), 'import'),
  ('admin', 'admin.ka_ko_kontinent', 'hr-HR', to_jsonb('Kontinent'::text), 'import'),
  ('admin', 'admin.ka_ko_kontinent', 'en-GB', to_jsonb('Continent'::text), 'import'),
  ('admin', 'admin.ka_ko_neu_h', 'hr-HR', to_jsonb('Šifra karte = šifra kontinenta (KO-EU). Vremenska zona sredine kontinenta. Zemlje: Igre › Interrail › Kontinenti.'::text), 'import'),
  ('admin', 'admin.ka_ko_neu_h', 'en-GB', to_jsonb('Map code = continent code (KO-EU). Time zone of the middle of the continent. Countries: Games › Interrail › Continents.'::text), 'import'),
  ('admin', 'admin.km_ko_h', 'hr-HR', to_jsonb('Kontinentalna karta: kolodvori s karata zemalja – predlažu se najveći gradovi (najveći u svakoj zemlji, zatim po stanovnicima uz razmak). Broj i razmak prilagodi pa ponovno predloži, pojedine dodaj ili makni klikom. Zemlje bez karte dolaze kad dobiju kartu.'::text), 'import'),
  ('admin', 'admin.km_ko_h', 'en-GB', to_jsonb('Continent map: stations from the country maps – the largest cities are suggested (the largest in each country, then by population with spacing). Adjust number and spacing and suggest again, add or remove single ones by clicking. Countries without a map join once they have one.'::text), 'import'),
  ('admin', 'admin.km_ko_bez_karte', 'hr-HR', to_jsonb('Još bez karte (nisu na kontinentalnoj karti): {laender}'::text), 'import'),
  ('admin', 'admin.km_ko_bez_karte', 'en-GB', to_jsonb('No map yet (not on the continent map): {laender}'::text), 'import')
on conflict do nothing;

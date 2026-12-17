-- 16. 12. 2026 (Kresimir): čarobnjak Nova karta – korak 7 samo pravila rute, korak 8 rute
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.ka_s_pravila', 'de-DE', 'admin', to_jsonb('Streckenregeln'::text), 'quelle'),
('admin.ka_s_pravila', 'en-GB', 'admin', to_jsonb('Route rules'::text), 'import'),
('admin.ka_s_pravila', 'hr-HR', 'admin', to_jsonb('Pravila rute'::text), 'import')
on conflict do nothing;
select string_agg(sprache||'='||(wert#>>'{}'), ', ') r from public.ui_texte where schluessel in ('admin.ka_s_pravila','admin.app_gen_strecken_titel') and sprache='hr-HR';

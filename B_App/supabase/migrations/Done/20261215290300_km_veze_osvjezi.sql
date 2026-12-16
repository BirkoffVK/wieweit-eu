-- 15. 12. 2026 (Kresimir): Nova karta › korak 3 – veze se slažu samo na gumb; de-DE u texte-admin.
insert into public.ui_texte (bereich, schluessel, sprache, wert, qa) values
  ('admin', 'admin.km_veze_osvjezi', 'hr-HR', to_jsonb('Osvježi veze'::text), 'import'),
  ('admin', 'admin.km_veze_osvjezi', 'en-GB', to_jsonb('Rebuild connections'::text), 'import')
on conflict do nothing;

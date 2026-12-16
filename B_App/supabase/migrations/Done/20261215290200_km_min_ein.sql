-- 15. 12. 2026 (Kresimir): Nova karta › korak 3 – polje „najmanje stanovnika“ za prijedlog kolodvora (kontinent zadano 100.000); de-DE u texte-admin.
insert into public.ui_texte (bereich, schluessel, sprache, wert, qa) values
  ('admin', 'admin.km_min_ein', 'hr-HR', to_jsonb('Najmanje stanovnika'::text), 'import'),
  ('admin', 'admin.km_min_ein', 'en-GB', to_jsonb('Min. population'::text), 'import')
on conflict do nothing;

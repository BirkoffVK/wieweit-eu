-- Sprint 81-13 (Kresimir 11. 12. 2026): slike kolodvora – prevelike slike se smanjuju, greška kod jednog kolodvora ne prekida ostale.
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.ks_preskoceno', 'de-DE', 'admin', to_jsonb('{n} übersprungen (Fehler): {liste}. Erneut starten versucht nur diese.'::text), 'quelle'),
('admin.ks_preskoceno', 'en-GB', 'admin', to_jsonb('{n} skipped (error): {liste}. Starting again tries only these.'::text), 'import'),
('admin.ks_preskoceno', 'hr-HR', 'admin', to_jsonb('{n} preskočeno (greška): {liste}. Ponovno pokretanje pokušava samo njih.'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

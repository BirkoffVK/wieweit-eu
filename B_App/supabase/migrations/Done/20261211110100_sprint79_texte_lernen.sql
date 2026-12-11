-- 20261211110100_sprint79_texte_lernen: tekstovi admina (de/en/hr)
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.jz_f_lernen', 'de-DE', 'admin', to_jsonb('Lernen'::text), 'quelle'),
('admin.jz_f_lernen', 'en-GB', 'admin', to_jsonb('Lernen'::text), 'import'),
('admin.jz_f_lernen', 'hr-HR', 'admin', to_jsonb('Lernen'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

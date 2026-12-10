-- 78-02: tekstovi okvira čarobnjaka
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.cb_stanje_gotovo', 'de-DE', 'admin', to_jsonb('erledigt'::text), 'quelle'),
('admin.cb_stanje_nedostaje', 'de-DE', 'admin', to_jsonb('fehlt'::text), 'quelle'),
('admin.cb_stanje_ceka', 'de-DE', 'admin', to_jsonb('wartet auf Veröffentlichung'::text), 'quelle'),
('admin.cb_stanje_gotovo', 'en-GB', 'admin', to_jsonb('done'::text), 'import'),
('admin.cb_stanje_nedostaje', 'en-GB', 'admin', to_jsonb('missing'::text), 'import'),
('admin.cb_stanje_ceka', 'en-GB', 'admin', to_jsonb('waiting for publication'::text), 'import'),
('admin.cb_stanje_gotovo', 'hr-HR', 'admin', to_jsonb('gotovo'::text), 'import'),
('admin.cb_stanje_nedostaje', 'hr-HR', 'admin', to_jsonb('nedostaje'::text), 'import'),
('admin.cb_stanje_ceka', 'hr-HR', 'admin', to_jsonb('čeka objavu'::text), 'import')
on conflict do nothing;

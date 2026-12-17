-- 16. 12. 2026 (Kresimir): Čarobnjaci › Nacionalne lige – najprije izbor IR lige, pa samo zemlje te IR lige (Liga.tsx).
begin;
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.lg_ir_liga', 'de-DE', 'admin', to_jsonb('IR-Liga'::text), 'quelle'),
('admin.lg_ir_liga', 'en-GB', 'admin', to_jsonb('IR league'::text), 'import'),
('admin.lg_ir_liga', 'hr-HR', 'admin', to_jsonb('IR liga'::text), 'import'),
('admin.lg_bez_ir', 'de-DE', 'admin', to_jsonb('ohne IR-Liga'::text), 'quelle'),
('admin.lg_bez_ir', 'en-GB', 'admin', to_jsonb('no IR league'::text), 'import'),
('admin.lg_bez_ir', 'hr-HR', 'admin', to_jsonb('bez IR lige'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;
commit;

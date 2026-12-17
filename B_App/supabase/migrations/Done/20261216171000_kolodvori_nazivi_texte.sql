-- 16. 12. 2026: korak 4 čarobnjaka Nova karta – gumb „svi jezici, samo što nedostaje“ (KartaSadrzaj.tsx)
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.kn_svi', 'de-DE', 'admin', to_jsonb('Alle Sprachen – fehlende Namen aus Wikidata'::text), 'quelle'),
('admin.kn_svi_ok', 'de-DE', 'admin', to_jsonb('{n} fehlende Namen in {j} Sprachen gespeichert (vorhandene Namen bleiben).'::text), 'quelle'),
('admin.kn_svi', 'en-GB', 'admin', to_jsonb('All languages – missing names from Wikidata'::text), 'quelle'),
('admin.kn_svi_ok', 'en-GB', 'admin', to_jsonb('{n} missing names saved in {j} languages (existing names stay).'::text), 'quelle'),
('admin.kn_svi', 'hr-HR', 'admin', to_jsonb('Svi jezici – nazivi koji nedostaju iz Wikidate'::text), 'quelle'),
('admin.kn_svi_ok', 'hr-HR', 'admin', to_jsonb('Spremljeno {n} naziva koji su nedostajali na {j} jezika (postojeći ostaju).'::text), 'quelle')
on conflict do nothing;

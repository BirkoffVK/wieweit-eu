-- 14. 12. 2026 (Kresimir): izvori pitanja za 13 zemalja bez izvora – nacionalna pitanja ed_03 (Haiku + Sonnet Batch).
-- Belgija i Luksemburg kao Švicarska (više jezika, jedna igra), Malta na engleskom + malteški.
insert into public.zielgruppen (id, sprache, gebiet, name, sortierung, dodatni_jezici) values
('en-IE', 'en', 'IE', 'Irska', (select coalesce(max(sortierung), 0) + 1 from public.zielgruppen), '{}'),
('nl-BE', 'nl', 'BE', 'Belgija', (select coalesce(max(sortierung), 0) + 2 from public.zielgruppen), array['fr', 'de']),
('lb-LU', 'lb', 'LU', 'Luksemburg', (select coalesce(max(sortierung), 0) + 3 from public.zielgruppen), array['fr', 'de']),
('et-EE', 'et', 'EE', 'Estonija', (select coalesce(max(sortierung), 0) + 4 from public.zielgruppen), '{}'),
('lv-LV', 'lv', 'LV', 'Latvija', (select coalesce(max(sortierung), 0) + 5 from public.zielgruppen), '{}'),
('lt-LT', 'lt', 'LT', 'Litva', (select coalesce(max(sortierung), 0) + 6 from public.zielgruppen), '{}'),
('sq-AL', 'sq', 'AL', 'Albanija', (select coalesce(max(sortierung), 0) + 7 from public.zielgruppen), '{}'),
('ro-MD', 'ro', 'MD', 'Moldavija', (select coalesce(max(sortierung), 0) + 8 from public.zielgruppen), '{}'),
('sr-ME', 'sr', 'ME', 'Crna Gora', (select coalesce(max(sortierung), 0) + 9 from public.zielgruppen), '{}'),
('en-MT', 'en', 'MT', 'Malta', (select coalesce(max(sortierung), 0) + 10 from public.zielgruppen), array['mt']),
('ka-GE', 'ka', 'GE', 'Gruzija', (select coalesce(max(sortierung), 0) + 11 from public.zielgruppen), '{}'),
('hy-AM', 'hy', 'AM', 'Armenija', (select coalesce(max(sortierung), 0) + 12 from public.zielgruppen), '{}'),
('az-AZ', 'az', 'AZ', 'Azerbajdžan', (select coalesce(max(sortierung), 0) + 13 from public.zielgruppen), '{}')
on conflict (id) do nothing;

-- 87-12 IR-TR: izvor pitanja tr-SIMPLON (osnovni tr, dodatni de, fr, nl, at), izdanje 02
insert into public.zielgruppen (id, sprache, gebiet, name, sortierung, dodatni_jezici)
values ('tr-SIMPLON', 'tr', 'IR-TR', 'Interrail – Simplon', (select coalesce(max(sortierung), 0) + 1 from public.zielgruppen), array['de', 'fr', 'nl', 'at']::text[])
on conflict (id) do nothing;

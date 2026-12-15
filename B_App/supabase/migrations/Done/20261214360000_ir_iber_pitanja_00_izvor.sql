-- 87-12 IR-IBER: izvor pitanja es-IBER (osnovni es, dodatni pt, en), izdanje 02
insert into public.zielgruppen (id, sprache, gebiet, name, sortierung, dodatni_jezici)
values ('es-IBER', 'es', 'IR-IBER', 'Interrail – Iberija', (select coalesce(max(sortierung), 0) + 1 from public.zielgruppen), array['pt', 'en']::text[])
on conflict (id) do nothing;

-- 87-12 IR-BRIT: izvor pitanja en-BRIT (osnovni en, dodatni –), izdanje 02
insert into public.zielgruppen (id, sprache, gebiet, name, sortierung, dodatni_jezici)
values ('en-BRIT', 'en', 'IR-BRIT', 'Interrail – Britanski otoci', (select coalesce(max(sortierung), 0) + 1 from public.zielgruppen), array[]::text[])
on conflict (id) do nothing;

-- 87-12 IR-V4: izvor pitanja pl-V4 (osnovni pl, dodatni cs, sk, hu), izdanje 02
insert into public.zielgruppen (id, sprache, gebiet, name, sortierung, dodatni_jezici)
values ('pl-V4', 'pl', 'IR-V4', 'Interrail – Srednja Europa (V4)', (select coalesce(max(sortierung), 0) + 1 from public.zielgruppen), array['cs', 'sk', 'hu']::text[])
on conflict (id) do nothing;

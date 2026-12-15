-- 87-12 IR-JIE: izvor pitanja ro-JIE (osnovni ro, dodatni bg, el, sq), izdanje 02
insert into public.zielgruppen (id, sprache, gebiet, name, sortierung, dodatni_jezici)
values ('ro-JIE', 'ro', 'IR-JIE', 'Interrail – Jugoistok', (select coalesce(max(sortierung), 0) + 1 from public.zielgruppen), array['bg', 'el', 'sq']::text[])
on conflict (id) do nothing;

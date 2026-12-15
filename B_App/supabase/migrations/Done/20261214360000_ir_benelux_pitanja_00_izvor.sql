-- 87-12 IR-BENELUX: izvor pitanja nl-BENELUX (osnovni nl, dodatni fr, de), izdanje 02
insert into public.zielgruppen (id, sprache, gebiet, name, sortierung, dodatni_jezici)
values ('nl-BENELUX', 'nl', 'IR-BENELUX', 'Interrail – Benelux', (select coalesce(max(sortierung), 0) + 1 from public.zielgruppen), array['fr', 'de']::text[])
on conflict (id) do nothing;

-- 87-12 IR-ISTOK: izvor pitanja uk-ISTOK (osnovni uk, dodatni ka, hy, az), izdanje 02
insert into public.zielgruppen (id, sprache, gebiet, name, sortierung, dodatni_jezici)
values ('uk-ISTOK', 'uk', 'IR-ISTOK', 'Interrail – Istok i Kavkaz', (select coalesce(max(sortierung), 0) + 1 from public.zielgruppen), array['ka', 'hy', 'az']::text[])
on conflict (id) do nothing;

-- 87-12 IR-NORD: izvor pitanja sv-NORD (osnovni sv, dodatni nb, da, fi, is, et, lv, lt), izdanje 02
insert into public.zielgruppen (id, sprache, gebiet, name, sortierung, dodatni_jezici)
values ('sv-NORD', 'sv', 'IR-NORD', 'Interrail – Sjever i Baltik', (select coalesce(max(sortierung), 0) + 1 from public.zielgruppen), array['nb', 'da', 'fi', 'is', 'et', 'lv', 'lt']::text[])
on conflict (id) do nothing;

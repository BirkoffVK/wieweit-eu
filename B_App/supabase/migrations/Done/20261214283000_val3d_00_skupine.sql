-- Treći val (d) prijevoda 152 zajedničkih pitanja (ru/az/hy/ka) iz en-GB, Haiku agenti + Claudeova provjera, 14. 12. 2026. Izvor: B_App/_tmp/prijevod_152_val1/sql_bauen.py – ne uređivati ručno.
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'ru-RU', 'ru', 'RU', 'Русский – Россия', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'az-AZ', 'az', 'AZ', 'Azərbaycan dili – Azərbaycan', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'hy-AM', 'hy', 'AM', 'Հայերեն – Հայաստան', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'ka-GE', 'ka', 'GE', 'ქართული – საქართველო', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;

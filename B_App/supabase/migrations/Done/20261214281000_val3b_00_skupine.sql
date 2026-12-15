-- Treći val (b) prijevoda 152 zajedničkih pitanja (sv/nb/da/fi/is) iz en-GB, Haiku agenti + Claudeova provjera, 14. 12. 2026. Izvor: B_App/_tmp/prijevod_152_val1/sql_bauen.py – ne uređivati ručno.
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'sv-SE', 'sv', 'SE', 'Svenska – Sverige', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'nb-NO', 'nb', 'NO', 'Norsk – Norge', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'da-DK', 'da', 'DK', 'Dansk – Danmark', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'fi-FI', 'fi', 'FI', 'Suomi – Suomi', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'is-IS', 'is', 'IS', 'Íslenska – Ísland', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;

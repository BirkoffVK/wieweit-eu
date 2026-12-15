-- Treći val (c) prijevoda 152 zajedničkih pitanja (et/lv/lt/ga/mt) iz en-GB, Haiku agenti + Claudeova provjera, 14. 12. 2026. Izvor: B_App/_tmp/prijevod_152_val1/sql_bauen.py – ne uređivati ručno.
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'et-EE', 'et', 'EE', 'Eesti – Eesti', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'lv-LV', 'lv', 'LV', 'Latviešu – Latvija', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'lt-LT', 'lt', 'LT', 'Lietuvių – Lietuva', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'ga-IE', 'ga', 'IE', 'Gaeilge – Éire', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'mt-MT', 'mt', 'MT', 'Malti – Malta', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;

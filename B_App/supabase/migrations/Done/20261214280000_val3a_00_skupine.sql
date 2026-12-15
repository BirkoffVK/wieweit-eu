-- Treći val (a) prijevoda 152 zajedničkih pitanja (pl/cs/sk/hu/uk) iz en-GB, Haiku agenti + Claudeova provjera, 14. 12. 2026. Izvor: B_App/_tmp/prijevod_152_val1/sql_bauen.py – ne uređivati ručno.
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'pl-PL', 'pl', 'PL', 'Polski – Polska', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'cs-CZ', 'cs', 'CZ', 'Čeština – Česko', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'sk-SK', 'sk', 'SK', 'Slovenčina – Slovensko', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'hu-HU', 'hu', 'HU', 'Magyar – Magyarország', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'uk-UA', 'uk', 'UA', 'Українська – Україна', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;

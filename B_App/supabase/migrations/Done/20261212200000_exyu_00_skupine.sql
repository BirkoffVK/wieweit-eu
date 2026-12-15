-- sl-SI / mk-MK / sq-XK iz hr-HR (Haiku agenti + Claudeova lokalna pitanja i pregled), 12. 12. 2026. Izvor: B_App/_tmp/exyu_prijevod/sql_bauen.py – ne uređivati ručno.
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'sl-SI', 'sl', 'SI', 'Slovenščina – Slovenija', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'mk-MK', 'mk', 'MK', 'Македонски – Северна Македонија', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'sq-XK', 'sq', 'XK', 'Shqip – Kosovë', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;

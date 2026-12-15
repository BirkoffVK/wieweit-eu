-- Drugi val prijevoda 152 zajedničkih pitanja (es/pt/brp) iz en-GB, Haiku agenti + Claudeova provjera, 14. 12. 2026. Izvor: B_App/_tmp/prijevod_152_val1/sql_bauen.py – ne uređivati ručno.
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'es-ES', 'es', 'ES', 'Español – España', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'pt-PT', 'pt', 'PT', 'Português – Portugal', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'pt-BR', 'brp', 'BR', 'Português – Brasil', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;

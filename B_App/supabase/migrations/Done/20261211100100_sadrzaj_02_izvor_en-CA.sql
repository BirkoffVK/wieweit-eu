-- Izvor pitanja en-CA (English – Canada), neaktivan; potreban za Vožnju i Duel en-CA.
-- Generira B_App/_tmp/sql_upis_2026-12-11.py – ne uređivati ručno.
begin;
update public.zielgruppen set sortierung = sortierung + 1 where sortierung >= 13;
insert into public.zielgruppen (id, sprache, gebiet, name, sortierung, aktiv) values ('en-CA', 'en', 'CA', 'English – Canada', 13, false)
on conflict (id) do nothing;
commit;

-- 87-12 (13. 12. 2026): izvor pitanja za Interrail Ex-Yu. Osnovni jezik hr, dodatni sr, bs, sl, mk, sq.
-- Dodatni jezici zasad sr, bs – sl, mk, sq tek kad budu u tablici jezici (provjera izvor:dodatni_jezik); tekstovi na sl, mk, sq su već upisani.
-- Pitanja: razina ir:IR-EXYU, typ offen, bez odobrenja (freigabe = false). Za igru: jezici sl, mk, sq još nisu u tablici jezici.
insert into public.zielgruppen (id, sprache, gebiet, name, sortierung, dodatni_jezici)
values ('hr-EXYU', 'hr', 'IR-EXYU', 'Interrail – Ex-Yu', (select coalesce(max(sortierung), 0) + 1 from public.zielgruppen), array['sr', 'bs'])
on conflict (id) do nothing;

-- 87-10 (13. 12. 2026): izvor pitanja za Interrail DACH. Osnovni jezik de, dodatni at (bez vlastitih redaka – pada na de), chd (ß → ss), chf, chi.
-- Pitanja: razina ir:IR-DACH, typ offen, bez odobrenja (freigabe = false) – odobrenje i „izdanje gotovo“ u adminu, zatim igra na karti IR-DACH.
insert into public.zielgruppen (id, sprache, gebiet, name, sortierung, dodatni_jezici)
values ('de-DACH', 'de', 'IR-DACH', 'Interrail – DACH', (select coalesce(max(sortierung), 0) + 1 from public.zielgruppen), array['at', 'chd', 'chf', 'chi'])
on conflict (id) do nothing;

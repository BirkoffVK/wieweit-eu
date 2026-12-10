-- Duel ed_02 de-DE: uključivanje (Kresimir 9. 12. 2026: „upiši de-DE ed_02 kao aktivna pitanja“)
update public.duell_fragen set aktiv = true where zielgruppe = 'de-DE' and edition = 'ed_02' and aktiv = false;
-- status izdanja u adminu (isto što radi admin_duell_izdanje_status_setzen)
insert into public.duell_izdanje_status (edition, zielgruppe, status, geaendert) values ('ed_02', 'de-DE', 'fertig', now())
on conflict (edition, zielgruppe) do update set status = excluded.status, geaendert = now();

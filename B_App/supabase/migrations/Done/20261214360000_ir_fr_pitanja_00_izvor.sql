-- 87-12 IR-FR: izvor pitanja fr-FRMC (osnovni fr, dodatni chf), izdanje 02
insert into public.zielgruppen (id, sprache, gebiet, name, sortierung, dodatni_jezici)
values ('fr-FRMC', 'fr', 'IR-FR', 'Interrail – Francuska i Monako', (select coalesce(max(sortierung), 0) + 1 from public.zielgruppen), array['chf']::text[])
on conflict (id) do nothing;

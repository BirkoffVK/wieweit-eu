-- 87-12 IR-APEN: izvor pitanja it-APEN (osnovni it, dodatni mt, en, chi), izdanje 02
insert into public.zielgruppen (id, sprache, gebiet, name, sortierung, dodatni_jezici)
values ('it-APEN', 'it', 'IR-APEN', 'Interrail – Apenini i Malta', (select coalesce(max(sortierung), 0) + 1 from public.zielgruppen), array['mt', 'en', 'chi']::text[])
on conflict (id) do nothing;

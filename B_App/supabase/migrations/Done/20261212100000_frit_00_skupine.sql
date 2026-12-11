-- fr-FR / it-IT iz de-CH (chf/chi) + Claudeova lokalna pitanja i pregled, 12. 12. 2026. Izvor: B_App/_tmp/frit_sadrzaj/sql_bauen.py – ne uređivati ručno.
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'fr-FR', 'fr', 'FR', 'Français – France', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;
insert into public.zielgruppen (id, sprache, gebiet, name, dodatni_jezici, sortierung)
select 'it-IT', 'it', 'IT', 'Italiano – Italia', '{}', coalesce(max(sortierung), 0) + 1 from public.zielgruppen
on conflict (id) do nothing;

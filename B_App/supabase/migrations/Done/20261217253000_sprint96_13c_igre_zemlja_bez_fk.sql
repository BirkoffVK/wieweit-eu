-- Sprint 96-13c (17. 12. 2026): HITNO – druga veza igre → karte (igre.zemlja) učinila je ugniježđeni upit PostgREST-a
-- `igre … karte(zeitzone)` (Edge fahrt, admin) dvosmislenim (PGRST201) → igra „Izvan mreže“. Stupac ostaje, bez stranog ključa.
alter table public.igre drop constraint if exists igre_zemlja_fkey;
notify pgrst, 'reload schema';

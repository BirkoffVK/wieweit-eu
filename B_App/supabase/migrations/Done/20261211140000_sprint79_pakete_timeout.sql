-- Sprint 79 (11. 12.): Spiel starten › Pakete pao na „statement timeout“ (authenticated = 8 s).
-- admin_pakete_igra najprije preračuna razine svih pitanja (katalog_stufen_aktualisieren), pa slaže pakete –
-- s hladnom bazom to prelazi 8 s. PostgREST primjenjuje statement_timeout iz postavki funkcije.
alter function public.admin_pakete_igra(text) set statement_timeout = '120s';
notify pgrst, 'reload schema';

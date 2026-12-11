-- Sprint 78 (Kresimir 10. 12. 2026: „Spiel starten“ stao na 5. koraku): pri novom stvaranju tablica (Sprint 77) izgubljen je SELECT za
-- authenticated na netz_orte / netz_kanten. Admin ih čita izravno (Pokretanje: broj kolodvora i veza; Novi jezik sučelja: kolodvori).
-- Policy netz_*_admin (is_admin()) i dalje propušta samo admina; anon ostaje bez pristupa.
grant select on public.netz_orte, public.netz_kanten to authenticated;

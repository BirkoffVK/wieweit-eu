-- 15. 12. 2026 (Kresimir: „složi boje za pozadine i krajolike“; dogovor od jutra: boje novih karata na kraju SQL-om).
-- Boje zemlje (A, B, C) istom funkcijom kao admin (admin_karta_farben_setzen, Nova karta › 9 Pozadina), kao admin:
--   karte zemalja: prijedlog iz kataloga paleta (farben_katalog) – AL, BG, ES, FR, GR, IT, ME, MK, PT, RO, SI, TR, XK;
--   IR-DACH = DE, IR-EXYU = HR (gumb „Boje kao …“; tijekom vožnje boja ionako prati državu kolodvora – 87-06c);
--   KO-EU: ublažena plava i zlatna zastave EU, svijetla treća (kao krem ostalih paleta).
-- Krajolici: sve zemlje imaju krajolik cijele zemlje u spremniku „krajolici“; IR i KO karte ih uzimaju s karata zemalja (karta_pozadina) – ništa za upis.
do $$
declare v_admin uuid; x record;
begin
  select user_id into v_admin from public.admins order by user_id limit 1;
  perform set_config('request.jwt.claims', json_build_object('sub', v_admin, 'role', 'authenticated', 'aal', 'aal2')::text, true);
  for x in
    select k.kod, f.a, f.b, f.c from public.karte k join public.farben_katalog f on f.land = k.kod where k.farben is null
    union all select 'IR-DACH', farben ->> 'a', farben ->> 'b', farben ->> 'c' from public.karte where kod = 'DE'
    union all select 'IR-EXYU', farben ->> 'a', farben ->> 'b', farben ->> 'c' from public.karte where kod = 'HR'
    union all select 'KO-EU', '#3E5C9A', '#D8B54A', '#F5F3EE'
  loop
    perform public.admin_karta_farben_setzen(x.kod, x.a, x.b, x.c);
  end loop;
end $$;

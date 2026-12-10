-- Kresimir 9. 12. 2026: „prebaci sva pitanja hr i gb u odobreno“ – istim admin funkcijama kao Admin › Editor / Izdanja.
--   Vožnja ed 02 en-GB: odobrenje svih pitanja + „Izdanje gotovo“ (hr-HR je već odobreno i gotovo)
--   Duel ed_02 hr-HR i en-GB: „Izdanje gotovo“ (= pitanja aktivna)
do $$
declare
  u uuid := (select user_id from public.admins order by user_id limit 1);
  n int;
begin
  perform set_config('request.jwt.claims', json_build_object('sub', u, 'role', 'authenticated', 'aal', 'aal2')::text, true);
  n := public.admin_ed_freigabe('en-GB', '02', (select array_agg(code) from public.katalog_fragen where zielgruppe = 'en-GB' and edition = '02'), true);
  raise notice 'freigabe en-GB: %', n;
  perform public.admin_izdanje_status_setzen('en-GB', '02', 'fertig');
  raise notice 'duel hr-HR: %', public.admin_duell_izdanje_status_setzen('hr-HR', 'ed_02', 'fertig');
  raise notice 'duel en-GB: %', public.admin_duell_izdanje_status_setzen('en-GB', 'ed_02', 'fertig');
end $$;

-- Test 24. 11. 2026 (odluka Kresimira): „Heutige Fahrten löschen“ u Mehr, samo u Testmodusu.
-- Briše današnje vožnje (sve lige) jednog igrača s odgovorima, prijavama i događajima (kaskadno),
-- današnje Erfolge, pa ponovo računa Bahnpunkte i napredak. Duel i lige ostaju.
-- Poziva ga samo Edge Function `fahrt` (service_role) i samo kad je postavljen WIEWEIT_TESTMODUS=1.
-- Dnevna statistika (answer_daily_stats, daily_summary) se popravi sama pri sljedećem satnom izračunu.
create or replace function public.test_heute_loeschen(p_user uuid)
returns integer
language plpgsql security definer set search_path = public
as $$
declare
  v_heute date := (now() at time zone 'Europe/Berlin')::date;
  v_n integer;
begin
  delete from public.journeys j
   using public.daily_offers o
   where o.id = j.daily_offer_id
     and j.owner_id = p_user
     and o.game_date = v_heute;
  get diagnostics v_n = row_count;

  delete from public.erfolge_erreicht
   where user_id = p_user
     and am >= (v_heute::timestamp at time zone 'Europe/Berlin');

  perform public.fortschritt_berechnen(p_user);
  return v_n;
end;
$$;
revoke all on function public.test_heute_loeschen(uuid) from public, anon, authenticated;
grant execute on function public.test_heute_loeschen(uuid) to service_role;

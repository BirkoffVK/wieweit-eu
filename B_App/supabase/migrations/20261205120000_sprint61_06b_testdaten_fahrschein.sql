-- Sprint 61-06 (dopuna, 4. 12. 2026): testni izazivači u duelu trebaju Fahrschein (izazov iz lige ga strogo traži – okidač fs_duell_neu).
-- Server (Edge Function fahrt, radnja „testdaten“) nema izravno pravo pisanja u fahrscheine (zaštita plaćanja) – zato ova funkcija:
-- jedna besplatna karta (art frei, grund admin, 1 dan) po igraču, SAMO za testne igrače (testdaten_spieler).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create or replace function public.testdaten_fahrschein(p_users uuid[])
returns integer
language plpgsql security definer set search_path = ''
as $$
declare
  n integer;
begin
  insert into public.fahrscheine (user_id, art, grund, menge, rest, gueltig_bis)
  select u, 'frei', 'admin', 1, 1, now() + interval '1 day'
    from unnest(p_users) u
   where exists (select 1 from public.testdaten_spieler t where t.user_id = u);
  get diagnostics n = row_count;
  return n;
end;
$$;
revoke all on function public.testdaten_fahrschein(uuid[]) from public, anon, authenticated;
grant execute on function public.testdaten_fahrschein(uuid[]) to service_role;

notify pgrst, 'reload schema';

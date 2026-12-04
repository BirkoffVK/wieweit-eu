-- Sprint 39b (nalaz Android 27. 11. 2026): bin_tester() po računu u auth.users, ne po claimovima JWT-a.
-- Simptom: na mobitelu (sesija vraćena iz pohrane, PWA) Testmodus se ne pojavi, a Edge Function (ist_tester po uid) radi.
-- Access token nosi e-poštu i is_anonymous iz trenutka izdavanja – nakon povezivanja anonimnog igrača s e-poštom / Googleom
-- spremljeni token do osvježenja (do 1 h) još kaže „anonimno, bez e-pošte“. Sada igra i server odlučuju isto (ist_tester).
-- Pokretanje: SQL Editor → Run (nakon 20261127210000_sprint39_testmodus.sql). Idempotentno.
create or replace function public.bin_tester()
returns boolean
language sql stable security definer set search_path = ''
as $$
  select coalesce(public.ist_tester((select auth.uid())), false);
$$;
revoke all on function public.bin_tester() from public, anon;
grant execute on function public.bin_tester() to authenticated;

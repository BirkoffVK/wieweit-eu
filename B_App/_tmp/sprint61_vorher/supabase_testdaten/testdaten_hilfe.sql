-- Wie weit? – pomoćne funkcije za testne podatke (web/scripts/testdaten.mjs). SAMO DEV PROJEKT.
-- Ovo NIJE migracija (namjerno izvan supabase/migrations) – ne ide u pravu bazu.
-- Pokretanje: SQL Editor (dev projekt) → Run, jednom prije `npm run testdaten`. Idempotentno.
-- Brisanje funkcija kad više ne trebaju: drop function public.testdaten_trigger(boolean), public.testdaten_als_gast(uuid[]);

-- Okidači napretka (Bahnpunkte/Erfolge) računaju sve za igrača pri SVAKOM retku – kod uvoza tisuća vožnji i desetaka
-- tisuća odgovora to traje satima. Skripta ih isključi za vrijeme uvoza i na kraju računa napredak jednom po igraču.
create or replace function public.testdaten_trigger(p_an boolean)
returns void
language plpgsql security definer set search_path = public
as $$
begin
  if p_an then
    alter table public.journeys enable trigger fs_journeys;
    alter table public.journey_answers enable trigger fs_answers_ins;
    alter table public.journey_answers enable trigger fs_answers_upd;
    alter table public.liga_mitglieder enable trigger fs_liga;
    alter table public.duelle enable trigger fs_duelle;
  else
    alter table public.journeys disable trigger fs_journeys;
    alter table public.journey_answers disable trigger fs_answers_ins;
    alter table public.journey_answers disable trigger fs_answers_upd;
    alter table public.liga_mitglieder disable trigger fs_liga;
    alter table public.duelle disable trigger fs_duelle;
  end if;
end;
$$;
revoke all on function public.testdaten_trigger(boolean) from public, anon, authenticated;
grant execute on function public.testdaten_trigger(boolean) to service_role;

-- Testni gost: korisnik se stvara preko Admin API (GoTrue popuni sve stupce), a ovdje postaje gost kao nakon
-- signInAnonymously (is_anonymous, bez e-pošte). Dira samo korisnike s user_metadata.testdaten = true.
create or replace function public.testdaten_als_gast(p_ids uuid[])
returns integer
language plpgsql security definer set search_path = public, auth
as $$
declare
  n integer;
begin
  update auth.users u
     set is_anonymous = true,
         email = null,
         email_confirmed_at = null,
         raw_app_meta_data = jsonb_build_object('provider', 'anonymous', 'providers', jsonb_build_array('anonymous'))
   where u.id = any (p_ids)
     and coalesce(u.raw_user_meta_data ->> 'testdaten', '') = 'true';
  get diagnostics n = row_count;
  delete from auth.identities i
   where i.user_id = any (p_ids)
     and exists (select 1 from auth.users u where u.id = i.user_id and coalesce(u.raw_user_meta_data ->> 'testdaten', '') = 'true');
  return n;
end;
$$;
revoke all on function public.testdaten_als_gast(uuid[]) from public, anon, authenticated;
grant execute on function public.testdaten_als_gast(uuid[]) to service_role;

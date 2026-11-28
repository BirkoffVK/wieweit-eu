-- Sprint 39 – Testmodus samo za testere (odluka Kresimira 27. 11. 2026, 15:13–15:15):
-- umjesto globalnog prekidača (TESTMODUS u kodu + secret WIEWEIT_TESTMODUS) testne mogućnosti (izbor dana, „Tag zurücksetzen“,
-- „Feier testen“, brojevi kao odgovori, erkennung-ispis) vide i smiju koristiti samo prijavljeni računi čija je e-pošta
-- u postavci `testmodus_emails` (Admin → Einstellungen, do 5 adresa odvojenih zarezom; prazno = nitko).
--   bin_tester()            – za igru (authenticated): je li prijavljeni korisnik tester
--   ist_tester(p_uid)       – za Edge Function (service_role): isto po user_id
-- Secret WIEWEIT_TESTMODUS ostaje glavni prekidač (0 = gasi sve testere odjednom); zadano 1.

alter table public.fahrschein_einstellungen drop constraint if exists fahrschein_einstellungen_typ_check;
alter table public.fahrschein_einstellungen add constraint fahrschein_einstellungen_typ_check check (typ in ('zahl', 'zeit', 'text', 'emails'));

insert into public.fahrschein_einstellungen (schluessel, wert, typ, bereich, reihenfolge, hinweis) values
  ('testmodus_emails', 'nova.rjesenja@gmail.com', 'emails', 'test', 90,
   'Testmodus: do 5 e-mail adresa, odvojene zarezom – samo ti računi (prijavljeni) vide testne gumbe, biraju dan i smiju upisivati brojeve kao odgovore. Prazno = nitko.')
on conflict (schluessel) do nothing;

-- admin_einstellung_setzen: novi tip „emails“ (do 5 adresa, mala slova, bez razmaka)
create or replace function public.admin_einstellung_setzen(p_schluessel text, p_wert text)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  e public.fahrschein_einstellungen;
  v_wert text := btrim(coalesce(p_wert, ''));
  v_fenster text;
  v_mails text[];
  v_m text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into e from public.fahrschein_einstellungen where schluessel = p_schluessel and bereich <> 'alt';
  if e.schluessel is null then raise exception 'einstellung_unbekannt' using errcode = 'P0001'; end if;
  if e.typ = 'zahl' and v_wert !~ '^\d{1,6}$' then raise exception 'einstellung_zahl' using errcode = 'P0001'; end if;
  if e.typ = 'zeit' and v_wert !~ '^([01]\d|2[0-3]):[0-5]\d$' then raise exception 'einstellung_zeit' using errcode = 'P0001'; end if;
  if e.typ = 'text' and length(v_wert) > 200 then raise exception 'einstellung_text' using errcode = 'P0001'; end if;
  if e.typ = 'emails' then
    v_mails := array_remove(regexp_split_to_array(lower(regexp_replace(v_wert, '\s', '', 'g')), ','), '');
    if coalesce(array_length(v_mails, 1), 0) > 5 then raise exception 'einstellung_emails' using errcode = 'P0001'; end if;
    foreach v_m in array v_mails loop
      if v_m !~ '^[^@\s,]+@[^@\s,]+\.[a-z]{2,}$' then raise exception 'einstellung_emails' using errcode = 'P0001'; end if;
    end loop;
    v_wert := array_to_string(v_mails, ',');
  end if;
  update public.fahrschein_einstellungen set wert = v_wert, geaendert = now() where schluessel = p_schluessel;
  -- prozor: „od“ mora biti prije „do“
  if e.typ = 'zeit' then
    v_fenster := regexp_replace(p_schluessel, '_(von|bis)$', '');
    if public.fs_text(v_fenster || '_von')::time >= public.fs_text(v_fenster || '_bis')::time then
      raise exception 'einstellung_fenster' using errcode = 'P0001';
    end if;
  end if;
  return public.admin_einstellungen();
end;
$$;
revoke all on function public.admin_einstellung_setzen(text, text) from public, anon;
grant execute on function public.admin_einstellung_setzen(text, text) to authenticated;

-- je li e-pošta na popisu testera
create or replace function public.tester_email(p_email text)
returns boolean
language sql stable security definer set search_path = ''
as $$
  select p_email is not null
     and lower(btrim(p_email)) = any (
       string_to_array(lower(regexp_replace(coalesce((select wert from public.fahrschein_einstellungen where schluessel = 'testmodus_emails'), ''), '\s', '', 'g')), ',')
     );
$$;
revoke all on function public.tester_email(text) from public, anon, authenticated;

-- igra: prijavljeni korisnik (JWT) – anonimni nikad
create or replace function public.bin_tester()
returns boolean
language sql stable security definer set search_path = ''
as $$
  select coalesce((select auth.jwt()) ->> 'is_anonymous', 'false') <> 'true'
     and public.tester_email((select auth.jwt()) ->> 'email');
$$;
revoke all on function public.bin_tester() from public, anon;
grant execute on function public.bin_tester() to authenticated;

-- Edge Function (service_role): po user_id
create or replace function public.ist_tester(p_uid uuid)
returns boolean
language sql stable security definer set search_path = ''
as $$
  select public.tester_email((select u.email from auth.users u where u.id = p_uid and coalesce(u.is_anonymous, false) = false));
$$;
revoke all on function public.ist_tester(uuid) from public, anon, authenticated;
grant execute on function public.ist_tester(uuid) to service_role;

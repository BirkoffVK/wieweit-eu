-- Sprint 105-12 (25. 12. 2026): zemlje u kojima se igra ne nudi (uvjeti, točka 15) – postavka u adminu; zadano PRAZNO, uključuje Kresimir (PLAN_Izdanje G2).
-- Usput: oznake cijena Familyja (pri_…) su tekst, ne broj – admin ih inače ne bi dao spremiti. Smije se pokrenuti više puta.
begin;

insert into public.fahrschein_einstellungen (schluessel, wert, typ, bereich, reihenfolge, hinweis, standard)
values ('laender_gesperrt', '', 'text', 'laender', 1, 'Zemlje u kojima se igra ne nudi (GB,BR); prazno = svugdje otvoreno', '')
on conflict (schluessel) do nothing;

update public.fahrschein_einstellungen set typ = 'text'
 where schluessel in ('paddle_family_preis_monat', 'paddle_family_preis_jahr') and typ <> 'text';

-- popis čita Worker (javni ključ); nije tajan
create or replace function public.laender_gesperrt()
 returns text[] language sql stable security definer set search_path to ''
as $function$
  select coalesce((select array_remove(string_to_array(e.wert, ','), '') from public.fahrschein_einstellungen e where e.schluessel = 'laender_gesperrt'), '{}');
$function$;
revoke all on function public.laender_gesperrt() from public, anon, authenticated;
grant execute on function public.laender_gesperrt() to anon, authenticated;

CREATE OR REPLACE FUNCTION public.admin_einstellungen_setzen(p jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  e public.fahrschein_einstellungen;
  r record;
  v_wert text;
  v_mails text[];
  v_m text;
  f text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p is null or jsonb_typeof(p) <> 'object' then raise exception 'einstellung_unbekannt' using errcode = 'P0001'; end if;

  for r in select key, value from jsonb_each_text(p) loop
    v_wert := btrim(coalesce(r.value, ''));
    select * into e from public.fahrschein_einstellungen where schluessel = r.key and bereich <> 'alt';
    if e.schluessel is null then raise exception 'einstellung_unbekannt' using errcode = 'P0001'; end if;
    if e.typ = 'zahl' and v_wert !~ '^\d{1,6}$' then raise exception 'einstellung_zahl' using errcode = 'P0001'; end if;
    if e.typ = 'zeit' and v_wert !~ '^([01]\d|2[0-3]):[0-5]\d$' then raise exception 'einstellung_zeit' using errcode = 'P0001'; end if;
    if e.typ = 'text' and length(v_wert) > 200 then raise exception 'einstellung_text' using errcode = 'P0001'; end if;
    if r.key = 'laender_gesperrt' then   -- 105-12: ISO oznake; „UK“ je u ISO popisu GB
      v_wert := regexp_replace(regexp_replace(upper(v_wert), '[\s,;]+', ',', 'g'), '^,|,$', '', 'g');
      v_wert := regexp_replace(v_wert, '\mUK\M', 'GB', 'g');
      if v_wert !~ '^([A-Z]{2}(,[A-Z]{2})*)?$' then raise exception 'einstellung_laender' using errcode = 'P0001'; end if;
    end if;
    if e.typ = 'emails' then
      v_mails := array_remove(regexp_split_to_array(lower(regexp_replace(v_wert, '\s', '', 'g')), ','), '');
      if coalesce(array_length(v_mails, 1), 0) > 5 then raise exception 'einstellung_emails' using errcode = 'P0001'; end if;
      foreach v_m in array v_mails loop
        if v_m !~ '^[^@\s,]+@[^@\s,]+\.[a-z]{2,}$' then raise exception 'einstellung_emails' using errcode = 'P0001'; end if;
      end loop;
      v_wert := array_to_string(v_mails, ',');
    end if;
    update public.fahrschein_einstellungen set wert = v_wert, geaendert = now()
     where schluessel = r.key and wert is distinct from v_wert;
  end loop;

  -- svaki prozor: „od“ mora biti prije „do“ (nakon svih upisa)
  for f in select regexp_replace(schluessel, '_von$', '') from public.fahrschein_einstellungen
            where typ = 'zeit' and schluessel like '%\_von' and bereich <> 'alt' loop
    if public.fs_text(f || '_von')::time >= public.fs_text(f || '_bis')::time then
      raise exception 'einstellung_fenster' using errcode = 'P0001';
    end if;
  end loop;

  return public.admin_einstellungen();
end;
$function$;

commit;

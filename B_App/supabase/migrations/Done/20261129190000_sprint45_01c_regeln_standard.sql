-- Sprint 45-01c (maketa „Regeln“, odobrena 29. 11. 2026): Betrieb › Regeln u novoj admin-aplikaciji.
--   1. fahrschein_einstellungen.standard – početna vrijednost postavke (za „Standard: …“ i „zurücksetzen“); null = nema standarda
--      (Paddle price ID, popis testera).
--   2. admin_einstellungen() vraća i `standard`.
--   3. admin_einstellungen_setzen(p jsonb) – više postavki odjednom, u jednoj transakciji (traka „Verwerfen / Speichern“ i „Rückgängig“):
--      sve ili ništa; prozor „od–do“ se provjerava tek nakon svih upisa (od i do se smiju promijeniti zajedno).
-- Stara funkcija admin_einstellung_setzen (jedna postavka) ostaje za stari admin.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

alter table public.fahrschein_einstellungen add column if not exists standard text;
comment on column public.fahrschein_einstellungen.standard is '45-01c: početna vrijednost (Standard / zurücksetzen u adminu); null = bez standarda';

-- početne vrijednosti iz migracija 37-05 (20261126100000) – ne dira trenutnu vrijednost (wert)
update public.fahrschein_einstellungen e set standard = v.standard
  from (values
    ('start', '5'), ('start_gruppe', '2'), ('tag_fahrten', '1'), ('frei_tage', '7'), ('frei_max', '10'), ('gruppe_max', '5'),
    ('fruehzug_von', '05:00'), ('fruehzug_bis', '05:09'), ('fruehzug_faktor', '3'),
    ('pendlerzug_von', '07:01'), ('pendlerzug_bis', '07:13'), ('pendlerzug_faktor', '2'),
    ('mittagszug_von', '12:31'), ('mittagszug_bis', '12:43'), ('mittagszug_gruppe', '1'),
    ('feierabendzug_von', '18:47'), ('feierabendzug_bis', '18:59'), ('feierabendzug_gruppe', '1'),
    ('abo_monat', '300'), ('abo_gruppe', '60'),
    ('paket', '2000'), ('paket_gruppe', '600'), ('paket_ab_abo_unter', '10'),
    ('gruppe_pro_karte', '5'), ('gruppe_themen', '2'), ('gruppe_fragen', '5'), ('gruppe_angebot', '6'), ('gruppe_frist_h', '24'),
    ('probe_tage', '7')
  ) as v(schluessel, standard)
 where e.schluessel = v.schluessel and e.standard is null;

-- Izvor: 20261127210000_sprint39_testmodus.sql – dodano polje 'standard'.
create or replace function public.admin_einstellungen()
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((select jsonb_agg(jsonb_build_object('schluessel', schluessel, 'wert', wert, 'typ', typ, 'bereich', bereich,
                                                       'hinweis', hinweis, 'geaendert', geaendert, 'standard', standard) order by reihenfolge, schluessel)
                     from public.fahrschein_einstellungen where bereich <> 'alt'), '[]'::jsonb);
end;
$$;

-- više postavki odjednom: p = { "frei_max": "12", "fruehzug_von": "05:10", … }
-- Provjere oblika kao u admin_einstellung_setzen (39); greška = ništa nije spremljeno.
create or replace function public.admin_einstellungen_setzen(p jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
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
$$;
revoke all on function public.admin_einstellungen_setzen(jsonb) from public, anon;
grant execute on function public.admin_einstellungen_setzen(jsonb) to authenticated;

-- provjera:
--   select schluessel, wert, standard from public.fahrschein_einstellungen where bereich <> 'alt' order by reihenfolge;

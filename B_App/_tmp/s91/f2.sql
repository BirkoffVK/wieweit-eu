-- ==== admin_igra_loeschen
CREATE OR REPLACE FUNCTION public.admin_igra_loeschen(p_igra text, p_bestaetigung text, p_liga_ziel text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  n int;
  v_info jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.igre where kod = p_igra) then raise exception 'igra:unbekannt' using errcode = 'P0001'; end if;
  if p_bestaetigung is distinct from p_igra then raise exception 'igra:bestaetigung' using errcode = 'P0001'; end if;
  if exists (select 1 from public.sponsor_buchungen where spiel = p_igra) then raise exception 'igra:partner' using errcode = 'P0001'; end if;
  if exists (select 1 from public.ligen where basis_spiel = p_igra)
     and (p_liga_ziel is null or p_liga_ziel = p_igra or not exists (select 1 from public.igre where kod = p_liga_ziel)) then
    raise exception 'igra:liga_ziel' using errcode = 'P0001';
  end if;

  -- 1. vožnje (odgovori, događaji, merkmale – kaskada)
  delete from public.journeys where id in (
    select j.id from public.journeys j
     where j.igra = p_igra or j.daily_offer_id in (select d.id from public.daily_offers d where d.igra = p_igra)
     limit 1000);
  get diagnostics n = row_count;
  if n > 0 then return jsonb_build_object('fertig', false, 'schritt', 'fahrten', 'n', n); end if;

  -- 2. dueli igre (runde – kaskada)
  delete from public.duell_suche where spiel = p_igra;
  delete from public.duelle where id in (select id from public.duelle where spiel = p_igra limit 300);
  get diagnostics n = row_count;
  if n > 0 then return jsonb_build_object('fertig', false, 'schritt', 'duelle', 'n', n); end if;

  -- 3. dani (sadržaj, statistika dana, moderacija dana – kaskada)
  delete from public.daily_offers where id in (select id from public.daily_offers where igra = p_igra limit 20);
  get diagnostics n = row_count;
  if n > 0 then return jsonb_build_object('fertig', false, 'schritt', 'tage', 'n', n); end if;

  -- 4. ostalo i igra
  v_info := jsonb_build_object('ligen', (select count(*) from public.ligen where basis_spiel = p_igra), 'liga_ziel', p_liga_ziel,
                               'spieler', (select count(*) from public.profiles where igra = p_igra));
  update public.ligen set basis_spiel = p_liga_ziel where basis_spiel = p_igra;
  delete from public.duell_wertung where spiel = p_igra;
  delete from public.katalog_objave where spiel = p_igra;
  delete from public.statistik_tag where spiel = p_igra;
  delete from public.statistik_start_tag where spiel = p_igra;
  delete from public.statistik_fahrzeug_tag where spiel = p_igra;
  delete from public.aktiv_tag where spiel = p_igra;
  delete from public.aktiv_erst where spiel = p_igra;
  delete from public.partner_start where spiel = p_igra;
  delete from public.fahrt_favoriten where spiel = p_igra;
  delete from public.igre where kod = p_igra; -- profiles.igra → null (kaskada)
  perform public.admin_protokoll_schreiben('igra_geloescht', null, p_igra, v_info);
  return jsonb_build_object('fertig', true);
end;
$function$

-- ==== duell_link_erstellen
CREATE OR REPLACE FUNCTION public.duell_link_erstellen()
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  v_id uuid;
  v_code text;
begin
  perform public.duell_ablauf();
  perform public.duell_suche_beenden();
  if (select count(*) from public.duelle where spieler_a = v_uid and status = 'offen' and spieler_b is null and link_code is not null) >= 3 then
    raise exception 'duell:link_zu_viele' using errcode = 'P0001';
  end if;
  perform public.duell_grenze_pruefen(v_uid);
  loop
    select string_agg(substr('ABCDEFGHJKMNPQRSTUVWXYZ23456789', 1 + floor(random() * 31)::int, 1), '') into v_code
      from generate_series(1, 8);
    exit when not exists (select 1 from public.duelle where link_code = v_code);
  end loop;
  insert into public.duelle (art, spieler_a, status, am_zug, frist, link_code)
  values ('offen', v_uid, 'offen', v_uid, now() + make_interval(hours => (public.duell_konst()->>'frist_h')::int), v_code)
  returning id into v_id;
  perform public.duell_runde_vorbereiten(v_id, 1);
  return jsonb_build_object('duell', v_id, 'code', v_code);
end;
$function$

-- ==== duell_merge
CREATE OR REPLACE FUNCTION public.duell_merge(p_alt uuid, p_neu uuid)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  n integer;
begin
  if p_alt is null or p_neu is null or p_alt = p_neu then return 0; end if;
  -- duel između starog i novog identiteta (isti igrač) nema smisla → prekinut
  update public.duelle set status = 'abgebrochen', am_zug = null, beendet = now()
   where status in ('angefragt', 'angebot', 'offen', 'laeuft')
     and ((spieler_a = p_alt and spieler_b = p_neu) or (spieler_a = p_neu and spieler_b = p_alt));
  -- isti protivnik aktivan na oba identiteta (u paru smije biti samo jedan aktivan duel) → stari se prekida
  update public.duelle d set status = 'abgebrochen', am_zug = null, beendet = now()
   where d.status in ('angefragt', 'angebot', 'laeuft') and (d.spieler_a = p_alt or d.spieler_b = p_alt)
     and exists (select 1 from public.duelle x
                  where x.status in ('angefragt', 'angebot', 'laeuft') and (x.spieler_a = p_neu or x.spieler_b = p_neu)
                    and public.duell_gegner(x, p_neu) = public.duell_gegner(d, p_alt));
  update public.duelle set spieler_a = p_neu where spieler_a = p_alt;
  get diagnostics n = row_count;
  update public.duelle set spieler_b = p_neu where spieler_b = p_alt;
  update public.duelle set am_zug = p_neu where am_zug = p_alt;
  update public.duell_runden set gewaehlt_von = p_neu where gewaehlt_von = p_alt;
  update public.duell_antworten set user_id = p_neu where user_id = p_alt;
  insert into public.duell_gesehen (user_id, frage_id, am)
    select p_neu, frage_id, am from public.duell_gesehen where user_id = p_alt
    on conflict (user_id, frage_id) do update set am = greatest(public.duell_gesehen.am, excluded.am);
  delete from public.duell_gesehen where user_id = p_alt;
  -- rang: ako račun još nema rang, preuzima rang gosta; inače ostaje rang računa
  if not exists (select 1 from public.duell_wertung where user_id = p_neu) then
    update public.duell_wertung set user_id = p_neu where user_id = p_alt;
  else
    delete from public.duell_wertung where user_id = p_alt;
  end if;
  delete from public.duell_suche where user_id = p_alt;
  -- Sprint 19c (nakon duela): izravne pozivnice u Freundesligu idu na račun
  update public.liga_direkt_einladungen set an = p_neu
   where an = p_alt and not exists (select 1 from public.liga_direkt_einladungen x where x.liga_id = liga_direkt_einladungen.liga_id and x.an = p_neu and x.status = 'offen');
  update public.liga_direkt_einladungen set von = p_neu where von = p_alt;
  delete from public.liga_direkt_einladungen where an = p_alt;
  return n;
end;
$function$

-- ==== fahrschein_rueck
CREATE OR REPLACE FUNCTION public.fahrschein_rueck(p_duell uuid, p_ausser uuid DEFAULT NULL::uuid)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  b record;
begin
  for b in select x.* from public.fahrschein_buchungen x
            where x.duell_id = p_duell and x.delta < 0
              and x.user_id is distinct from p_ausser
              and not exists (select 1 from public.fahrschein_buchungen r where r.rueck_von = x.id)
  loop
    update public.duell_suche set fahrschein_buchung = b.id
     where user_id = b.user_id and fahrschein_buchung is null;
    if found then
      update public.fahrschein_buchungen set duell_id = null where id = b.id;
    else
      perform public.fahrschein_buchung_rueck(b.id);
    end if;
  end loop;
end;
$function$

-- ==== fs_duell_neu
CREATE OR REPLACE FUNCTION public.fs_duell_neu()
 RETURNS trigger
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
begin
  if new.art = 'zufall' then
    if not public.fs_reservierung_nutzen(new.spieler_a, new.id) then
      perform public.fahrschein_abbuchen(new.spieler_a, new.id, false);   -- samo traženja starija od ove dopune
    end if;
  else
    perform public.fahrschein_abbuchen(new.spieler_a, new.id, true);
  end if;
  return null;
end;
$function$

-- ==== fs_reservierung_nutzen
CREATE OR REPLACE FUNCTION public.fs_reservierung_nutzen(p_user uuid, p_duell uuid)
 RETURNS boolean
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_b uuid;
begin
  select fahrschein_buchung into v_b from public.duell_suche where user_id = p_user for update;
  if v_b is null then return false; end if;
  update public.duell_suche set fahrschein_buchung = null where user_id = p_user;
  update public.fahrschein_buchungen set duell_id = p_duell where id = v_b;
  return true;
end;
$function$

-- ==== fs_suche_neu
CREATE OR REPLACE FUNCTION public.fs_suche_neu()
 RETURNS trigger
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
begin
  if exists (select 1 from public.duell_suche where user_id = new.user_id) then return new; end if;
  new.fahrschein_buchung := public.fahrschein_abbuchen(new.user_id, null, true);   -- bez Konta / slobodnog Fahrscheina: greška
  return new;
end;
$function$

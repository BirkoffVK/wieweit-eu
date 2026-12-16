-- 91-05 (Sprint 91, nakon deploya 15. 12. 2026): traženje protivnika uklonjeno iz baze – duell_suchen, duell_bestaetigen,
-- duell_suche_beenden, fs_reservierung_nutzen, fs_suche_neu i tablica duell_suche; funkcije koje su ih zvale bez tih redaka.
-- rezervirani Fahrscheini aktivnih traženja vraćaju se igračima
select public.fahrschein_buchung_rueck(fahrschein_buchung) from public.duell_suche where fahrschein_buchung is not null;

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
    perform public.fahrschein_buchung_rueck(b.id);   -- 91-05: bez rezervacije traženja
  end loop;
end;
$function$;

CREATE OR REPLACE FUNCTION public.fs_duell_neu()
 RETURNS trigger
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
begin
  perform public.fahrschein_abbuchen(new.spieler_a, new.id, true);   -- 91-05: nema više nasumičnog para (zufall) s rezervacijom
  return null;
end;
$function$;

CREATE OR REPLACE FUNCTION public.duell_ablauf()
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  n integer;
  m integer;
begin
  -- istekao rok poteza / izazova / otvorenog duela → poništen (bez rezultata, bez ranga)
  update public.duelle set status = 'abgelaufen', am_zug = null, beendet = now()
   where status in ('angefragt', 'offen', 'laeuft') and frist < now();
  get diagnostics n = row_count;
  -- nasumični par nije potvrđen na vrijeme
  update public.duelle set status = 'abgebrochen', beendet = now()
   where status = 'angebot' and angebot_bis < now();
  get diagnostics m = row_count;
  -- 91-02 (O8): duel iz reda čekanja koji nitko nije prihvatio – briše se (Fahrschein je vraćen pri promjeni statusa)
  delete from public.duell_antworten a using public.duelle d
   where a.duell_id = d.id and d.art = 'offen' and d.spieler_b is null and d.status = 'abgelaufen';
  delete from public.duelle where art = 'offen' and spieler_b is null and status = 'abgelaufen';
  return n + m;
end;
$function$;

CREATE OR REPLACE FUNCTION public.duell_offen_erstellen()
 RETURNS uuid
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  v_id uuid;
begin
  perform public.duell_ablauf();
  if (select count(*) from public.duelle where spieler_a = v_uid and status = 'offen' and spieler_b is null)
     >= (public.duell_konst()->>'offen_max')::int then
    raise exception 'duell:offen_schon' using errcode = 'P0001';
  end if;
  perform public.duell_grenze_pruefen(v_uid);
  insert into public.duelle (art, spieler_a, status, am_zug, frist, themen_vorab)
  values ('offen', v_uid, 'offen', v_uid, public.duell_red_frist(), true)   -- 91-02: rok = kraj sljedećeg dana (O8)
  returning id into v_id;
  return v_id;
end;
$function$;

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
$function$;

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
  -- Sprint 19c (nakon duela): izravne pozivnice u Freundesligu idu na račun
  update public.liga_direkt_einladungen set an = p_neu
   where an = p_alt and not exists (select 1 from public.liga_direkt_einladungen x where x.liga_id = liga_direkt_einladungen.liga_id and x.an = p_neu and x.status = 'offen');
  update public.liga_direkt_einladungen set von = p_neu where von = p_alt;
  delete from public.liga_direkt_einladungen where an = p_alt;
  return n;
end;
$function$;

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
$function$;

CREATE OR REPLACE FUNCTION public.meine_duelle()
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  k jsonb := public.duell_konst();
  v_abo boolean := public.recht(public.duell_uid(), 'premium');
begin
  perform public.duell_ablauf();
  return jsonb_build_object(
    'grenzen', public.duell_grenzen(v_uid),
    'wertung', coalesce((select jsonb_build_object('rating', w.rating, 'duelle', w.duelle, 'siege', w.siege,
                                                    'remis', w.remis, 'niederlagen', w.niederlagen)
                           from public.duell_wertung w where w.user_id = v_uid),
                        jsonb_build_object('rating', (k->>'elo_start')::int, 'duelle', 0, 'siege', 0, 'remis', 0, 'niederlagen', 0)),
    'dran', (select count(*) from public.duelle d
              where (d.spieler_a = v_uid or d.spieler_b = v_uid) and d.status in ('angefragt', 'laeuft', 'offen')
                and d.am_zug = v_uid),
    'suche', false,   -- 91-05: traženja više nema
    'duelle', coalesce((
      select jsonb_agg(jsonb_build_object(
        'id', d.id, 'art', d.art, 'status', d.status, 'runde', d.runde,
        'variante', d.variante,   -- 85: Klassisch / Weiche u popisu
        'liga', (select name from public.ligen where id = d.liga_id),
        'gegner', case when public.duell_gegner(d, v_uid) is null then null
                       else jsonb_build_object('user', public.duell_gegner(d, v_uid), 'name', public.anzeige_name(public.duell_gegner(d, v_uid))) end,
        'dran', d.am_zug = v_uid and d.status in ('angefragt', 'laeuft', 'offen'),
        'schritt', public.duell_schritt(d, v_uid)->>'schritt',
        'frist', d.frist,
        'punkte_ich', case when d.spieler_a = v_uid then d.punkte_a else d.punkte_b end,
        'punkte_gegner', case when d.status = 'beendet' then case when d.spieler_a = v_uid then d.punkte_b else d.punkte_a end end,
        'ergebnis', case when d.ergebnis is null then null when d.ergebnis = 'remis' then 'remis'
                         when (d.ergebnis = 'a') = (d.spieler_a = v_uid) then 'sieg' else 'niederlage' end,
        'elo_diff', case when d.spieler_a = v_uid then d.elo_a_nachher - d.elo_a_vorher else d.elo_b_nachher - d.elo_b_vorher end,
        'erstellt', d.erstellt, 'beendet', d.beendet
      ) order by (d.am_zug = v_uid) desc nulls last, d.status in ('angefragt', 'angebot', 'offen', 'laeuft') desc,
                 coalesce(d.beendet, d.erstellt) desc)
        from (select * from public.duelle x
               where (x.spieler_a = v_uid or x.spieler_b = v_uid)
                 and (x.status in ('angefragt', 'offen', 'laeuft')
                      or (x.status in ('beendet', 'abgelaufen', 'abgelehnt', 'zurueckgezogen') and (v_abo or x.beendet > now() - interval '30 days')))
               order by coalesce(x.beendet, x.erstellt) desc limit case when v_abo then 200 else 60 end) d
    ), '[]'::jsonb));
end;
$function$;

drop function if exists public.duell_suchen();
drop function if exists public.duell_bestaetigen(uuid, boolean);
drop function if exists public.duell_suche_beenden();
drop function if exists public.fs_reservierung_nutzen(uuid, uuid);
drop table if exists public.duell_suche;
drop function if exists public.fs_suche_neu();

-- 25. 12. 2026 (Kresimir): 1) uklonjeni član lige ne može natrag poveznicom dok ga organizator ne pusti
-- 2) vožnja započeta prije ponoći smije se predati do 00:30 (prije 00:15), a i prijedlog odgovora; zatvaranje dana u :35 (prije :15)
create table if not exists public.liga_ausschluss (
  liga_id uuid not null references public.ligen(id) on delete cascade,
  user_id uuid not null references public.profiles(id) on delete cascade,
  am timestamptz not null default now(),
  primary key (liga_id, user_id)
);
create index if not exists liga_ausschluss_user on public.liga_ausschluss (user_id);
alter table public.liga_ausschluss enable row level security;
revoke all on public.liga_ausschluss from public, anon, authenticated;

CREATE OR REPLACE FUNCTION public.einladung_info(p_code text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
  v_code text := upper(btrim(coalesce(p_code, '')));
  e public.einladungen;
  l public.ligen;
begin
  if (select count(*) from public.einladung_fehlversuche where user_id = v_uid and zeit > now() - interval '1 hour') >= 20 then
    return jsonb_build_object('fehler', 'einladung:zu_viele');
  end if;
  select * into e from public.einladungen where code = v_code;
  if e.code is null or not e.aktiv or (e.gueltig_bis is not null and e.gueltig_bis < now())
     or (e.max_nutzungen is not null and e.genutzt >= e.max_nutzungen) then
    insert into public.einladung_fehlversuche (user_id) values (v_uid);
    return jsonb_build_object('fehler', 'einladung:unbekannt');
  end if;
  if e.art = 'liga' then
    select * into l from public.ligen where id = e.liga_id;
    if l.id is null or l.archiviert_at is not null then
      return jsonb_build_object('fehler', 'einladung:liga_weg');
    end if;
    -- 25. 12. 2026: uklonjen iz lige – samo organizator može dopustiti povratak
    if exists (select 1 from public.liga_ausschluss a where a.liga_id = l.id and a.user_id = v_uid)
       and not exists (select 1 from public.liga_mitglieder m where m.liga_id = l.id and m.user_id = v_uid) then
      return jsonb_build_object('fehler', 'liga:ausgeschlossen');
    end if;
    return jsonb_build_object(
      'art', 'liga', 'code', e.code, 'liga_id', l.id, 'name', l.name,
      'von', public.anzeige_name(coalesce(e.erstellt_von, l.besitzer)),
      'mitglieder', (select count(*) from public.liga_mitglieder where liga_id = l.id),
      'voll', (select count(*) from public.liga_mitglieder where liga_id = l.id) >= (public.liga_grenzen(v_uid)->>'mitglieder_pro_liga')::int,
      'schon_dabei', exists (select 1 from public.liga_mitglieder where liga_id = l.id and user_id = v_uid)
    );
  end if;
  return jsonb_build_object('art', e.art, 'code', e.code);
end;
$function$;

CREATE OR REPLACE FUNCTION public.liga_verwalten(p_liga uuid, p_aktion text, p_wert text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
  v_name text;
  v_code text;
begin
  if not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid and rolle = 'besitzer') then
    raise exception 'liga:nur_organisator' using errcode = 'P0001';
  end if;
  if p_aktion = 'umbenennen' then
    v_name := btrim(regexp_replace(coalesce(p_wert, ''), '\s+', ' ', 'g'));
    if char_length(v_name) < 3 or char_length(v_name) > 40 then
      raise exception 'liga:name_laenge' using errcode = 'P0001';
    end if;
    update public.ligen set name = v_name where id = p_liga;
    return jsonb_build_object('name', v_name);
  elsif p_aktion = 'link_neu' then
    update public.einladungen set aktiv = false where liga_id = p_liga and art = 'liga' and aktiv;
    v_code := public.einladung_code();
    insert into public.einladungen (code, art, liga_id, erstellt_von) values (v_code, 'liga', p_liga, v_uid);
    return jsonb_build_object('code', v_code);
  elsif p_aktion = 'entfernen' then
    if p_wert is null or p_wert::uuid = v_uid then
      raise exception 'liga:organisator_bleibt' using errcode = 'P0001';
    end if;
    delete from public.liga_mitglieder where liga_id = p_liga and user_id = p_wert::uuid;
    if found then
      insert into public.liga_ausschluss (liga_id, user_id) values (p_liga, p_wert::uuid) on conflict do nothing;
    end if;
    return jsonb_build_object('entfernt', p_wert);
  end if;
  if p_aktion = 'zulassen' then
    delete from public.liga_ausschluss where liga_id = p_liga and user_id = p_wert::uuid;
    return jsonb_build_object('zugelassen', p_wert);
  end if;
  raise exception 'liga:aktion_unbekannt' using errcode = 'P0001';
end;
$function$;

create or replace function public.liga_entfernte(p_liga uuid)
 returns jsonb language plpgsql stable security definer set search_path to 'public'
as $function$
begin
  if not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = (select auth.uid()) and rolle = 'besitzer') then
    raise exception 'liga:nur_organisator' using errcode = 'P0001';
  end if;
  return coalesce((select jsonb_agg(jsonb_build_object('user', a.user_id, 'name', public.anzeige_name(a.user_id)) order by a.am desc)
                     from public.liga_ausschluss a where a.liga_id = p_liga), '[]'::jsonb);
end;
$function$;
revoke all on function public.liga_entfernte(uuid) from public, anon;
grant execute on function public.liga_entfernte(uuid) to authenticated;

CREATE OR REPLACE FUNCTION public.ligen_merge(p_alt uuid, p_neu uuid)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  n integer;
begin
  update public.ligen set besitzer = p_neu where besitzer = p_alt;
  update public.liga_mitglieder m set user_id = p_neu
  where m.user_id = p_alt
    and not exists (select 1 from public.liga_mitglieder x where x.liga_id = m.liga_id and x.user_id = p_neu);
  get diagnostics n = row_count;
  update public.liga_mitglieder set rolle = 'mitglied' where user_id = p_alt;
  delete from public.liga_mitglieder where user_id = p_alt;
  update public.liga_mitglieder x set rolle = 'besitzer'
  where x.user_id = p_neu and exists (select 1 from public.ligen l where l.id = x.liga_id and l.besitzer = p_neu);
  insert into public.blockiert (user_id, blockiert, erstellt)
    select p_neu, b.blockiert, b.erstellt from public.blockiert b where b.user_id = p_alt and b.blockiert <> p_neu
    on conflict do nothing;
  insert into public.blockiert (user_id, blockiert, erstellt)
    select b.user_id, p_neu, b.erstellt from public.blockiert b where b.blockiert = p_alt and b.user_id <> p_neu
    on conflict do nothing;
  delete from public.blockiert where user_id = p_alt or blockiert = p_alt;
  -- uklonjeni gost ostaje uklonjen i nakon prijave
  insert into public.liga_ausschluss (liga_id, user_id, am)
    select a.liga_id, p_neu, a.am from public.liga_ausschluss a where a.user_id = p_alt
       and not exists (select 1 from public.liga_mitglieder x where x.liga_id = a.liga_id and x.user_id = p_neu)
    on conflict do nothing;
  delete from public.liga_ausschluss where user_id = p_alt;
  perform public.lern_merge(p_alt, p_neu);   -- 105-04: napredak u Učenju
  perform public.recht_merge(p_alt, p_neu);   -- 105-06: prikazani uvjeti, pristanak, 16+
  -- 105-03: favoriti (srce uz vožnju) idu na račun
  insert into public.fahrt_favoriten (user_id, spiel, d, created_at)
    select p_neu, f.spiel, f.d, f.created_at from public.fahrt_favoriten f where f.user_id = p_alt
    on conflict do nothing;
  delete from public.fahrt_favoriten where user_id = p_alt;
  perform public.duell_merge(p_alt, p_neu);
  perform public.gruppe_merge(p_alt, p_neu);   -- Sprint 37-05
  return n;
end;
$function$;

CREATE OR REPLACE FUNCTION public.game_date_open(p_date date)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select p_date = public.game_today()
      or (p_date = public.game_today() - 1
          and (now() at time zone public.standard_zone())::time < time '00:30')
$function$;

CREATE OR REPLACE FUNCTION public.game_date_open(p_date date, p_spiel text)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select p_date = public.game_today(p_spiel)
      or (p_date = public.game_today(p_spiel) - 1
          and (now() at time zone public.spiel_zone(p_spiel))::time < time '00:30')
$function$;

CREATE OR REPLACE FUNCTION public.kandidat_waehlen(p_owner uuid, p_journey uuid, p_direction text, p_position smallint, p_nr smallint)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_j public.journeys;
  v_date date;
  v_a public.journey_answers;
  v_dir public.direction;
  v_review bigint;
  v_status public.review_status;
begin
  if p_direction not in ('hin', 'rueck') then raise exception 'kandidat:richtung'; end if;
  v_dir := p_direction::public.direction;

  select j.* into v_j from public.journeys j where j.id = p_journey for update;
  if not found or v_j.owner_id <> p_owner then raise exception 'kandidat:fahrt_fehlt'; end if;
  if v_j.superseded_at is not null then raise exception 'kandidat:nur_offiziell'; end if;
  select o.game_date into v_date from public.daily_offers o where o.id = v_j.daily_offer_id;
  if not public.game_date_open(v_date, (select o.igra from public.daily_offers o where o.id = v_j.daily_offer_id)) then raise exception 'kandidat:zu_spaet'; end if;

  select * into v_a from public.journey_answers
   where journey_id = p_journey and direction = v_dir and position = p_position
   for update;
  if not found then raise exception 'kandidat:frage_fehlt'; end if;
  if v_a.candidate_no is not null then raise exception 'kandidat:schon'; end if;
  if coalesce(jsonb_array_length(v_a.kandidat_upisi), 0) = 0 then raise exception 'kandidat:nichts'; end if;
  if not exists (select 1 from jsonb_array_elements(v_a.kandidat_upisi) e where (e ->> 'nr')::smallint = p_nr) then
    raise exception 'kandidat:antwort_fehlt';
  end if;

  update public.journey_answers set
    candidate_no = p_nr,
    candidate_auto = false,
    candidate_at = now()
  where journey_id = p_journey and direction = v_dir and position = p_position;

  v_review := public.kandidat_eintragen(p_journey, v_dir, p_position);
  select status into v_status from public.answer_reviews where id = v_review;

  insert into public.journey_events (journey_id, owner_id, event, data)
  values (p_journey, p_owner, 'kandidat',
          jsonb_build_object('direction', p_direction, 'position', p_position, 'nr', p_nr, 'review', v_review));

  return jsonb_build_object('review', v_review, 'status', v_status);
end;
$function$;

CREATE OR REPLACE FUNCTION public.spieler_daten(p_user uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_abos text[] := array(select distinct e.external_subscription_id from public.entitlements e where e.user_id = p_user and e.external_subscription_id is not null);
  -- izjave bez prijave nose samo e-poštu: vrijedi jedino potvrđena adresa računa
  v_email text := (select lower(u.email) from auth.users u where u.id = p_user and u.email_confirmed_at is not null);
begin
  return jsonb_build_object(
    'erstellt', now(),
    'konto', (select jsonb_build_object('id', u.id, 'email', u.email, 'anonym', u.is_anonymous, 'erstellt', u.created_at, 'letzte_anmeldung', u.last_sign_in_at) from auth.users u where u.id = p_user),
    'anmeldung_ueber', coalesce((select jsonb_agg(jsonb_build_object('anbieter', i.provider, 'daten', i.identity_data, 'seit', i.created_at, 'zuletzt', i.last_sign_in_at) order by i.created_at) from auth.identities i where i.user_id = p_user), '[]'::jsonb),
    'sitzungen', coalesce((select jsonb_agg(jsonb_build_object('seit', s.created_at, 'zuletzt', coalesce(s.refreshed_at::timestamptz, s.updated_at), 'browser', s.user_agent, 'ip', s.ip::text) order by s.created_at) from auth.sessions s where s.user_id = p_user), '[]'::jsonb),
    'profil', (select to_jsonb(p) from public.profiles p where p.id = p_user),
    'fahrten', coalesce((select jsonb_agg(to_jsonb(j) - 'owner_id' - 'hin_request_id' - 'rueck_request_id' || jsonb_build_object('datum', o.game_date) order by j.hin_completed_at) from public.journeys j left join public.daily_offers o on o.id = j.daily_offer_id where j.owner_id = p_user), '[]'::jsonb),
    'antworten', coalesce((select jsonb_agg(to_jsonb(a) order by a.journey_id, a.direction, a.position) from public.journey_answers a join public.journeys j on j.id = a.journey_id where j.owner_id = p_user), '[]'::jsonb),
    'vorgeschlagene_antworten', coalesce((select jsonb_agg(jsonb_build_object('text', e.raw_text, 'am', coalesce(e.entered_at, e.created_at), 'fahrt', e.journey_id, 'frage', r.question_id, 'status', r.status, 'antwort', r.canonical) order by e.id) from public.answer_entries e join public.journeys j on j.id = e.journey_id left join public.answer_reviews r on r.id = e.review_id where j.owner_id = p_user), '[]'::jsonb),
    'ereignisse', coalesce((select jsonb_agg(to_jsonb(e) - 'owner_id' order by e.created_at) from public.journey_events e where e.owner_id = p_user), '[]'::jsonb),
    'favoriten', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.created_at) from public.fahrt_favoriten x where x.user_id = p_user), '[]'::jsonb))
  || jsonb_build_object(
    'freundesligen', coalesce((select jsonb_agg(jsonb_build_object('liga', l.name, 'rolle', m.rolle, 'beigetreten', m.beigetreten_at) order by m.beigetreten_at) from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id where m.user_id = p_user), '[]'::jsonb),
    'einladungen', coalesce((select jsonb_agg(jsonb_build_object('art', i.art, 'code', i.code, 'liga', (select l.name from public.ligen l where l.id = i.liga_id), 'erstellt', i.created_at, 'genutzt', i.genutzt, 'aktiv', i.aktiv) order by i.created_at) from public.einladungen i where i.erstellt_von = p_user), '[]'::jsonb),
    'liga_einladungen', coalesce((select jsonb_agg(jsonb_build_object('richtung', case when i.von = p_user then 'gesendet' else 'erhalten' end, 'spieler', public.anzeige_name(case when i.von = p_user then i.an else i.von end), 'liga', (select l.name from public.ligen l where l.id = i.liga_id), 'status', i.status, 'erstellt', i.erstellt) order by i.erstellt) from public.liga_direkt_einladungen i where i.von = p_user or i.an = p_user), '[]'::jsonb),
    'blockiert', coalesce((select jsonb_agg(jsonb_build_object('name', public.anzeige_name(b.blockiert), 'seit', b.erstellt) order by b.erstellt) from public.blockiert b where b.user_id = p_user), '[]'::jsonb),
    'duelle', coalesce((
      select jsonb_agg(jsonb_build_object(
               'gegner', public.anzeige_name(case when d.spieler_a = p_user then d.spieler_b else d.spieler_a end),
               'variante', d.variante, 'art', d.art, 'status', d.status, 'erstellt', d.erstellt, 'beendet', d.beendet,
               'punkte_ich', case when d.spieler_a = p_user then d.punkte_a else d.punkte_b end,
               'punkte_gegner', case when d.spieler_a = p_user then d.punkte_b else d.punkte_a end,
               'wertung_vorher', case when d.spieler_a = p_user then d.elo_a_vorher else d.elo_b_vorher end,
               'wertung_nachher', case when d.spieler_a = p_user then d.elo_a_nachher else d.elo_b_nachher end,
               'antworten', (select coalesce(jsonb_agg(to_jsonb(x) - 'user_id' - 'duell_id' order by x.runde, x.pos), '[]'::jsonb)
                               from public.duell_antworten x where x.duell_id = d.id and x.user_id = p_user),
               'weiche', (select to_jsonb(w) - 'user_id' - 'duell_id' from public.weiche_spiel w where w.duell_id = d.id and w.user_id = p_user),
               'weiche_antworten', (select coalesce(jsonb_agg(to_jsonb(x) - 'user_id' - 'duell_id' order by x.pos), '[]'::jsonb)
                                      from public.weiche_antworten x where x.duell_id = d.id and x.user_id = p_user)
             ) order by d.erstellt)
      from public.duelle d where d.spieler_a = p_user or d.spieler_b = p_user), '[]'::jsonb),
    'duell_wertung', (select to_jsonb(w) - 'user_id' from public.duell_wertung w where w.user_id = p_user),
    'weiche_wertung', (select to_jsonb(w) - 'user_id' from public.weiche_wertung w where w.user_id = p_user),
    'duell_fragen_gesehen', coalesce((select jsonb_agg(jsonb_build_object('frage', x.frage_id, 'am', x.am) order by x.am) from public.duell_gesehen x where x.user_id = p_user), '[]'::jsonb),
    'liga_ausschluesse', coalesce((select jsonb_agg(jsonb_build_object('liga', l.name, 'am', a.am) order by a.am) from public.liga_ausschluss a join public.ligen l on l.id = a.liga_id where a.user_id = p_user), '[]'::jsonb),
    'gruppen_duelle', coalesce((select jsonb_agg(jsonb_build_object('liga', (select l.name from public.ligen l where l.id = g.liga_id), 'herausforderer', public.anzeige_name(g.herausforderer), 'erstellt', g.erstellt, 'beendet', g.beendet, 'ich', to_jsonb(t) - 'user_id' - 'gruppe_id',
             'antworten', (select coalesce(jsonb_agg(to_jsonb(a) - 'user_id' - 'gruppe_id' order by a.pos), '[]'::jsonb) from public.gruppen_antworten a where a.gruppe_id = t.gruppe_id and a.user_id = p_user)) order by g.erstellt) from public.gruppen_teilnehmer t join public.gruppen_duelle g on g.id = t.gruppe_id where t.user_id = p_user), '[]'::jsonb))
  || jsonb_build_object(
    'bahnpunkte', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.am) from public.punkte_buchungen x where x.user_id = p_user), '[]'::jsonb),
    'bahnpunkte_monat', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.monat) from public.punkte_monat x where x.user_id = p_user), '[]'::jsonb),
    'tausch', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.am) from public.bahnpunkte_tausch x where x.user_id = p_user), '[]'::jsonb),
    'erfolge', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.am) from public.erfolg_stufen_erreicht x where x.user_id = p_user), '[]'::jsonb),
    'erfolge_alt', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.am) from public.erfolge_erreicht x where x.user_id = p_user), '[]'::jsonb),
    'statistik', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.spiel) from public.spieler_wissen x where x.user_id = p_user), '[]'::jsonb),
    'fortschritt', coalesce((select jsonb_agg(jsonb_build_object('spiel', x.spiel, 'werte', x.werte, 'aktualisiert', x.aktualisiert) order by x.spiel) from public.fortschritt_stand x where x.user_id = p_user), '[]'::jsonb),
    'fahrscheine', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.erstellt) from public.fahrscheine x where x.user_id = p_user), '[]'::jsonb),
    'fahrschein_buchungen', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.am) from public.fahrschein_buchungen x where x.user_id = p_user), '[]'::jsonb))
  || jsonb_build_object(
    'lernen', coalesce((select jsonb_agg(jsonb_build_object('sprache', x.sprache, 'stand', x.stand, 'geraete', x.geraete, 'aktualisiert', x.aktualisiert) order by x.sprache) from public.lern_fortschritt x where x.user_id = p_user), '[]'::jsonb),
    'bedingungen_und_alter', coalesce((select jsonb_agg(jsonb_build_object('art', x.art, 'version', nullif(x.verzija, 0), 'sprache', x.jezik, 'am', x.am) order by x.am) from public.recht_bestaetigung x where x.user_id = p_user), '[]'::jsonb),
    'spieltage', coalesce((select jsonb_agg(jsonb_build_object('datum', x.datum, 'spiel', x.spiel) order by x.datum) from public.aktiv_tag x where x.user_id = p_user), '[]'::jsonb),
    'spiel_begonnen', coalesce((select jsonb_agg(jsonb_build_object('datum', x.datum, 'spiel', x.spiel) order by x.datum) from public.aktiv_erst x where x.user_id = p_user), '[]'::jsonb),
    'erster_start_am_tag', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.datum) from public.partner_start x where x.user_id = p_user), '[]'::jsonb),
    'sponsoren_gezaehlt', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.erst) from public.partner_spieler x where x.user_id = p_user), '[]'::jsonb),
    'familie', public.familie_info(p_user),
    'rechte', coalesce((select jsonb_agg(to_jsonb(x) - 'user_id' order by x.created_at) from public.entitlements x where x.user_id = p_user), '[]'::jsonb),
    'zahlungen', coalesce((select jsonb_agg(to_jsonb(z) order by z.am) from public.paddle_zahlungen z where z.subscription_id = any (v_abos)), '[]'::jsonb),
    'zahlungen_erstattet', coalesce((select jsonb_agg(to_jsonb(z) order by z.am) from public.paddle_anpassungen z where z.subscription_id = any (v_abos)), '[]'::jsonb),
    'erstattungen', coalesce((select jsonb_agg(to_jsonb(r) - 'erledigt_von' - 'notiz' order by r.am) from public.erstattungen r where r.paddle_abo = any (v_abos)), '[]'::jsonb),
    'kuendigung_widerruf', coalesce((select jsonb_agg(to_jsonb(v) - 'erledigt_von' - 'notiz' - 'abos' order by v.am) from public.vertrag_erklaerungen v where v.paddle_abo = any (v_abos) or lower(v.email) = v_email), '[]'::jsonb),
    'sperre', (select jsonb_build_object('stufe', s.stufe, 'grund', s.grund, 'seit', s.seit, 'bis', s.bis) from public.spieler_sperre s where s.user_id = p_user),
    'mitteilungen', coalesce((select jsonb_agg(jsonb_build_object('art', x.art, 'alt', x.alt, 'neu', x.neu, 'am', x.am, 'gelesen', x.gelesen_am) order by x.am) from public.massnahmen x where x.user_id = p_user), '[]'::jsonb),
    'massnahmen', coalesce((select jsonb_agg(jsonb_build_object('am', a.am, 'aktion', a.aktion) order by a.am) from public.admin_protokoll a where a.ziel_user = p_user), '[]'::jsonb));
end;
$function$;

select cron.alter_job(jobid, schedule => '35 * * * *') from cron.job where jobname = 'wieweit-tag-abschluss';

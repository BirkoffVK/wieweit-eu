-- Sprint 65-01 (Kresimir 5. 12. 2026: „ništa ne smije biti hardkodirano – sve što igra govori, javlja ili pokazuje mora ići kroz switch jezika“):
-- greške baze koje igrač može vidjeti kao KOD „podrucje:kod“ (igra: db.<podrucje>_<kod> na jeziku igrača), nikad njemački tekst.
-- Doslovne kopije zadnjih verzija; promijenjene samo poruke grešaka:
--   complete_hin, complete_rueck  → fahrt:request_fremd | tag_unveroeffentlicht | tag_vorbei | strecke_falsch | keine_hinfahrt | rueck_zu_frueh
--   kandidat_waehlen              → kandidat:richtung | fahrt_fehlt | nur_offiziell | frage_fehlt | antwort_fehlt
--   liga_verwalten                → liga:aktion_unbekannt
--   abzeichen_setzen, sprachen_einstellen, favorit_setzen → konto:nicht_angemeldet, favorit:tag_ungueltig | zu_viele
-- Goli kodovi koje već šalju liga_*, duell_profil, duell_rangliste, spieler_karte (npr. liga_kein_mitglied) prevodi igra (db.<kod>) – bez promjene ovdje.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

-- ===== complete_hin (izvor: 20261205190000_sprint63_03e_kod_direkt.sql) – promijenjene samo poruke grešaka
create or replace function public.complete_hin(p_owner uuid, p jsonb)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_offer public.daily_offers;
  v_request uuid := (p ->> 'request_id')::uuid;
  v_journey public.journeys;
begin
  select * into v_journey from public.journeys where hin_request_id = v_request;
  if found then
    if v_journey.owner_id <> p_owner then raise exception 'fahrt:request_fremd'; end if;
    return jsonb_build_object('status', 'repeat', 'journey', to_jsonb(v_journey));
  end if;

  select * into v_offer from public.daily_offers
   where country = coalesce(p ->> 'country', public.standard_spiel()) and game_date = (p ->> 'game_date')::date;
  if not found or v_offer.status <> 'published' then raise exception 'fahrt:tag_unveroeffentlicht'; end if;
  if not public.game_date_open(v_offer.game_date) then raise exception 'fahrt:tag_vorbei'; end if;
  if not (p ->> 'origin' = any (v_offer.stations) and p ->> 'destination' = any (v_offer.stations))
     or p ->> 'origin' = p ->> 'destination' then
    raise exception 'fahrt:strecke_falsch';
  end if;

  insert into public.journeys
    (owner_id, daily_offer_id, origin, destination, hin_started_at, calc_version, hin_result, hin_request_id)
  values (
    p_owner, v_offer.id, p ->> 'origin', p ->> 'destination',
    (p ->> 'started_at')::timestamptz, (p ->> 'calc_version')::integer, p -> 'result', v_request
  )
  on conflict (owner_id, daily_offer_id) where superseded_at is null do nothing
  returning * into v_journey;

  if v_journey.id is null then
    select * into v_journey from public.journeys
     where owner_id = p_owner and daily_offer_id = v_offer.id and superseded_at is null;
    return jsonb_build_object('status', 'other_device', 'journey', to_jsonb(v_journey));
  end if;

  insert into public.journey_answers
    (journey_id, direction, position, question_id, raw_answer, normalized, canonical, antwort_kod, answer_index,
     recognition, vehicle, km, attempts, answered_at, rules_version, confirmed)
  select v_journey.id, 'hin', a.position, a.question_id, coalesce(a.raw_answer, ''), coalesce(a.normalized, ''),
         a.canonical, a.antwort_kod, a.answer_index, a.recognition, a.vehicle, coalesce(a.km, 0), coalesce(a.attempts, '[]'),
         a.answered_at, p ->> 'rules_version', coalesce(a.confirmed, false)
    from jsonb_to_recordset(p -> 'answers') as a(
      position smallint, question_id text, raw_answer text, normalized text, canonical text, antwort_kod text, answer_index integer,
      recognition text, vehicle text, km numeric, attempts jsonb, answered_at timestamptz, confirmed boolean);

  insert into public.journey_events (journey_id, owner_id, event, data)
  values (v_journey.id, p_owner, 'hin_completed',
          jsonb_build_object('request_id', v_request, 'origin', v_journey.origin, 'destination', v_journey.destination));

  return jsonb_build_object('status', 'official', 'journey', to_jsonb(v_journey));
end;
$$;

-- ===== complete_rueck (izvor: 20261128110000_sprint44_03a_spiel_zone.sql) – promijenjene samo poruke grešaka
create or replace function public.complete_rueck(p_owner uuid, p jsonb)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_request uuid := (p ->> 'request_id')::uuid;
  v_journey public.journeys;
begin
  select j.* into v_journey
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
   where j.owner_id = p_owner
     and j.superseded_at is null
     and o.country = coalesce(p ->> 'country', public.standard_spiel())
     and o.game_date = (p ->> 'game_date')::date
   for update of j;
  if not found then raise exception 'fahrt:keine_hinfahrt'; end if;

  if v_journey.rueck_request_id = v_request then
    return jsonb_build_object('status', 'repeat', 'journey', to_jsonb(v_journey));
  end if;
  if v_journey.status <> 'hin_completed' then
    return jsonb_build_object('status', 'already_completed', 'journey', to_jsonb(v_journey));
  end if;
  if not public.game_date_open((p ->> 'game_date')::date) then raise exception 'fahrt:tag_vorbei'; end if;
  if (p ->> 'started_at')::timestamptz < v_journey.hin_completed_at then
    raise exception 'fahrt:rueck_zu_frueh';
  end if;

  update public.journeys set
    status = 'completed',
    rueck_started_at = (p ->> 'started_at')::timestamptz,
    rueck_completed_at = now(),
    rueck_result = p -> 'result',
    rueck_request_id = v_request
  where id = v_journey.id
  returning * into v_journey;

  insert into public.journey_answers
    (journey_id, direction, position, question_id, raw_answer, normalized, canonical, answer_index,
     recognition, vehicle, km, attempts, answered_at, rules_version, confirmed)
  select v_journey.id, 'rueck', a.position, a.question_id, coalesce(a.raw_answer, ''), coalesce(a.normalized, ''),
         a.canonical, a.answer_index, a.recognition, a.vehicle, coalesce(a.km, 0), coalesce(a.attempts, '[]'),
         a.answered_at, p ->> 'rules_version', coalesce(a.confirmed, false)
    from jsonb_to_recordset(p -> 'answers') as a(
      position smallint, question_id text, raw_answer text, normalized text, canonical text, answer_index integer,
      recognition text, vehicle text, km numeric, attempts jsonb, answered_at timestamptz, confirmed boolean);

  insert into public.journey_events (journey_id, owner_id, event, data)
  values (v_journey.id, p_owner, 'rueck_completed', jsonb_build_object('request_id', v_request));

  return jsonb_build_object('status', 'completed', 'journey', to_jsonb(v_journey));
end;
$$;

-- ===== kandidat_waehlen (izvor: 20261128100000_sprint44_02_fehler_codes.sql) – promijenjene samo poruke grešaka
create or replace function public.kandidat_waehlen(p_owner uuid, p_journey uuid, p_direction text, p_position smallint, p_nr smallint)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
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
  if v_date <> public.game_today() then raise exception 'kandidat:zu_spaet'; end if;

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
$$;

-- ===== liga_verwalten (izvor: 20261128100000_sprint44_02_fehler_codes.sql) – promijenjene samo poruke grešaka
create or replace function public.liga_verwalten(p_liga uuid, p_aktion text, p_wert text default null)
returns jsonb
language plpgsql security definer set search_path = public
as $$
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
    return jsonb_build_object('entfernt', p_wert);
  end if;
  raise exception 'liga:aktion_unbekannt' using errcode = 'P0001';
end;
$$;

-- ===== abzeichen_setzen (izvor: 20261128100000_sprint44_02_fehler_codes.sql) – promijenjene samo poruke grešaka
create or replace function public.abzeichen_setzen(p_liste text[])
returns text[]
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v text[];
begin
  if v_uid is null then raise exception 'konto:nicht_angemeldet' using errcode = 'P0001'; end if;
  select coalesce(array_agg(x order by o), '{}') into v from (
    select distinct on (x) x, o from unnest(coalesce(p_liste, '{}')) with ordinality t(x, o) order by x, o) u
   where exists (select 1 from public.erfolg_stufen_erreicht ee
                  where ee.user_id = v_uid and ee.familie = split_part(x, '@', 1) and ee.spiel = split_part(x, '@', 2)
                    and exists (select 1 from public.erfolg_familien f where f.id = ee.familie and f.sammlung is null and f.aktiv));
  if cardinality(v) > 3 then raise exception 'abzeichen:hoechstens' using errcode = 'P0001'; end if;
  update public.profiles set abzeichen = v where id = v_uid;
  return v;
end;
$$;

-- ===== sprachen_einstellen (izvor: 20261129100000_sprint44_05_profil_sprachen.sql) – promijenjene samo poruke grešaka
create or replace function public.sprachen_einstellen(p_ui text, p_spiele text[])
returns jsonb language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_ui text := nullif(btrim(coalesce(p_ui, '')), '');
  v_spiele text[];
begin
  if v_uid is null then raise exception 'konto:nicht_angemeldet' using errcode = 'P0001'; end if;
  if v_ui is not null and v_ui !~ '^[a-z]{2}-[A-Z]{2}$' then
    raise exception 'sprache:ui_ungueltig' using errcode = 'P0001';
  end if;
  -- bez ponavljanja, redoslijed kako je igrač poslao
  v_spiele := array(select z.x from (select u.x, min(u.o) as o from unnest(coalesce(p_spiele, '{}')) with ordinality as u(x, o) group by u.x) z order by z.o);
  if cardinality(v_spiele) > 3 then
    raise exception 'sprache:zu_viele' using errcode = 'P0001', detail = json_build_object('n', 3)::text;
  end if;
  if exists (select 1 from unnest(v_spiele) as u(x)
              where not exists (select 1 from public.spiele s where s.id = u.x and s.art = 'haupt' and s.aktiv)) then
    raise exception 'sprache:spiel_unbekannt' using errcode = 'P0001';
  end if;
  update public.profiles
     set ui_sprache = v_ui, spiele = nullif(v_spiele, '{}')
   where id = v_uid;
  return jsonb_build_object('ui_sprache', v_ui, 'spiele', to_jsonb(public.meine_spiele(v_uid)));
end;
$$;

-- ===== favorit_setzen (izvor: 20261127200000_sprint37_13_favoriten.sql) – promijenjene samo poruke grešaka
create or replace function public.favorit_setzen(p_spiel text, p_d date, p_an boolean)
returns boolean
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
begin
  if v_uid is null then
    raise exception 'konto:nicht_angemeldet';
  end if;
  if p_spiel is null or p_spiel !~ '^[a-z0-9-]{2,40}$' or p_d is null or p_d > public.game_today() then
    raise exception 'favorit:tag_ungueltig';
  end if;
  if p_an then
    if (select count(*) from public.fahrt_favoriten where user_id = v_uid) >= 500 then
      raise exception 'favorit:zu_viele';
    end if;
    insert into public.fahrt_favoriten (user_id, spiel, d) values (v_uid, p_spiel, p_d) on conflict do nothing;
  else
    delete from public.fahrt_favoriten where user_id = v_uid and spiel = p_spiel and d = p_d;
  end if;
  return p_an;
end;
$$;

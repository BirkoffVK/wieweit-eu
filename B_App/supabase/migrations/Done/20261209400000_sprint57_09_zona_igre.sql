-- 57-09 (Kresimir 9. 12. 2026): dan igre po vremenskoj zoni karte (spiele.zeitzone, Admin › Mreža › „Vremenska zona“).
-- Do sada je baza „danas“ računala po glavnoj igri (Europe/Berlin): za gb (Europe/London) završetak vožnje u 23:xx bio bi odbijen,
-- a Reisen / kolodvori / lige pokazivali bi dan sat ranije. game_today(spiel), game_date_open(datum, spiel) i spiel_zone postoje od Sprinta 37.
--   * funkcije s p_spiel: game_today() → game_today(p_spiel), reisen_offen(d) → reisen_offen(d, p_spiel)
--   * complete_hin / complete_rueck: dan otvoren po zoni igre vožnje
--   * kandidat_eintragen / kandidat_waehlen, recalc_*: „danas / jučer“ po igri dana
-- Ostaje po glavnoj igri (nisu vezane uz jednu kartu): noćni poslovi, Fahrscheine (zona igrača), Erfolgi, napredak, admin pregledi.
-- Sadržaj funkcija = trenutačno stanje u bazi (pg_get_functiondef), mijenjaju se samo navedeni izrazi.
begin;

create or replace function public.reisen_offen(p_datum date, p_spiel text)
returns boolean language sql stable set search_path to '' as
$function$ select p_datum is not null and p_datum < public.game_today(p_spiel) and not public.game_date_open(p_datum, p_spiel) $function$;

CREATE OR REPLACE FUNCTION public.bahnhof_liste(p_spiel text DEFAULT 'de'::text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select jsonb_build_object(
    'stationen', coalesce((
      select jsonb_object_agg(x.s, jsonb_build_object('trokut', x.n, 'zuletzt', x.z))
        from (select unnest(o.stations) as s, count(*) as n, max(o.game_date) as z
                from public.daily_offers o
               where o.country = p_spiel and o.status = 'published' and public.reisen_offen(o.game_date, p_spiel)
               group by 1) x), '{}'::jsonb),
    'heute', coalesce((
      -- 73-04b: danas samo polazište (cilj je skriven do kraja vožnje)
      select to_jsonb(o.stations[1:1]) from public.daily_offers o
       where o.country = p_spiel and o.status = 'published' and o.game_date = public.game_today(p_spiel)), '[]'::jsonb),
    'stand', now()
  )
$function$;

CREATE OR REPLACE FUNCTION public.bahnhof_seite(p_id text, p_spiel text DEFAULT 'de'::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_min integer := (public.reisen_konst() ->> 'min_tag')::int;
  v_tage jsonb;
  v_heute boolean;
  v_stat jsonb;
  v_befahren boolean;
  v_heimat bigint;
  v_fragen jsonb := '[]'::jsonb;
  r record;
begin
  if p_id is null or p_id !~ '^[a-z0-9_]{2,40}$' then return null; end if;

  -- dani u trokutu (samo zatvoreni) + Sprint 16: polasci / dolasci toga dana
  select coalesce(jsonb_agg(jsonb_build_object(
           'datum', o.game_date, 'tag', o.day_no, 'stationen', to_jsonb(o.stations),
           -- 45-K6c: iz brojača po danu i kolodvoru (bahnhof_tag, K6b)
           'start', public.reisen_zelle(coalesce((select b.start from public.bahnhof_tag b
                                                   where b.daily_offer_id = o.id and b.station = p_id), 0)::bigint),
           'ziel', public.reisen_zelle(coalesce((select b.ziel from public.bahnhof_tag b
                                                  where b.daily_offer_id = o.id and b.station = p_id), 0)::bigint))
                            order by o.game_date desc), '[]'::jsonb)
    into v_tage
    from public.daily_offers o
   where o.country = p_spiel and o.status = 'published' and p_id = any (o.stations) and public.reisen_offen(o.game_date, p_spiel);

  select exists (select 1 from public.daily_offers o
                  where o.country = p_spiel and o.status = 'published' and o.game_date = public.game_today(p_spiel)
                    and p_id = o.stations[1])  -- 73-04b: danas samo polazište (cilj je skriven do kraja vožnje)
    into v_heute;

  -- službene vožnje zatvorenih dana
  -- 45-K6c: zbroj brojača zatvorenih dana (jedan redak po danu u kojem je kolodvor dotaknut) – vožnje se ne čitaju
  select jsonb_build_object(
           'start', public.reisen_zelle(coalesce(sum(b.start), 0)::bigint),
           'ziel', public.reisen_zelle(coalesce(sum(b.ziel), 0)::bigint),
           'durch', public.reisen_zelle(coalesce(sum(b.durch), 0)::bigint),
           'endstation', public.reisen_zelle(coalesce(sum(b.endstation), 0)::bigint)),
         -- Sprint 16 (O6): je li ijedna službena vožnja krenula, stigla, prošla ili stala ovdje (redak u brojaču postoji)
         count(*) > 0
    into v_stat, v_befahren
    from public.bahnhof_tag b
    join public.daily_offers o on o.id = b.daily_offer_id
   where b.station = p_id and o.country = p_spiel and public.reisen_offen(o.game_date, p_spiel);

  select count(*) into v_heimat from public.profiles where heimat_station = p_id;

  -- lokalna pitanja ove stanice koja su se već pojavila (zadnjih 30 dana s takvim pitanjem)
  for r in
    select distinct o.id, o.game_date, public.reisen_fahrten(o.id) >= v_min as ok,
           o.public_day -> 'routenfrage' -> 'je_ort' -> p_id as codes
      from public.daily_offers o
     where o.country = p_spiel and o.status = 'published' and public.reisen_offen(o.game_date, p_spiel)
       -- 45-K6c: pitanje se taj dan pojavilo = ima redak u brojaču pitanja (frage_zaehler, K5a) – odgovori se ne čitaju
       and exists (
         select 1 from public.frage_zaehler z
          where z.daily_offer_id = o.id and z.n_total > 0
            and z.question_id in (
              select lower(replace(x, '-', '_'))
                from jsonb_array_elements_text(coalesce(o.public_day -> 'routenfrage' -> 'je_ort' -> p_id, '[]'::jsonb)) x))
     order by o.game_date desc
     limit 30
  loop
    v_fragen := v_fragen || (
      select coalesce(jsonb_agg(f || jsonb_build_object('datum', r.game_date)), '[]'::jsonb)
        from jsonb_array_elements(public.reisen_fragen(r.id, r.ok)) f
       where (f ->> 'lokal')::boolean
         and f ->> 'id' in (select lower(replace(x, '-', '_')) from jsonb_array_elements_text(coalesce(r.codes, '[]'::jsonb)) x));
  end loop;

  return jsonb_build_object(
    'id', p_id,
    'heute', v_heute,
    'tage', v_tage,
    'trokut', jsonb_array_length(v_tage),
    'statistik', v_stat,
    'befahren', coalesce(v_befahren, false),
    'heimat', public.reisen_zelle(v_heimat),
    'fragen', v_fragen,
    'index', jsonb_array_length(v_tage) > 0,
    'stand', now(),
    'konst', public.reisen_konst()
  );
end;
$function$;

CREATE OR REPLACE FUNCTION public.complete_hin(p_owner uuid, p jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_offer public.daily_offers;
  v_request uuid := (p ->> 'request_id')::uuid;
  v_journey public.journeys;
  v_zg text;
begin
  select * into v_journey from public.journeys where hin_request_id = v_request;
  if found then
    if v_journey.owner_id <> p_owner then raise exception 'fahrt:request_fremd'; end if;
    return jsonb_build_object('status', 'repeat', 'journey', to_jsonb(v_journey));
  end if;

  select * into v_offer from public.daily_offers
   where country = coalesce(p ->> 'country', public.standard_spiel()) and game_date = (p ->> 'game_date')::date;
  if not found or v_offer.status <> 'published' then raise exception 'fahrt:tag_unveroeffentlicht'; end if;
  if not public.game_date_open(v_offer.game_date, v_offer.country) then raise exception 'fahrt:tag_vorbei'; end if;
  if not (p ->> 'origin' = any (v_offer.stations) and p ->> 'destination' = any (v_offer.stations))
     or p ->> 'origin' = p ->> 'destination' then
    raise exception 'fahrt:strecke_falsch';
  end if;

  -- 74-04: skupina vožnje
  select g.zielgruppe into v_zg
    from public.daily_offer_gruppe g join public.spiele s on s.id = v_offer.country
   where g.daily_offer_id = v_offer.id and g.zielgruppe = p ->> 'zielgruppe' and g.zielgruppe is distinct from s.zielgruppe;

  insert into public.journeys
    (owner_id, daily_offer_id, origin, destination, hin_started_at, calc_version, hin_result, hin_request_id, sprache, zielgruppe)
  values (
    p_owner, v_offer.id, p ->> 'origin', p ->> 'destination',
    (p ->> 'started_at')::timestamptz, (p ->> 'calc_version')::integer, p -> 'result', v_request,
    case when p ->> 'sprache' ~ '^[a-z]{2}$' then p ->> 'sprache' end, -- 65-04b1: jezik igrača (prijedlozi i pravila po jeziku)
    v_zg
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
$function$;

CREATE OR REPLACE FUNCTION public.complete_rueck(p_owner uuid, p jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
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
  if not public.game_date_open((p ->> 'game_date')::date, coalesce(p ->> 'country', public.standard_spiel())) then raise exception 'fahrt:tag_vorbei'; end if;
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
$function$;

CREATE OR REPLACE FUNCTION public.favorit_setzen(p_spiel text, p_d date, p_an boolean)
 RETURNS boolean
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
begin
  if v_uid is null then
    raise exception 'konto:nicht_angemeldet';
  end if;
  if p_spiel is null or p_spiel !~ '^[a-z0-9-]{2,40}$' or p_d is null or p_d > public.game_today(p_spiel) then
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
$function$;

CREATE OR REPLACE FUNCTION public.kandidat_eintragen(p_journey uuid, p_direction direction, p_position smallint)
 RETURNS bigint
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_a public.journey_answers;
  v_e jsonb;
  v_offer bigint;
  v_date date;
  v_done timestamptz;
  v_zeit timestamptz;
  v_review bigint;
  v_status public.review_status;
  v_rule public.answer_rules;
  v_sprache text;      -- 65-04b1: jezik upisa = jezik igrača u vožnji
begin
  select * into v_a from public.journey_answers
   where journey_id = p_journey and direction = p_direction and position = p_position;
  if not found or v_a.candidate_no is null then return null; end if;
  -- 45-02c2b2: prijedlog blokiranog igrača ne ide u moderaciju (ostaje zapisan uz njegov odgovor, bez prijave)
  if public.sperre_stufe((select j.owner_id from public.journeys j where j.id = p_journey)) is not null then return null; end if;

  select e into v_e
    from jsonb_array_elements(coalesce(v_a.kandidat_upisi, '[]'::jsonb)) e
   where (e ->> 'nr')::smallint = v_a.candidate_no
   limit 1;
  if v_e is null then return null; end if;

  select j.daily_offer_id, o.game_date,
         coalesce(case when p_direction = 'hin' then j.hin_completed_at else j.rueck_completed_at end, now()),
         coalesce(j.sprache, left(public.spiel_sprache(o.country), 2), 'de')
    into v_offer, v_date, v_done, v_sprache
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
   where j.id = p_journey;

  v_zeit := case when v_e ->> 'zeit' ~ '^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}' then (v_e ->> 'zeit')::timestamptz end;

  insert into public.answer_reviews as r (daily_offer_id, question_id, sprache, normalized, sample, first_entered_at)
  values (v_offer, v_a.question_id, v_sprache, v_e ->> 'norm', v_e ->> 'text', coalesce(v_zeit, v_done))
  on conflict (daily_offer_id, question_id, sprache, normalized) do update
    set first_entered_at = least(r.first_entered_at, excluded.first_entered_at)
  returning r.id, r.status into v_review, v_status;

  insert into public.answer_entries (review_id, journey_id, direction, position, attempt_no, raw_text, entered_at, field_hit)
  values (v_review, p_journey, p_direction, p_position, v_a.candidate_no, v_e ->> 'text', v_zeit, false)
  on conflict (journey_id, direction, position, attempt_no) do nothing;

  if v_status = 'pending' then
    -- već postoji trajna odluka za ovaj upis → riješi automatski (i preračunaj ako treba)
    select * into v_rule from public.answer_rules
     where question_id = v_a.question_id and sprache = v_sprache and normalized = v_e ->> 'norm';
    if found then
      update public.answer_reviews set
        status = v_rule.kind,
        canonical = v_rule.canonical,
        auto = true,
        decided_at = now()
      where id = v_review;
      if v_rule.kind <> 'falsch' then
        insert into public.recalc_jobs (journey_id, reason)
        values (p_journey, 'rule:' || v_rule.id)
        on conflict (journey_id, reason) do nothing;
      end if;
    end if;
  elsif v_status in ('heute', 'dauerhaft', 'alias') and v_date >= public.game_today((select o.country from public.daily_offers o where o.id = v_offer)) - 1 then
    insert into public.recalc_jobs (journey_id, reason)
    values (p_journey, 'kandidat:' || v_review)
    on conflict (journey_id, reason) do nothing;
  end if;

  return v_review;
end;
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
  if v_date <> public.game_today((select o.country from public.daily_offers o where o.id = v_j.daily_offer_id)) then raise exception 'kandidat:zu_spaet'; end if;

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

CREATE OR REPLACE FUNCTION public.liga_antworten(p_liga uuid, p_user uuid, p_datum date DEFAULT NULL::date, p_spiel text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
  v_heute date := public.game_today(p_spiel);
  v_datum date := coalesce(p_datum, public.game_today(p_spiel));
  l public.ligen;
  v_spiel text;
  v_offer bigint;
  v_journey uuid;
  v_meine uuid;
  j public.journeys;
begin
  select * into l from public.ligen where id = p_liga and archiviert_at is null;
  if l.id is null
     or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid)
     or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = p_user) then
    raise exception 'liga_kein_mitglied' using errcode = 'P0001';
  end if;
  if not public.ist_angemeldet(v_uid) then
    raise exception 'liga_antworten_konto' using errcode = 'P0001';
  end if;
  if v_datum <> v_heute and not public.recht(v_uid, 'premium') then
    raise exception 'liga_antworten_nur_heute' using errcode = 'P0001';
  end if;
  v_spiel := coalesce(nullif(p_spiel, ''), l.basis_spiel);
  if v_spiel <> l.basis_spiel and public.spiel_haupt(v_spiel) <> l.basis_spiel then
    raise exception 'liga_spiel_unbekannt' using errcode = 'P0001';
  end if;
  select o.id into v_offer from public.daily_offers o where o.country = v_spiel and o.game_date = v_datum;
  if v_offer is null then raise exception 'liga_antworten_keine_fahrt' using errcode = 'P0001'; end if;
  select jo.id into v_meine from public.journeys jo where jo.daily_offer_id = v_offer and jo.owner_id = v_uid and jo.superseded_at is null;
  if v_datum = v_heute and v_meine is null and p_user <> v_uid then
    raise exception 'liga_antworten_erst_fahren' using errcode = 'P0001';
  end if;
  select * into j from public.journeys jo where jo.daily_offer_id = v_offer and jo.owner_id = p_user and jo.superseded_at is null;
  if j.id is null then raise exception 'liga_antworten_keine_fahrt' using errcode = 'P0001'; end if;

  return jsonb_build_object(
    'von', j.origin,
    'nach', j.destination,
    'antworten', coalesce((
      select jsonb_agg(jsonb_build_object(
               'pos', a.position,
               'frage', a.question_id,
               'eingabe', a.raw_answer,
               'antwort', coalesce(public.katalog_antwort_text(a.antwort_kod, public.anzeige_sprache(), a.question_id), a.canonical),
               'fahrzeug', a.vehicle,
               'km', a.km,
               -- udio službenih vožnji toga dana s istim priznatim odgovorom na isto pitanje
               'anteil', case when a.canonical is null then null else (
                 select round((count(*) filter (where x.canonical = a.canonical))::numeric / nullif(count(*), 0), 4)
                   from public.journey_answers x
                   join public.journeys jx on jx.id = x.journey_id and jx.superseded_at is null and jx.daily_offer_id = v_offer
                  where x.direction = 'hin' and x.question_id = a.question_id) end,
               -- Sprint 37-02 dopuna 6: usporedba s drugima na istom pitanju (isti dan, ista igra)
               -- mjesto u ligi po km (jednaki km = isto mjesto) i broj članova lige s tim pitanjem
               'liga_platz', 1 + (select count(*) from public.journey_answers y
                   join public.journeys jy on jy.id = y.journey_id and jy.superseded_at is null and jy.daily_offer_id = v_offer
                   join public.liga_mitglieder m on m.liga_id = p_liga and m.user_id = jy.owner_id
                  where y.direction = 'hin' and y.question_id = a.question_id and y.km > a.km),
               'liga_n', (select count(*) from public.journey_answers y
                   join public.journeys jy on jy.id = y.journey_id and jy.superseded_at is null and jy.daily_offer_id = v_offer
                   join public.liga_mitglieder m on m.liga_id = p_liga and m.user_id = jy.owner_id
                  where y.direction = 'hin' and y.question_id = a.question_id),
               -- najbolji priznati odgovor u ligi (najviše km)
               'liga_beste', (select jsonb_build_object('antwort', coalesce(public.katalog_antwort_text(y.antwort_kod, public.anzeige_sprache(), y.question_id), y.canonical), 'km', y.km) from public.journey_answers y
                   join public.journeys jy on jy.id = y.journey_id and jy.superseded_at is null and jy.daily_offer_id = v_offer
                   join public.liga_mitglieder m on m.liga_id = p_liga and m.user_id = jy.owner_id
                  where y.direction = 'hin' and y.question_id = a.question_id and y.canonical is not null
                  order by y.km desc, y.canonical limit 1),
               -- najčešći priznati odgovor svih igrača i udio bez odgovora
               'haeufigste', (select jsonb_build_object('antwort', coalesce(public.katalog_antwort_text(h.kod, public.anzeige_sprache(), a.question_id), h.canonical), 'anteil', round(h.anteil, 4)) from (
                   select x.canonical, min(x.antwort_kod) as kod, count(*)::numeric / sum(count(*)) over () as anteil
                     from public.journey_answers x
                     join public.journeys jx on jx.id = x.journey_id and jx.superseded_at is null and jx.daily_offer_id = v_offer
                    where x.direction = 'hin' and x.question_id = a.question_id
                    group by x.canonical) h
                  where h.canonical is not null order by h.anteil desc, h.canonical limit 1),
               'ohne', (select round((count(*) filter (where x.canonical is null))::numeric / nullif(count(*), 0), 4)
                   from public.journey_answers x
                   join public.journeys jx on jx.id = x.journey_id and jx.superseded_at is null and jx.daily_offer_id = v_offer
                  where x.direction = 'hin' and x.question_id = a.question_id),
               -- „isto kao ti“: igrač je na isto pitanje dao isti priznati odgovor
               'gleich', p_user <> v_uid and a.canonical is not null and exists (
                 select 1 from public.journey_answers y
                  where y.journey_id = v_meine and y.direction = 'hin' and y.question_id = a.question_id and y.canonical = a.canonical))
             order by a.position)
        from public.journey_answers a
       where a.journey_id = j.id and a.direction = 'hin'), '[]'::jsonb)
  );
end;
$function$;

CREATE OR REPLACE FUNCTION public.liga_statistik(p_liga uuid, p_spiel text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
  v_heute date := public.game_today(p_spiel);
  v_abo boolean;
  v_von date;
  v_spiel text;
  l public.ligen;
begin
  select * into l from public.ligen where id = p_liga and archiviert_at is null;
  if l.id is null or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'liga_kein_mitglied' using errcode = 'P0001';
  end if;
  v_abo := public.recht(v_uid, 'premium');
  v_von := case when v_abo then date '2000-01-01' else date_trunc('month', v_heute)::date end;
  -- dopuna 37-02 (odluka Kresimira 25. 11. 2026): statistika i po Regio ligama (bez p_spiel: osnovna igra lige = Bundesliga)
  v_spiel := coalesce(nullif(p_spiel, ''), l.basis_spiel);
  if v_spiel <> l.basis_spiel and public.spiel_haupt(v_spiel) <> l.basis_spiel then
    raise exception 'liga_spiel_unbekannt' using errcode = 'P0001';
  end if;
  return (
    with f as (
      select m.user_id, o.game_date as tag,
             case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else coalesce((j.hin_result->>'proz')::numeric, 0) end as proz,
             j.origin as von, j.destination as nach, (j.hin_result->>'km')::numeric as km,
             coalesce((j.hin_result->>'radar')::boolean, false) as radar
        from public.liga_mitglieder m
        join public.journeys j on j.owner_id = m.user_id and j.superseded_at is null
        join public.daily_offers o on o.id = j.daily_offer_id and o.country = v_spiel and o.game_date between v_von and v_heute
       where m.liga_id = p_liga),
    s as (select f.*, (f.proz > 0 and f.proz = max(f.proz) over (partition by f.tag)) as sieg from f),
    g as (select f.user_id, f.tag, f.tag - (row_number() over (partition by f.user_id order by f.tag))::int as grp from f),
    sl as (select g.user_id, count(*)::int as laenge, max(g.tag) as bis from g group by g.user_id, g.grp),
    p as (select s.user_id, count(*)::int as tage, round(avg(s.proz), 1) as schnitt, max(s.proz) as beste,
                 (count(*) filter (where s.sieg))::int as siege
            from s group by s.user_id)
    select jsonb_build_object(
      'zeitraum', case when v_abo then 'alle' else 'monat' end,
      'spiel', v_spiel,
      'heute', v_heute,
      -- dopuna 3: vožnje razdoblja za kartu lige (trase i polja računa igra): [igrač, dan, od, do, km], bez radara
      'fahrten', coalesce((select jsonb_agg(jsonb_build_array(f.user_id, f.tag, f.von, f.nach, f.km) order by f.tag)
                             from f where not f.radar and f.von is not null and f.nach is not null and f.km is not null), '[]'::jsonb),
      -- igre u kojima su članovi vozili u razdoblju: prvo osnovna (Bundesliga), zatim Regio lige
      'spiele', (select coalesce(jsonb_agg(x.c order by x.c <> l.basis_spiel, x.c), jsonb_build_array(l.basis_spiel))
                   from (select distinct o2.country as c
                           from public.liga_mitglieder m2
                           join public.journeys j2 on j2.owner_id = m2.user_id and j2.superseded_at is null
                           join public.daily_offers o2 on o2.id = j2.daily_offer_id and o2.game_date between v_von and v_heute
                          where m2.liga_id = p_liga
                            and (o2.country = l.basis_spiel or public.spiel_haupt(o2.country) = l.basis_spiel)
                         union select l.basis_spiel) x),
      'von', case when v_abo then null else v_von end,
      'tage', (select count(distinct f.tag) from f),
      'mitglieder', coalesce((
        select jsonb_agg(jsonb_build_object(
                 'user', m.user_id, 'name', public.anzeige_name(m.user_id), 'ich', m.user_id = v_uid,
                 'tage', coalesce(p.tage, 0), 'schnitt', p.schnitt, 'beste', p.beste, 'siege', coalesce(p.siege, 0),
                 'serie_max', coalesce((select max(sl.laenge) from sl where sl.user_id = m.user_id), 0),
                 'serie', coalesce((select sl.laenge from sl where sl.user_id = m.user_id and sl.bis >= v_heute - 1
                                     order by sl.bis desc limit 1), 0))
               order by coalesce(p.siege, 0) desc, p.schnitt desc nulls last, m.user_id)
          from public.liga_mitglieder m left join p on p.user_id = m.user_id
         where m.liga_id = p_liga), '[]'::jsonb),
      'rekord', (select jsonb_build_object('name', public.anzeige_name(s.user_id), 'proz', s.proz, 'tag', s.tag)
                   from s order by s.proz desc, s.tag limit 1))
  );
end;
$function$;

CREATE OR REPLACE FUNCTION public.liga_tabelle(p_liga uuid, p_datum date DEFAULT NULL::date, p_spiel text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
  v_heute date := public.game_today(p_spiel);
  v_datum date := coalesce(p_datum, public.game_today(p_spiel));
  l public.ligen;
  v_spiel text;
  v_spiele text[];
begin
  select * into l from public.ligen where id = p_liga and archiviert_at is null;
  if l.id is null or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'liga:kein_zugang' using errcode = 'P0001';
  end if;
  if v_datum > v_heute then raise exception 'liga:tag_zukunft' using errcode = 'P0001'; end if;
  if v_datum < v_heute - 1 and not public.recht(v_uid, 'premium') then
    raise exception 'liga:aeltere_abo' using errcode = 'P0001';
  end if;
  -- Sprint 37-02 (dopuna, odluka Kresimira 25. 11. 2026): uz Bundesligu i Regio lige otvorene taj dan (iste za sve igrače)
  v_spiele := array[l.basis_spiel] || array(select x from unnest(public.regio_offen(v_datum)) x where public.spiel_haupt(x) = l.basis_spiel);
  v_spiel := coalesce(nullif(p_spiel, ''), l.basis_spiel);
  if not (v_spiel = any (v_spiele)) then
    raise exception 'liga_spiel_nicht_offen' using errcode = 'P0001';
  end if;
  return jsonb_build_object(
    'liga', jsonb_build_object('id', l.id, 'name', l.name, 'basis', l.basis_spiel),
    'spiel', v_spiel,
    'spiele', to_jsonb(v_spiele),
    'datum', v_datum,
    'heute', v_heute,
    'premium', public.recht(v_uid, 'premium'),
    'ich_besitzer', l.besitzer = v_uid,
    'zeilen', coalesce((
      select jsonb_agg(z order by (z->>'gefahren')::boolean desc, (z->>'radar')::boolean, (z->>'proz')::numeric desc nulls last,
                       (z->>'km2')::numeric desc nulls last, z->>'name')
      from (
        select jsonb_build_object(
          'user', m.user_id,
          'name', public.anzeige_name(m.user_id),
          'ich', m.user_id = v_uid,
          'besitzer', m.rolle = 'besitzer',
          'gast', not public.ist_angemeldet(m.user_id),
          'gefahren', j.id is not null,
          'radar', coalesce((j.hin_result->>'radar')::boolean, false),
          'proz', case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else (j.hin_result->>'proz')::numeric end,
          'km2', (j.hin_result->>'km2')::numeric,
          'km', (j.hin_result->>'km')::numeric,
          'station', j.hin_result->>'station',
          'von', j.origin,
          'nach', j.destination
        ) as z
        from public.liga_mitglieder m
        left join public.daily_offers o on o.country = v_spiel and o.game_date = v_datum
        left join public.journeys j on j.daily_offer_id = o.id and j.owner_id = m.user_id and j.superseded_at is null
                                    -- 45-02c2b2: vožnju blokiranog člana vidi samo on sam (ostalima „nicht gefahren“)
                                    and (m.user_id = v_uid or public.sperre_stufe(m.user_id) is null)
        where m.liga_id = p_liga
      ) t
    ), '[]'::jsonb)
  );
end;
$function$;

CREATE OR REPLACE FUNCTION public.meine_statistik(p_spiel text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
  v_spiel text := nullif(p_spiel, '');
  v_karte text := coalesce(nullif(p_spiel, ''), public.standard_spiel());
  v_voll boolean;
  v_zone text;
  v_heute date := public.game_today(p_spiel);
  v_j jsonb;          -- službene vožnje (odabrane lige) kao niz – osnova za sve odjeljke
  v_w jsonb;          -- 45-K4c: zbrojevi odgovora iz spieler_wissen (odabrana liga ili zbroj svih liga)
  v_l jsonb;          -- 45-K4c: kratke liste iz spieler_wissen
  v_r record;
  v_tage jsonb;       -- nizovi (od–do, dana)
  v_bereiche jsonb;
  v_karte_j jsonb;
  v_out jsonb;
  v_q jsonb;          -- po vožnji: % drugih nižih (q) i prosjek svih tog dana
  -- najbolji mogući udio km po odgovoru = km_anteil_max iz content/regeln.yaml (0,125); Raketa se reže na 100 %
  c_max constant numeric := 0.125;
begin
  if v_uid is null or not public.ist_angemeldet(v_uid) then
    return jsonb_build_object('stufe', 'gast');
  end if;
  v_voll := public.recht(v_uid, 'premium');
  select coalesce(nullif(zeitzone, ''), public.standard_zone()) into v_zone from public.profiles where id = v_uid;
  v_zone := coalesce(v_zone, public.standard_zone());

  select coalesce(jsonb_agg(jsonb_build_object(
           'id', j.id, 'spiel', o.country, 'd', o.game_date, 'von', j.origin, 'nach', j.destination,
           'proz', coalesce((j.hin_result->>'proz')::numeric, 0),
           'km', coalesce((j.hin_result->>'km')::numeric, 0),
           'radar', coalesce((j.hin_result->>'radar')::boolean, false),
           'ids', coalesce(j.hin_result->'ids', '[]'::jsonb),
           'start', j.hin_started_at, 'ende', j.hin_completed_at, 'offer', o.id, 'nr', o.day_no,
           'l', nullif(coalesce(o.public_day->'trasse'->>'km', o.public_day->'trassen'->(j.origin || '>' || j.destination)->>'km'), '')::numeric)), '[]'::jsonb)
    into v_j
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
   where j.owner_id = v_uid and j.superseded_at is null
     and (v_spiel is null or o.country = v_spiel);

  -- nizovi uzastopnih dana (sve odabrane lige: dan s barem jednom službenom vožnjom)
  with t as (select distinct (x->>'d')::date as d from jsonb_array_elements(v_j) x),
       g as (select d, d - (row_number() over (order by d))::int as grp from t),
       s as (select min(d) as von, max(d) as bis, count(*) as tage from g group by grp)
  select coalesce(jsonb_agg(jsonb_build_object('von', von, 'bis', bis, 'tage', tage) order by bis desc), '[]'::jsonb)
    into v_tage from s;

  -- karta: osvojena polja odabrane lige (sve lige → Bundesliga); vožnje s radarom ne osvajaju
  with ids as (select distinct jsonb_array_elements_text(x->'ids') as id
                 from jsonb_array_elements(v_j) x
                where x->>'spiel' = v_karte and not (x->>'radar')::boolean),
       f as (select * from public.spiel_felder sf where sf.spiel = v_karte)
  select jsonb_build_object(
           'spiel', v_karte,
           'proz', case when (select sum(km2) from f) > 0
                        then round(100.0 * coalesce((select sum(km2) from f where f.id in (select id from ids)), 0) / (select sum(km2) from f), 1)
                        else 0 end,
           'bahnhoefe', (select count(*) from f where f.id in (select id from ids)),
           'bahnhoefe_alle', (select count(*) from f),
           'laender', coalesce((select jsonb_agg(jsonb_build_object('bl', b.bl, 'proz', b.proz) order by b.proz desc, b.bl)
                                  from (select f.bl, round(100.0 * coalesce(sum(f.km2) filter (where f.id in (select id from ids)), 0) / nullif(sum(f.km2), 0), 1) as proz
                                          from f where f.bl is not null group by f.bl) b), '[]'::jsonb))
    into v_karte_j;

  v_out := jsonb_build_object(
    'stufe', case when v_voll then 'voll' else 'konto' end,
    'probe_moeglich', not v_voll and not exists (select 1 from public.entitlements e where e.user_id = v_uid and e.entitlement_key = 'probe'),
    'spiel', v_spiel,
    -- lige u kojima je igrač ikad vozio (čipovi), Bundesliga prva
    'spiele', coalesce((select jsonb_agg(s.country order by (public.spiel_haupt(s.country) = s.country) desc, s.country)
                          from (select distinct o.country from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
                                 where j.owner_id = v_uid and j.superseded_at is null) s), '[]'::jsonb),
    'uebersicht', (select jsonb_build_object(
        'fahrten', count(*),
        'gesamt_km', coalesce(round(sum((x->>'km')::numeric)), 0),
        'weiteste', coalesce(max((x->>'km')::numeric) filter (where not (x->>'radar')::boolean), 0),
        'erobert', (v_karte_j->>'proz')::numeric,
        'karte', v_karte,
        'serie', coalesce((select (s->>'tage')::int from jsonb_array_elements(v_tage) s
                            where (s->>'bis')::date >= v_heute - 1 order by (s->>'bis')::date desc limit 1), 0),
        'laengste', coalesce((select max((s->>'tage')::int) from jsonb_array_elements(v_tage) s), 0),
        'geblitzt', count(*) filter (where (x->>'radar')::boolean),
        -- 37-12b: datum i Tag N uz rekorde
        'weiteste_d', (select jsonb_build_object('d', y->>'d', 'nr', (y->>'nr')::int, 'spiel', y->>'spiel') from jsonb_array_elements(v_j) y
                        where not (y->>'radar')::boolean order by (y->>'km')::numeric desc, (y->>'d')::date desc limit 1),
        'bester_d', (select jsonb_build_object('d', y->>'d', 'nr', (y->>'nr')::int, 'spiel', y->>'spiel') from jsonb_array_elements(v_j) y
                      order by (y->>'proz')::numeric desc, (y->>'d')::date desc limit 1),
        'schnitt', coalesce(round(avg((x->>'proz')::numeric), 1), 0),
        'bester', coalesce(max((x->>'proz')::numeric), 0))
      from jsonb_array_elements(v_j) x));

  -- 45-K4c: odgovori iz brojača igrača (spieler_wissen, K4b) – odgovori vožnji se više ne čitaju.
  -- Sve lige = zbroj redaka po ligi; liste se spajaju (najnovije / najbolje prve).
  v_w := '{}'::jsonb;
  for v_r in select w.werte from public.spieler_wissen w where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel) loop
    v_w := public.jsonb_plus(v_w, v_r.werte);
  end loop;
  v_l := jsonb_build_object(
    'raketen', coalesce((select jsonb_agg(t.e) from (
                 select u.e from public.spieler_wissen w
                  cross join lateral jsonb_array_elements(coalesce(w.listen->'raketen', '[]'::jsonb)) with ordinality u(e, i)
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel)
                  order by u.e->>'d' desc, u.i limit 30) t), '[]'::jsonb),
    'fehler', coalesce((select jsonb_agg(t.e) from (
                 select u.e from public.spieler_wissen w
                  cross join lateral jsonb_array_elements(coalesce(w.listen->'fehler', '[]'::jsonb)) with ordinality u(e, i)
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel)
                  order by u.e->>'d' desc, u.i limit 5) t), '[]'::jsonb),
    'einzig', coalesce((select jsonb_agg(t.e) from (
                 select u.e from public.spieler_wissen w
                  cross join lateral jsonb_array_elements(coalesce(w.listen->'einzig', '[]'::jsonb)) with ordinality u(e, i)
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel)
                  order by u.e->>'d' desc, u.i limit 30) t), '[]'::jsonb),
    'seltenste', coalesce((select jsonb_agg(t.e) from (
                 select u.e from public.spieler_wissen w
                  cross join lateral jsonb_array_elements(coalesce(w.listen->'seltenste', '[]'::jsonb)) with ordinality u(e, i)
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel)
                  order by (u.e->>'share')::numeric asc, u.e->>'d' desc, u.i limit 10) t), '[]'::jsonb),
    'meiste_km', (select w.listen->'meiste_km' from public.spieler_wissen w
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel) and jsonb_typeof(w.listen->'meiste_km') = 'object'
                  order by (w.listen->'meiste_km'->>'km')::numeric desc, w.listen->'meiste_km'->>'d' desc limit 1),
    'laengste', (select w.listen->'laengste' from public.spieler_wissen w
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel) and jsonb_typeof(w.listen->'laengste') = 'object'
                  order by char_length(w.listen->'laengste'->>'antwort') desc, w.listen->'laengste'->>'d' desc limit 1),
    'schnellste', (select w.listen->'schnellste' from public.spieler_wissen w
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel) and jsonb_typeof(w.listen->'schnellste') = 'object'
                  order by (w.listen->'schnellste'->>'s')::numeric asc limit 1));
  -- 63-03d: tekst odgovora i pitanja po šifri na jeziku izabrane igre (i „Alle“ preko igara na različitim jezicima pokazuje jedan jezik)
  v_l := public.wissen_sprache(v_l, public.anzeige_sprache());

  -- 37-10b (odluka Kresimira 27. 11. 2026): dva stupnja – područje i u njemu grupe Kataloga („anteil“ u brojaču je zbroj → prosjek = zbroj / n)
  select coalesce(jsonb_agg(jsonb_build_object('bereich', b.key, 'n', (b.value->>'n')::numeric,
                    'anteil', round(100 * (b.value->>'anteil')::numeric / nullif((b.value->>'n')::numeric, 0), 1),
                    'leer', coalesce((b.value->>'leer')::numeric, 0),
                    'richtig', round(100.0 * coalesce((b.value->>'richtig')::numeric, 0) / nullif((b.value->>'n')::numeric, 0), 1),
                    'gruppen', coalesce((select jsonb_agg(jsonb_build_object('gruppe', g.key, 'n', (g.value->>'n')::numeric,
                                                  'anteil', round(100 * (g.value->>'anteil')::numeric / nullif((g.value->>'n')::numeric, 0), 1),
                                                  'richtig', round(100.0 * coalesce((g.value->>'richtig')::numeric, 0) / nullif((g.value->>'n')::numeric, 0), 1))
                                                order by round(100 * (g.value->>'anteil')::numeric / nullif((g.value->>'n')::numeric, 0), 1) desc, g.key)
                                           from jsonb_each(coalesce(b.value->'gruppen', '{}'::jsonb)) g), '[]'::jsonb))
                            order by round(100 * (b.value->>'anteil')::numeric / nullif((b.value->>'n')::numeric, 0), 1) desc nulls last, b.key), '[]'::jsonb)
    into v_bereiche
    from jsonb_each(coalesce(v_w->'bereiche', '{}'::jsonb)) b;

  -- Wissen ukratko (i za Konto): najjače i najslabije područje (barem 3 odgovora)
  v_out := v_out || jsonb_build_object('wissen_kurz', (
    select jsonb_build_object(
      'stark', (select b->>'bereich' from jsonb_array_elements(v_bereiche) b where (b->>'n')::int >= 3
                 order by (b->>'anteil')::numeric desc limit 1),
      'schwach', (select b->>'bereich' from jsonb_array_elements(v_bereiche) b where (b->>'n')::int >= 3
                   order by (b->>'anteil')::numeric asc limit 1))));

  if not v_voll then
    return v_out;
  end if;

  -- 37-12: po vožnji udio drugih službenih vožnji istog dana s nižim % (q) i prosjek svih (daily_summary)
  select coalesce(jsonb_agg(jsonb_build_object('d', x->>'d', 'proz', (x->>'proz')::numeric, 'alle', ds.hin_proz_avg,
           -- 45-K4a: iz histograma dana (fahrt_histogramm, K2) – jedan redak po danu umjesto svih vožnji tog dana.
           -- Iza mene = geblitzt + niži cijeli postotak; od ostalih (n − 1); moja geblitzt vožnja = 0.
           'q', (select case when h.n > 1 then least(1,
                          (case when (x->>'radar')::boolean then 0
                                else h.radar + coalesce((select sum(b.v) from unnest(h.bins) with ordinality b(v, k)
                                                          where b.k < least(120, greatest(0, floor((x->>'proz')::numeric)))::int + 1), 0)
                           end)::numeric / (h.n - 1)) end
                   from public.fahrt_histogramm h
                  where h.daily_offer_id = (x->>'offer')::bigint and h.dir = 'hin'))), '[]'::jsonb)
    into v_q
    from jsonb_array_elements(v_j) x
    left join public.daily_summary ds on ds.daily_offer_id = (x->>'offer')::bigint;

  v_out := v_out || jsonb_build_object(
    -- B Fahrten: kalendar (zadnjih 365 dana), po ligi, doba dana, trajanje
    'kalender', coalesce((select jsonb_agg(jsonb_build_object('d', d, 'proz', proz, 'n', n) order by d)
                            from (select (x->>'d')::date as d, round(avg((x->>'proz')::numeric), 1) as proz, count(*) as n
                                    from jsonb_array_elements(v_j) x where (x->>'d')::date > v_heute - 365 group by 1) k), '[]'::jsonb),
    'ligen', coalesce((select jsonb_agg(jsonb_build_object('spiel', spiel, 'n', n, 'schnitt', schnitt) order by n desc, spiel)
                         from (select x->>'spiel' as spiel, count(*) as n, round(avg((x->>'proz')::numeric), 1) as schnitt
                                 from jsonb_array_elements(v_j) x group by 1) l), '[]'::jsonb),
    'tageszeit', (select jsonb_build_object(
                    'morgen', count(*) filter (where h between 5 and 10),
                    'mittag', count(*) filter (where h between 11 and 16),
                    'abend', count(*) filter (where h between 17 and 22),
                    'nacht', count(*) filter (where h >= 23 or h <= 4))
                    from (select extract(hour from (coalesce(x->>'start', x->>'ende'))::timestamptz at time zone v_zone)::int as h
                            from jsonb_array_elements(v_j) x where coalesce(x->>'start', x->>'ende') is not null) z),
    'dauer_s', (select round(avg(s)) from (select extract(epoch from (x->>'ende')::timestamptz - (x->>'start')::timestamptz) as s
                                             from jsonb_array_elements(v_j) x where x->>'start' is not null and x->>'ende' is not null) z
                 where s between 10 and 3600),
    -- C najboljih 5
    'beste', coalesce((select jsonb_agg(b) from (
                 select jsonb_build_object('d', x->>'d', 'spiel', x->>'spiel', 'von', x->>'von', 'nach', x->>'nach',
                                           'km', (x->>'km')::numeric, 'proz', (x->>'proz')::numeric) as b
                   from jsonb_array_elements(v_j) x where not (x->>'radar')::boolean
                  order by (x->>'proz')::numeric desc, (x->>'d')::date desc limit 5) t), '[]'::jsonb),
    -- D karta
    'karte_info', v_karte_j || jsonb_build_object(
        'von', coalesce((select jsonb_agg(jsonb_build_object('id', id, 'n', n)) from (
                 select x->>'von' as id, count(*) as n from jsonb_array_elements(v_j) x group by 1 order by 2 desc, 1 limit 3) t), '[]'::jsonb),
        'nach', coalesce((select jsonb_agg(jsonb_build_object('id', id, 'n', n)) from (
                 select x->>'nach' as id, count(*) as n from jsonb_array_elements(v_j) x group by 1 order by 2 desc, 1 limit 3) t), '[]'::jsonb)),
    -- E nizovi od 3 dana (najdulji prvi, najviše 10)
    'serien', coalesce((select jsonb_agg(s order by (s->>'tage')::int desc, (s->>'bis')::date desc)
                          from (select s from jsonb_array_elements(v_tage) s where (s->>'tage')::int >= 3
                                 order by (s->>'tage')::int desc, (s->>'bis')::date desc limit 10) t), '[]'::jsonb),
    -- F radar
    'blitz', coalesce((select jsonb_agg(jsonb_build_object('d', x->>'d', 'spiel', x->>'spiel', 'von', x->>'von', 'nach', x->>'nach')
                                        order by (x->>'d')::date desc)
                         from jsonb_array_elements(v_j) x where (x->>'radar')::boolean), '[]'::jsonb),
    -- G tjedni prosjek: ti i svi igrači na iste dane (daily_summary)
    'verlauf', coalesce((select jsonb_agg(jsonb_build_object('woche', w, 'ich', ich, 'alle', alle) order by w) from (
                 select date_trunc('week', (x->>'d')::date)::date as w,
                        round(avg((x->>'proz')::numeric), 1) as ich,
                        round(avg(ds.hin_proz_avg), 1) as alle
                   from jsonb_array_elements(v_j) x
                   left join public.daily_summary ds on ds.daily_offer_id = (x->>'offer')::bigint
                  where (x->>'d')::date > v_heute - 364
                  group by 1) t), '[]'::jsonb),
    -- „besser als x % der Spieler“: po vožnji udio drugih službenih vožnji istog dana s nižim %, prosjek
    'besser_als', (select round(100 * avg((y->>'q')::numeric), 0) from jsonb_array_elements(v_q) y where y->>'q' is not null),
    -- 37-12: dani iznad prosjeka svih i dani u najboljih 10 %
    'vergleich', (select jsonb_build_object(
                    'ueber', count(*) filter (where (y->>'alle') is not null and (y->>'proz')::numeric > (y->>'alle')::numeric),
                    'von', count(*) filter (where (y->>'alle') is not null),
                    'top10', count(*) filter (where (y->>'q')::numeric >= 0.9),
                    'top_von', count(*) filter (where (y->>'q') is not null))
                    from jsonb_array_elements(v_q) y),
    -- H Wissen
    'wissen', jsonb_build_object(
        'bereiche', v_bereiche,
        'seltenste', v_l->'seltenste',
        'fahrzeuge', coalesce(v_w->'fahrzeuge', '{}'::jsonb),
        'zeit_s', round((v_w->>'zeit_s')::numeric / nullif((v_w->>'zeit_n')::numeric, 0), 1),
        'gesamt', coalesce((v_w->>'gesamt')::numeric, 0),
        'leer', coalesce((v_w->>'leer')::numeric, 0),
        'verziehen', coalesce((v_w->>'verziehen')::numeric, 0)));

  -- 37-12: vožnje – medijan, najkraća, do cilja; gdje staneš (% duljine rute); km po danu u tjednu
  v_out := v_out || jsonb_build_object(
    'fahrten_mehr', (select jsonb_build_object(
        'median', coalesce(round((percentile_cont(0.5) within group (order by (x->>'km')::numeric))::numeric), 0),
        'kuerzeste', coalesce(round(min((x->>'km')::numeric)), 0),
        -- Kresimir 12:34: prikaz u % (ne u km)
        'median_proz', coalesce(round((percentile_cont(0.5) within group (order by (x->>'proz')::numeric))::numeric, 1), 0),
        'schwaechste', coalesce(min((x->>'proz')::numeric), 0),
        'ziel', count(*) filter (where (x->>'l')::numeric > 0 and (x->>'km')::numeric >= (x->>'l')::numeric))
      from jsonb_array_elements(v_j) x),
    'halt', (select coalesce(jsonb_agg(coalesce(c.n, 0) order by g.b), '[]'::jsonb)
               from generate_series(0, 10) g(b)
               left join (select case when (x->>'km')::numeric >= (x->>'l')::numeric then 10
                                      else least(9, floor(10 * (x->>'km')::numeric / (x->>'l')::numeric))::int end as b, count(*) as n
                            from jsonb_array_elements(v_j) x where (x->>'l')::numeric > 0 group by 1) c on c.b = g.b),
    'wochentage', (select coalesce(jsonb_agg(jsonb_build_object('tag', g.t, 'km', coalesce(w.km, 0), 'proz', coalesce(w.proz, 0), 'n', coalesce(w.n, 0)) order by g.t), '[]'::jsonb)
                     from generate_series(1, 7) g(t)
                     left join (select extract(isodow from (x->>'d')::date)::int as t, round(avg((x->>'km')::numeric)) as km,
                                       round(avg((x->>'proz')::numeric), 1) as proz, count(*) as n
                                  from jsonb_array_elements(v_j) x group by 1) w on w.t = g.t),
    -- 37-12: odgovori (45-K4c: iz brojača)
    'antworten', jsonb_build_object(
        'gesamt', coalesce((v_w->>'gesamt')::numeric, 0),
        'richtig', coalesce((v_w->>'richtig')::numeric, 0),
        'erste', coalesce((v_w->>'erste')::numeric, 0),
        'versuche', round((v_w->>'versuche')::numeric / nullif((v_w->>'gesamt')::numeric, 0), 1),
        -- „nur du“, prosječni udio istog odgovora: noćni prolaz zatvorenog dana (K4b2) – današnja vožnja ulazi sutra
        'einzig', coalesce((v_w->>'einzig')::numeric, 0),
        -- 37-12b: krivo upisano / bez upisa; priznate prijave (kandidati)
        'falsch', coalesce((v_w->>'falsch')::numeric, 0),
        'ohne', coalesce((v_w->>'ohne')::numeric, 0),
        -- 45-K7b: priznati predloženi odgovori = stavke Bahnpunkte „antwort“ (trajne); answer_entries se briše s detaljima vožnje
        'anerkannt', (select count(*) from public.punkte_buchungen pb
                       where pb.user_id = v_uid and pb.quelle = 'antwort' and (v_spiel is null or pb.spiel = v_spiel)),
        'gleich_schnitt', round(100 * (v_w->>'share_s')::numeric / nullif((v_w->>'share_n')::numeric, 0), 1),
        'meiste_km', case when jsonb_typeof(v_l->'meiste_km') = 'object'
                          then (v_l->'meiste_km') || jsonb_build_object('km', round((v_l->'meiste_km'->>'km')::numeric)) end,
        'laengste', v_l->'laengste',
        'schnellste', case when jsonb_typeof(v_l->'schnellste') = 'object'
                           then (v_l->'schnellste') || jsonb_build_object('s', round((v_l->'schnellste'->>'s')::numeric, 1)) end,
        'fehler', v_l->'fehler',
        'buchstaben', coalesce((select jsonb_agg(jsonb_build_object('b', t.b, 'n', t.n) order by t.n desc, t.b) from (
                         select e.key as b, (e.value #>> '{}')::numeric as n
                           from jsonb_each(coalesce(v_w->'buchstaben', '{}'::jsonb)) e
                          order by 2 desc, 1 limit 5) t), '[]'::jsonb)),
    -- 37-12: po redu pitanja (Ø km po mjestu pitanja)
    -- (Kresimir 12:16: u % ostvarenih najviše mogućih km – kao „vom Max.“ u Wissen)
    'positionen', coalesce((select jsonb_agg(jsonb_build_object('pos', t.p, 'km', t.km, 'proz', t.proz, 'n', t.n) order by t.p) from (
                     select e.key::int as p,
                            round((e.value->>'km')::numeric / nullif((e.value->>'n')::numeric, 0)) as km,
                            round(100 * (e.value->>'anteil')::numeric / nullif((e.value->>'n')::numeric, 0), 1) as proz,
                            (e.value->>'n')::numeric as n
                       from jsonb_each(coalesce(v_w->'positionen', '{}'::jsonb)) e) t), '[]'::jsonb));

  -- 37-12b: zadnjih 14 dana – ti i prosjek svih (po danu); vožnje po satu (24); Raketen (jackpot vozilo iz regeln.yaml: id 'rakete')
  v_out := v_out || jsonb_build_object(
    'tage14', coalesce((select jsonb_agg(z order by z->>'d') from (
                 select jsonb_build_object('d', y->>'d', 'ich', round(avg((y->>'proz')::numeric), 1), 'alle', round(avg((y->>'alle')::numeric), 1)) as z
                   from jsonb_array_elements(v_q) y group by y->>'d' order by y->>'d' desc limit 14) t), '[]'::jsonb),
    'stunden', (select coalesce(jsonb_agg(coalesce(c.n, 0) order by g.h), '[]'::jsonb)
                  from generate_series(0, 23) g(h)
                  left join (select extract(hour from (coalesce(x->>'start', x->>'ende'))::timestamptz at time zone v_zone)::int as h, count(*) as n
                               from jsonb_array_elements(v_j) x where coalesce(x->>'start', x->>'ende') is not null group by 1) c on c.h = g.h),
    'raketen', jsonb_build_object(
        'n', coalesce((v_w->>'raketen')::numeric, 0),
        'letzte', v_l->'raketen'->0,
        -- Kresimir 12:58: pločica otvara popis (najviše 30, najnovije prve)
        'liste', v_l->'raketen'),
    -- Kresimir 12:58: odgovori koje je dao samo igrač (pločica „nur du“ otvara popis; najviše 30) – 45-K4c: iz noćnog prolaza
    'einzig_liste', v_l->'einzig');
  return v_out;
end;
$function$;

CREATE OR REPLACE FUNCTION public.plan_rechnen(p_spiel text, p_zielgruppe text, p_izdanja text[], p_ab date, p_tage integer)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_heute date := public.game_today(p_spiel);
  v_haupt boolean;
  v_ab date;
  v_bis date;
  v_heute_bleibt boolean := false;
  v_fragen int;
  v_letzter date;
begin
  if p_ab is null then raise exception 'plan:ab_vergangen'; end if; -- 9. 12.: i prošli dani (Kresimir)
  if p_tage is null or p_tage < 1 or p_tage > 400 then raise exception 'plan:tage'; end if;
  if coalesce(cardinality(p_izdanja), 0) = 0 then raise exception 'plan:izdanja'; end if;
  if not exists (select 1 from public.zielgruppen where id = p_zielgruppe) then raise exception 'plan:skupina'; end if;
  if exists (select 1 from unnest(p_izdanja) e(ed)
              where not exists (select 1 from public.katalog_izdanje_status s
                                 where s.zielgruppe = p_zielgruppe and s.edition = e.ed and s.status = 'fertig')) then
    raise exception 'plan:nicht_fertig';
  end if;
  v_haupt := exists (select 1 from public.spiele where id = p_spiel and zielgruppe = p_zielgruppe);

  -- prvi dan ostaje ako već ima vožnji (glavna skupina: bilo koje vožnje dana; ostale: vožnje te skupine)
  v_ab := p_ab;
  if exists (select 1 from public.daily_offers o join public.journeys j on j.daily_offer_id = o.id
              where o.country = p_spiel and o.game_date = p_ab
                and (v_haupt or j.zielgruppe = p_zielgruppe)) then
    v_heute_bleibt := true;
    v_ab := p_ab + 1;
  end if;
  v_bis := v_ab + p_tage - 1;

  -- zadnji postojeći dan skupine iza plana (ostaje nepromijenjen)
  select max(o.game_date) into v_letzter
    from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
   where o.country = p_spiel and g.zielgruppe = p_zielgruppe;

  select count(*) into v_fragen from public.katalog_fragen_spiel k
   where k.zielgruppe = p_zielgruppe and k.edition = any (p_izdanja) and k.stufe in ('leicht', 'mittel', 'schwer');

  return jsonb_build_object(
    'haupt', v_haupt,
    'ab', v_ab,
    'bis', v_bis,
    'tage', p_tage,
    'erster_bleibt', v_heute_bleibt,
    'danach_bis', case when v_letzter > v_bis then v_letzter end,
    'ersetzt', (select count(*) from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
                 where o.country = p_spiel and g.zielgruppe = p_zielgruppe and o.game_date between v_ab and v_bis),
    'neu', (select count(*) from generate_series(v_ab, v_bis, interval '1 day') d(x)
             where not exists (select 1 from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
                                where o.country = p_spiel and o.game_date = d.x::date and g.zielgruppe = p_zielgruppe)),
    'ohne_trasse', (select count(*) from generate_series(v_ab, v_bis, interval '1 day') d(x)
                     where not exists (select 1 from public.tag_trassen t where t.spiel = p_spiel and t.datum = d.x::date)),
    'fragen', v_fragen,
    'tage_ohne_wdh', v_fragen / 8);
end;
$function$;

CREATE OR REPLACE FUNCTION public.recalc_enqueue(p_review bigint, p_reason text)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_n integer;
begin
  insert into public.recalc_jobs (journey_id, reason)
  select distinct e.journey_id, p_reason
    from public.answer_entries e
    join public.journeys j on j.id = e.journey_id
    join public.daily_offers o on o.id = j.daily_offer_id
   where e.review_id = p_review
     and not e.field_hit
     and j.superseded_at is null
     and o.game_date >= public.game_today(o.country) - 1
  on conflict (journey_id, reason) do nothing;
  get diagnostics v_n = row_count;
  return v_n;
end;
$function$;

CREATE OR REPLACE FUNCTION public.recalc_impact(p_review bigint)
 RETURNS integer
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select count(distinct e.journey_id)::integer
    from public.answer_entries e
    join public.journeys j on j.id = e.journey_id
    join public.daily_offers o on o.id = j.daily_offer_id
   where e.review_id = p_review
     and not e.field_hit
     and j.superseded_at is null
     and o.game_date >= public.game_today(o.country) - 1
$function$;

CREATE OR REPLACE FUNCTION public.recalc_tag(p_offer bigint, p_reason text)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_n integer;
begin
  insert into public.recalc_jobs (journey_id, reason)
  select j.id, p_reason
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
   where j.daily_offer_id = p_offer
     and j.superseded_at is null
     and o.game_date >= public.game_today(o.country) - 1
  on conflict (journey_id, reason) do nothing;
  get diagnostics v_n = row_count;
  return v_n;
end;
$function$;

CREATE OR REPLACE FUNCTION public.reisen_archiv(p_monat text DEFAULT NULL::text, p_spiel text DEFAULT 'de'::text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select coalesce(jsonb_agg(jsonb_build_object(
           'datum', x.game_date,
           'tag', x.day_no,
           'stationen', to_jsonb(x.stations),
           'fahrten', case when x.n >= (public.reisen_konst() ->> 'min_tag')::int then x.n end,
           'index', x.n >= (public.reisen_konst() ->> 'min_tag')::int)
         order by x.game_date desc), '[]'::jsonb)
    from (
      select o.game_date, o.day_no, o.stations, public.reisen_fahrten(o.id) as n
        from public.daily_offers o
       where o.country = p_spiel and o.status = 'published'
         and public.reisen_offen(o.game_date, p_spiel)
         and (p_monat is null or to_char(o.game_date, 'YYYY-MM') = p_monat)
    ) x
$function$;

CREATE OR REPLACE FUNCTION public.reisen_tag(p_datum date, p_spiel text DEFAULT 'de'::text, p_sprache text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_o public.daily_offers;
  v_n integer;
  v_ok boolean;
  v_fragen jsonb;
  v_stat jsonb;
  v_stand timestamptz;
begin
  if not public.reisen_offen(p_datum, p_spiel) then return null; end if;
  select * into v_o from public.daily_offers
   where country = p_spiel and game_date = p_datum and status = 'published';
  if not found then return null; end if;

  v_n := public.reisen_fahrten(v_o.id);
  v_ok := v_n >= (public.reisen_konst() ->> 'min_tag')::int;
  v_fragen := public.reisen_fragen(v_o.id, v_ok, p_sprache); -- 65-06: pitanja i odgovori na jeziku zahtjeva
  select computed_at into v_stand from public.daily_summary where daily_offer_id = v_o.id;

  if v_ok then
    -- 45-K6a: iz brojača dana (fahrt_histogramm K2, daily_summary K5b) – vožnje dana se ne čitaju
    select jsonb_build_object(
             'rueck', coalesce(hr.n, 0),
             'meister', public.reisen_zelle(coalesce(ds.meister, 0)::bigint),
             'radar_hin', public.reisen_zelle(coalesce(hh.radar, 0)::bigint),
             'radar_rueck', public.reisen_zelle(coalesce(hr.radar, 0)::bigint),
             'richtungen', (select coalesce(jsonb_object_agg(x.key, public.reisen_zelle((x.value #>> '{}')::bigint)), '{}'::jsonb)
                              from jsonb_each(coalesce(ds.richtungen, '{}'::jsonb)) x),
             'hin', public.reisen_histogramm(v_o.id, 'hin'),
             'rueck_hist', case when coalesce(hr.n, 0) >= (public.reisen_konst() ->> 'min_tag')::int
                                then public.reisen_histogramm(v_o.id, 'rueck') end)
      into v_stat
      from (select 1) e
      left join public.fahrt_histogramm hh on hh.daily_offer_id = v_o.id and hh.dir = 'hin'
      left join public.fahrt_histogramm hr on hr.daily_offer_id = v_o.id and hr.dir = 'rueck'
      left join public.daily_summary ds on ds.daily_offer_id = v_o.id;
  end if;

  return jsonb_build_object(
    'datum', p_datum,
    'tag', v_o.day_no,
    'stationen', to_jsonb(v_o.stations),
    -- 61-05: trasa dana (format 3: von, ziel, trasse); Worker i dalje dobiva mapu "von>ziel"
    'trassen', coalesce(v_o.public_day -> 'trassen',
                        jsonb_build_object((v_o.public_day ->> 'von') || '>' || (v_o.public_day ->> 'ziel'), v_o.public_day -> 'trasse')),
    'endgueltig', p_datum < public.game_today(p_spiel) - 1,  -- od dana +2 se više ništa ne preračunava
    'stand', coalesce(v_stand, now()),
    'fahrten', v_n,
    'statistik_ok', v_ok,
    'statistik', v_stat,
    'fragen', v_fragen,
    'schwerste', case when v_ok then public.reisen_schwerste(v_fragen) end,
    'vortag', (select max(o2.game_date) from public.daily_offers o2
                where o2.country = p_spiel and o2.status = 'published' and o2.game_date < p_datum),
    'folgetag', (select min(o2.game_date) from public.daily_offers o2
                  where o2.country = p_spiel and o2.status = 'published' and o2.game_date > p_datum
                    and public.reisen_offen(o2.game_date, p_spiel)),
    'konst', public.reisen_konst()
  );
end;
$function$;

CREATE OR REPLACE FUNCTION public.reisen_uebersicht(p_spiel text DEFAULT 'de'::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_heute public.daily_offers;
  v_gestern date;
  v_g jsonb;
begin
  select * into v_heute from public.daily_offers
   where country = p_spiel and status = 'published' and game_date = public.game_today(p_spiel);

  select max(o.game_date) into v_gestern from public.daily_offers o
   where o.country = p_spiel and o.status = 'published' and public.reisen_offen(o.game_date, p_spiel);
  v_g := public.reisen_tag(v_gestern, p_spiel);

  return jsonb_build_object(
    'heute', case when v_heute.id is not null then
               jsonb_build_object('datum', v_heute.game_date, 'tag', v_heute.day_no, 'stationen', to_jsonb(v_heute.stations)) end,
    'gestern', case when v_g is not null then
                 jsonb_build_object('datum', v_g -> 'datum', 'tag', v_g -> 'tag', 'stationen', v_g -> 'stationen',
                                    'fahrten', case when (v_g ->> 'statistik_ok')::boolean then v_g -> 'fahrten' end,
                                    'statistik_ok', v_g -> 'statistik_ok', 'schwerste', v_g -> 'schwerste') end,
    'letzte', (select coalesce(jsonb_agg(e order by e ->> 'datum' desc), '[]'::jsonb)
                 from (select e from jsonb_array_elements(public.reisen_archiv(null, p_spiel)) e limit 7) z),
    'monate', (select coalesce(jsonb_agg(jsonb_build_object('monat', m.monat, 'tage', m.n) order by m.monat desc), '[]'::jsonb)
                 from (select to_char(o.game_date, 'YYYY-MM') as monat, count(*) as n
                         from public.daily_offers o
                        where o.country = p_spiel and o.status = 'published' and public.reisen_offen(o.game_date, p_spiel)
                        group by 1) m),
    'konst', public.reisen_konst()
  );
end;
$function$;

CREATE OR REPLACE FUNCTION public.startseite_gesehen(p_spiel text, p_geraet text)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_uid uuid := (select auth.uid());
begin
  if v_uid is null or not public.partner_zaehlt(v_uid) then return; end if;
  if not exists (select 1 from public.profiles p where p.id = v_uid) then return; end if;
  if not exists (select 1 from public.spiele s where s.id = p_spiel) then return; end if;
  insert into public.partner_start (datum, spiel, user_id, geraet, stunde)
  values (public.game_today(p_spiel), p_spiel, v_uid, case when p_geraet = 'mobil' then 'mobil' else 'desktop' end,
          extract(hour from now() at time zone public.spiel_zone(p_spiel))::smallint)
  on conflict do nothing;
end;
$function$;

CREATE OR REPLACE FUNCTION public.tage_erzeugen(p_spiel text DEFAULT 'de'::text, p_ab date DEFAULT NULL::date, p_bis date DEFAULT NULL::date, p_ersetzen boolean DEFAULT false)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_ab date := coalesce(p_ab, public.game_today(p_spiel));
  v_bis date := coalesce(p_bis, public.game_today(p_spiel) + 30);
  v_d date;
  v_st text;
  v_erg jsonb := '{}'::jsonb;
begin
  if v_bis < v_ab then raise exception 'bis (%) prije ab (%)', v_bis, v_ab; end if;
  if v_bis - v_ab > 800 then raise exception 'najviše 800 dana odjednom'; end if;
  v_d := v_ab;
  while v_d <= v_bis loop
    v_st := public.tag_erstellen(p_spiel, v_d, p_ersetzen);
    v_erg := jsonb_set(v_erg, array[v_st], to_jsonb(coalesce((v_erg ->> v_st)::int, 0) + 1));
    v_d := v_d + 1;
  end loop;
  return v_erg; -- npr. {"neu": 30, "vorhanden": 1, "keine_trasse": 0}
end;
$function$;

CREATE OR REPLACE FUNCTION public.tage_gruppe(p_spiel text, p_sprache text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select coalesce(jsonb_agg(jsonb_build_object('tag', o.day_no, 'zielgruppe', g.zielgruppe, 'fragen', g.fragen) order by o.day_no), '[]'::jsonb)
    from public.daily_offers o
    join public.daily_offer_gruppe g on g.daily_offer_id = o.id and g.zielgruppe = public.tag_gruppe_waehlen(o.id, p_sprache)
   where o.country = p_spiel and o.status <> 'draft' and o.game_date <= public.game_today(p_spiel);
$function$;

CREATE OR REPLACE FUNCTION public.tage_gruppe_zg(p_spiel text, p_zielgruppe text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select jsonb_build_object(
    'haupt', exists (select 1 from public.spiele s where s.id = p_spiel and s.zielgruppe = p_zielgruppe),
    'tage', coalesce((
      select jsonb_agg(jsonb_build_object('tag', o.day_no, 'zielgruppe', g.zielgruppe, 'fragen', g.fragen) order by o.day_no)
        from public.daily_offers o
        join public.daily_offer_gruppe g on g.daily_offer_id = o.id and g.zielgruppe = p_zielgruppe
        join public.spiele s on s.id = o.country
       where o.country = p_spiel and o.status <> 'draft' and o.game_date <= public.game_today(p_spiel)
         and g.zielgruppe is distinct from s.zielgruppe), '[]'::jsonb));
$function$;

commit;
notify pgrst, 'reload schema';

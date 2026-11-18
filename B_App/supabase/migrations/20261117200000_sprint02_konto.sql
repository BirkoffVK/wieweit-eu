-- Wie weit? – Sprint 02: račun (e-pošta s kodom) i spajanje povijesti
-- Pokretanje: Supabase → SQL Editor → zalijepiti cijelu datoteku → Run (jednom, nakon 20261117170000_sprint02_basis.sql).
--
-- Odluke Kresimira (17. 11. 2026):
-- - prijava samo e-poštom (6-znamenkasti kod), bez Googlea/Applea za sada; igra ostaje igriva bez računa
-- - kad se spajaju dva identiteta (npr. anonimni mobitel i račun) i oba imaju službenu vožnju istog dana:
--   službena ostaje RANIJE dovršena; mlađa ostaje spremljena kao „nicht offiziell“ (superseded) i ne broji se nigdje

-- „nicht offiziell“: vožnja je bila službena na drugom uređaju, ali je pri spajanju izgubila od ranije
alter table public.journeys add column superseded_at timestamptz;

-- jedna SLUŽBENA vožnja po vlasniku i danu (nadjačane se ne broje)
alter table public.journeys drop constraint journeys_one_per_day;
create unique index journeys_one_official_per_day
  on public.journeys (owner_id, daily_offer_id)
  where superseded_at is null;

alter table public.journey_events drop constraint journey_events_event_check;
alter table public.journey_events add constraint journey_events_event_check
  check (event in ('hin_completed', 'rueck_completed', 'recalculated', 'owner_changed', 'superseded'));

-- complete_hin: konflikt samo sa službenom vožnjom (partial unique index)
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
    if v_journey.owner_id <> p_owner then raise exception 'request_id gehört zu einem anderen Nutzer'; end if;
    return jsonb_build_object('status', 'repeat', 'journey', to_jsonb(v_journey));
  end if;

  select * into v_offer from public.daily_offers
   where country = coalesce(p ->> 'country', 'de') and game_date = (p ->> 'game_date')::date;
  if not found or v_offer.status <> 'published' then raise exception 'Tag nicht veröffentlicht'; end if;
  if not public.game_date_open(v_offer.game_date) then raise exception 'Tag ist schon vorbei'; end if;
  if not (p ->> 'origin' = any (v_offer.stations) and p ->> 'destination' = any (v_offer.stations))
     or p ->> 'origin' = p ->> 'destination' then
    raise exception 'Von/Nach gehören nicht zum Tagesdreieck';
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
    (journey_id, direction, position, question_id, raw_answer, normalized, canonical, answer_index,
     recognition, vehicle, km, attempts, answered_at, rules_version)
  select v_journey.id, 'hin', a.position, a.question_id, coalesce(a.raw_answer, ''), coalesce(a.normalized, ''),
         a.canonical, a.answer_index, a.recognition, a.vehicle, coalesce(a.km, 0), coalesce(a.attempts, '[]'),
         a.answered_at, p ->> 'rules_version'
    from jsonb_to_recordset(p -> 'answers') as a(
      position smallint, question_id text, raw_answer text, normalized text, canonical text, answer_index integer,
      recognition text, vehicle text, km numeric, attempts jsonb, answered_at timestamptz);

  insert into public.journey_events (journey_id, owner_id, event, data)
  values (v_journey.id, p_owner, 'hin_completed',
          jsonb_build_object('request_id', v_request, 'origin', v_journey.origin, 'destination', v_journey.destination));

  return jsonb_build_object('status', 'official', 'journey', to_jsonb(v_journey));
end;
$$;

-- complete_rueck: samo uz službenu (ne nadjačanu) Hinfahrt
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
     and o.country = coalesce(p ->> 'country', 'de')
     and o.game_date = (p ->> 'game_date')::date
   for update of j;
  if not found then raise exception 'keine offizielle Hinfahrt für diesen Tag'; end if;

  if v_journey.rueck_request_id = v_request then
    return jsonb_build_object('status', 'repeat', 'journey', to_jsonb(v_journey));
  end if;
  if v_journey.status <> 'hin_completed' then
    return jsonb_build_object('status', 'already_completed', 'journey', to_jsonb(v_journey));
  end if;
  if not public.game_date_open((p ->> 'game_date')::date) then raise exception 'Tag ist schon vorbei'; end if;
  if (p ->> 'started_at')::timestamptz < v_journey.hin_completed_at then
    raise exception 'Rückfahrt vor dem Ende der Hinfahrt';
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
     recognition, vehicle, km, attempts, answered_at, rules_version)
  select v_journey.id, 'rueck', a.position, a.question_id, coalesce(a.raw_answer, ''), coalesce(a.normalized, ''),
         a.canonical, a.answer_index, a.recognition, a.vehicle, coalesce(a.km, 0), coalesce(a.attempts, '[]'),
         a.answered_at, p ->> 'rules_version'
    from jsonb_to_recordset(p -> 'answers') as a(
      position smallint, question_id text, raw_answer text, normalized text, canonical text, answer_index integer,
      recognition text, vehicle text, km numeric, attempts jsonb, answered_at timestamptz);

  insert into public.journey_events (journey_id, owner_id, event, data)
  values (v_journey.id, p_owner, 'rueck_completed', jsonb_build_object('request_id', v_request));

  return jsonb_build_object('status', 'completed', 'journey', to_jsonb(v_journey));
end;
$$;

-- Spajanje: sve vožnje starog (anonimnog) identiteta prelaze na račun.
-- Isti dan na oba: službena ostaje ranije dovršena Hinfahrt, druga postaje „nicht offiziell“.
-- Poziva samo Edge Function nakon što je provjerila da igrač posjeduje oba identiteta.
create or replace function public.merge_accounts(p_alt uuid, p_neu uuid)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  r public.journeys;
  e public.journeys;
  n_verschoben integer := 0;
  n_nicht_offiziell integer := 0;
begin
  if p_alt = p_neu then
    return jsonb_build_object('verschoben', 0, 'nicht_offiziell', 0);
  end if;

  for r in select * from public.journeys where owner_id = p_alt order by hin_completed_at for update loop
    if r.superseded_at is not null then
      -- već nadjačana: samo prelazi na račun
      update public.journeys set owner_id = p_neu where id = r.id;
      n_verschoben := n_verschoben + 1;
      continue;
    end if;

    select * into e from public.journeys
     where owner_id = p_neu and daily_offer_id = r.daily_offer_id and superseded_at is null
     for update;

    if not found then
      update public.journeys set owner_id = p_neu where id = r.id;
      n_verschoben := n_verschoben + 1;
    elsif r.hin_completed_at < e.hin_completed_at then
      -- vožnja s ovog uređaja je ranija: ostaje službena, ona s računa postaje „nicht offiziell“
      update public.journeys set superseded_at = now() where id = e.id;
      update public.journeys set owner_id = p_neu where id = r.id;
      insert into public.journey_events (journey_id, owner_id, event, data)
      values (e.id, p_neu, 'superseded', jsonb_build_object('zugunsten_von', r.id));
      n_verschoben := n_verschoben + 1;
      n_nicht_offiziell := n_nicht_offiziell + 1;
    else
      update public.journeys set superseded_at = now(), owner_id = p_neu where id = r.id;
      insert into public.journey_events (journey_id, owner_id, event, data)
      values (r.id, p_neu, 'superseded', jsonb_build_object('zugunsten_von', e.id));
      n_nicht_offiziell := n_nicht_offiziell + 1;
    end if;

    insert into public.journey_events (journey_id, owner_id, event, data)
    values (r.id, p_neu, 'owner_changed', jsonb_build_object('von', p_alt, 'nach', p_neu));
  end loop;

  return jsonb_build_object('verschoben', n_verschoben, 'nicht_offiziell', n_nicht_offiziell);
end;
$$;

revoke all on function public.merge_accounts(uuid, uuid) from public, anon, authenticated;
grant execute on function public.merge_accounts(uuid, uuid) to service_role;
revoke all on function public.complete_hin(uuid, jsonb) from public, anon, authenticated;
revoke all on function public.complete_rueck(uuid, jsonb) from public, anon, authenticated;
grant execute on function public.complete_hin(uuid, jsonb) to service_role;
grant execute on function public.complete_rueck(uuid, jsonb) to service_role;

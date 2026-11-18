-- Wie weit? – Sprint 03b: preračun službenih vožnji nakon odluke moderatora
-- Pokretanje: Supabase → SQL Editor → zalijepiti cijelu datoteku → Run (jednom, nakon 20261118170000_sprint03a_moderation.sql).
--
-- Odluke Kresimira (18. 11. 2026, A_Doku/AC_Sprint/03_…):
-- - preračun radi server (Edge Function „fahrt“) iz izvornih upisa, istim planom dana i istom logikom igre
-- - polje koje je na kraju bilo pogođeno ostaje kako je bilo; prazno polje dobiva prvi priznati pokušaj po vremenu
-- - samo vožnje danas i jučer (red puni recalc_enqueue iz 03a)
-- - svaki preračun ostavlja trag u journey_events (staro → novo); status vožnje (hin_completed/completed) se ne mijenja

-- ───────────────────────── journeys: oznaka preračuna ─────────────────────────
alter table public.journeys
  add column recalculated_at timestamptz,
  add column recalc_count integer not null default 0;

-- ───────────────────────── complete_hin / complete_rueck: + confirmed („Meinst du – ja“) ─────────────────────────
-- isto kao u 20261117200000_sprint02_konto.sql, samo se sprema i confirmed (potreban za ponovno prepoznavanje)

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
     recognition, vehicle, km, attempts, answered_at, rules_version, confirmed)
  select v_journey.id, 'hin', a.position, a.question_id, coalesce(a.raw_answer, ''), coalesce(a.normalized, ''),
         a.canonical, a.answer_index, a.recognition, a.vehicle, coalesce(a.km, 0), coalesce(a.attempts, '[]'),
         a.answered_at, p ->> 'rules_version', coalesce(a.confirmed, false)
    from jsonb_to_recordset(p -> 'answers') as a(
      position smallint, question_id text, raw_answer text, normalized text, canonical text, answer_index integer,
      recognition text, vehicle text, km numeric, attempts jsonb, answered_at timestamptz, confirmed boolean);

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

-- ───────────────────────── red za preračun: preuzimanje poslova ─────────────────────────
-- p_journey: samo poslovi jedne vožnje (igrač otvori igru → njegova vožnja se odmah preračuna)
-- posao koji „visi“ u running dulje od 5 min (pad funkcije) preuzima se ponovno; najviše 5 pokušaja
create or replace function public.claim_recalc_jobs(p_limit integer default 20, p_journey uuid default null)
returns setof public.recalc_jobs
language plpgsql
security definer
set search_path = ''
as $$
begin
  return query
  update public.recalc_jobs r set
    status = 'running',
    started_at = now(),
    tries = r.tries + 1
  where r.id in (
    select q.id
      from public.recalc_jobs q
     where (q.status = 'queued' or (q.status = 'running' and q.started_at < now() - interval '5 minutes'))
       and q.tries < 5
       and (p_journey is null or q.journey_id = p_journey)
     order by q.id
     limit greatest(1, least(coalesce(p_limit, 20), 200))
       for update skip locked)
  returning r.*;
end;
$$;

-- ───────────────────────── preračun: spremanje rezultata (jedna transakcija) ─────────────────────────
-- p: { changed, calc_version, hin_result, rueck_result, answers[{direction, position, question_id, canonical,
--      answer_index, recognition, vehicle, km}], alt, neu }
-- raw_answer, attempts i vremena upisa se nikad ne mijenjaju (izvorni podaci igrača)
create or replace function public.apply_recalc(p_job bigint, p jsonb)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_job public.recalc_jobs;
  v_j public.journeys;
  v_changed boolean := coalesce((p ->> 'changed')::boolean, true);
begin
  select * into v_job from public.recalc_jobs where id = p_job for update;
  if not found then raise exception 'Job % fehlt', p_job; end if;

  select * into v_j from public.journeys where id = v_job.journey_id for update;
  if not found then
    update public.recalc_jobs set status = 'skipped', done_at = now(), error = 'Fahrt fehlt' where id = p_job;
    return jsonb_build_object('status', 'skipped');
  end if;

  if v_changed then
    update public.journeys set
      hin_result = p -> 'hin_result',
      rueck_result = case when v_j.rueck_result is null then null else nullif(p -> 'rueck_result', 'null'::jsonb) end,
      calc_version = (p ->> 'calc_version')::integer,
      recalculated_at = now(),
      recalc_count = v_j.recalc_count + 1
    where id = v_j.id;

    update public.journey_answers ja set
      question_id = a.question_id,
      canonical = a.canonical,
      answer_index = a.answer_index,
      recognition = a.recognition,
      vehicle = a.vehicle,
      km = coalesce(a.km, 0)
    from jsonb_to_recordset(p -> 'answers') as a(
      direction public.direction, position smallint, question_id text, canonical text,
      answer_index integer, recognition text, vehicle text, km numeric)
    where ja.journey_id = v_j.id
      and ja.direction = a.direction
      and ja.position = a.position;

    insert into public.journey_events (journey_id, owner_id, event, data)
    values (v_j.id, v_j.owner_id, 'recalculated',
            jsonb_build_object('job', p_job, 'reason', v_job.reason, 'alt', p -> 'alt', 'neu', p -> 'neu'));
  end if;

  -- ostali poslovi iste vožnje su time riješeni (preračun uvijek uzima sve trenutne odluke)
  update public.recalc_jobs set status = 'done', done_at = now(), error = null
   where journey_id = v_j.id and (id = p_job or status = 'queued');

  return jsonb_build_object('status', 'done', 'changed', v_changed);
end;
$$;

-- ───────────────────────── prava ─────────────────────────
revoke execute on function public.complete_hin(uuid, jsonb), public.complete_rueck(uuid, jsonb),
  public.claim_recalc_jobs(integer, uuid), public.apply_recalc(bigint, jsonb)
  from public, anon, authenticated;
grant execute on function public.complete_hin(uuid, jsonb), public.complete_rueck(uuid, jsonb),
  public.claim_recalc_jobs(integer, uuid), public.apply_recalc(bigint, jsonb)
  to service_role;

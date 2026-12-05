-- Sprint 65-04b1 (Kresimir 5. 12. 2026: cijela igra i odgovori na jeziku igrača): moderacija po jeziku – podaci.
--   journeys.sprache          – jezik igrača u vožnji (Edge šalje uz complete_hin)
--   answer_reviews.sprache    – jezik upisa; isti upis na dva jezika = dva prijedloga (jedinstveno: dan, pitanje, jezik, upis)
--   answer_rules.sprache      – trajno pravilo (alias / krivo / trajno) vrijedi samo na jeziku na kojem je nastalo
--   complete_hin, kandidat_eintragen, review_entscheiden – doslovne kopije zadnjih verzija + jezik (izvori: 20261206190000_sprint65_01_fehler_codes.sql, 20261130235700_sprint45_02c2b2_sperre_still.sql, 20261118230000_sprint03g_llm.sql)
-- Postojeći retci dobivaju 'de' (jezik igre de). Edge (fahrt) primjenjuje alias samo na jeziku na kojem je nastao.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

alter table public.journeys add column if not exists sprache text;
comment on column public.journeys.sprache is '65-04b1: jezik igrača u vožnji (dva slova) – jezik prijedloga odgovora';
alter table public.answer_reviews add column if not exists sprache text not null default 'de';
alter table public.answer_rules add column if not exists sprache text not null default 'de';

-- jedinstvenost s jezikom (stara ograničenja bez jezika se uklanjaju)
do $$
declare
  c text;
begin
  for c in select con.conname from pg_constraint con
            where con.conrelid = 'public.answer_reviews'::regclass and con.contype = 'u'
              and (select array_agg(a.attname::text order by a.attname) from unnest(con.conkey) k join pg_attribute a on a.attrelid = con.conrelid and a.attnum = k)
                  = array['daily_offer_id', 'normalized', 'question_id'] loop
    execute format('alter table public.answer_reviews drop constraint %I', c);
  end loop;
  for c in select con.conname from pg_constraint con
            where con.conrelid = 'public.answer_rules'::regclass and con.contype = 'u'
              and (select array_agg(a.attname::text order by a.attname) from unnest(con.conkey) k join pg_attribute a on a.attrelid = con.conrelid and a.attnum = k)
                  = array['normalized', 'question_id'] loop
    execute format('alter table public.answer_rules drop constraint %I', c);
  end loop;
end $$;
create unique index if not exists answer_reviews_tag_frage_sprache_upis on public.answer_reviews (daily_offer_id, question_id, sprache, normalized);
create unique index if not exists answer_rules_frage_sprache_upis on public.answer_rules (question_id, sprache, normalized);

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
    (owner_id, daily_offer_id, origin, destination, hin_started_at, calc_version, hin_result, hin_request_id, sprache)
  values (
    p_owner, v_offer.id, p ->> 'origin', p ->> 'destination',
    (p ->> 'started_at')::timestamptz, (p ->> 'calc_version')::integer, p -> 'result', v_request,
    case when p ->> 'sprache' ~ '^[a-z]{2}$' then p ->> 'sprache' end -- 65-04b1: jezik igrača (prijedlozi i pravila po jeziku)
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

create or replace function public.kandidat_eintragen(p_journey uuid, p_direction public.direction, p_position smallint)
returns bigint
language plpgsql
security definer
set search_path = ''
as $$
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
  elsif v_status in ('heute', 'dauerhaft', 'alias') and v_date >= public.game_today() - 1 then
    insert into public.recalc_jobs (journey_id, reason)
    values (p_journey, 'kandidat:' || v_review)
    on conflict (journey_id, reason) do nothing;
  end if;

  return v_review;
end;
$$;

create or replace function public.review_entscheiden(
  p_review bigint, p_action text, p_canonical text, p_reason text, p_via text, p_actor uuid)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_old public.answer_reviews;
  v_new public.answer_reviews;
  v_status public.review_status;
  v_event bigint;
  v_jobs integer := 0;
begin
  if p_action not in ('heute', 'dauerhaft', 'alias', 'falsch', 'pending') then
    raise exception 'unbekannte Aktion %', p_action;
  end if;
  v_status := p_action::public.review_status;

  select * into v_old from public.answer_reviews where id = p_review for update;
  if not found then raise exception 'Eintrag % nicht gefunden', p_review; end if;
  if v_status = 'alias' and coalesce(btrim(p_canonical), '') = '' then
    raise exception 'Alias braucht die bestehende Antwort';
  end if;

  update public.answer_reviews set
    status = v_status,
    canonical = case
      when v_status = 'alias' then btrim(p_canonical)
      when v_status in ('heute', 'dauerhaft') then coalesce(nullif(btrim(p_canonical), ''), v_old.sample)
      else null end,
    reason = p_reason,
    auto = false,
    decided_by = case when v_status = 'pending' then null else p_actor end,
    decided_at = case when v_status = 'pending' then null else now() end,
    decided_via = case when v_status = 'pending' then null else p_via end
  where id = p_review
  returning * into v_new;

  if v_status in ('dauerhaft', 'alias', 'falsch') then
    insert into public.answer_rules as ru (question_id, sprache, normalized, kind, display, canonical, review_id)
    values (v_new.question_id, v_new.sprache, v_new.normalized, v_status, v_old.sample, v_new.canonical, v_new.id)
    on conflict (question_id, sprache, normalized) do update set
      kind = excluded.kind,
      display = excluded.display,
      canonical = excluded.canonical,
      review_id = excluded.review_id,
      yaml_done_at = null,
      updated_at = now();
  else
    delete from public.answer_rules where review_id = v_new.id;
  end if;

  insert into public.moderation_events (review_id, actor, action, before, after, reason, via)
  values (p_review, p_actor, p_action, to_jsonb(v_old), to_jsonb(v_new), p_reason, p_via)
  returning id into v_event;

  if v_old.status is distinct from v_new.status or v_old.canonical is distinct from v_new.canonical then
    v_jobs := public.recalc_enqueue(p_review, 'review:' || p_review || ':' || v_event);
  end if;

  return jsonb_build_object('review', to_jsonb(v_new), 'preracun', v_jobs);
end;
$$;

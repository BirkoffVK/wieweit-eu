-- Sprint 63-03e (odluka Kresimira 5. 12. 2026: „ako znamo da nešto može generirati problem, riješimo odmah“):
-- šifra odgovora stiže IZRAVNO, okidači 63-03a/b ostaju samo kao zaštita (rade samo kad šifre nema).
--   server fahrt šalje antwort_kod (iz dana igre) u complete_hin i u preračunu (apply_recalc)
--   antwort_zaehler_fahrt upisuje statistiku dana sa šifrom iz odgovora vožnje (bez traženja u danu)
--   okidači journey_answers_kod / answer_daily_stats_kod: šifra već postoji → ništa ne traže
-- Svaka funkcija je doslovna kopija zadnje verzije (izvor naveden); promijenjeni su samo označeni redci.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run; zatim deploy funkcije fahrt.

create or replace function public.journey_answers_kod()
returns trigger
language plpgsql security definer set search_path = ''
as $$
begin
  if new.canonical is null or new.answer_index is null then
    new.antwort_kod := null;
    return new;
  end if;
  -- 63-03e: šifru šalje server – traži se samo ako je nema (stari klijent, ručni upis)
  if new.antwort_kod is not null and (tg_op = 'INSERT' or new.answer_index is not distinct from old.answer_index) then
    return new;
  end if;
  select q -> 'antworten' -> new.answer_index ->> 'k' into new.antwort_kod
    from public.journeys j
    join public.daily_offer_content c on c.daily_offer_id = j.daily_offer_id
    cross join lateral jsonb_array_elements(c.full_day -> 'fragen') q
   where j.id = new.journey_id and q ->> 'id' = new.question_id
   limit 1;
  if new.antwort_kod is null and new.question_id like 'kat\_%' then
    new.antwort_kod := public.katalog_antwort_kod(new.question_id, new.canonical);
  end if;
  return new;
end;
$$;

create or replace function public.answer_daily_stats_kod()
returns trigger
language plpgsql security definer set search_path = ''
as $$
begin
  if new.antwort_kod is not null then return new; end if;   -- 63-03e: šifra stigla s odgovorom vožnje
  if new.question_id like 'kat\_%' then
    new.antwort_kod := public.katalog_antwort_kod(new.question_id, new.canonical);   -- indeksirano, bez čitanja punog dana
  end if;
  return new;
end;
$$;

-- ===== complete_hin (izvor: 20261128110000_sprint44_03a_spiel_zone.sql) – 63-03e: + antwort_kod iz zahtjeva servera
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
   where country = coalesce(p ->> 'country', public.standard_spiel()) and game_date = (p ->> 'game_date')::date;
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

-- ===== apply_recalc (izvor: 20261129235000_sprint45_k5a_antwort_zaehler.sql) – 63-03e: + antwort_kod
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
  v_aend jsonb;
  v_final boolean;
begin
  select * into v_job from public.recalc_jobs where id = p_job for update;
  if not found then raise exception 'Job % fehlt', p_job; end if;

  select * into v_j from public.journeys where id = v_job.journey_id for update;
  if not found then
    update public.recalc_jobs set status = 'skipped', done_at = now(), error = 'Fahrt fehlt' where id = p_job;
    return jsonb_build_object('status', 'skipped');
  end if;

  if v_changed then
    -- 45-P1: što se mijenja u odgovorima (prije upisa); 45-K5a: za svaki dan (brojači vrijede i za današnji)
    v_final := exists (select 1 from public.daily_summary ds where ds.daily_offer_id = v_j.daily_offer_id and ds.final);
    select jsonb_agg(jsonb_build_object('direction', ja.direction, 'q_alt', ja.question_id, 'alt', ja.canonical,
                                        'q_neu', a.question_id, 'neu', a.canonical))
      into v_aend
      from public.journey_answers ja
      join jsonb_to_recordset(p -> 'answers') as a(direction public.direction, position smallint, question_id text, canonical text)
        on a.direction = ja.direction and a.position = ja.position
     where ja.journey_id = v_j.id
       and (ja.canonical is distinct from a.canonical or ja.question_id is distinct from a.question_id);

    update public.journeys set
      hin_result = p -> 'hin_result',
      rueck_result = case when v_j.rueck_result is null then null else nullif(p -> 'rueck_result', 'null'::jsonb) end,
      calc_version = (p ->> 'calc_version')::integer,
      recalculated_at = now(),
      recalc_count = v_j.recalc_count + 1
    where id = v_j.id;

    update public.journey_answers ja set
      antwort_kod = a.antwort_kod,   -- 63-03e: šifra odgovora iz preračuna servera
      question_id = a.question_id,
      canonical = a.canonical,
      answer_index = a.answer_index,
      recognition = a.recognition,
      vehicle = a.vehicle,
      km = coalesce(a.km, 0)
    from jsonb_to_recordset(p -> 'answers') as a(
      direction public.direction, position smallint, question_id text, canonical text, antwort_kod text,
      answer_index integer, recognition text, vehicle text, km numeric)
    where ja.journey_id = v_j.id
      and ja.direction = a.direction
      and ja.position = a.position;

    -- 45-K2: histogram dana – stari rezultat van, novi unutra (greška ovdje ne smije zaustaviti preračun)
    begin
      perform public.fahrt_hist_aendern(v_j.daily_offer_id, 'hin', v_j.hin_result, -1);
      perform public.fahrt_hist_aendern(v_j.daily_offer_id, 'hin', p -> 'hin_result', 1);
    exception when others then
      raise warning 'apply_recalc: fahrt_histogramm – %', sqlerrm;
    end;

    insert into public.journey_events (journey_id, owner_id, event, data)
    values (v_j.id, v_j.owner_id, 'recalculated',
            jsonb_build_object('job', p_job, 'reason', v_job.reason, 'alt', p -> 'alt', 'neu', p -> 'neu'));

    -- 45-P1: brojač (greška ovdje nikad ne smije zaustaviti preračun vožnje)
    if v_aend is not null then
      -- 45-K5a: brojač po pitanju (pogodak ±1; ako se promijenilo pitanje, i vožnje ±1)
      begin
        insert into public.frage_zaehler as z (daily_offer_id, direction, question_id, n_total, treffer)
        select v_j.daily_offer_id, d.direction, d.q, sum(d.dn)::integer, sum(d.dt)::integer
          from (
            select x.direction, x.q_alt as q,
                   case when x.q_alt is distinct from x.q_neu then -1 else 0 end as dn,
                   case when x.alt is not null then -1 else 0 end as dt
              from jsonb_to_recordset(v_aend) as x(direction public.direction, q_alt text, alt text, q_neu text, neu text)
            union all
            select x.direction, x.q_neu,
                   case when x.q_alt is distinct from x.q_neu then 1 else 0 end,
                   case when x.neu is not null then 1 else 0 end
              from jsonb_to_recordset(v_aend) as x(direction public.direction, q_alt text, alt text, q_neu text, neu text)
          ) d
         where d.q is not null
         group by d.direction, d.q
        having sum(d.dn) <> 0 or sum(d.dt) <> 0
         order by d.q
        on conflict (daily_offer_id, direction, question_id) do update set
          n_total = greatest(0, z.n_total + excluded.n_total),
          treffer = greatest(0, z.treffer + excluded.treffer);
      exception when others then
        raise warning 'apply_recalc: frage_zaehler – %', sqlerrm;
      end;
      begin
        update public.answer_daily_stats s set
          n = s.n - 1,
          share = round((s.n - 1)::numeric / greatest(s.n_total, 1), 5),
          computed_at = now()
        from jsonb_to_recordset(v_aend) as x(direction public.direction, q_alt text, alt text)
        where s.daily_offer_id = v_j.daily_offer_id and s.direction = x.direction
          and s.question_id = x.q_alt and s.canonical = x.alt and s.n > 0;

        insert into public.answer_daily_stats as s (daily_offer_id, direction, question_id, canonical, n, n_total, share, seltenheit, final)
        select v_j.daily_offer_id, x.direction, x.q_neu, x.neu, count(*)::integer, t.n_total,
               least(1, round(count(*)::numeric / greatest(t.n_total, 1), 5)), null, v_final
          from jsonb_to_recordset(v_aend) as x(direction public.direction, q_neu text, neu text)
          cross join lateral (
            select coalesce(
                     (select z.n_total from public.frage_zaehler z
                       where z.daily_offer_id = v_j.daily_offer_id and z.direction = x.direction and z.question_id = x.q_neu),
                     (select max(s2.n_total) from public.answer_daily_stats s2
                       where s2.daily_offer_id = v_j.daily_offer_id and s2.direction = x.direction and s2.question_id = x.q_neu),
                     (select count(*) from public.journey_answers a2 join public.journeys j2 on j2.id = a2.journey_id
                       where j2.daily_offer_id = v_j.daily_offer_id and j2.superseded_at is null
                         and a2.direction = x.direction and a2.question_id = x.q_neu))::integer as n_total
          ) t
         where x.neu is not null
         group by x.direction, x.q_neu, x.neu, t.n_total
        on conflict (daily_offer_id, direction, question_id, canonical) do update set
          n = s.n + excluded.n,
          share = least(1, round((s.n + excluded.n)::numeric / greatest(s.n_total, 1), 5)),
          computed_at = now();
      exception when others then
        raise warning 'apply_recalc: Zähler answer_daily_stats – %', sqlerrm;
      end;
    end if;
  end if;

  -- ostali poslovi iste vožnje su time riješeni (preračun uvijek uzima sve trenutne odluke)
  update public.recalc_jobs set status = 'done', done_at = now(), error = null
   where journey_id = v_j.id and (id = p_job or status = 'queued');

  return jsonb_build_object('status', 'done', 'changed', v_changed);
end;
$$;

-- ===== antwort_zaehler_fahrt (izvor: 20261130150000_sprint45_k6a_reisen_zaehler.sql) – 63-03e: + antwort_kod iz odgovora vožnje
create or replace function public.antwort_zaehler_fahrt(p_journey uuid)
returns void
language plpgsql security definer set search_path = public
as $$
begin
  insert into public.frage_zaehler as z (daily_offer_id, direction, question_id, n_total, treffer, pos)
  select j.daily_offer_id, a.direction, a.question_id, count(*)::integer, count(a.canonical)::integer, min(a.position)::smallint
    from public.journey_answers a
    join public.journeys j on j.id = a.journey_id
   where a.journey_id = p_journey and a.direction = 'hin' and j.superseded_at is null
   group by j.daily_offer_id, a.direction, a.question_id
   order by a.question_id
  on conflict (daily_offer_id, direction, question_id) do update set
    n_total = z.n_total + excluded.n_total,
    treffer = z.treffer + excluded.treffer,
    pos = least(z.pos, excluded.pos); -- 45-K6a

  insert into public.answer_daily_stats as s (daily_offer_id, direction, question_id, canonical, antwort_kod, n, n_total, share, seltenheit, final)
  select j.daily_offer_id, a.direction, a.question_id, a.canonical, a.antwort_kod, 1, z.n_total,   -- 63-03e: šifra iz odgovora vožnje
         least(1, round(1::numeric / greatest(z.n_total, 1), 5)), null,
         coalesce((select ds.final from public.daily_summary ds where ds.daily_offer_id = j.daily_offer_id), false)
    from public.journey_answers a
    join public.journeys j on j.id = a.journey_id
    join public.frage_zaehler z
      on z.daily_offer_id = j.daily_offer_id and z.direction = a.direction and z.question_id = a.question_id
   where a.journey_id = p_journey and a.direction = 'hin' and a.canonical is not null and j.superseded_at is null
   order by a.question_id, a.canonical
  on conflict (daily_offer_id, direction, question_id, canonical) do update set
    n = s.n + 1,
    n_total = excluded.n_total,
    share = least(1, round((s.n + 1)::numeric / greatest(excluded.n_total, 1), 5)),
    computed_at = now();
end;
$$;

notify pgrst, 'reload schema';

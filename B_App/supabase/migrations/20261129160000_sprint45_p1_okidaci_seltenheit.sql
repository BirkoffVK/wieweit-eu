-- Sprint 45-P1 (odluke Kresimira 29. 11. 2026, „Pregled opterećenja“ u A_Doku/AC_Sprint/45_…):
--   1. Erfolgi i Bahnpunkte se NE preračunavaju nakon moderacije, preračuna vožnje ni promjena u ligi (dekoracija ne smije opterećivati bazu).
--   2. Rijetkost: konačna u ponoć jednom; nakon toga odluka moderacije = BROJAČ odgovora ±1 i preračun samo vožnji s tim odgovorom
--      (recalc_enqueue, kao i dosad) – nikad više preračun cijelog dana (to je dio Edge funkcije `fahrt`, vidi supabase/README.md).
-- Povod: KI-Prüfung → „Anwenden“ → statement timeout (okidač fs_review je za svaku odluku računao sve Erfolge svih igrača tog odgovora).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno). Zatim odmah 45-P2.

-- ---------- 1. okidači Erfolga koji se miču ----------
-- odluka moderacije → ništa (prije: fortschritt_berechnen za svakog igrača s tim odgovorom)
drop trigger if exists fs_review on public.answer_reviews;
-- preračun vožnje (apply_recalc mijenja journey_answers i journeys.hin_result) → ništa
drop trigger if exists fs_answers_upd on public.journey_answers;
-- journeys: ostaje samo promjena vlasnika (spajanje računa) do 45-P2; unos vožnje pokriva fs_answers_ins (odgovori se upisuju odmah nakon vožnje),
-- promjena rezultata (preračun) i superseded_at (test) više ne računaju ništa
drop trigger if exists fs_journeys on public.journeys;
create trigger fs_journeys after update of owner_id on public.journeys
  for each row execute function public.fs_trg_journeys();

-- liga: samo igrač koji je ušao / izašao (prije: svi članovi lige)
-- Izvor: 20261123160000_sprint20_bahnpunkte_erfolge.sql – petlja po članovima zamijenjena jednim igračem.
create or replace function public.fs_trg_liga()
returns trigger
language plpgsql security definer set search_path = public
as $$
begin
  perform public.fortschritt_sicher(coalesce(new.user_id, old.user_id));
  return null;
end;
$$;

-- ---------- 2. apply_recalc: brojač odgovora zatvorenog dana ----------
-- Izvor: 20261118190000_sprint03b_preracun.sql – doslovna kopija + blok „brojač“ (v_aend).
-- Kad je dan konačan (daily_summary.final), preračunata vožnja pomakne brojač starog i novog odgovora u answer_daily_stats (n ± 1, share);
-- `seltenheit` ostalih se NE dira (odluka: sitan pomak nitko ne primijeti). Novi odgovor dobiva red bez rijetkosti → boduje se seltenheit_start.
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
begin
  select * into v_job from public.recalc_jobs where id = p_job for update;
  if not found then raise exception 'Job % fehlt', p_job; end if;

  select * into v_j from public.journeys where id = v_job.journey_id for update;
  if not found then
    update public.recalc_jobs set status = 'skipped', done_at = now(), error = 'Fahrt fehlt' where id = p_job;
    return jsonb_build_object('status', 'skipped');
  end if;

  if v_changed then
    -- 45-P1: što se mijenja u odgovorima (prije upisa) – samo za konačan dan
    if exists (select 1 from public.daily_summary ds where ds.daily_offer_id = v_j.daily_offer_id and ds.final) then
      select jsonb_agg(jsonb_build_object('direction', ja.direction, 'q_alt', ja.question_id, 'alt', ja.canonical,
                                          'q_neu', a.question_id, 'neu', a.canonical))
        into v_aend
        from public.journey_answers ja
        join jsonb_to_recordset(p -> 'answers') as a(direction public.direction, position smallint, question_id text, canonical text)
          on a.direction = ja.direction and a.position = ja.position
       where ja.journey_id = v_j.id
         and (ja.canonical is distinct from a.canonical or ja.question_id is distinct from a.question_id);
    end if;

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

    -- 45-P1: brojač (greška ovdje nikad ne smije zaustaviti preračun vožnje)
    if v_aend is not null then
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
               least(1, round(count(*)::numeric / greatest(t.n_total, 1), 5)), null, true
          from jsonb_to_recordset(v_aend) as x(direction public.direction, q_neu text, neu text)
          cross join lateral (
            select coalesce(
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

-- provjera:
--   select tgname, tgrelid::regclass from pg_trigger where tgname like 'fs\_%' and not tgisinternal order by 1;
--   → nema fs_review ni fs_answers_upd; fs_journeys postoji (samo owner_id)

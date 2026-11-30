-- Sprint 45-K5a (odluka Kresimira 29. 11. 2026: brojači): udio odgovora dana kao brojači pri kraju vožnje.
-- Do sada: answer_daily_stats se za DANAS svaki sat briše i slaže iznova iz svih odgovora dana (stats_berechnen, Edge fahrt → cron).
-- Sada (prvi od dva koraka): kraj vožnje povećava
--   1. frage_zaehler – JEDAN redak po danu, smjeru i pitanju: vožnje s tim pitanjem (n_total) i pogoci (treffer);
--   2. answer_daily_stats.n retka vlastitog odgovora (+ n_total i share samo TOG retka; ostali retci pitanja se ne diraju –
--      n_total je zapisan u svakom retku, usklađuje ih satni posao).
-- Preračun vožnje (priznat vlastiti odgovor) pomiče brojače za SVAKI dan, ne samo za konačan.
-- stats_berechnen se u ovom koraku NE mijenja: i dalje svaki sat slaže dan iznova – to je provjera brojača (neposredno prije punog
-- sata brojači moraju biti jednaki izračunu). U K5b postaje lagano usklađivanje iz brojača, bez čitanja vožnji.
-- Čitanje (Edge fahrt, reisen_fragen, meine_statistik) bez izmjena. Bez deploya (samo baza).
-- Vožnje koje nestanu naknadno (spajanje računa, brisanje testnog dana) ostaju u brojačima – kao u K2.
-- Redoslijed zaključavanja uvijek isti (frage_zaehler pa answer_daily_stats, retci po šifri pitanja) – dvije vožnje se ne mogu međusobno zaključati.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create table if not exists public.frage_zaehler (
  daily_offer_id bigint not null references public.daily_offers (id) on delete cascade,
  direction public.direction not null,
  question_id text not null,
  n_total integer not null default 0,    -- službene vožnje u kojima je bilo ovo pitanje (i prazna polja)
  treffer integer not null default 0,    -- od toga s priznatim odgovorom
  primary key (daily_offer_id, direction, question_id)
);
alter table public.frage_zaehler enable row level security;
revoke all on table public.frage_zaehler from public, anon, authenticated;
comment on table public.frage_zaehler is '45-K5a: brojač po pitanju dana (vožnje, pogoci) – udio odgovora bez čitanja vožnji';

-- kraj vožnje: pitanja vožnje +1, vlastiti priznati odgovori +1
create or replace function public.antwort_zaehler_fahrt(p_journey uuid)
returns void
language plpgsql security definer set search_path = public
as $$
begin
  insert into public.frage_zaehler as z (daily_offer_id, direction, question_id, n_total, treffer)
  select j.daily_offer_id, a.direction, a.question_id, count(*)::integer, count(a.canonical)::integer
    from public.journey_answers a
    join public.journeys j on j.id = a.journey_id
   where a.journey_id = p_journey and a.direction = 'hin' and j.superseded_at is null
   group by j.daily_offer_id, a.direction, a.question_id
   order by a.question_id
  on conflict (daily_offer_id, direction, question_id) do update set
    n_total = z.n_total + excluded.n_total,
    treffer = z.treffer + excluded.treffer;

  insert into public.answer_daily_stats as s (daily_offer_id, direction, question_id, canonical, n, n_total, share, seltenheit, final)
  select j.daily_offer_id, a.direction, a.question_id, a.canonical, 1, z.n_total,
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

revoke all on function public.antwort_zaehler_fahrt(uuid) from public, anon, authenticated;

-- Izvor: 20261129230000_sprint45_k2_histogramm.sql (fs_trg_answers) – doslovna kopija + blok 45-K5a.
create or replace function public.fs_trg_answers()
returns trigger
language plpgsql security definer set search_path = public
as $$
declare
  v_j uuid;
begin
  for v_j in select distinct n.journey_id from neu n where n.direction = 'hin' loop
    begin
      perform public.fortschritt_fahrt(v_j);
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'fahrt ' || v_j, sqlerrm);
    end;
    begin
      perform public.statistik_fahrt(v_j); -- 45-K1a
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'statistik fahrt ' || v_j, sqlerrm);
    end;
    begin
      perform public.fahrt_hist_fahrt(v_j); -- 45-K2
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'histogramm fahrt ' || v_j, sqlerrm);
    end;
    begin
      perform public.antwort_zaehler_fahrt(v_j); -- 45-K5a
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'antwort zaehler ' || v_j, sqlerrm);
    end;
  end loop;
  return null;
end;
$$;

-- ---------- preračun vožnje: brojači za svaki dan ----------
-- Izvor: 20261129230000_sprint45_k2_histogramm.sql (apply_recalc) – doslovna kopija + izmjene 45-K5a:
-- razlika u odgovorima za svaki dan (ne samo konačan), brojač po pitanju, n_total novog retka iz brojača, final po danu.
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

-- ---------- prijelaz (jednom): brojač po pitanju za sve dosadašnje dane iz odgovora ----------
insert into public.frage_zaehler as z (daily_offer_id, direction, question_id, n_total, treffer)
select j.daily_offer_id, a.direction, a.question_id, count(*)::integer, count(a.canonical)::integer
  from public.journey_answers a
  join public.journeys j on j.id = a.journey_id
 where j.superseded_at is null
 group by j.daily_offer_id, a.direction, a.question_id
on conflict (daily_offer_id, direction, question_id) do update set
  n_total = excluded.n_total, treffer = excluded.treffer;

-- provjera 1 (odmah nakon migracije; mora dati 0 redaka): brojač po pitanju = izračun iz odgovora
--   select o.country, o.game_date, r.direction, r.question_id, z.n_total, r.n_total as soll_total, z.treffer, r.treffer as soll_treffer
--     from (select j.daily_offer_id, a.direction, a.question_id, count(*)::int as n_total, count(a.canonical)::int as treffer
--             from public.journey_answers a join public.journeys j on j.id = a.journey_id
--            where j.superseded_at is null group by 1, 2, 3) r
--     join public.daily_offers o on o.id = r.daily_offer_id
--     left join public.frage_zaehler z
--       on z.daily_offer_id = r.daily_offer_id and z.direction = r.direction and z.question_id = r.question_id
--    where z.n_total is distinct from r.n_total or z.treffer is distinct from r.treffer;
--
-- provjera 2 (nakon nove vožnje, PRIJE punog sata; mora dati 0 redaka): današnji brojač odgovora = izračun iz odgovora
--   select coalesce(s.question_id, r.question_id) as frage, coalesce(s.canonical, r.canonical) as antwort, s.n, r.n as soll
--     from (select st.* from public.answer_daily_stats st join public.daily_offers o on o.id = st.daily_offer_id
--            where o.game_date = public.game_today()) s
--     full join (select j.daily_offer_id, a.direction, a.question_id, a.canonical, count(*)::int as n
--                  from public.journey_answers a join public.journeys j on j.id = a.journey_id
--                  join public.daily_offers o on o.id = j.daily_offer_id
--                 where j.superseded_at is null and a.canonical is not null and o.game_date = public.game_today()
--                 group by 1, 2, 3, 4) r
--       on r.daily_offer_id = s.daily_offer_id and r.direction = s.direction and r.question_id = s.question_id and r.canonical = s.canonical
--    where coalesce(s.n, 0) is distinct from coalesce(r.n, 0);
--
-- greške brojanja:  select * from public.fortschritt_fehler order by id desc limit 5;

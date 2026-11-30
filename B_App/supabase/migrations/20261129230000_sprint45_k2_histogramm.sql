-- Sprint 45-K2 (odluka Kresimira 29. 11. 2026: brojači): „Im Vergleich“ i broj vožnji dana bez čitanja vožnji.
-- Do sada: reisen_fahrten / reisen_histogramm / reisen_vergleich pri SVAKOM pozivu čitaju sve vožnje dana (tagesstand: nakon vožnje i svakih
-- 5 min dok je prikaz otvoren; javne stranice Reisen i kolodvora). Sada: jedan redak po danu, ligi i smjeru (fahrt_histogramm) s brojačima –
-- broj vožnji, geblitzt, zbroj i najviši postotak, 121 razred po 1 % (0 … 120). Kraj vožnje povećava jedan razred; preračun vožnje
-- (priznat vlastiti odgovor) stari rezultat oduzme, novi doda.
-- Potpisi i oblik odgovora funkcija isti → tagesstand, reisen_tag, stranice kolodvora rade bez izmjena.
-- Promjena značenja (svjesno): usporedba „dalje od X %“ je na cijeli postotak – vožnje s istim cijelim postotkom vrijede kao „gleich“.
-- Vožnje koje nestanu naknadno (spajanje računa, brisanje testnog dana) ostaju u histogramu.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create table if not exists public.fahrt_histogramm (
  daily_offer_id bigint not null references public.daily_offers (id) on delete cascade,
  dir text not null check (dir in ('hin', 'rueck')),
  n integer not null default 0,          -- službene vožnje
  radar integer not null default 0,      -- geblitzt
  wertung integer not null default 0,    -- vožnje s postotkom (bez radara)
  summe numeric not null default 0,      -- zbroj postotaka (za prosjek)
  max numeric,                           -- najviši postotak
  bins integer[] not null,               -- 121 razred: bins[k + 1] = vožnje s floor(postotak) = k (0 … 120)
  primary key (daily_offer_id, dir)
);
alter table public.fahrt_histogramm enable row level security;
revoke all on table public.fahrt_histogramm from public, anon, authenticated;
comment on table public.fahrt_histogramm is '45-K2: brojači rezultata dana (histogram po 1 %) – „Im Vergleich“ i Reisen bez čitanja vožnji';

-- jedna vožnja unutra (p_delta = 1) ili van (−1); p_result = journeys.hin_result / rueck_result
create or replace function public.fahrt_hist_aendern(p_offer bigint, p_dir text, p_result jsonb, p_delta integer)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  v_radar boolean := coalesce((p_result->>'radar')::boolean, false);
  v_proz numeric := (p_result->>'proz')::numeric;
  v_k integer;
begin
  if p_result is null or p_offer is null then return; end if;
  insert into public.fahrt_histogramm (daily_offer_id, dir, bins) values (p_offer, p_dir, array_fill(0, array[121]))
  on conflict (daily_offer_id, dir) do nothing;
  if v_radar then
    update public.fahrt_histogramm h set n = h.n + p_delta, radar = h.radar + p_delta
     where h.daily_offer_id = p_offer and h.dir = p_dir;
  elsif v_proz is null then
    update public.fahrt_histogramm h set n = h.n + p_delta where h.daily_offer_id = p_offer and h.dir = p_dir;
  else
    v_k := least(120, greatest(0, floor(v_proz)))::int + 1;
    update public.fahrt_histogramm h
       set n = h.n + p_delta, wertung = h.wertung + p_delta, summe = h.summe + p_delta * v_proz,
           max = case when p_delta > 0 then greatest(coalesce(h.max, v_proz), v_proz) else h.max end,
           bins[v_k] = h.bins[v_k] + p_delta
     where h.daily_offer_id = p_offer and h.dir = p_dir;
  end if;
end;
$$;

-- kraj vožnje
create or replace function public.fahrt_hist_fahrt(p_journey uuid)
returns void
language sql security definer set search_path = public
as $$
  select public.fahrt_hist_aendern(j.daily_offer_id, 'hin', j.hin_result, 1)
    from public.journeys j where j.id = p_journey and j.superseded_at is null;
$$;

-- Izvor: 20261129210000_sprint45_k1a_statistik_zaehler.sql (fs_trg_answers) – dodan blok histograma.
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
  end loop;
  return null;
end;
$$;

-- ---------- čitanje iz brojača (isti potpisi i oblik kao 04c) ----------
create or replace function public.reisen_fahrten(p_offer bigint)
returns integer
language sql
stable
security definer
set search_path = ''
as $$ select coalesce((select h.n from public.fahrt_histogramm h where h.daily_offer_id = p_offer and h.dir = 'hin'), 0) $$;

-- {n, radar, avg, max, bins[20]} – bins po 5 % (zbroj pet razreda od 1 %; sve od 95 % naviše u zadnjem), geblitzt nije u binovima
create or replace function public.reisen_histogramm(p_offer bigint, p_dir text)
returns jsonb
language sql
stable
security definer
set search_path = ''
as $$
  select jsonb_build_object(
    'n', coalesce(max(h.n), 0),
    'radar', coalesce(max(h.radar), 0),
    'avg', max(round(h.summe / nullif(h.wertung, 0), 1)),
    'max', max(round(h.max, 1)),
    'bins', (select jsonb_agg(coalesce(c.n, 0) order by g.i)
               from generate_series(0, 19) g(i)
               left join (
                 select least(19, (b.k - 1) / 5)::int as i, sum(b.v) as n
                   from public.fahrt_histogramm h2 cross join lateral unnest(h2.bins) with ordinality b(v, k)
                  where h2.daily_offer_id = p_offer and h2.dir = p_dir
                  group by 1
               ) c on c.i = g.i))
    from public.fahrt_histogramm h
   where h.daily_offer_id = p_offer and h.dir = p_dir
$$;

-- usporedba na cijeli postotak: hinter = geblitzt + niži razredi, vor = viši razredi, gleich = isti razred
create or replace function public.reisen_vergleich(p_offer bigint, p_dir text, p_proz numeric, p_radar boolean)
returns jsonb
language sql
stable
security definer
set search_path = ''
as $$
  select case when p_proz is null or coalesce(p_radar, false) then '{}'::jsonb
         else coalesce((
           select jsonb_build_object(
                    'hinter', h.radar + coalesce(sum(b.v) filter (where b.k < x.k), 0),
                    'vor', coalesce(sum(b.v) filter (where b.k > x.k), 0),
                    'gleich', coalesce(sum(b.v) filter (where b.k = x.k), 0))
             from public.fahrt_histogramm h
             cross join lateral unnest(h.bins) with ordinality b(v, k)
             cross join (select least(120, greatest(0, floor(round(p_proz, 2))))::int + 1 as k) x
            where h.daily_offer_id = p_offer and h.dir = p_dir
            group by h.radar), jsonb_build_object('hinter', 0, 'vor', 0, 'gleich', 0))
         end
$$;

revoke all on function public.fahrt_hist_aendern(bigint, text, jsonb, integer), public.fahrt_hist_fahrt(uuid) from public, anon, authenticated;

-- ---------- preračun vožnje: stari rezultat van, novi unutra ----------
-- Izvor: 20261129160000_sprint45_p1_okidaci_seltenheit.sql (apply_recalc) – doslovna kopija + blok 45-K2.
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

-- ---------- prijelaz (jednom): histogram svih dosadašnjih dana iz vožnji ----------
with w as (
  select j.daily_offer_id as offer, 'hin'::text as dir,
         coalesce((j.hin_result->>'radar')::boolean, false) as radar, (j.hin_result->>'proz')::numeric as proz
    from public.journeys j where j.superseded_at is null and j.hin_result is not null
  union all
  select j.daily_offer_id, 'rueck',
         coalesce((j.rueck_result->>'radar')::boolean, false), (j.rueck_result->>'proz')::numeric
    from public.journeys j where j.superseded_at is null and j.rueck_result is not null
)
insert into public.fahrt_histogramm as h (daily_offer_id, dir, n, radar, wertung, summe, max, bins)
select x.offer, x.dir, count(*)::int, (count(*) filter (where x.radar))::int,
       (count(*) filter (where not x.radar and x.proz is not null))::int,
       coalesce(sum(x.proz) filter (where not x.radar), 0), max(x.proz) filter (where not x.radar),
       (select array_agg(coalesce(c.n, 0)::int order by g.i)
          from generate_series(0, 120) g(i)
          left join (select least(120, greatest(0, floor(y.proz)))::int as k, count(*) as n
                       from w y where y.offer = x.offer and y.dir = x.dir and not y.radar and y.proz is not null
                      group by 1) c on c.k = g.i)
  from w x
 group by x.offer, x.dir
on conflict (daily_offer_id, dir) do update set
  n = excluded.n, radar = excluded.radar, wertung = excluded.wertung, summe = excluded.summe, max = excluded.max, bins = excluded.bins;

-- provjera (brojač = izračun iz vožnji; nakon nove vožnje oba rastu za 1):
--   select o.country, o.game_date, h.n, (select count(*) from public.journeys j where j.daily_offer_id = o.id and j.superseded_at is null) as fahrten
--     from public.fahrt_histogramm h join public.daily_offers o on o.id = h.daily_offer_id where h.dir = 'hin' order by o.game_date desc, o.country limit 12;
--   select public.reisen_histogramm(id, 'hin') from public.daily_offers where country = 'de' order by game_date desc limit 1;

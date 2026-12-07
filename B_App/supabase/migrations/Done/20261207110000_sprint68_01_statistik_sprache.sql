-- Sprint 68-01 (Kresimir 6. 12. 2026, opcija B): statistika odgovora PO JEZIKU SADRŽAJA igrača (journeys.sprache, 2 slova; bez jezika = jezik igre).
-- Hrvat vidi udio i „3 najčešća“ među igračima na hrvatskom, Nijemac među igračima na njemačkom. Bodovanje se ne mijenja (45-P4: km iz popisa).
--   frage_zaehler_sprache   – vožnje po pitanju i jeziku (nazivnik udjela); frage_zaehler ostaje zbroj svih jezika (Reisen, sažetak dana)
--   answer_daily_stats      – novi stupac sprache, primarni ključ s jezikom
--   pisci:  antwort_zaehler_fahrt, stats_berechnen, apply_recalc – po jeziku vožnje
--   čitači: meine_fahrt_gleich, wissen_nacht_fahrt (jezik vožnje), reisen_fragen (jezik stranice), admin_antworten_tag (izbor jezika / svi)
--   na kraju: brojači i statistika svih dana iznova iz vožnji (jednom; ~30 tis. redaka)

-- ───────────── tablice ─────────────
create table if not exists public.frage_zaehler_sprache (
  daily_offer_id bigint not null references public.daily_offers (id) on delete cascade,
  direction public.direction not null,
  question_id text not null,
  sprache text not null,
  n_total integer not null default 0,
  primary key (daily_offer_id, direction, question_id, sprache)
);
alter table public.frage_zaehler_sprache enable row level security;
revoke all on table public.frage_zaehler_sprache from public, anon, authenticated;
grant all on table public.frage_zaehler_sprache to service_role;
comment on table public.frage_zaehler_sprache is '68-01: vožnje po pitanju i jeziku sadržaja igrača – nazivnik udjela u answer_daily_stats';

alter table public.answer_daily_stats add column if not exists sprache text not null default 'de';
alter table public.answer_daily_stats drop constraint if exists answer_daily_stats_pkey;
alter table public.answer_daily_stats add primary key (daily_offer_id, direction, question_id, canonical, sprache);
comment on column public.answer_daily_stats.sprache is '68-01: jezik sadržaja igrača (journeys.sprache, bez jezika = jezik igre)';

-- jezik sadržaja vožnje (2 slova)
create or replace function public.fahrt_sprache(p_sprache text, p_spiel text)
returns text
language sql stable security definer set search_path = ''
as $$
  select coalesce(nullif(left(lower(p_sprache), 2), ''), public.spiel_sprache(p_spiel));
$$;
revoke all on function public.fahrt_sprache(text, text) from public, anon;
grant execute on function public.fahrt_sprache(text, text) to authenticated, service_role;

-- ───────────── pisci ─────────────
create or replace function public.antwort_zaehler_fahrt(p_journey uuid)
returns void
language plpgsql security definer set search_path to 'public'
as $function$
declare
  v_l text;
begin
  select public.fahrt_sprache(j.sprache, o.country) into v_l
    from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
   where j.id = p_journey;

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

  -- 68-01: nazivnik po jeziku
  insert into public.frage_zaehler_sprache as z (daily_offer_id, direction, question_id, sprache, n_total)
  select j.daily_offer_id, a.direction, a.question_id, v_l, count(*)::integer
    from public.journey_answers a
    join public.journeys j on j.id = a.journey_id
   where a.journey_id = p_journey and a.direction = 'hin' and j.superseded_at is null
   group by j.daily_offer_id, a.direction, a.question_id
   order by a.question_id
  on conflict (daily_offer_id, direction, question_id, sprache) do update set
    n_total = z.n_total + excluded.n_total;

  insert into public.answer_daily_stats as s (daily_offer_id, direction, question_id, canonical, sprache, antwort_kod, n, n_total, share, seltenheit, final)
  select j.daily_offer_id, a.direction, a.question_id, a.canonical, v_l, a.antwort_kod, 1, z.n_total,   -- 63-03e: šifra iz odgovora vožnje
         least(1, round(1::numeric / greatest(z.n_total, 1), 5)), null,
         coalesce((select ds.final from public.daily_summary ds where ds.daily_offer_id = j.daily_offer_id), false)
    from public.journey_answers a
    join public.journeys j on j.id = a.journey_id
    join public.frage_zaehler_sprache z
      on z.daily_offer_id = j.daily_offer_id and z.direction = a.direction and z.question_id = a.question_id and z.sprache = v_l
   where a.journey_id = p_journey and a.direction = 'hin' and a.canonical is not null and j.superseded_at is null
   order by a.question_id, a.canonical
  on conflict (daily_offer_id, direction, question_id, canonical, sprache) do update set
    n = s.n + 1,
    n_total = excluded.n_total,
    share = least(1, round((s.n + 1)::numeric / greatest(excluded.n_total, 1), 5)),
    computed_at = now();
end;
$function$;

create or replace function public.stats_berechnen(p_offer bigint, p_min integer, p_k numeric, p_final boolean)
returns jsonb
language plpgsql security definer set search_path to ''
as $function$
declare
  v_alt jsonb;
  v_neu jsonb;
  v_n integer;
begin
  -- retke dana zaključati istim redoslijedom kojim ih zaključava kraj vožnje (antwort_zaehler_fahrt) – bez međusobnog zaključavanja
  perform 1 from public.answer_daily_stats s
    where s.daily_offer_id = p_offer
    order by s.direction, s.question_id, s.canonical, s.sprache
    for update;

  select coalesce(jsonb_object_agg(s.direction || '|' || s.question_id || '|' || s.canonical || '|' || s.sprache, s.seltenheit), '{}'::jsonb)
    into v_alt
    from public.answer_daily_stats s
   where s.daily_offer_id = p_offer and s.seltenheit is not null;

  delete from public.answer_daily_stats s where s.daily_offer_id = p_offer and s.n <= 0;

  -- 68-01: nazivnik i rijetkost po jeziku
  update public.answer_daily_stats s set
    n_total = z.n_total,
    share = least(1, round(s.n::numeric / greatest(z.n_total, 1), 5)),
    seltenheit = case when z.n_total >= p_min
                      then round(greatest(0, least(1, 1 - ln(1 + p_k * least(1, s.n::numeric / greatest(z.n_total, 1))) / ln(1 + p_k))), 3)
                 end,
    final = p_final,
    computed_at = now()
  from public.frage_zaehler_sprache z
  where s.daily_offer_id = p_offer
    and z.daily_offer_id = p_offer and z.direction = s.direction and z.question_id = s.question_id and z.sprache = s.sprache;

  select coalesce(jsonb_object_agg(s.direction || '|' || s.question_id || '|' || s.canonical || '|' || s.sprache, s.seltenheit), '{}'::jsonb)
    into v_neu
    from public.answer_daily_stats s
   where s.daily_offer_id = p_offer and s.seltenheit is not null;

  -- richtungen (brojač pri kraju vožnje, summary_fahrt) i meister se ovdje ne diraju
  insert into public.daily_summary as d
    (daily_offer_id, journeys, rueck, radar_hin, radar_rueck, hin_proz_avg, rueck_proz_avg, antworten, final, computed_at)
  select p_offer,
         coalesce(hh.n, 0),
         coalesce(hr.n, 0),
         coalesce(hh.radar, 0),
         coalesce(hr.radar, 0),
         round(hh.summe / nullif(hh.wertung, 0), 2),
         round(hr.summe / nullif(hr.wertung, 0), 2),
         jsonb_build_object(
           'erkannt', (select coalesce(sum(z.treffer), 0) from public.frage_zaehler z where z.daily_offer_id = p_offer),
           'leer', (select coalesce(sum(z.n_total - z.treffer), 0) from public.frage_zaehler z where z.daily_offer_id = p_offer),
           'offen', (select count(*) from public.answer_reviews r where r.daily_offer_id = p_offer and r.status = 'pending'),
           'anerkannt', (select count(*) from public.answer_reviews r where r.daily_offer_id = p_offer and r.status in ('heute', 'dauerhaft', 'alias')),
           'falsch', (select count(*) from public.answer_reviews r where r.daily_offer_id = p_offer and r.status = 'falsch')),
         p_final,
         now()
    from (select 1) e
    left join public.fahrt_histogramm hh on hh.daily_offer_id = p_offer and hh.dir = 'hin'
    left join public.fahrt_histogramm hr on hr.daily_offer_id = p_offer and hr.dir = 'rueck'
  on conflict (daily_offer_id) do update set
    journeys = excluded.journeys,
    rueck = excluded.rueck,
    radar_hin = excluded.radar_hin,
    radar_rueck = excluded.radar_rueck,
    hin_proz_avg = excluded.hin_proz_avg,
    rueck_proz_avg = excluded.rueck_proz_avg,
    antworten = excluded.antworten,
    final = excluded.final,
    computed_at = excluded.computed_at;

  select count(*) into v_n from public.answer_daily_stats s where s.daily_offer_id = p_offer;
  return jsonb_build_object('changed', v_alt is distinct from v_neu, 'odgovora', v_n, 'rijetkosti', (select count(*) from jsonb_object_keys(v_neu)));
end;
$function$;

create or replace function public.apply_recalc(p_job bigint, p jsonb)
returns jsonb
language plpgsql security definer set search_path to ''
as $function$
declare
  v_job public.recalc_jobs;
  v_j public.journeys;
  v_changed boolean := coalesce((p ->> 'changed')::boolean, true);
  v_aend jsonb;
  v_final boolean;
  v_l text;
begin
  select * into v_job from public.recalc_jobs where id = p_job for update;
  if not found then raise exception 'Job % fehlt', p_job; end if;

  select * into v_j from public.journeys where id = v_job.journey_id for update;
  if not found then
    update public.recalc_jobs set status = 'skipped', done_at = now(), error = 'Fahrt fehlt' where id = p_job;
    return jsonb_build_object('status', 'skipped');
  end if;
  -- 68-01: statistika po jeziku vožnje
  v_l := public.fahrt_sprache(v_j.sprache, (select o.country from public.daily_offers o where o.id = v_j.daily_offer_id));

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
      -- 45-K5a: brojač po pitanju (pogodak ±1; ako se promijenilo pitanje, i vožnje ±1); 68-01: isto po jeziku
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

        insert into public.frage_zaehler_sprache as z (daily_offer_id, direction, question_id, sprache, n_total)
        select v_j.daily_offer_id, d.direction, d.q, v_l, sum(d.dn)::integer
          from (
            select x.direction, x.q_alt as q, -1 as dn
              from jsonb_to_recordset(v_aend) as x(direction public.direction, q_alt text, q_neu text)
             where x.q_alt is distinct from x.q_neu
            union all
            select x.direction, x.q_neu, 1
              from jsonb_to_recordset(v_aend) as x(direction public.direction, q_alt text, q_neu text)
             where x.q_alt is distinct from x.q_neu
          ) d
         where d.q is not null
         group by d.direction, d.q
        having sum(d.dn) <> 0
         order by d.q
        on conflict (daily_offer_id, direction, question_id, sprache) do update set
          n_total = greatest(0, z.n_total + excluded.n_total);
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
          and s.question_id = x.q_alt and s.canonical = x.alt and s.sprache = v_l and s.n > 0;

        insert into public.answer_daily_stats as s (daily_offer_id, direction, question_id, canonical, sprache, n, n_total, share, seltenheit, final)
        select v_j.daily_offer_id, x.direction, x.q_neu, x.neu, v_l, count(*)::integer, t.n_total,
               least(1, round(count(*)::numeric / greatest(t.n_total, 1), 5)), null, v_final
          from jsonb_to_recordset(v_aend) as x(direction public.direction, q_neu text, neu text)
          cross join lateral (
            select coalesce(
                     (select z.n_total from public.frage_zaehler_sprache z
                       where z.daily_offer_id = v_j.daily_offer_id and z.direction = x.direction and z.question_id = x.q_neu and z.sprache = v_l),
                     (select max(s2.n_total) from public.answer_daily_stats s2
                       where s2.daily_offer_id = v_j.daily_offer_id and s2.direction = x.direction and s2.question_id = x.q_neu and s2.sprache = v_l),
                     1)::integer as n_total
          ) t
         where x.neu is not null
         group by x.direction, x.q_neu, x.neu, t.n_total
        on conflict (daily_offer_id, direction, question_id, canonical, sprache) do update set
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
$function$;

-- ───────────── čitači ─────────────
create or replace function public.meine_fahrt_gleich(p_datum date, p_spiel text)
returns jsonb
language sql stable security definer set search_path to 'public'
as $function$
  select coalesce(jsonb_agg(jsonb_build_object('pos', a.position, 'share', s.share, 'final', s.final) order by a.position), '[]'::jsonb)
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
    join public.journey_answers a on a.journey_id = j.id and a.direction = 'hin'
    left join public.answer_daily_stats s
      on s.daily_offer_id = o.id and s.direction = 'hin' and s.question_id = a.question_id and s.canonical = a.canonical
     and s.sprache = public.fahrt_sprache(j.sprache, o.country)   -- 68-01
   where j.owner_id = (select auth.uid()) and (select auth.uid()) is not null
     and j.superseded_at is null and o.game_date = p_datum and o.country = coalesce(nullif(p_spiel, ''), public.standard_spiel());
$function$;

create or replace function public.wissen_nacht_fahrt(p_journey uuid)
returns void
language plpgsql security definer set search_path to 'public'
as $function$
declare
  v_user uuid;
  v_liga text;
  v_a jsonb;          -- priznati odgovori vožnje s udjelom dana, zadnje pitanje prvo
  v_delta jsonb;
  v_li jsonb;
  v_einzig jsonb;
  v_selten jsonb;
begin
  select q.owner_id, q.country, jsonb_agg(q.z order by q.pos desc)
    into v_user, v_liga, v_a
    from (
      select jj.owner_id, o.country, a.position as pos,
             jsonb_build_object(
               'd', o.game_date, 'antwort', a.canonical, 'kod', a.antwort_kod, 'q', a.question_id,   -- 63-03d: šifre uz tekst
               'frage', coalesce((select e->>'frage' from jsonb_array_elements(coalesce(o.public_day->'fragen', o.public_day->'hin')) e where e->>'id' = a.question_id limit 1),
                                 a.question_id),
               'share', st.share, 'gleich', st.n) as z
        from public.journey_answers a
        join public.journeys jj on jj.id = a.journey_id
        join public.daily_offers o on o.id = jj.daily_offer_id
        left join public.answer_daily_stats st
          on st.daily_offer_id = o.id and st.direction = 'hin' and st.question_id = a.question_id and st.canonical = a.canonical
         and st.sprache = public.fahrt_sprache(jj.sprache, o.country)   -- 68-01
       where a.journey_id = p_journey and a.direction = 'hin' and a.canonical is not null and jj.superseded_at is null
    ) q
   group by q.owner_id, q.country;
  if v_a is null or v_user is null then return; end if;

  select jsonb_build_object(
           'einzig', count(*) filter (where (x->>'gleich')::int = 1),
           'share_n', count(*) filter (where x->>'share' is not null),
           'share_s', coalesce(sum((x->>'share')::numeric), 0))
    into v_delta
    from jsonb_array_elements(v_a) x;

  select jsonb_agg(jsonb_build_object('d', u.e->>'d', 'antwort', u.e->>'antwort', 'frage', u.e->>'frage') || jsonb_strip_nulls(jsonb_build_object('kod', u.e->'kod', 'q', u.e->'q')) order by u.i)
    into v_einzig
    from jsonb_array_elements(v_a) with ordinality u(e, i) where (u.e->>'gleich')::int = 1;
  select jsonb_agg(jsonb_build_object('d', u.e->>'d', 'frage', u.e->>'frage', 'antwort', u.e->>'antwort', 'share', (u.e->>'share')::numeric) || jsonb_strip_nulls(jsonb_build_object('kod', u.e->'kod', 'q', u.e->'q')) order by u.i)
    into v_selten
    from jsonb_array_elements(v_a) with ordinality u(e, i) where u.e->>'share' is not null;

  select w.listen into v_li from public.spieler_wissen w where w.user_id = v_user and w.spiel = v_liga for update;
  v_li := coalesce(v_li, '{}'::jsonb);
  v_li := jsonb_strip_nulls(v_li || jsonb_build_object(
    'einzig', (select jsonb_agg(t.e order by t.i) from (
                 select u.e, u.i from jsonb_array_elements(coalesce(v_einzig, '[]'::jsonb) || coalesce(v_li->'einzig', '[]'::jsonb)) with ordinality u(e, i)
                  order by u.i limit 30) t),
    'seltenste', (select jsonb_agg(t.e order by t.sh asc, t.tag desc, t.i) from (
                    select u.e, u.i, (u.e->>'share')::numeric as sh, u.e->>'d' as tag
                      from jsonb_array_elements(coalesce(v_selten, '[]'::jsonb) || coalesce(v_li->'seltenste', '[]'::jsonb)) with ordinality u(e, i)
                     order by 3 asc, 4 desc, 2 limit 10) t)));

  insert into public.spieler_wissen as w (user_id, spiel, werte, listen)
  values (v_user, v_liga, v_delta, v_li)
  on conflict (user_id, spiel) do update set
    werte = public.jsonb_plus(w.werte, excluded.werte),
    listen = excluded.listen,
    aktualisiert = now();
end;
$function$;

create or replace function public.reisen_fragen(p_offer bigint, p_mit_stat boolean, p_sprache text default null::text)
returns jsonb
language sql stable security definer set search_path to ''
as $function$
  with k as (select public.reisen_konst() as c),
  -- 65-06: jezik prikaza – jezik zahtjeva (Worker), inače jezik igre dana; z = jezik zahtjeva ako nije jezik igre (inače tekst dana)
  sp as (
    select x.basis, case when left(p_sprache, 2) ~ '^[a-z]{2}$' and left(p_sprache, 2) <> x.basis then left(p_sprache, 2) end as z
      from (select public.spiel_sprache((select o.country from public.daily_offers o where o.id = p_offer)) as basis) x
  ),
  tag as (select c.full_day as d from public.daily_offer_content c where c.daily_offer_id = p_offer),
  basis as (
    select 'hin'::text as dir, t.ord::int as pos, t.q, false as lokal
      from tag, jsonb_array_elements(coalesce(tag.d -> 'fragen', tag.d -> 'hin', '[]'::jsonb)) with ordinality as t(q, ord)
  ),
  -- 45-K6a: lokalna pitanja koja su se pojavila = pitanja u brojaču dana koja nisu u osnovnom setu (bez čitanja odgovora)
  lokal as (
    select z.direction::text as dir, z.pos::int as pos,
           public.frage_aus_tag(p_offer, z.question_id) as q, true as lokal
      from public.frage_zaehler z
     where z.daily_offer_id = p_offer and z.n_total > 0
       and not exists (select 1 from basis b where b.dir = z.direction::text and b.q ->> 'id' = z.question_id)
  ),
  alle as (select * from basis union all select * from lokal where q is not null),
  -- 45-K6a: vožnje i pogoci po pitanju iz brojača (frage_zaehler, K5a)
  quote as (
    select z.direction::text as dir, z.question_id, z.n_total, z.treffer
      from public.frage_zaehler z
     where z.daily_offer_id = p_offer
  )
  select coalesce(jsonb_agg(
    jsonb_build_object(
      'richtung', al.dir,
      'position', al.pos,
      'lokal', al.lokal,
      'id', al.q ->> 'id',
      'frage', coalesce(tx.t ->> 'frage', al.q ->> 'frage'),                                      -- 65-06: na jeziku zahtjeva
      'grenzen', case when tx.t ? 'frage' then tx.t ->> 'grenzen' else al.q ->> 'grenzen' end,
      'bereich', al.q ->> 'bereich',
      'schwierigkeit', al.q ->> 'schwierigkeit',
      'ort', al.q ->> 'ort',
      'anzahl_antworten', jsonb_array_length(coalesce(al.q -> 'antworten', '[]'::jsonb)),
      'fahrten', coalesce(qu.n_total, 0),
      'treffer', case when p_mit_stat then qu.treffer end,
      'treffer_prozent', case when p_mit_stat and qu.n_total >= (k.c ->> 'min_prozent')::int
                              then round(100.0 * qu.treffer / qu.n_total, 1) end,
      'top', case when p_mit_stat then (
        select coalesce(jsonb_agg(jsonb_build_object(
                 -- 63-03d: tekst odgovora po šifri; 65-06: na jeziku zahtjeva, inače jeziku igre dana (nema prijevoda / šifre → spremljeni tekst)
                 'antwort', coalesce(public.katalog_antwort_text(s.antwort_kod, coalesce(sp.z, sp.basis)), public.katalog_antwort_text(s.antwort_kod, sp.basis), s.canonical),
                 'prozent', case when s.n_total >= (k.c ->> 'min_prozent')::int then round(100 * s.share, 1) end)
               order by s.n desc, s.canonical), '[]'::jsonb)
          from (
            select st.*
              from public.answer_daily_stats st
             where st.daily_offer_id = p_offer
               and st.direction::text = al.dir
               and st.question_id = al.q ->> 'id'
               and st.sprache = coalesce(sp.z, sp.basis)   -- 68-01: najčešći među igračima jezika stranice
               and (
                 exists (select 1 from jsonb_array_elements(coalesce(al.q -> 'antworten', '[]'::jsonb)) x
                          where x ->> 'n' = st.canonical)
                 or exists (select 1 from public.answer_rules ru
                             where ru.question_id = st.question_id and ru.kind = 'dauerhaft' and ru.canonical = st.canonical)
                 or st.n >= (k.c ->> 'min_spieler')::int)
             order by st.n desc, st.canonical
             limit (k.c ->> 'top')::int
          ) s) end)
    order by (al.dir = 'rueck'), al.pos, al.lokal), '[]'::jsonb)
    from alle al
    cross join k
    cross join sp
    cross join lateral (select case when sp.z is not null then public.fragen_texte(array[al.q ->> 'id'], sp.z) -> (al.q ->> 'id') end as t) tx
    left join quote qu on qu.dir = al.dir and qu.question_id = al.q ->> 'id'
$function$;

-- admin Odgovori dana: izbor jezika (null = svi jezici zajedno) + popis jezika dana
drop function if exists public.admin_antworten_tag(date, text);
create or replace function public.admin_antworten_tag(p_datum date, p_spiel text default 'de', p_sprache text default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_offer bigint;
  v_fragen jsonb;
  v_l text := nullif(left(lower(p_sprache), 2), '');
  r jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select o.id, c.full_day->'fragen' into v_offer, v_fragen
    from public.daily_offers o
    join public.daily_offer_content c on c.daily_offer_id = o.id
   where o.country = p_spiel and o.game_date = p_datum;
  if v_offer is null then
    return jsonb_build_object('datum', p_datum, 'fahrten', 0, 'sprachen', '[]'::jsonb, 'fragen', '[]'::jsonb);
  end if;

  with
  j0 as (select id, public.fahrt_sprache(sprache, p_spiel) l from public.journeys
          where daily_offer_id = v_offer and superseded_at is null and hin_completed_at is not null),
  j as (select id from j0 where v_l is null or l = v_l),
  ja as (select x.journey_id, x.position, x.question_id, x.raw_answer, x.normalized, x.canonical, x.attempts
           from public.journey_answers x join j on j.id = x.journey_id
          where x.direction = 'hin'),
  nt as (select question_id, sum(n_total)::int n_total from public.frage_zaehler_sprache
          where daily_offer_id = v_offer and direction = 'hin' and (v_l is null or sprache = v_l)
          group by question_id),
  st as (select s.question_id, s.canonical, sum(s.n)::int n,
                round(sum(s.n)::numeric / greatest(max(nt.n_total), 1), 5) share
           from public.answer_daily_stats s
           left join nt on nt.question_id = s.question_id
          where s.daily_offer_id = v_offer and s.direction = 'hin' and (v_l is null or s.sprache = v_l)
          group by s.question_id, s.canonical),
  -- nepriznato: konačni upis bez priznanja i krivi pokušaji (bez dvostrukog brojanja u istom polju)
  fu as (select distinct on (ja.journey_id, ja.position, u.norm) ja.question_id, u.norm, u.text
           from ja
           cross join lateral (
             select coalesce(nullif(v->>'norm', ''), lower(btrim(v->>'text'))) norm, v->>'text' text
               from jsonb_array_elements(coalesce(ja.attempts, '[]'::jsonb)) v
              where btrim(coalesce(v->>'text', '')) <> ''
             union all
             select ja.normalized, ja.raw_answer where ja.canonical is null and btrim(ja.raw_answer) <> ''
           ) u),
  fr as (select e.ord::int pos, e.f from jsonb_array_elements(v_fragen) with ordinality e(f, ord))
  select jsonb_build_object(
    'datum', p_datum,
    'sprache', v_l,
    'fahrten', (select count(*) from j),
    'sprachen', (select coalesce(jsonb_agg(jsonb_build_object('sprache', x.l, 'fahrten', x.n) order by x.n desc), '[]'::jsonb)
                   from (select l, count(*) n from j0 group by l) x),
    'fragen', coalesce(jsonb_agg(jsonb_build_object(
      'pos', fr.pos,
      'id', fr.f->>'id',
      'frage', fr.f->>'frage',
      'bereich', fr.f->>'bereich',
      'n_total', coalesce((select nt.n_total from nt where nt.question_id = fr.f->>'id'), 0),
      'antworten', (
        select coalesce(jsonb_agg(jsonb_build_object(
                 'n', a->>'n', 'k', a->>'k', 's', (a->>'s')::numeric, 'j', a ? 'j',
                 'anzahl', coalesce(st.n, 0), 'anteil', st.share)
               order by coalesce(st.n, 0) desc, (a->>'s')::numeric), '[]'::jsonb)
          from jsonb_array_elements(fr.f->'antworten') a
          left join st on st.question_id = fr.f->>'id' and st.canonical = a->>'n'),
      'extra', (
        select coalesce(jsonb_agg(jsonb_build_object('n', st.canonical, 'anzahl', st.n, 'anteil', st.share)
               order by st.n desc), '[]'::jsonb)
          from st
         where st.question_id = fr.f->>'id' and st.n > 0
           and not exists (select 1 from jsonb_array_elements(fr.f->'antworten') a where a->>'n' = st.canonical)),
      'falsch', (
        select coalesce(jsonb_agg(jsonb_build_object('text', w.text, 'anzahl', w.anzahl)
               order by w.anzahl desc, w.text), '[]'::jsonb)
          from (select min(fu.text) text, count(*) anzahl
                  from fu
                 where fu.question_id = fr.f->>'id'
                 group by fu.norm
                 order by count(*) desc, min(fu.text)
                 limit 100) w),
      'leer', (select count(*) from ja where ja.question_id = fr.f->>'id' and btrim(ja.raw_answer) = '')
    ) order by fr.pos), '[]'::jsonb))
  into r
  from fr;
  return r;
end;
$$;
revoke all on function public.admin_antworten_tag(date, text, text) from public, anon;
grant execute on function public.admin_antworten_tag(date, text, text) to authenticated;

-- ───────────── jednom: postojeća statistika → po jeziku ─────────────
-- Detalji odgovora starijih dana brišu se nakon 15 dana (45-K7) – zato se NE računa iznova iz vožnji. Postojeći retci dobili su jezik igre
-- (default 'de'); premještaju se samo vožnje na drugom jeziku (sve novije od 65-04b1, detalji još postoje).
create temporary table t68_ander as
select j.daily_offer_id, a.direction, a.question_id, a.canonical, a.antwort_kod, public.fahrt_sprache(j.sprache, o.country) l,
       public.spiel_sprache(o.country) b
  from public.journey_answers a
  join public.journeys j on j.id = a.journey_id
  join public.daily_offers o on o.id = j.daily_offer_id
 where a.direction = 'hin' and j.superseded_at is null
   and public.fahrt_sprache(j.sprache, o.country) <> public.spiel_sprache(o.country);

-- nazivnik: jezik igre = dosadašnji brojač − vožnje drugih jezika; drugi jezici iz njihovih vožnji
delete from public.frage_zaehler_sprache;
insert into public.frage_zaehler_sprache (daily_offer_id, direction, question_id, sprache, n_total)
select z.daily_offer_id, z.direction, z.question_id, public.spiel_sprache(o.country),
       greatest(0, z.n_total - coalesce((select count(*) from t68_ander t
                                          where t.daily_offer_id = z.daily_offer_id and t.direction = z.direction and t.question_id = z.question_id), 0))::integer
  from public.frage_zaehler z
  join public.daily_offers o on o.id = z.daily_offer_id;
insert into public.frage_zaehler_sprache (daily_offer_id, direction, question_id, sprache, n_total)
select daily_offer_id, direction, question_id, l, count(*)::integer from t68_ander group by 1, 2, 3, 4;

-- retci odgovora: dio drugih jezika iz retka jezika igre u redak svog jezika
update public.answer_daily_stats s set n = greatest(0, s.n - x.n)
  from (select daily_offer_id, direction, question_id, canonical, b, count(*) n
          from t68_ander where canonical is not null group by 1, 2, 3, 4, 5) x
 where s.daily_offer_id = x.daily_offer_id and s.direction = x.direction and s.question_id = x.question_id
   and s.canonical = x.canonical and s.sprache = x.b;
update public.answer_daily_stats s set sprache = public.spiel_sprache(o.country)
  from public.daily_offers o
 where o.id = s.daily_offer_id and s.sprache <> public.spiel_sprache(o.country);
insert into public.answer_daily_stats (daily_offer_id, direction, question_id, canonical, sprache, antwort_kod, n, n_total, share, seltenheit, final)
select x.daily_offer_id, x.direction, x.question_id, x.canonical, x.l, x.kod, x.n, 0, 0, null, false
  from (select daily_offer_id, direction, question_id, canonical, l, max(antwort_kod) kod, count(*)::integer n
          from t68_ander where canonical is not null group by 1, 2, 3, 4, 5) x;

-- nazivnik, udio, rijetkost i konačnost za dane s vožnjama drugih jezika (isto kao noćni izračun; prazni retci se brišu)
select public.stats_berechnen(d.daily_offer_id,
         coalesce((r.regeln->>'seltenheit_min_fahrten')::int, 50), coalesce((r.regeln->>'seltenheit_k')::numeric, 100),
         coalesce(ds.final, false))
  from (select distinct t.daily_offer_id, o.country from t68_ander t join public.daily_offers o on o.id = t.daily_offer_id) d
  left join public.daily_summary ds on ds.daily_offer_id = d.daily_offer_id
  left join public.spiel_regeln r on r.spiel = d.country;

drop table t68_ander;

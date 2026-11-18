-- Wie weit? – Sprint 03e: rijetkost iz odgovora igrača, dnevni sažetak, zapis automatskih poslova
-- Pokretanje: Supabase → SQL Editor → zalijepiti cijelu datoteku → Run (jednom, nakon 03a i 03b).
-- Raspored (pg_cron) je posebno: 20261118210100_sprint03e_zeitplan.sql (vidi supabase/README.md, Sprint 03e).
--
-- Odluke Kresimira (17.–18. 11. 2026, A_Doku/AC_Sprint/03_…):
-- - rijetkost je konačna u ponoć; tijekom dana igra boduje sa seltenheit_start (novi priznati odgovor: Flugzeug)
-- - stvarni udjeli vrijede tek od 50 službenih vožnji dana po pitanju i smjeru (Hin/Rück); do tada seltenheit_start
-- - ponoćni preračun automatski u 00:05 (Europe/Berlin); jučerašnji dan se smije mijenjati do kraja današnjeg
-- - agregati u ovom sprintu: samo dnevni sažetak i statistika odgovora (stanice i rute: Sprint 05)
-- Formula i prag su u content/regeln.yaml (seltenheit_k, seltenheit_min_fahrten); ovdje dolaze kao parametri.

-- ───────────────────────── answer_daily_stats: udio svakog odgovora ─────────────────────────
create table public.answer_daily_stats (
  daily_offer_id bigint not null references public.daily_offers (id) on delete cascade,
  direction public.direction not null,
  question_id text not null,
  canonical text not null,
  n integer not null,                       -- službenih vožnji s ovim odgovorom
  n_total integer not null,                 -- službenih vožnji u kojima je bilo ovo pitanje (i prazna polja)
  share numeric(6, 5) not null,             -- n / n_total
  seltenheit numeric(4, 3),                 -- null = premalo vožnji (vrijedi seltenheit_start)
  final boolean not null default false,     -- false = „Stand“ tijekom dana (ne boduje se)
  computed_at timestamptz not null default now(),
  primary key (daily_offer_id, direction, question_id, canonical)
);

-- ───────────────────────── daily_summary: dnevni sažetak ─────────────────────────
create table public.daily_summary (
  daily_offer_id bigint primary key references public.daily_offers (id) on delete cascade,
  journeys integer not null default 0,          -- službene vožnje
  rueck integer not null default 0,             -- od toga s Rückfahrtom
  radar_hin integer not null default 0,
  radar_rueck integer not null default 0,
  meister integer not null default 0,           -- Streckenmeister
  hin_proz_avg numeric(6, 2),
  rueck_proz_avg numeric(6, 2),
  richtungen jsonb not null default '{}',       -- {"von>nach": broj}
  antworten jsonb not null default '{}',        -- {erkannt, leer, offen, anerkannt, falsch}
  final boolean not null default false,
  computed_at timestamptz not null default now()
);

-- ───────────────────────── cron_log: što je automatski posao već napravio ─────────────────────────
-- npr. 'mail:2026-11-18:9' – ista e-poruka se ne šalje dvaput ako se posao pokrene dvaput u istom satu
create table public.cron_log (
  key text primary key,
  data jsonb not null default '{}',
  created_at timestamptz not null default now()
);

-- ───────────────────────── izračun (dan) ─────────────────────────
-- seltenheit = 1 − ln(1 + k·udio) / ln(1 + k), samo ako je n_total ≥ p_min
-- vraća {changed}: je li se ijedna rijetkost promijenila (tada treba preračunati vožnje dana)
create or replace function public.stats_berechnen(p_offer bigint, p_min integer, p_k numeric, p_final boolean)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_alt jsonb;
  v_neu jsonb;
  v_n integer;
begin
  select coalesce(jsonb_object_agg(s.direction || '|' || s.question_id || '|' || s.canonical, s.seltenheit), '{}'::jsonb)
    into v_alt
    from public.answer_daily_stats s
   where s.daily_offer_id = p_offer and s.seltenheit is not null;

  delete from public.answer_daily_stats where daily_offer_id = p_offer;

  insert into public.answer_daily_stats (daily_offer_id, direction, question_id, canonical, n, n_total, share, seltenheit, final)
  with basis as (
    select a.direction, a.question_id, a.canonical
      from public.journey_answers a
      join public.journeys j on j.id = a.journey_id
     where j.daily_offer_id = p_offer
       and j.superseded_at is null
  ),
  ukupno as (
    select b.direction, b.question_id, count(*)::integer as n_total from basis b group by 1, 2
  ),
  po_odgovoru as (
    select b.direction, b.question_id, b.canonical, count(*)::integer as n
      from basis b where b.canonical is not null group by 1, 2, 3
  )
  select p_offer, o.direction, o.question_id, o.canonical, o.n, u.n_total,
         round(o.n::numeric / u.n_total, 5),
         case when u.n_total >= p_min
              then round(greatest(0, least(1, 1 - ln(1 + p_k * o.n::numeric / u.n_total) / ln(1 + p_k))), 3)
         end,
         p_final
    from po_odgovoru o
    join ukupno u on u.direction = o.direction and u.question_id = o.question_id;

  select coalesce(jsonb_object_agg(s.direction || '|' || s.question_id || '|' || s.canonical, s.seltenheit), '{}'::jsonb)
    into v_neu
    from public.answer_daily_stats s
   where s.daily_offer_id = p_offer and s.seltenheit is not null;

  insert into public.daily_summary as d
    (daily_offer_id, journeys, rueck, radar_hin, radar_rueck, meister, hin_proz_avg, rueck_proz_avg, richtungen, antworten, final, computed_at)
  select p_offer,
         count(*)::integer,
         count(*) filter (where j.rueck_result is not null)::integer,
         count(*) filter (where (j.hin_result ->> 'radar')::boolean)::integer,
         count(*) filter (where (j.rueck_result ->> 'radar')::boolean)::integer,
         count(*) filter (where (j.rueck_result ->> 'meister')::boolean)::integer,
         round(avg((j.hin_result ->> 'proz')::numeric), 2),
         round(avg((j.rueck_result ->> 'proz')::numeric), 2),
         coalesce((select jsonb_object_agg(x.r, x.n) from (
           select j2.origin || '>' || j2.destination as r, count(*) as n
             from public.journeys j2
            where j2.daily_offer_id = p_offer and j2.superseded_at is null
            group by 1) x), '{}'::jsonb),
         jsonb_build_object(
           'erkannt', (select count(*) from public.journey_answers a join public.journeys j3 on j3.id = a.journey_id
                        where j3.daily_offer_id = p_offer and j3.superseded_at is null and a.canonical is not null),
           'leer', (select count(*) from public.journey_answers a join public.journeys j3 on j3.id = a.journey_id
                     where j3.daily_offer_id = p_offer and j3.superseded_at is null and a.canonical is null),
           'offen', (select count(*) from public.answer_reviews r where r.daily_offer_id = p_offer and r.status = 'pending'),
           'anerkannt', (select count(*) from public.answer_reviews r where r.daily_offer_id = p_offer and r.status in ('heute', 'dauerhaft', 'alias')),
           'falsch', (select count(*) from public.answer_reviews r where r.daily_offer_id = p_offer and r.status = 'falsch')),
         p_final,
         now()
    from public.journeys j
   where j.daily_offer_id = p_offer and j.superseded_at is null
  on conflict (daily_offer_id) do update set
    journeys = excluded.journeys,
    rueck = excluded.rueck,
    radar_hin = excluded.radar_hin,
    radar_rueck = excluded.radar_rueck,
    meister = excluded.meister,
    hin_proz_avg = excluded.hin_proz_avg,
    rueck_proz_avg = excluded.rueck_proz_avg,
    richtungen = excluded.richtungen,
    antworten = excluded.antworten,
    final = excluded.final,
    computed_at = excluded.computed_at;

  select count(*) into v_n from public.answer_daily_stats where daily_offer_id = p_offer;
  return jsonb_build_object('changed', v_alt is distinct from v_neu, 'odgovora', v_n, 'rijetkosti', (select count(*) from jsonb_object_keys(v_neu)));
end;
$$;

-- sve službene vožnje dana u red za preračun (nakon promjene rijetkosti); samo danas i jučer
create or replace function public.recalc_tag(p_offer bigint, p_reason text)
returns integer
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_n integer;
begin
  insert into public.recalc_jobs (journey_id, reason)
  select j.id, p_reason
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
   where j.daily_offer_id = p_offer
     and j.superseded_at is null
     and o.game_date >= public.game_today() - 1
  on conflict (journey_id, reason) do nothing;
  get diagnostics v_n = row_count;
  return v_n;
end;
$$;

-- ───────────────────────── RLS i prava ─────────────────────────
alter table public.answer_daily_stats enable row level security;
alter table public.daily_summary enable row level security;
alter table public.cron_log enable row level security;
revoke all on public.answer_daily_stats, public.daily_summary, public.cron_log from anon, authenticated;
grant all on public.answer_daily_stats, public.daily_summary, public.cron_log to service_role;
-- javni prikaz (stranica dana, Sprint 04) dolazi kasnije, uz prag anonimnosti

revoke execute on function public.stats_berechnen(bigint, integer, numeric, boolean), public.recalc_tag(bigint, text)
  from public, anon, authenticated;
grant execute on function public.stats_berechnen(bigint, integer, numeric, boolean), public.recalc_tag(bigint, text)
  to service_role;

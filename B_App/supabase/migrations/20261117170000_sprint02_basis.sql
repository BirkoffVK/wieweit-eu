-- Wie weit? – Sprint 02a: identitet, dnevna ponuda i službena vožnja
-- Pokretanje: Supabase → SQL Editor → zalijepiti cijelu datoteku → Run (jednom, na praznom projektu).
--
-- Načela (A_Doku/AC_Sprint/02_…, odluke 17. 11. 2026):
-- - jedan identitet + jedan dan = najviše jedna službena vožnja → jedinstveno ograničenje u bazi
-- - službena je prva DOVRŠENA Hinfahrt: redak u journeys nastaje tek pri dovršetku (atomski insert),
--   nedovršena igra živi samo u pregledniku
-- - popisi odgovora nisu dostupni pregledniku (daily_offer_content čita samo server)
-- - klijent nikad ne piše rezultate: sve upise rade funkcije koje smije zvati samo service_role (Edge Functions)
-- - „Automatically expose new tables“ je isključen → sva prava su ovdje izričito navedena

-- ───────────────────────── tipovi ─────────────────────────
create type public.offer_status as enum ('draft', 'published', 'closed');
create type public.journey_status as enum ('hin_completed', 'completed', 'recalculated');
create type public.direction as enum ('hin', 'rueck');

-- današnji datum igre (svi DACH dani počinju u ponoć po Europe/Berlin)
create or replace function public.game_today()
returns date
language sql
stable
set search_path = ''
as $$ select (now() at time zone 'Europe/Berlin')::date $$;

-- ───────────────────────── profiles ─────────────────────────
-- bez obveznih osobnih podataka; nastaje automatski za svakog korisnika (i anonimnog)
create table public.profiles (
  id uuid primary key references auth.users (id) on delete cascade,
  language text not null default 'de',
  time_zone text not null default 'Europe/Berlin',
  created_at timestamptz not null default now()
);

create or replace function public.handle_new_user()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
begin
  insert into public.profiles (id) values (new.id) on conflict (id) do nothing;
  return new;
end;
$$;

create trigger on_auth_user_created
  after insert on auth.users
  for each row execute function public.handle_new_user();

-- ───────────────────────── daily_offers ─────────────────────────
-- javni dio dana: tri stanice, trase, pitanja BEZ popisa odgovora (public_day)
create table public.daily_offers (
  id bigint generated always as identity primary key,
  country text not null default 'de',
  game_date date not null,
  day_no integer not null,                 -- Tag N iz plana (Tag 1 = 16. 11. 2026)
  time_zone text not null default 'Europe/Berlin',
  stations text[] not null check (cardinality(stations) = 3),
  plan_version text not null,              -- sažetak sadržaja dana (mijenja se kad se sadržaj promijeni)
  rules_version text not null,             -- sažetak regeln.yaml
  status public.offer_status not null default 'draft',
  public_day jsonb not null,
  published_at timestamptz,
  closed_at timestamptz,
  updated_at timestamptz not null default now(),
  unique (country, game_date),
  unique (country, day_no)
);

-- puni dan s odgovorima – samo za server (prepoznavanje i izračun)
create table public.daily_offer_content (
  daily_offer_id bigint primary key references public.daily_offers (id) on delete cascade,
  full_day jsonb not null,
  updated_at timestamptz not null default now()
);

-- ───────────────────────── journeys ─────────────────────────
create table public.journeys (
  id uuid primary key default gen_random_uuid(),
  owner_id uuid not null references public.profiles (id) on delete cascade,
  daily_offer_id bigint not null references public.daily_offers (id),
  origin text not null,
  destination text not null,
  status public.journey_status not null default 'hin_completed',
  hin_started_at timestamptz,
  hin_completed_at timestamptz not null default now(),
  rueck_started_at timestamptz,
  rueck_completed_at timestamptz,
  calc_version integer not null,           -- verzija izračuna (za kasniji preračun)
  hin_result jsonb not null,               -- km2, moeglich, proz, endstation, radar, felder …
  rueck_result jsonb,
  hin_request_id uuid not null unique,     -- idempotencija: ponovljena predaja ne stvara duplikat
  rueck_request_id uuid unique,
  created_at timestamptz not null default now(),
  constraint journeys_one_per_day unique (owner_id, daily_offer_id),
  constraint journeys_route check (origin <> destination)
);
create index journeys_daily_offer_idx on public.journeys (daily_offer_id);

-- potpuni odgovori službene vožnje (potrebni za ponoćni i svaki kasniji preračun)
create table public.journey_answers (
  journey_id uuid not null references public.journeys (id) on delete cascade,
  direction public.direction not null,
  position smallint not null check (position between 1 and 30),
  question_id text not null,
  raw_answer text not null default '',     -- što je igrač upisao
  normalized text not null default '',     -- normalisieren(raw_answer)
  canonical text,                          -- priznati odgovor (name), null = ništa
  answer_index integer,                    -- indeks u popisu u trenutku igre
  recognition text not null,               -- exakt / Schreibweise / Tippfehler … / nichts
  vehicle text,
  km numeric(7, 2) not null default 0,
  attempts jsonb not null default '[]',    -- krivi pokušaji [{text, grund}]
  answered_at timestamptz,
  rules_version text not null,
  primary key (journey_id, direction, position)
);

-- neizmjenjivi trag važnih događaja (ne svaki klik)
create table public.journey_events (
  id bigint generated always as identity primary key,
  journey_id uuid references public.journeys (id) on delete cascade,
  owner_id uuid not null,
  event text not null check (event in ('hin_completed', 'rueck_completed', 'recalculated', 'owner_changed')),
  data jsonb not null default '{}',
  created_at timestamptz not null default now()
);
create index journey_events_journey_idx on public.journey_events (journey_id);

create or replace function public.journey_events_immutable()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
  raise exception 'journey_events se ne mijenjaju';
end;
$$;

-- brisanje ostaje moguće samo kaskadno (brisanje računa); izmjena nikad
create trigger journey_events_no_update
  before update on public.journey_events
  for each row execute function public.journey_events_immutable();

-- ───────────────────────── RLS i prava ─────────────────────────
alter table public.profiles enable row level security;
alter table public.daily_offers enable row level security;
alter table public.daily_offer_content enable row level security;
alter table public.journeys enable row level security;
alter table public.journey_answers enable row level security;
alter table public.journey_events enable row level security;

revoke all on public.profiles, public.daily_offers, public.daily_offer_content,
  public.journeys, public.journey_answers, public.journey_events from anon, authenticated;

grant all on public.profiles, public.daily_offers, public.daily_offer_content,
  public.journeys, public.journey_answers, public.journey_events to service_role;

-- javnost i igrači: objavljeni dani do danas (sutrašnji dan nije vidljiv ni ako je već učitan)
grant select on public.daily_offers to anon, authenticated;
create policy daily_offers_visible on public.daily_offers
  for select to anon, authenticated
  using (status <> 'draft' and game_date <= public.game_today());

-- daily_offer_content: bez prava i bez policyja za klijente → čita samo service_role

-- profil: samo vlastiti; mijenjati se smiju samo jezik i vremenska zona
grant select on public.profiles to authenticated;
grant update (language, time_zone) on public.profiles to authenticated;
create policy profiles_own_select on public.profiles
  for select to authenticated
  using ((select auth.uid()) = id);
create policy profiles_own_update on public.profiles
  for update to authenticated
  using ((select auth.uid()) = id)
  with check ((select auth.uid()) = id);

-- vožnje, odgovori, događaji: samo čitanje vlastitih (anonimni korisnik ima ulogu authenticated)
grant select on public.journeys, public.journey_answers, public.journey_events to authenticated;
create policy journeys_own on public.journeys
  for select to authenticated
  using ((select auth.uid()) = owner_id);
create policy journey_answers_own on public.journey_answers
  for select to authenticated
  using (exists (
    select 1 from public.journeys j
    where j.id = journey_answers.journey_id and j.owner_id = (select auth.uid())
  ));
create policy journey_events_own on public.journey_events
  for select to authenticated
  using ((select auth.uid()) = owner_id);

-- ───────────────────────── serverske funkcije (samo service_role) ─────────────────────────

-- je li datum još „igriv“: danas, ili jučer u prvih 15 minuta nakon ponoći (vožnja započeta prije ponoći)
create or replace function public.game_date_open(p_date date)
returns boolean
language sql
stable
set search_path = ''
as $$
  select p_date = public.game_today()
      or (p_date = public.game_today() - 1
          and (now() at time zone 'Europe/Berlin')::time < time '00:15')
$$;

-- Učitavanje/ažuriranje dana (scripts/supabase-tage.mjs).
-- Dan koji već ima službene vožnje ne smije dobiti drugačiji sadržaj (preračun bi se pokvario), osim uz force.
create or replace function public.upsert_day(p jsonb)
returns bigint
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_country text := coalesce(p ->> 'country', 'de');
  v_date date := (p ->> 'game_date')::date;
  v_status public.offer_status := coalesce(p ->> 'status', 'published')::public.offer_status;
  v_id bigint;
  v_old text;
begin
  select o.id, o.plan_version into v_id, v_old
    from public.daily_offers o
   where o.country = v_country and o.game_date = v_date;

  if v_id is not null
     and v_old is distinct from p ->> 'plan_version'
     and exists (select 1 from public.journeys j where j.daily_offer_id = v_id)
     and not coalesce((p ->> 'force')::boolean, false) then
    raise exception 'Tag % (%) hat schon offizielle Fahrten – Inhalt wird nicht geändert', p ->> 'day_no', v_date;
  end if;

  insert into public.daily_offers as o
    (country, game_date, day_no, stations, plan_version, rules_version, status, public_day, published_at, updated_at)
  values (
    v_country, v_date, (p ->> 'day_no')::integer,
    array(select jsonb_array_elements_text(p -> 'stations')),
    p ->> 'plan_version', p ->> 'rules_version', v_status, p -> 'public_day',
    case when v_status <> 'draft' then now() end, now()
  )
  on conflict (country, game_date) do update set
    day_no = excluded.day_no,
    stations = excluded.stations,
    plan_version = excluded.plan_version,
    rules_version = excluded.rules_version,
    status = excluded.status,
    public_day = excluded.public_day,
    published_at = coalesce(o.published_at, excluded.published_at),
    updated_at = now()
  returning o.id into v_id;

  insert into public.daily_offer_content as c (daily_offer_id, full_day, updated_at)
  values (v_id, p -> 'full_day', now())
  on conflict (daily_offer_id) do update set full_day = excluded.full_day, updated_at = now();

  return v_id;
end;
$$;

-- Dovršetak Hinfahrt – jedna transakcija. Rezultat je već izračunat na serveru (Edge Function)
-- iz sirovih odgovora; ova funkcija samo atomski zauzima mjesto „korisnik + dan“.
-- p: request_id, game_date, origin, destination, started_at, calc_version, rules_version, result, answers[]
-- Vraća {status: official | repeat | other_device, journey}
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
  -- idempotencija: isti zahtjev već obrađen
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
  on conflict (owner_id, daily_offer_id) do nothing
  returning * into v_journey;

  -- drugi uređaj je bio brži: vrati njegovu službenu vožnju
  if v_journey.id is null then
    select * into v_journey from public.journeys where owner_id = p_owner and daily_offer_id = v_offer.id;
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

-- Dovršetak Rückfahrt – samo uz vlastitu službenu Hinfahrt istog dana; idempotentno.
-- Vremensko pravilo (čekanje 4 h / 1 h, start do 23:30) provjerava Edge Function prema regeln.yaml.
-- p: request_id, game_date, started_at, result, rules_version, answers[]
-- Vraća {status: completed | repeat | already_completed, journey}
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

-- serverske funkcije ne smije zvati preglednik
revoke all on function public.upsert_day(jsonb) from public, anon, authenticated;
revoke all on function public.complete_hin(uuid, jsonb) from public, anon, authenticated;
revoke all on function public.complete_rueck(uuid, jsonb) from public, anon, authenticated;
revoke all on function public.handle_new_user() from public, anon, authenticated;
grant execute on function public.upsert_day(jsonb) to service_role;
grant execute on function public.complete_hin(uuid, jsonb) to service_role;
grant execute on function public.complete_rueck(uuid, jsonb) to service_role;

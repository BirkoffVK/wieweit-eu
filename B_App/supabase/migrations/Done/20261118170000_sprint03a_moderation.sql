-- Wie weit? – Sprint 03a: red za pregled odgovora, odluke moderatora, vrijeme upisa, Entdecker
-- Pokretanje: Supabase → SQL Editor → zalijepiti cijelu datoteku → Run (jednom, nakon migracija Sprinta 02).
--
-- Odluke Kresimira (17. i 18. 11. 2026, A_Doku/AC_Sprint/03_…):
-- - svaki neprepoznat upis službene vožnje (krivi pokušaj ili konačni upis polja) ulazi u red,
--   grupiran po danu, pitanju i normaliziranom obliku (jedna odluka rješava sve jednake upise)
-- - akcije: heute (vrijedi samo taj dan) · dauerhaft (ide u YAML; dok ne uđe, vrijedi kao trajno pravilo)
--   · alias (tipfeler/sinonim postojećeg odgovora, trajno) · falsch; zaseban prekidač lustig („Perle des Tages“)
-- - vrijeme svakog upisa se sprema; najstariji upis priznatog NOVOG odgovora (heute/dauerhaft) = Entdecker
-- - priznati pokušaj mijenja vožnju samo ako polje nije bilo pogođeno (field_hit = false);
--   tada polje dobiva prvi priznati pokušaj po vremenu (to radi preračun, Sprint 03b)
-- - naknadno priznanje mijenja rezultat samo do kraja sljedećeg dana; poslije se ništa ne preračunava
-- - admin je zasebna stranica nad istom bazom; prava provjerava baza: uloga admin + prijava s drugim faktorom (aal2)
-- - sve tablice čita samo server; admin samo kroz funkcije admin_* (provjeravaju is_admin)

-- ───────────────────────── tipovi ─────────────────────────
create type public.review_status as enum ('pending', 'heute', 'dauerhaft', 'alias', 'falsch');

-- ───────────────────────── admin ─────────────────────────
-- dodaje se ručno u SQL Editoru, nakon što admin račun postoji (vidi supabase/README.md, Sprint 03a):
--   insert into public.admins (user_id) select id from auth.users where email = '…';
create table public.admins (
  user_id uuid primary key references auth.users (id) on delete cascade,
  note text,
  created_at timestamptz not null default now()
);

-- admin = upisan u admins I prijavljen s drugim faktorom (TOTP) u ovoj sesiji
create or replace function public.is_admin()
returns boolean
language sql
stable
security definer
set search_path = ''
as $$
  select exists (select 1 from public.admins a where a.user_id = (select auth.uid()))
     and coalesce((select auth.jwt()) ->> 'aal', '') = 'aal2'
$$;

-- ───────────────────────── journey_answers: „Meinst du – ja“ ─────────────────────────
-- potrebno za ponovno prepoznavanje pri preračunu (Edge Function ga upisuje od Sprinta 03b)
alter table public.journey_answers add column confirmed boolean not null default false;

-- ───────────────────────── answer_reviews: red za pregled ─────────────────────────
-- jedan redak = jedan dan + jedno pitanje + jedan normalizirani upis (npr. 37× „Kölsch“ = jedan redak)
create table public.answer_reviews (
  id bigint generated always as identity primary key,
  daily_offer_id bigint not null references public.daily_offers (id) on delete cascade,
  question_id text not null,
  normalized text not null,
  sample text not null,                         -- prvi sirovi upis (prikaz moderatoru)
  status public.review_status not null default 'pending',
  canonical text,                               -- heute/dauerhaft: ime novog odgovora; alias: postojeći odgovor
  lustig boolean,                               -- null = nije procijenjeno; true = smije u „Perle des Tages“
  reason text,
  auto boolean not null default false,          -- riješeno automatski iz trajnog pravila (answer_rules)
  decided_by uuid references auth.users (id) on delete set null,
  decided_at timestamptz,
  lustig_at timestamptz,
  first_entered_at timestamptz not null,        -- vrijeme najstarijeg upisa
  created_at timestamptz not null default now(),
  unique (daily_offer_id, question_id, normalized),
  constraint answer_reviews_canonical check (status not in ('heute', 'dauerhaft', 'alias') or canonical is not null)
);
create index answer_reviews_pending_idx on public.answer_reviews (first_entered_at) where status = 'pending';
create index answer_reviews_question_idx on public.answer_reviews (question_id, normalized);

-- ───────────────────────── answer_entries: svaki pojedini upis ─────────────────────────
create table public.answer_entries (
  id bigint generated always as identity primary key,
  review_id bigint not null references public.answer_reviews (id) on delete cascade,
  journey_id uuid not null,
  direction public.direction not null,
  position smallint not null,
  attempt_no smallint not null,                 -- 0 = konačni upis polja, 1, 2 … = krivi pokušaj po redu
  raw_text text not null,
  entered_at timestamptz,                       -- vrijeme upisa (prvenstvo, Entdecker); null = stari zapis bez vremena
  field_hit boolean not null,                   -- polje je na kraju ipak pogođeno → priznanje ne mijenja vožnju
  created_at timestamptz not null default now(),
  unique (journey_id, direction, position, attempt_no),
  foreign key (journey_id, direction, position)
    references public.journey_answers (journey_id, direction, position) on delete cascade
);
create index answer_entries_review_idx on public.answer_entries (review_id);

-- ───────────────────────── answer_rules: trajne odluke ─────────────────────────
-- vrijede i za sljedeća pojavljivanja kategorije (pitanje se vraća nakon 30–60 dana)
-- dauerhaft/alias: server ih priznaje odmah (Sprint 03b), dok Kresimir ne upiše odgovor u YAML (yaml_done_at)
-- falsch: igrač vidi „Schon geprüft – nicht anerkannt.“ (ideja, Sprint 03d)
create table public.answer_rules (
  id bigint generated always as identity primary key,
  question_id text not null,
  normalized text not null,
  kind public.review_status not null check (kind in ('dauerhaft', 'alias', 'falsch')),
  display text not null,                        -- upis igrača iz kojeg je pravilo nastalo
  canonical text,                               -- dauerhaft: ime novog odgovora; alias: postojeći odgovor; falsch: null
  review_id bigint references public.answer_reviews (id) on delete set null,
  yaml_done_at timestamptz,                     -- upisano u YAML (tada pravilo više nije potrebno, ali ne smeta)
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (question_id, normalized),
  constraint answer_rules_canonical check (kind = 'falsch' or canonical is not null)
);

-- ───────────────────────── moderation_events: neizmjenjiv trag odluka ─────────────────────────
create table public.moderation_events (
  id bigint generated always as identity primary key,
  review_id bigint not null references public.answer_reviews (id) on delete cascade,
  actor uuid,                                   -- admin; null = automatski
  action text not null check (action in ('heute', 'dauerhaft', 'alias', 'falsch', 'pending', 'lustig_ja', 'lustig_nein', 'lustig_offen')),
  before jsonb not null,
  after jsonb not null,
  reason text,
  created_at timestamptz not null default now()
);
create index moderation_events_review_idx on public.moderation_events (review_id);

create or replace function public.row_immutable()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
  raise exception '% se ne mijenja', tg_table_name;
end;
$$;

create trigger moderation_events_no_update
  before update on public.moderation_events
  for each row execute function public.row_immutable();

-- ───────────────────────── recalc_jobs: red za preračun ─────────────────────────
-- obrađuje Edge Function (Sprint 03b); ista odluka ne stvara dvostruki posao (unique journey_id + reason)
create table public.recalc_jobs (
  id bigint generated always as identity primary key,
  journey_id uuid not null references public.journeys (id) on delete cascade,
  reason text not null,                         -- 'review:<id>:<event>'
  status text not null default 'queued' check (status in ('queued', 'running', 'done', 'failed', 'skipped')),
  tries smallint not null default 0,
  error text,
  created_at timestamptz not null default now(),
  started_at timestamptz,
  done_at timestamptz,
  unique (journey_id, reason)
);
create index recalc_jobs_queued_idx on public.recalc_jobs (created_at) where status = 'queued';

-- ───────────────────────── vožnje koje odluka smije preračunati ─────────────────────────
-- polje nije pogođeno, vožnja je službena, dan je danas ili jučer (odluka Kresimira 18. 11. 2026)
create or replace function public.recalc_impact(p_review bigint)
returns integer
language sql
stable
security definer
set search_path = ''
as $$
  select count(distinct e.journey_id)::integer
    from public.answer_entries e
    join public.journeys j on j.id = e.journey_id
    join public.daily_offers o on o.id = j.daily_offer_id
   where e.review_id = p_review
     and not e.field_hit
     and j.superseded_at is null
     and o.game_date >= public.game_today() - 1
$$;

create or replace function public.recalc_enqueue(p_review bigint, p_reason text)
returns integer
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_n integer;
begin
  insert into public.recalc_jobs (journey_id, reason)
  select distinct e.journey_id, p_reason
    from public.answer_entries e
    join public.journeys j on j.id = e.journey_id
    join public.daily_offers o on o.id = j.daily_offer_id
   where e.review_id = p_review
     and not e.field_hit
     and j.superseded_at is null
     and o.game_date >= public.game_today() - 1
  on conflict (journey_id, reason) do nothing;
  get diagnostics v_n = row_count;
  return v_n;
end;
$$;

-- ───────────────────────── upisi u red: automatski iz journey_answers ─────────────────────────
-- Svaki novi redak službene vožnje: krivi pokušaji (attempts [{text, grund, norm?, zeit?}]) i neprepoznat
-- konačni upis postaju answer_entries. norm i zeit šalje Edge Function od Sprinta 03b; bez norm se koristi
-- lower(trim) – takvi stari zapisi se grupiraju malo grublje.
create or replace function public.answer_entries_from_answer()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_offer bigint;
  v_done timestamptz;
  v_hit boolean := new.canonical is not null;
  v_review bigint;
  v_status public.review_status;
  v_rule public.answer_rules;
  e record;
begin
  select j.daily_offer_id,
         coalesce(case when new.direction = 'hin' then j.hin_completed_at else j.rueck_completed_at end, now())
    into v_offer, v_done
    from public.journeys j
   where j.id = new.journey_id;

  -- greška ovdje nikad ne smije srušiti spremanje službene vožnje: tada se upis u red preskače (upozorenje u logu)
  begin
  for e in
    select x.no, btrim(x.txt) as txt, x.norm, x.zeit
      from (
        select t.ord::smallint as no,
               t.a ->> 'text' as txt,
               coalesce(nullif(t.a ->> 'norm', ''), lower(btrim(t.a ->> 'text'))) as norm,
               case when t.a ->> 'zeit' ~ '^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}' then (t.a ->> 'zeit')::timestamptz end as zeit
          from jsonb_array_elements(coalesce(new.attempts, '[]'::jsonb)) with ordinality as t(a, ord)
        union all
        -- konačni upis bez pogotka (ako nije isti kao zadnji krivi pokušaj; bez upisa iz Testmodusa)
        select 0::smallint, new.raw_answer, new.normalized, new.answered_at
         where new.canonical is null
           and btrim(new.raw_answer) <> ''
           and new.recognition not like 'Test %'
           and not exists (
             select 1 from jsonb_array_elements(coalesce(new.attempts, '[]'::jsonb)) a
              where lower(btrim(a ->> 'text')) = lower(btrim(new.raw_answer)))
      ) x
     where coalesce(btrim(x.txt), '') <> ''
       and coalesce(x.norm, '') <> ''
  loop
    insert into public.answer_reviews as r (daily_offer_id, question_id, normalized, sample, first_entered_at)
    values (v_offer, new.question_id, e.norm, left(e.txt, 200), coalesce(e.zeit, v_done))
    on conflict (daily_offer_id, question_id, normalized) do update
      set first_entered_at = least(r.first_entered_at, excluded.first_entered_at)
    returning r.id, r.status into v_review, v_status;

    insert into public.answer_entries (review_id, journey_id, direction, position, attempt_no, raw_text, entered_at, field_hit)
    values (v_review, new.journey_id, new.direction, new.position, e.no, left(e.txt, 200), e.zeit, v_hit)
    on conflict (journey_id, direction, position, attempt_no) do nothing;

    -- već postoji trajna odluka za ovaj upis → riješi automatski (i preračunaj ako treba)
    if v_status = 'pending' then
      select * into v_rule from public.answer_rules
       where question_id = new.question_id and normalized = e.norm;
      if found then
        update public.answer_reviews set
          status = v_rule.kind,
          canonical = v_rule.canonical,
          auto = true,
          decided_at = now()
        where id = v_review;
        if v_rule.kind <> 'falsch' and not v_hit then
          insert into public.recalc_jobs (journey_id, reason)
          values (new.journey_id, 'rule:' || v_rule.id)
          on conflict (journey_id, reason) do nothing;
        end if;
      end if;
    end if;
  end loop;
  exception when others then
    raise warning 'answer_entries_from_answer (%, %, %): %', new.journey_id, new.direction, new.position, sqlerrm;
  end;

  return new;
end;
$$;

create trigger journey_answers_to_review
  after insert on public.journey_answers
  for each row execute function public.answer_entries_from_answer();

-- ───────────────────────── Entdecker ─────────────────────────
-- broj novih odgovora (heute/dauerhaft) koje je igrač prvi upisao; računa se uvijek iznova,
-- pa vrijedi i nakon spajanja računa (vožnje prelaze na novog vlasnika)
create or replace function public.entdecker_anzahl(p_owner uuid)
returns integer
language sql
stable
security definer
set search_path = ''
as $$
  select count(*)::integer
    from public.answer_reviews r
    cross join lateral (
      select j.owner_id
        from public.answer_entries e
        join public.journeys j on j.id = e.journey_id
       where e.review_id = r.id
         and j.superseded_at is null
       order by coalesce(e.entered_at, e.created_at), e.id
       limit 1
    ) prvi
   where r.status in ('heute', 'dauerhaft')
     and prvi.owner_id = p_owner
$$;

-- ───────────────────────── admin: red za pregled ─────────────────────────
-- p_status: 'pending' (zadano), 'heute', 'dauerhaft', 'alias', 'falsch' ili null = sve; p_from: od datuma igre
create or replace function public.admin_queue(p_status text default 'pending', p_from date default null, p_limit integer default 200)
returns table (
  id bigint,
  daily_offer_id bigint,
  game_date date,
  question_id text,
  normalized text,
  sample text,
  varianten text[],
  status public.review_status,
  canonical text,
  lustig boolean,
  auto boolean,
  anzahl integer,
  spieler integer,
  preracun integer,
  first_entered_at timestamptz,
  decided_at timestamptz
)
language plpgsql
stable
security definer
set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return query
  select r.id, r.daily_offer_id, o.game_date, r.question_id, r.normalized, r.sample,
         array(select distinct e2.raw_text from public.answer_entries e2 where e2.review_id = r.id limit 5),
         r.status, r.canonical, r.lustig, r.auto,
         s.anzahl, s.spieler, public.recalc_impact(r.id),
         r.first_entered_at, r.decided_at
    from public.answer_reviews r
    join public.daily_offers o on o.id = r.daily_offer_id
    cross join lateral (
      select count(*)::integer as anzahl, count(distinct j.owner_id)::integer as spieler
        from public.answer_entries e
        join public.journeys j on j.id = e.journey_id
       where e.review_id = r.id and j.superseded_at is null
    ) s
   where (p_status is null or r.status = p_status::public.review_status)
     and (p_from is null or o.game_date >= p_from)
   order by s.spieler desc, r.first_entered_at
   limit greatest(1, least(coalesce(p_limit, 200), 1000));
end;
$$;

-- broj otvorenih upisa (ikona Admina, e-poruka u 9/12/15/18 h)
create or replace function public.admin_pending_count()
returns integer
language plpgsql
stable
security definer
set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (select count(*)::integer from public.answer_reviews where status = 'pending');
end;
$$;

-- pitanje uz upis: tekst, granice i postojeći odgovori (za „Alias von …“)
create or replace function public.admin_frage(p_review bigint)
returns jsonb
language plpgsql
stable
security definer
set search_path = ''
as $$
declare
  v_r public.answer_reviews;
  v_day jsonb;
  v_q jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into v_r from public.answer_reviews where id = p_review;
  if not found then raise exception 'Eintrag % nicht gefunden', p_review; end if;
  select c.full_day into v_day from public.daily_offer_content c where c.daily_offer_id = v_r.daily_offer_id;

  select s.q into v_q
    from (
      select value as q from jsonb_array_elements(coalesce(v_day -> 'hin', '[]'::jsonb))
      union all
      select value from jsonb_array_elements(coalesce(v_day -> 'rueck', '[]'::jsonb))
      union all
      select value from jsonb_each(coalesce(v_day -> 'routenfragen', '{}'::jsonb))
    ) s
   where s.q ->> 'id' = v_r.question_id
   limit 1;

  return jsonb_build_object(
    'id', v_r.question_id,
    'frage', v_q ->> 'frage',
    'grenzen', v_q ->> 'grenzen',
    'typ', v_q ->> 'typ',
    'antworten', (select coalesce(jsonb_agg(a ->> 'n' order by a ->> 'n'), '[]'::jsonb)
                    from jsonb_array_elements(coalesce(v_q -> 'antworten', '[]'::jsonb)) a),
    'regeln', (select coalesce(jsonb_agg(jsonb_build_object('upis', ru.display, 'art', ru.kind, 'antwort', ru.canonical)
                                         order by ru.created_at), '[]'::jsonb)
                 from public.answer_rules ru where ru.question_id = v_r.question_id)
  );
end;
$$;

-- ───────────────────────── admin: odluka ─────────────────────────
-- p_action: heute | dauerhaft | alias | falsch | pending (poništi odluku)
-- p_canonical: heute/dauerhaft – ime odgovora (zadano: upis igrača); alias – postojeći odgovor (obvezno)
-- Vraća {review, preracun}: broj vožnji stavljenih u red za preračun.
create or replace function public.admin_decide(p_review bigint, p_action text, p_canonical text default null, p_reason text default null)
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
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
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
    decided_by = case when v_status = 'pending' then null else (select auth.uid()) end,
    decided_at = case when v_status = 'pending' then null else now() end
  where id = p_review
  returning * into v_new;

  -- trajno pravilo: dauerhaft, alias i falsch vrijede i za sljedeća pojavljivanja kategorije
  if v_status in ('dauerhaft', 'alias', 'falsch') then
    insert into public.answer_rules as ru (question_id, normalized, kind, display, canonical, review_id)
    values (v_new.question_id, v_new.normalized, v_status, v_old.sample, v_new.canonical, v_new.id)
    on conflict (question_id, normalized) do update set
      kind = excluded.kind,
      display = excluded.display,
      canonical = excluded.canonical,
      review_id = excluded.review_id,
      yaml_done_at = null,
      updated_at = now();
  else
    -- heute ili poništeno: trajno pravilo iz ove odluke više ne vrijedi
    delete from public.answer_rules where review_id = v_new.id;
  end if;

  insert into public.moderation_events (review_id, actor, action, before, after, reason)
  values (p_review, (select auth.uid()), p_action, to_jsonb(v_old), to_jsonb(v_new), p_reason)
  returning id into v_event;

  if v_old.status is distinct from v_new.status or v_old.canonical is distinct from v_new.canonical then
    v_jobs := public.recalc_enqueue(p_review, 'review:' || p_review || ':' || v_event);
  end if;

  return jsonb_build_object('review', to_jsonb(v_new), 'preracun', v_jobs);
end;
$$;

-- „Lustig – darf öffentlich“: true = kandidat za „Perle des Tages“, false = ne, null = još nije procijenjeno
create or replace function public.admin_lustig(p_review bigint, p_lustig boolean, p_reason text default null)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_old public.answer_reviews;
  v_new public.answer_reviews;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into v_old from public.answer_reviews where id = p_review for update;
  if not found then raise exception 'Eintrag % nicht gefunden', p_review; end if;

  update public.answer_reviews set
    lustig = p_lustig,
    lustig_at = case when p_lustig is null then null else now() end
  where id = p_review
  returning * into v_new;

  insert into public.moderation_events (review_id, actor, action, before, after, reason)
  values (p_review, (select auth.uid()),
          case when p_lustig then 'lustig_ja' when not p_lustig then 'lustig_nein' else 'lustig_offen' end,
          to_jsonb(v_old), to_jsonb(v_new), p_reason);

  return to_jsonb(v_new);
end;
$$;

-- ───────────────────────── RLS i prava ─────────────────────────
alter table public.admins enable row level security;
alter table public.answer_reviews enable row level security;
alter table public.answer_entries enable row level security;
alter table public.answer_rules enable row level security;
alter table public.moderation_events enable row level security;
alter table public.recalc_jobs enable row level security;

revoke all on public.admins, public.answer_reviews, public.answer_entries, public.answer_rules,
  public.moderation_events, public.recalc_jobs from anon, authenticated;
grant all on public.admins, public.answer_reviews, public.answer_entries, public.answer_rules,
  public.moderation_events, public.recalc_jobs to service_role;
-- bez policyja za klijente: igrači ne vide tuđe upise; admin čita samo kroz funkcije admin_*

-- serverske funkcije: samo service_role
-- (uključujući funkcije iz Sprinta 02 – Supabase ih inače može izložiti svim ulogama preko /rpc)
revoke execute on function public.upsert_day(jsonb), public.complete_hin(uuid, jsonb), public.complete_rueck(uuid, jsonb),
  public.merge_accounts(uuid, uuid), public.neue_fahrgast_nr(),
  public.recalc_impact(bigint), public.recalc_enqueue(bigint, text), public.entdecker_anzahl(uuid),
  public.answer_entries_from_answer(), public.row_immutable()
  from public, anon, authenticated;
grant execute on function public.upsert_day(jsonb), public.complete_hin(uuid, jsonb), public.complete_rueck(uuid, jsonb),
  public.merge_accounts(uuid, uuid), public.neue_fahrgast_nr(),
  public.recalc_impact(bigint), public.recalc_enqueue(bigint, text), public.entdecker_anzahl(uuid)
  to service_role;

-- admin funkcije: samo prijavljeni korisnik; same provjeravaju is_admin() (uloga + aal2)
revoke execute on function public.is_admin(), public.admin_queue(text, date, integer), public.admin_pending_count(),
  public.admin_frage(bigint), public.admin_decide(bigint, text, text, text), public.admin_lustig(bigint, boolean, text)
  from public, anon;
grant execute on function public.is_admin(), public.admin_queue(text, date, integer), public.admin_pending_count(),
  public.admin_frage(bigint), public.admin_decide(bigint, text, text, text), public.admin_lustig(bigint, boolean, text)
  to authenticated, service_role;

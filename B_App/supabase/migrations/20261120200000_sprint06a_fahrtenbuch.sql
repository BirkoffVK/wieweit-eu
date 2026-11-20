-- Sprint 06a – Fahrtenbuch: prava pristupa (entitlements) i zaključavanje starije osobne arhive NA SERVERU.
-- Odluke Kresimira 20. 11. 2026 (A_Doku/AC_Sprint/06_Sprint_Meine_Fahrtenbuch_Pretplata.md):
--   - najprije bez naplate (06a); naplata (Paddle) kasnije kao 06b – pravo se za test upisuje ručno (SQL dolje)
--   - današnja i jučerašnja službena vožnja: detalji besplatno; starije: pravo `fahrtenbuch_archive`
--   - pregled vožnji (datum, relacija, rezultat) i bilanca ostaju besplatni; zaključani su detalji
--     (odgovori po pitanju, vozila, km po pitanju) – journey_answers i akcija `fahrt` Edge funkcije
--   - DSGVO izvoz uvijek sadrži sve vlastite podatke (daten_export), bez obzira na pravo
-- Idempotentno (smije se pokrenuti više puta).

-- ───────────────────────── prava pristupa ─────────────────────────
create table if not exists public.entitlements (
  id bigint generated always as identity primary key,
  user_id uuid not null references public.profiles (id) on delete cascade,
  entitlement_key text not null check (entitlement_key in ('fahrtenbuch_archive')),
  status text not null default 'active' check (status in ('active', 'grace', 'past_due', 'expired', 'refunded')),
  starts_at timestamptz not null default now(),
  ends_at timestamptz,                         -- null = bez kraja (promo / podrška / test)
  source text not null check (source in ('abo', 'promo', 'support', 'test')),
  external_customer_id text,                   -- 06b: ID kupca kod pružatelja naplate (samo gdje je nužno)
  external_subscription_id text,               -- 06b: ID pretplate
  last_webhook_at timestamptz,                 -- 06b: zadnja potvrda webhooka
  note text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists entitlements_user_idx on public.entitlements (user_id, entitlement_key);

alter table public.entitlements enable row level security;
revoke all on public.entitlements from anon, authenticated;
grant select on public.entitlements to authenticated;
grant all on public.entitlements to service_role;   -- Edge funkcije (popravak 20. 11.)
grant usage, select on sequence public.entitlements_id_seq to service_role;
drop policy if exists entitlements_own on public.entitlements;
create policy entitlements_own on public.entitlements
  for select to authenticated
  using ((select auth.uid()) = user_id);

-- ima li korisnik trenutno pravo (active/grace, unutar razdoblja)
create or replace function public.hat_recht(p_user uuid, p_key text)
returns boolean
language sql stable security definer set search_path = public
as $$
  select exists (
    select 1 from public.entitlements e
    where e.user_id = p_user and e.entitlement_key = p_key
      and e.status in ('active', 'grace')
      and e.starts_at <= now() and (e.ends_at is null or e.ends_at > now())
  );
$$;
revoke all on function public.hat_recht(uuid, text) from public, anon, authenticated;
grant execute on function public.hat_recht(uuid, text) to service_role;

-- vremensko pravilo: službeni datum igre danas ili jučer (Europe/Berlin, game_today) = otvoreno, starije = pravo
create or replace function public.archiv_offen(p_user uuid, p_datum date)
returns boolean
language sql stable security definer set search_path = public
as $$
  select p_datum >= public.game_today() - 1 or public.hat_recht(p_user, 'fahrtenbuch_archive');
$$;
revoke all on function public.archiv_offen(uuid, date) from public, anon;
grant execute on function public.archiv_offen(uuid, date) to authenticated, service_role;

-- igra: ima li prijavljeni igrač arhivu (samo prikaz – server ionako provjerava)
create or replace function public.mein_archiv()
returns boolean
language sql stable security definer set search_path = public
as $$
  select public.hat_recht((select auth.uid()), 'fahrtenbuch_archive');
$$;
revoke all on function public.mein_archiv() from public, anon;
grant execute on function public.mein_archiv() to authenticated;

-- ───────────────────────── zaključavanje detalja starijih vožnji ─────────────────────────
-- odgovori po pitanju: vlastiti, i samo za otvorene datume (danas, jučer) ili s pravom
drop policy if exists journey_answers_own on public.journey_answers;
create policy journey_answers_own on public.journey_answers
  for select to authenticated
  using (exists (
    select 1 from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
    where j.id = journey_answers.journey_id
      and j.owner_id = (select auth.uid())
      and public.archiv_offen(j.owner_id, o.game_date)
  ));

-- događaji (preračun sadrži detalje): isto pravilo; događaji bez vožnje ostaju vidljivi
drop policy if exists journey_events_own on public.journey_events;
create policy journey_events_own on public.journey_events
  for select to authenticated
  using (
    (select auth.uid()) = owner_id
    and (
      journey_id is null
      or exists (
        select 1 from public.journeys j
        join public.daily_offers o on o.id = j.daily_offer_id
        where j.id = journey_events.journey_id and public.archiv_offen(j.owner_id, o.game_date)
      )
    )
  );

-- ───────────────────────── DSGVO izvoz (uvijek sve vlastito) ─────────────────────────
create or replace function public.daten_export()
returns jsonb
language sql stable security definer set search_path = public
as $$
  select jsonb_build_object(
    'antworten', coalesce((
      select jsonb_agg(to_jsonb(a) order by a.journey_id, a.direction, a.position)
      from public.journey_answers a join public.journeys j on j.id = a.journey_id
      where j.owner_id = (select auth.uid())
    ), '[]'::jsonb),
    'ereignisse', coalesce((
      select jsonb_agg(to_jsonb(e) order by e.created_at)
      from public.journey_events e where e.owner_id = (select auth.uid())
    ), '[]'::jsonb),
    'rechte', coalesce((
      select jsonb_agg(to_jsonb(r) order by r.created_at)
      from public.entitlements r where r.user_id = (select auth.uid())
    ), '[]'::jsonb)
  );
$$;
revoke all on function public.daten_export() from public, anon;
grant execute on function public.daten_export() to authenticated;

-- ───────────────────────── spajanje računa: pravo ide s vožnjama ─────────────────────────
-- (anonimni uređaj → račun s e-poštom; merge_accounts iz Sprinta 02 ostaje nepromijenjen)
create or replace function public.entitlements_merge(p_alt uuid, p_neu uuid)
returns integer
language sql security definer set search_path = public
as $$
  with u as (update public.entitlements set user_id = p_neu, updated_at = now() where user_id = p_alt returning 1)
  select count(*)::integer from u;
$$;
revoke all on function public.entitlements_merge(uuid, uuid) from public, anon, authenticated;
grant execute on function public.entitlements_merge(uuid, uuid) to service_role;

-- ───────────────────────── za test (Kresimir, SQL Editor) ─────────────────────────
-- pravo za svog Fahrgasta (broj vidiš u igri: 👤 Fahrgast):
--   insert into public.entitlements (user_id, entitlement_key, source, note)
--   select id, 'fahrtenbuch_archive', 'test', 'Test Kresimir' from public.profiles where fahrgast_nr = <broj>;
-- ukinuti:
--   update public.entitlements set status = 'expired', ends_at = now(), updated_at = now()
--   where user_id = (select id from public.profiles where fahrgast_nr = <broj>);

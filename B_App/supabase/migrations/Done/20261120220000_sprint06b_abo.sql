-- Sprint 06b – Wie weit? Abo (Paddle), proba 14 dana, Regio prema pretplati.
-- Odluke Kresimira 20. 11. 2026 (A_Doku/AC_Sprint/06_Sprint_Meine_Fahrtenbuch_Pretplata.md, odjeljak 06b):
--   - Abo 3,99 €/mj ili 29,99 €/god (Paddle, Merchant of Record); prijava e-poštom prije kupnje; otkaz jednim klikom
--   - proba 14 dana bez kartice, jednom po računu; u probi samo 1 Regio liga po izboru, ali NE domaća
--     (domaća = Regio liga savezne zemlje iz Fahrgast → Heimat); kreiranje lige i dvoboji uključeni (kad budu postojali)
--   - Regio lige samo s pretplatom (ili probom za izabranu ligu); glavna igra besplatna
--   - Fahrtenbuch (detalji starijih dana) s pretplatom ili probom (prijedlog Claude: proba = sve osim ograničenja Regia)
-- Pokretanje: Supabase → SQL Editor → zalijepiti cijelu datoteku → Run (nakon 06a i 10b). Idempotentno.

-- ───────────────────────── Regio: savezne zemlje regije (za domaću ligu) ─────────────────────────
-- isto kao laender u content/spiele.yaml
alter table public.spiele add column if not exists laender text[] not null default '{}';
update public.spiele set laender = '{SH,HH,HB,NI}'       where id = 'de-regio-nord';
update public.spiele set laender = '{BE,BB,MV,SN,ST,TH}' where id = 'de-regio-ost';
update public.spiele set laender = '{NW,RP,SL}'          where id = 'de-regio-west';
update public.spiele set laender = '{BW,HE}'             where id = 'de-regio-suedwest';
update public.spiele set laender = '{BY}'                where id = 'de-regio-bayern';

-- ───────────────────────── prava: abo i proba ─────────────────────────
-- fahrtenbuch_archive (06a) ostaje za test/podršku (samo Fahrtenbuch); abo = sve; probe = 14 dana, jedna Regio liga
alter table public.entitlements drop constraint if exists entitlements_entitlement_key_check;
alter table public.entitlements add constraint entitlements_entitlement_key_check
  check (entitlement_key in ('fahrtenbuch_archive', 'abo', 'probe'));
alter table public.entitlements add column if not exists regio text references public.spiele (id);  -- probe: izabrana liga
alter table public.entitlements add column if not exists plan text check (plan in ('monat', 'jahr')); -- abo: razdoblje
alter table public.entitlements add column if not exists cancel_at timestamptz;   -- abo otkazan: vrijedi do (Gekündigt zum)
alter table public.entitlements add column if not exists erinnert_at timestamptz; -- probe: e-mail 3 dana prije kraja poslan
-- jedna pretplata kod Paddlea = jedan redak; proba jednom po računu
create unique index if not exists entitlements_sub_uidx on public.entitlements (external_subscription_id)
  where external_subscription_id is not null;
create unique index if not exists entitlements_probe_uidx on public.entitlements (user_id) where entitlement_key = 'probe';

-- trenutno važeća prava korisnika (active/grace, unutar razdoblja)
create or replace function public.rechte_aktiv(p_user uuid)
returns setof public.entitlements
language sql stable security definer set search_path = public
as $$
  select * from public.entitlements e
  where e.user_id = p_user and e.status in ('active', 'grace')
    and e.starts_at <= now() and (e.ends_at is null or e.ends_at > now());
$$;
revoke all on function public.rechte_aktiv(uuid) from public, anon, authenticated;
grant execute on function public.rechte_aktiv(uuid) to service_role;

-- jedno mjesto za pitanje „smije li?“:
--   'fahrtenbuch'      – detalji starijih vožnji
--   'spiel' + p_spiel  – igranje izdanja igre (glavna igra uvijek; premium/Regio: abo ili proba za tu ligu)
--   'premium'          – funkcije pretplate (kreiranje lige, pozivnice, dvoboji – kasniji sprintovi)
create or replace function public.recht(p_user uuid, p_was text, p_spiel text default null)
returns boolean
language sql stable security definer set search_path = public
as $$
  select case p_was
    when 'fahrtenbuch' then exists (
      select 1 from public.rechte_aktiv(p_user) r where r.entitlement_key in ('abo', 'probe', 'fahrtenbuch_archive'))
    when 'spiel' then
      not exists (select 1 from public.spiele s where s.id = coalesce(p_spiel, 'de') and s.premium)
      or exists (
        select 1 from public.rechte_aktiv(p_user) r
        where r.entitlement_key = 'abo' or (r.entitlement_key = 'probe' and r.regio = p_spiel))
    when 'premium' then exists (
      select 1 from public.rechte_aktiv(p_user) r where r.entitlement_key in ('abo', 'probe'))
    else false
  end;
$$;
revoke all on function public.recht(uuid, text, text) from public, anon, authenticated;
grant execute on function public.recht(uuid, text, text) to service_role;

-- 06a pravila sada preko recht(): Fahrtenbuch otvaraju abo, proba i staro test-pravo
create or replace function public.archiv_offen(p_user uuid, p_datum date)
returns boolean
language sql stable security definer set search_path = public
as $$
  select p_datum >= public.game_today() - 1 or public.recht(p_user, 'fahrtenbuch');
$$;
revoke all on function public.archiv_offen(uuid, date) from public, anon;
grant execute on function public.archiv_offen(uuid, date) to authenticated, service_role;

create or replace function public.mein_archiv()
returns boolean
language sql stable security definer set search_path = public
as $$
  select public.recht((select auth.uid()), 'fahrtenbuch');
$$;
revoke all on function public.mein_archiv() from public, anon;
grant execute on function public.mein_archiv() to authenticated;

-- domaća Regio liga iz Heimat (DE|BW → de-regio-suedwest); AT/CH i bez Heimat → null
create or replace function public.heimat_regio(p_user uuid)
returns text
language sql stable security definer set search_path = public
as $$
  select s.id from public.profiles p join public.spiele s
    on s.art = 'regio' and split_part(p.heimat_region, '|', 1) = 'DE' and split_part(p.heimat_region, '|', 2) = any (s.laender)
  where p.id = p_user
  limit 1;
$$;
revoke all on function public.heimat_regio(uuid) from public, anon, authenticated;
grant execute on function public.heimat_regio(uuid) to service_role;

-- stanje pretplate za igru (prikaz; server i RLS ionako provjeravaju sami)
create or replace function public.mein_status()
returns jsonb
language sql stable security definer set search_path = public
as $$
  with u as (select (select auth.uid()) as id),
  konto as (
    select coalesce(not au.is_anonymous and au.email is not null, false) as angemeldet
    from u left join auth.users au on au.id = u.id
  ),
  abo as (
    select e.* from public.entitlements e, u
    where e.user_id = u.id and e.entitlement_key = 'abo'
    order by (e.status in ('active', 'grace') and (e.ends_at is null or e.ends_at > now())) desc, e.updated_at desc
    limit 1
  ),
  probe as (select e.* from public.entitlements e, u where e.user_id = u.id and e.entitlement_key = 'probe' limit 1),
  premium as (select s.id from public.spiele s where s.premium order by s.reihenfolge)
  select jsonb_build_object(
    'angemeldet', (select angemeldet from konto),
    'abo', (select jsonb_build_object(
              'status', a.status, 'plan', a.plan, 'bis', a.ends_at, 'gekuendigt_zum', a.cancel_at,
              'aktiv', a.status in ('active', 'grace') and (a.ends_at is null or a.ends_at > now()),
              'quelle', a.source)
            from abo a),
    'probe', (select jsonb_build_object(
                'regio', p.regio, 'seit', p.starts_at, 'bis', p.ends_at,
                'aktiv', p.status in ('active', 'grace') and (p.ends_at is null or p.ends_at > now()))
              from probe p),
    'probe_moeglich', (select angemeldet from konto)
                      and not exists (select 1 from probe)
                      and not public.recht((select id from u), 'premium'),
    'heimat', (select heimat_region from public.profiles, u where profiles.id = u.id),
    'heimat_regio', public.heimat_regio((select id from u)),
    'fahrtenbuch', public.recht((select id from u), 'fahrtenbuch'),
    'premium', public.recht((select id from u), 'premium'),
    'spiele', coalesce((select jsonb_agg(p.id) from premium p
                        where public.recht((select id from u), 'spiel', p.id)), '[]'::jsonb)
  );
$$;
revoke all on function public.mein_status() from public, anon;
grant execute on function public.mein_status() to authenticated;

-- proba: 14 dana, jednom po računu, samo s e-poštom, jedna Regio liga koja nije domaća
create or replace function public.probe_starten(p_regio text)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_heimat text;
  v_ok boolean;
begin
  select coalesce(not au.is_anonymous and au.email is not null, false) into v_ok from auth.users au where au.id = v_uid;
  if not coalesce(v_ok, false) then
    raise exception 'Für die Probe brauchst du ein Konto mit E-Mail.' using errcode = 'P0001';
  end if;
  if exists (select 1 from public.entitlements where user_id = v_uid and entitlement_key = 'probe') then
    raise exception 'Die Probe hast du schon genutzt.' using errcode = 'P0001';
  end if;
  if public.recht(v_uid, 'premium') then
    raise exception 'Du hast schon ein Abo.' using errcode = 'P0001';
  end if;
  if not exists (select 1 from public.spiele where id = p_regio and art = 'regio') then
    raise exception 'Diese Regio-Liga gibt es nicht.' using errcode = 'P0001';
  end if;
  if (select heimat_region from public.profiles where id = v_uid) is null then
    raise exception 'Bitte trage zuerst deine Heimat ein (Fahrgast → Heimat).' using errcode = 'P0001';
  end if;
  v_heimat := public.heimat_regio(v_uid);
  if v_heimat = p_regio then
    raise exception 'Deine Heimat-Liga gibt es mit dem Abo – wähle für die Probe eine andere Regio-Liga.' using errcode = 'P0001';
  end if;
  insert into public.entitlements (user_id, entitlement_key, status, starts_at, ends_at, source, regio, note)
  values (v_uid, 'probe', 'active', now(), now() + interval '14 days', 'promo', p_regio, 'Probe 14 Tage');
  return public.mein_status();
exception when unique_violation then
  raise exception 'Die Probe hast du schon genutzt.' using errcode = 'P0001';
end;
$$;
revoke all on function public.probe_starten(text) from public, anon;
grant execute on function public.probe_starten(text) to authenticated;

-- ───────────────────────── Paddle webhook: događaji (idempotentno, redoslijed) ─────────────────────────
-- Edge funkcija `paddle` provjerava potpis i zove paddle_ereignis(događaj). Svaki događaj se sprema jednom (event_id);
-- stariji događaj od već primijenjenog (occurred_at) se ne primjenjuje.
create table if not exists public.paddle_events (
  event_id text primary key,
  event_type text not null,
  occurred_at timestamptz not null,
  subscription_id text,
  payload jsonb not null,
  ergebnis text,
  received_at timestamptz not null default now()
);
alter table public.paddle_events enable row level security;  -- bez politika: samo service_role
revoke all on public.paddle_events from anon, authenticated;
grant all on public.paddle_events to service_role;   -- Edge funkcije (popravak 20. 11.)

create or replace function public.paddle_ereignis(p jsonb)
returns text
language plpgsql security definer set search_path = public
as $$
declare
  v_typ text := p->>'event_type';
  v_zeit timestamptz := (p->>'occurred_at')::timestamptz;
  d jsonb := p->'data';
  v_sub text := d->>'id';
  v_uid uuid;
  v_roh text := d->'custom_data'->>'user_id';
  v_alt public.entitlements;
  v_status text;
  v_bis timestamptz;
  v_cancel timestamptz;
  v_plan text;
  v_erg text;
begin
  insert into public.paddle_events (event_id, event_type, occurred_at, subscription_id, payload)
  values (p->>'event_id', v_typ, v_zeit, case when v_typ like 'subscription.%' then v_sub end, p)
  on conflict (event_id) do nothing;
  if not found then return 'doppelt'; end if;

  if v_typ not like 'subscription.%' then
    v_erg := 'ignoriert';
  else
    select * into v_alt from public.entitlements where external_subscription_id = v_sub;
    if v_roh ~* '^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$' then v_uid := v_roh::uuid; end if;
    v_uid := coalesce(v_alt.user_id, v_uid);
    if v_uid is null or not exists (select 1 from public.profiles where id = v_uid) then
      v_erg := 'ohne_nutzer';                      -- ručno provjeriti (paddle_events)
    elsif v_alt.id is not null and v_alt.last_webhook_at is not null and v_alt.last_webhook_at > v_zeit then
      v_erg := 'veraltet';                         -- noviji događaj već primijenjen (isto vrijeme se primjenjuje)
    else
      v_status := case d->>'status'
        when 'active' then 'active' when 'trialing' then 'active'
        when 'past_due' then 'grace'               -- Paddle još pokušava naplatu: pristup ostaje
        else 'expired' end;                        -- paused, canceled
      -- 3 dana zaštite nakon kraja razdoblja, da kasni webhook obnove ne zaključa igrača
      v_bis := case when v_status in ('active', 'grace')
        then coalesce((d->'current_billing_period'->>'ends_at')::timestamptz, v_zeit) + interval '3 days'
        else coalesce((d->>'canceled_at')::timestamptz, v_zeit) end;
      v_cancel := case when d->'scheduled_change'->>'action' = 'cancel'
        then (d->'scheduled_change'->>'effective_at')::timestamptz end;
      v_plan := case d->'billing_cycle'->>'interval' when 'year' then 'jahr' when 'month' then 'monat' end;
      if v_alt.id is null then
        insert into public.entitlements (user_id, entitlement_key, status, starts_at, ends_at, source,
          external_customer_id, external_subscription_id, last_webhook_at, plan, cancel_at, note)
        values (v_uid, 'abo', v_status,
          coalesce((d->>'started_at')::timestamptz, (d->'current_billing_period'->>'starts_at')::timestamptz, v_zeit),
          v_bis, 'abo', d->>'customer_id', v_sub, v_zeit, v_plan, v_cancel, 'Paddle');
      else
        update public.entitlements set status = v_status, ends_at = v_bis, cancel_at = v_cancel,
          plan = coalesce(v_plan, plan), external_customer_id = coalesce(d->>'customer_id', external_customer_id),
          last_webhook_at = v_zeit, updated_at = now()
        where id = v_alt.id;
      end if;
      -- kupnja usred probe: proba završava (odluka 20. 11. 2026)
      if v_status = 'active' then
        update public.entitlements set status = 'expired', ends_at = least(ends_at, now()), updated_at = now()
        where user_id = v_uid and entitlement_key = 'probe' and status = 'active' and ends_at > now();
      end if;
      v_erg := 'ok';
    end if;
  end if;
  update public.paddle_events set ergebnis = v_erg where event_id = p->>'event_id';
  return v_erg;
end;
$$;
revoke all on function public.paddle_ereignis(jsonb) from public, anon, authenticated;
grant execute on function public.paddle_ereignis(jsonb) to service_role;

-- ───────────────────────── spajanje računa (06a) – proba se ne smije udvostručiti ─────────────────────────
create or replace function public.entitlements_merge(p_alt uuid, p_neu uuid)
returns integer
language sql security definer set search_path = public
as $$
  with u as (
    update public.entitlements e set user_id = p_neu, updated_at = now()
    where e.user_id = p_alt
      and not (e.entitlement_key = 'probe'
               and exists (select 1 from public.entitlements n where n.user_id = p_neu and n.entitlement_key = 'probe'))
    returning 1)
  select count(*)::integer from u;
$$;
revoke all on function public.entitlements_merge(uuid, uuid) from public, anon, authenticated;
grant execute on function public.entitlements_merge(uuid, uuid) to service_role;

-- ───────────────────────── za test (Kresimir, SQL Editor) ─────────────────────────
-- abo bez Paddlea (sve otključano) za svog Fahrgasta:
--   insert into public.entitlements (user_id, entitlement_key, source, note)
--   select id, 'abo', 'test', 'Test Kresimir' from public.profiles where fahrgast_nr = '<broj>';
-- probu ponovno omogućiti (testni račun):
--   update public.entitlements set entitlement_key = 'fahrtenbuch_archive', status = 'expired', ends_at = now(),
--     note = 'Probe zurückgesetzt (Test)'
--   where entitlement_key = 'probe' and user_id = (select id from public.profiles where fahrgast_nr = '<broj>');
-- kraj probe odmah (test podsjetnika / zaključavanja):
--   update public.entitlements set ends_at = now() + interval '2 days 12 hours', erinnert_at = null
--   where entitlement_key = 'probe' and user_id = (select id from public.profiles where fahrgast_nr = '<broj>');
-- Paddle događaji (zadnjih 20):
--   select event_type, occurred_at, subscription_id, ergebnis from public.paddle_events order by received_at desc limit 20;

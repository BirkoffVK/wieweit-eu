-- Sprint 104-01/02 (23. 12. 2026): Family Abo – do 4 računa, 2 × Solo (odluke 28. 11. i 23. 12. 2026, A_Doku/AC_Sprint/Sprint-104).
-- Obiteljska pretplata platitelja je obično pravo `abo` (Paddle webhook, note 'Paddle Family'); rechte_aktiv ga daje i članovima,
-- pa postojeće provjere (recht abo / premium / fahrtenbuch, mjesečni Fahrscheini) rade bez izmjene. Svatko svoje (Fahrscheini, napredak, lige).
begin;

create table if not exists public.familien (
  id uuid primary key default gen_random_uuid(),
  platitelj uuid references public.profiles(id) on delete set null, -- obitelj postoji i bez platitelja (preuzimanje plaćanja)
  kod text not null unique,
  pretplata bigint references public.entitlements(id) on delete set null,
  angelegt timestamptz not null default now()
);
create table if not exists public.familie_clanovi (
  nr bigint generated always as identity unique, -- za uklanjanje u igri (UUID se nikad ne pokazuje)
  familie uuid not null references public.familien(id) on delete cascade,
  user_id uuid not null unique references public.profiles(id) on delete cascade, -- igrač u najviše jednoj obitelji
  seit timestamptz not null default now(),
  primary key (familie, user_id)
);
alter table public.familien enable row level security;
alter table public.familie_clanovi enable row level security;
revoke all on public.familien, public.familie_clanovi from public, anon, authenticated;

insert into public.fahrschein_einstellungen (schluessel, wert, hinweis) values
  ('paddle_family_preis_monat', '', 'Paddle price ID Family mjesečno (pri_…) = 2 × Solo; prazno = Family se ne prodaje'),
  ('paddle_family_preis_jahr', '', 'Paddle price ID Family godišnje (pri_…) = 2 × Solo; prazno = Family se ne prodaje')
on conflict (schluessel) do nothing;

create or replace function public.familie_kod_novi()
 returns text language sql volatile set search_path to 'public'
as $$ select upper(substr(md5(gen_random_uuid()::text), 1, 8)) $$;

-- pretplata obitelji aktivna?
create or replace function public.familie_aktivna(p_familie uuid)
 returns boolean language sql stable security definer set search_path to 'public'
as $$
  select exists (select 1 from public.familien f join public.entitlements e on e.id = f.pretplata
                  where f.id = p_familie and e.status in ('active', 'grace') and (e.ends_at is null or e.ends_at > now()));
$$;

-- webhook (paddle_ereignis): nova Family pretplata → nova obitelj ili preuzimanje plaćanja postojeće (custom_data.familie_id)
create or replace function public.familie_pretplata(p_user uuid, p_entitlement bigint, p_familie text)
 returns uuid language plpgsql security definer set search_path to 'public'
as $$
declare
  v_f uuid;
  v_alt uuid;
begin
  if p_familie ~* '^[0-9a-f-]{36}$' then
    select c.familie into v_f from public.familie_clanovi c where c.familie = p_familie::uuid and c.user_id = p_user;
  end if;
  if v_f is not null then -- preuzimanje: član plaća za svoju obitelj
    update public.familien set platitelj = p_user, pretplata = p_entitlement where id = v_f;
    return v_f;
  end if;
  -- platitelj u drugoj obitelji → izlazi iz nje (igrač u najviše jednoj obitelji); prazna obitelj nestaje
  select c.familie into v_alt from public.familie_clanovi c where c.user_id = p_user;
  if v_alt is not null then
    delete from public.familie_clanovi where user_id = p_user;
    delete from public.familien f where f.id = v_alt and not exists (select 1 from public.familie_clanovi c where c.familie = f.id);
  end if;
  insert into public.familien (platitelj, kod, pretplata) values (p_user, public.familie_kod_novi(), p_entitlement) returning id into v_f;
  insert into public.familie_clanovi (familie, user_id) values (v_f, p_user);
  return v_f;
end;
$$;
revoke all on function public.familie_pretplata(uuid, bigint, text) from public, anon, authenticated;

-- stanje obitelji za igrača (null = nije u obitelji); kod vidi samo platitelj; id obitelji samo za preuzimanje plaćanja (checkout)
create or replace function public.familie_info(p_user uuid)
 returns jsonb language sql stable security definer set search_path to 'public'
as $$
  select jsonb_build_object(
    'id', f.id,
    'ja_platitelj', f.platitelj is not distinct from p_user,
    'kod', case when f.platitelj = p_user then f.kod end,
    'platitelj', (select p.spitzname from public.profiles p where p.id = f.platitelj),
    'aktiv', public.familie_aktivna(f.id),
    'plan', e.plan, 'bis', e.ends_at, 'gekuendigt_zum', e.cancel_at, 'status', e.status,
    'max', 4,
    'clanovi', coalesce((select jsonb_agg(jsonb_build_object('nr', c.nr, 'ime', p.spitzname, 'platitelj', c.user_id = f.platitelj, 'ja', c.user_id = p_user) order by c.seit)
                           from public.familie_clanovi c left join public.profiles p on p.id = c.user_id where c.familie = f.id), '[]'::jsonb))
  from public.familie_clanovi me
  join public.familien f on f.id = me.familie
  left join public.entitlements e on e.id = f.pretplata
  where me.user_id = p_user;
$$;
revoke all on function public.familie_info(uuid) from public, anon, authenticated;

create or replace function public.familie_moja()
 returns jsonb language sql stable security definer set search_path to 'public'
as $$ select public.familie_info((select auth.uid())) $$;

create or replace function public.familie_einladung_info(p_kod text)
 returns jsonb language sql stable security definer set search_path to 'public'
as $$
  select coalesce((
    select jsonb_build_object(
      'platitelj', (select p.spitzname from public.profiles p where p.id = f.platitelj),
      'clanova', (select count(*) from public.familie_clanovi c where c.familie = f.id),
      'max', 4,
      'aktiv', public.familie_aktivna(f.id),
      'vec_clan', exists (select 1 from public.familie_clanovi c where c.familie = f.id and c.user_id = (select auth.uid())),
      'druga', exists (select 1 from public.familie_clanovi c where c.familie <> f.id and c.user_id = (select auth.uid())))
    from public.familien f where f.kod = upper(btrim(p_kod))), jsonb_build_object('fehler', 'familie:kod'));
$$;

create or replace function public.familie_beitreten(p_kod text)
 returns jsonb language plpgsql security definer set search_path to 'public'
as $$
declare
  v_uid uuid := (select auth.uid());
  v_f public.familien;
begin
  if v_uid is null or not exists (select 1 from auth.users u where u.id = v_uid and not u.is_anonymous and u.email is not null) then
    raise exception 'familie:konto';
  end if;
  select * into v_f from public.familien where kod = upper(btrim(p_kod)) for update;
  if v_f.id is null then raise exception 'familie:kod'; end if;
  if exists (select 1 from public.familie_clanovi where familie = v_f.id and user_id = v_uid) then return public.familie_info(v_uid); end if;
  if exists (select 1 from public.familie_clanovi where user_id = v_uid) then raise exception 'familie:schon'; end if;
  if not public.familie_aktivna(v_f.id) then raise exception 'familie:nicht_aktiv'; end if;
  if (select count(*) from public.familie_clanovi where familie = v_f.id) >= 4 then raise exception 'familie:voll'; end if;
  insert into public.familie_clanovi (familie, user_id) values (v_f.id, v_uid);
  return public.familie_info(v_uid);
end;
$$;

-- izlazak: član uvijek; platitelj samo kad obiteljska pretplata ne teče dalje (najprije otkaz – Paddle inače naplaćuje dalje)
create or replace function public.familie_verlassen()
 returns jsonb language plpgsql security definer set search_path to 'public'
as $$
declare
  v_uid uuid := (select auth.uid());
  v_f public.familien;
begin
  select f.* into v_f from public.familie_clanovi c join public.familien f on f.id = c.familie where c.user_id = v_uid;
  if v_f.id is null then return null; end if;
  if v_f.platitelj = v_uid and public.familie_aktivna(v_f.id)
     and not exists (select 1 from public.entitlements e where e.id = v_f.pretplata and e.cancel_at is not null) then
    raise exception 'familie:zahler';
  end if;
  delete from public.familie_clanovi where user_id = v_uid;
  if v_f.platitelj = v_uid then update public.familien set platitelj = null where id = v_f.id; end if;
  delete from public.familien f where f.id = v_f.id and not exists (select 1 from public.familie_clanovi c where c.familie = f.id);
  return null;
end;
$$;

create or replace function public.familie_entfernen(p_nr bigint)
 returns jsonb language plpgsql security definer set search_path to 'public'
as $$
declare
  v_uid uuid := (select auth.uid());
  v_f uuid;
begin
  select f.id into v_f from public.familien f where f.platitelj = v_uid;
  if v_f is null then raise exception 'familie:nur_zahler'; end if;
  delete from public.familie_clanovi where familie = v_f and nr = p_nr and user_id <> v_uid;
  return public.familie_info(v_uid);
end;
$$;

create or replace function public.familie_kod_neu()
 returns jsonb language plpgsql security definer set search_path to 'public'
as $$
declare
  v_uid uuid := (select auth.uid());
begin
  update public.familien set kod = public.familie_kod_novi() where platitelj = v_uid;
  if not found then raise exception 'familie:nur_zahler'; end if;
  return public.familie_info(v_uid);
end;
$$;

revoke all on function public.familie_moja(), public.familie_einladung_info(text), public.familie_beitreten(text),
  public.familie_verlassen(), public.familie_entfernen(bigint), public.familie_kod_neu() from public, anon;
grant execute on function public.familie_moja(), public.familie_einladung_info(text), public.familie_beitreten(text),
  public.familie_verlassen(), public.familie_entfernen(bigint), public.familie_kod_neu() to authenticated;

-- admin: popis obitelji (bez e-pošte i UUID-a)
create or replace function public.admin_familien()
 returns jsonb language plpgsql stable security definer set search_path to 'public'
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((select jsonb_agg(jsonb_build_object(
      'kod', f.kod, 'angelegt', f.angelegt,
      'platitelj', (select p.spitzname from public.profiles p where p.id = f.platitelj),
      'clanova', (select count(*) from public.familie_clanovi c where c.familie = f.id),
      'clanovi', (select jsonb_agg(coalesce(p.spitzname, '–') order by c.seit) from public.familie_clanovi c left join public.profiles p on p.id = c.user_id where c.familie = f.id),
      'aktiv', public.familie_aktivna(f.id), 'plan', e.plan, 'bis', e.ends_at, 'gekuendigt_zum', e.cancel_at, 'status', e.status)
    order by f.angelegt desc)
    from public.familien f left join public.entitlements e on e.id = f.pretplata), '[]'::jsonb);
end;
$$;
revoke all on function public.admin_familien() from public, anon;
grant execute on function public.admin_familien() to authenticated;

CREATE OR REPLACE FUNCTION public.rechte_aktiv(p_user uuid)
 RETURNS SETOF entitlements
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select * from public.entitlements e
  where e.user_id = p_user and e.status in ('active', 'grace')
    and e.starts_at <= now() and (e.ends_at is null or e.ends_at > now())
  union all
  -- Sprint 104 (23. 12. 2026): član obitelji ima pretplatu platitelja (Family = sve pogodnosti Solo Aboa)
  select e.* from public.familie_clanovi c
    join public.familien f on f.id = c.familie
    join public.entitlements e on e.id = f.pretplata
  where c.user_id = p_user and e.user_id is distinct from p_user and e.status in ('active', 'grace')
    and e.starts_at <= now() and (e.ends_at is null or e.ends_at > now());
$function$;

CREATE OR REPLACE FUNCTION public.fahrscheine_auffuellen(p_user uuid)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_heute date := public.game_today();
  v_tz text := public.fs_zone(p_user);
  v_frei_bis timestamptz := now() + make_interval(days => public.fs_wert('frei_tage'));
  v_fenster text;
  v_n integer;
  v_platz integer;
  f text;
  e public.entitlements;
  v_k integer;
  v_ab timestamptz;
begin
  if p_user is null or not public.ist_angemeldet(p_user) then return; end if;

  -- početak (jednom po vrsti)
  insert into public.fahrscheine (user_id, art, grund, gruppe, menge, rest, gueltig_bis)
  values (p_user, 'frei', 'start', false, public.fs_wert('start'), public.fs_wert('start'), v_frei_bis)
  on conflict do nothing;
  insert into public.fahrscheine (user_id, art, grund, gruppe, menge, rest, gueltig_bis)
  values (p_user, 'frei', 'start', true, public.fs_wert('start_gruppe'), public.fs_wert('start_gruppe'), v_frei_bis)
  on conflict do nothing;

  -- osnova za vožnje dana; Frühzug / Pendlerzug množe osnovu
  if not exists (select 1 from public.fahrscheine where user_id = p_user and not gruppe and grund = 'fahrten' and datum = v_heute)
     and public.fs_alle_fahrten(p_user, v_heute) then
    v_fenster := public.fs_fahrten_fenster(p_user, v_heute, v_tz);
    v_n := public.fs_wert('tag_fahrten') * case when v_fenster is null then 1 else greatest(public.fs_wert(v_fenster || '_faktor'), 1) end;
    v_platz := greatest(public.fs_wert('frei_max') - public.fs_frei_bestand(p_user, false), 0);
    v_n := least(v_n, v_platz);                                      -- 0 = zarađeno, ali zaliha je puna
    insert into public.fahrscheine (user_id, art, grund, gruppe, datum, menge, rest, gueltig_bis, fenster)
    values (p_user, 'frei', 'fahrten', false, v_heute, v_n, v_n, v_frei_bis, v_fenster)
    on conflict do nothing;
  end if;

  -- grupni prozori: završen duel u prozoru
  foreach f in array array['mittagszug', 'feierabendzug'] loop
    if public.fs_wert(f || '_gruppe') > 0
       and not exists (select 1 from public.fahrscheine where user_id = p_user and grund = 'fenster' and datum = v_heute and fenster = f)
       and public.fs_duell_fenster(p_user, f, v_tz) then
      v_platz := greatest(public.fs_wert('gruppe_max') - public.fs_frei_bestand(p_user, true), 0);
      v_n := least(public.fs_wert(f || '_gruppe'), v_platz);
      insert into public.fahrscheine (user_id, art, grund, gruppe, datum, menge, rest, gueltig_bis, fenster)
      values (p_user, 'frei', 'fenster', true, v_heute, v_n, v_n, v_frei_bis, f)
      on conflict do nothing;
    end if;
  end loop;

  -- Sprint 104 (23. 12. 2026): i član obitelji (rechte_aktiv daje pretplatu platitelja) – njegova oznaka dobiva id člana
  -- Abo (samo pravi Abo, ne proba): na dan sklapanja pretplate i zatim svaki mjesec od tog dana
  select r.* into e from public.rechte_aktiv(p_user) r where r.entitlement_key = 'abo' order by r.starts_at desc limit 1;
  if e.id is not null then
    v_k := greatest((extract(year from age(now(), e.starts_at)) * 12 + extract(month from age(now(), e.starts_at)))::int, 0);
    v_ab := e.starts_at + make_interval(months => v_k);
    -- obične: ne ako još vrijedi mjesečni paket iz 37-04 (bez oznake razdoblja)
    if not exists (select 1 from public.fahrscheine
                    where user_id = p_user and art = 'abo' and not gruppe and bezug is null and gueltig_bis > now()) then
      insert into public.fahrscheine (user_id, art, grund, gruppe, datum, menge, rest, gueltig_bis, bezug)
      values (p_user, 'abo', 'abo', false, v_heute, public.fs_wert('abo_monat'), public.fs_wert('abo_monat'),
              v_ab + interval '1 month', 'abo:' || e.id || ':' || v_k || case when e.user_id <> p_user then ':' || p_user else '' end)
      on conflict do nothing;
    end if;
    insert into public.fahrscheine (user_id, art, grund, gruppe, datum, menge, rest, gueltig_bis, bezug)
    values (p_user, 'abo', 'abo', true, v_heute, public.fs_wert('abo_gruppe'), public.fs_wert('abo_gruppe'),
            v_ab + interval '1 month', 'abo:' || e.id || ':' || v_k || ':g' || case when e.user_id <> p_user then ':' || p_user else '' end)
    on conflict do nothing;
  end if;
end;
$function$;

CREATE OR REPLACE FUNCTION public.paddle_ereignis(p jsonb)
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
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
  v_preis text;
  v_stueck integer;
  v_neu bigint;
  v_family boolean;
begin
  insert into public.paddle_events (event_id, event_type, occurred_at, subscription_id, payload)
  values (p->>'event_id', v_typ, v_zeit, case when v_typ like 'subscription.%' then v_sub end, p)
  on conflict (event_id) do nothing;
  if not found then return 'doppelt'; end if;

  if v_typ = 'transaction.completed' then
    v_preis := public.fs_text('paddle_paket_preis');
    select coalesce(sum(coalesce((i->>'quantity')::int, 1)), 0)::int into v_stueck
      from jsonb_array_elements(coalesce(d->'items', '[]'::jsonb)) i
     where v_preis <> '' and coalesce(i->'price'->>'id', i->>'price_id') = v_preis;
    if v_stueck = 0 then
      v_erg := 'ignoriert';
    else
      if v_roh ~* '^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$' then v_uid := v_roh::uuid; end if;
      if v_uid is null or not exists (select 1 from public.profiles where id = v_uid) then
        v_erg := 'ohne_nutzer';
      else
        insert into public.fahrscheine (user_id, art, grund, gruppe, menge, rest, gueltig_bis, bezug)
        values (v_uid, 'paket', 'paket', false, public.fs_wert('paket') * v_stueck, public.fs_wert('paket') * v_stueck, null, d->>'id')
        on conflict do nothing;
        -- Sprint 37-05: u istom paketu i grupne
        insert into public.fahrscheine (user_id, art, grund, gruppe, menge, rest, gueltig_bis, bezug)
        values (v_uid, 'paket', 'paket', true, public.fs_wert('paket_gruppe') * v_stueck, public.fs_wert('paket_gruppe') * v_stueck, null, (d->>'id') || ':g')
        on conflict do nothing;
        v_erg := 'paket';
      end if;
    end if;
  elsif v_typ not like 'subscription.%' then
    v_erg := 'ignoriert';
  else
    select * into v_alt from public.entitlements where external_subscription_id = v_sub;
    if v_roh ~* '^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$' then v_uid := v_roh::uuid; end if;
    v_uid := coalesce(v_alt.user_id, v_uid);
    if v_uid is null or not exists (select 1 from public.profiles where id = v_uid) then
      v_erg := 'ohne_nutzer';
    elsif v_alt.id is not null and v_alt.last_webhook_at is not null and v_alt.last_webhook_at > v_zeit then
      v_erg := 'veraltet';
    else
      v_status := case d->>'status'
        when 'active' then 'active' when 'trialing' then 'active'
        when 'past_due' then 'grace'
        else 'expired' end;
      v_bis := case when v_status in ('active', 'grace')
        then coalesce((d->'current_billing_period'->>'ends_at')::timestamptz, v_zeit) + interval '3 days'
        else coalesce((d->>'canceled_at')::timestamptz, v_zeit) end;
      v_cancel := case when d->'scheduled_change'->>'action' = 'cancel'
        then (d->'scheduled_change'->>'effective_at')::timestamptz end;
      v_plan := case d->'billing_cycle'->>'interval' when 'year' then 'jahr' when 'month' then 'monat' end;
      -- Sprint 104: Family = checkout s custom_data.familie ili cijena Family (fahrschein_einstellungen)
      v_family := coalesce(d->'custom_data'->>'familie', '') in ('1', 'true')
        or exists (select 1 from jsonb_array_elements(coalesce(d->'items', '[]'::jsonb)) i
                    where coalesce(i->'price'->>'id', i->>'price_id') in (nullif(public.fs_text('paddle_family_preis_monat'), ''), nullif(public.fs_text('paddle_family_preis_jahr'), '')));
      if v_alt.id is null then
        insert into public.entitlements (user_id, entitlement_key, status, starts_at, ends_at, source,
          external_customer_id, external_subscription_id, last_webhook_at, plan, cancel_at, note)
        values (v_uid, 'abo', v_status,
          coalesce((d->>'started_at')::timestamptz, (d->'current_billing_period'->>'starts_at')::timestamptz, v_zeit),
          v_bis, 'abo', d->>'customer_id', v_sub, v_zeit, v_plan, v_cancel, case when v_family then 'Paddle Family' else 'Paddle' end)
        returning id into v_neu;
        if v_family then perform public.familie_pretplata(v_uid, v_neu, d->'custom_data'->>'familie_id'); end if;
      else
        update public.entitlements set status = v_status, ends_at = v_bis, cancel_at = v_cancel,
          plan = coalesce(v_plan, plan), external_customer_id = coalesce(d->>'customer_id', external_customer_id),
          last_webhook_at = v_zeit, updated_at = now()
        where id = v_alt.id;
      end if;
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
$function$;

CREATE OR REPLACE FUNCTION public.mein_status()
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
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
  probe as (select e.* from public.entitlements e, u where e.user_id = u.id and e.entitlement_key = 'probe' limit 1)
  select jsonb_build_object(
    'angemeldet', (select angemeldet from konto),
    'abo', (select jsonb_build_object(
              'status', a.status, 'plan', a.plan, 'bis', a.ends_at, 'gekuendigt_zum', a.cancel_at,
              'aktiv', a.status in ('active', 'grace') and (a.ends_at is null or a.ends_at > now()),
              'quelle', a.source)
            from abo a),
    'probe', (select jsonb_build_object(
                'regio', null, 'seit', p.starts_at, 'bis', p.ends_at,
                'aktiv', p.status in ('active', 'grace') and (p.ends_at is null or p.ends_at > now()))
              from probe p),
    'probe_moeglich', (select angemeldet from konto)
                      and not exists (select 1 from probe)
                      and not public.recht((select id from u), 'premium'),
    'heimat', (select coalesce(heimat_region, heimat_station) from public.profiles, u where profiles.id = u.id),
    'heimat_regio', null,   -- 77-06c: Regio više ne postoji (ključevi ostaju)
    'fahrtenbuch', public.recht((select id from u), 'fahrtenbuch'),
    'premium', public.recht((select id from u), 'premium'),
    'spiele', '[]'::jsonb,        -- 77-06c: nema premium igara
    'regio_offen', '[]'::jsonb,   -- 77-06c: nema Regio liga
    'familie', public.familie_info((select id from u))   -- Sprint 104: Family Abo (null = nije u obitelji)
  );
$function$;

commit;

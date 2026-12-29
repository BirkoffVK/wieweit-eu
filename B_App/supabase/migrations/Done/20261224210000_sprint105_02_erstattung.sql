-- Sprint 105-02: povrat i pretplata.
-- 1) Paddle javi odobren PUN povrat za tekuće razdoblje → pristup prestaje odmah (Family svima), Edge funkcija otkazuje pretplatu.
--    Djelomičan povrat, povrat starog razdoblja, Chargeback i neodobren zahtjev samo se zabilježe. Isti povrat nikad dvaput.
-- 2) Neiskorišteni dio kod blokade dulje od 7 dana i kod brisanja od strane admina: samo izračun i stavka u adminu, iz stvarno naplaćenog
--    iznosa i valute. Novac vraća admin u Paddleu. Kad igrač sam obriše račun, povrata nema (uvjeti, odjeljak 7) – okidač više ne postoji.
-- 3) mein_status: do kada vrijedi povrat u 14 dana i što pretplata daje.
-- Ponovljivo. Nakon ovoga objaviti Edge funkciju „paddle“ pa u Paddleu uključiti adjustment.created, adjustment.updated i transaction.completed.
begin;

create table if not exists public.paddle_zahlungen (
  transaction_id text primary key,
  subscription_id text not null,
  betrag bigint not null,          -- najmanja jedinica valute (cent; JPY bez decimala)
  waehrung text not null,
  von timestamptz not null,
  bis timestamptz not null,
  am timestamptz not null
);
create index if not exists paddle_zahlungen_abo on public.paddle_zahlungen (subscription_id, bis desc);
create table if not exists public.paddle_anpassungen (
  adjustment_id text primary key,
  transaction_id text,
  subscription_id text,
  aktion text,
  voll boolean not null default false,
  status text,
  betrag bigint,
  waehrung text,
  am timestamptz not null,
  angewendet_am timestamptz,
  kuendigung_noetig boolean not null default false,
  kuendigung_am timestamptz
);
create index if not exists paddle_anpassungen_abo on public.paddle_anpassungen (subscription_id);
alter table public.paddle_zahlungen enable row level security;
alter table public.paddle_anpassungen enable row level security;
revoke all on public.paddle_zahlungen, public.paddle_anpassungen from public, anon, authenticated;

alter table public.erstattungen add column if not exists waehrung text;
alter table public.erstattungen add column if not exists familie boolean not null default false;
alter table public.erstattungen add column if not exists bereits_cent bigint not null default 0;
alter table public.erstattungen drop constraint if exists erstattungen_quelle_check;
alter table public.erstattungen add constraint erstattungen_quelle_check check (quelle in ('spieler', 'admin', 'sperre'));

-- naplata iz Paddle transakcije (događaj transaction.completed ili GET /transactions/{id})
create or replace function public.paddle_zahlung_speichern(p_tx jsonb)
 returns void
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_betrag bigint := coalesce(nullif(p_tx->'details'->'totals'->>'grand_total', ''), nullif(p_tx->'details'->'totals'->>'total', ''))::bigint;
  v_am timestamptz := coalesce((p_tx->>'billed_at')::timestamptz, (p_tx->>'created_at')::timestamptz, now());
  v_von timestamptz := coalesce((p_tx->'billing_period'->>'starts_at')::timestamptz, v_am);
  v_bis timestamptz := (p_tx->'billing_period'->>'ends_at')::timestamptz;
  c jsonb;
begin
  if p_tx->>'subscription_id' is null or coalesce(v_betrag, 0) <= 0 then return; end if;   -- paket ili promjena načina plaćanja
  if v_bis is null then
    select i->'price'->'billing_cycle' into c from jsonb_array_elements(coalesce(p_tx->'items', '[]'::jsonb)) i
     where i->'price'->'billing_cycle'->>'interval' is not null limit 1;
    if c is null then return; end if;
    v_bis := v_von + (coalesce(c->>'frequency', '1') || ' ' || (c->>'interval'))::interval;
  end if;
  insert into public.paddle_zahlungen (transaction_id, subscription_id, betrag, waehrung, von, bis, am)
  values (p_tx->>'id', p_tx->>'subscription_id', v_betrag, p_tx->>'currency_code', v_von, v_bis, v_am)
  on conflict (transaction_id) do nothing;
end;
$function$;

-- neiskorišteni dio plaćenog razdoblja; nepoznata naplata → iznosi null (admin ih upiše iz Paddlea)
create or replace function public.erstattung_berechnen(e public.entitlements)
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
declare
  z public.paddle_zahlungen;
  v_bis timestamptz := e.ends_at - interval '3 days';      -- 3 dana rezerve iz paddle_ereignis
  v_von timestamptz;
  v_periode integer;
  v_rest integer;
  v_bereits bigint := 0;
begin
  select * into z from public.paddle_zahlungen x where x.subscription_id = e.external_subscription_id order by x.bis desc limit 1;
  if found and e.status = 'active' and z.bis < v_bis - interval '1 day' then z := null; end if;   -- naplata tekućeg razdoblja nije zabilježena
  if z.transaction_id is not null then
    v_bis := z.bis; v_von := z.von;
    v_bereits := greatest(
      (select coalesce(sum(a.betrag), 0) from public.paddle_anpassungen a
        where a.transaction_id = z.transaction_id and a.aktion = 'refund' and a.status = 'approved'),
      (select coalesce(sum(r.betrag_cent), 0) from public.erstattungen r
        where r.paddle_abo = e.external_subscription_id and r.status = 'erledigt' and r.periode_bis = z.bis));
  else
    v_von := v_bis - case when e.plan = 'jahr' then interval '1 year' else interval '1 month' end;
  end if;
  v_periode := greatest(1, (v_bis at time zone 'Europe/Berlin')::date - (v_von at time zone 'Europe/Berlin')::date);
  v_rest := greatest(0, least(v_periode, (v_bis at time zone 'Europe/Berlin')::date - (now() at time zone 'Europe/Berlin')::date));
  return jsonb_build_object(
    'periode_bis', v_bis, 'tage_periode', v_periode, 'tage_rest', v_rest,
    'preis_cent', z.betrag, 'waehrung', z.waehrung, 'bereits_cent', v_bereits,
    'vorschlag_cent', case when v_rest = 0 then 0 when z.betrag is null then null else greatest(0, round(z.betrag::numeric * v_rest / v_periode) - v_bereits)::integer end,
    'familie', exists (select 1 from public.familien f where f.pretplata = e.id) or coalesce(e.note, '') = 'Paddle Family');
end;
$function$;

-- jedna otvorena stavka po pretplati: ponovna blokada ili brisanje je osvježi, ne stvara drugu
create or replace function public.erstattung_erfassen(e public.entitlements, p_quelle text)
 returns bigint
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v jsonb := public.erstattung_berechnen(e);
  v_id bigint;
begin
  select r.id into v_id from public.erstattungen r
   where r.paddle_abo = e.external_subscription_id and r.status = 'offen' order by r.id desc limit 1 for update;
  if v_id is null then
    insert into public.erstattungen (quelle, paddle_kunde, paddle_abo) values (p_quelle, e.external_customer_id, e.external_subscription_id)
    returning id into v_id;
  end if;
  update public.erstattungen r
     set quelle = p_quelle, plan = e.plan, periode_bis = (v ->> 'periode_bis')::timestamptz, tage_rest = (v ->> 'tage_rest')::integer,
         tage_periode = (v ->> 'tage_periode')::integer, preis_cent = (v ->> 'preis_cent')::integer, vorschlag_cent = (v ->> 'vorschlag_cent')::integer,
         waehrung = v ->> 'waehrung', bereits_cent = (v ->> 'bereits_cent')::bigint, familie = (v ->> 'familie')::boolean
   where r.id = v_id;
  return v_id;
end;
$function$;

-- otkaz pretplate nakon punog povrata radi Edge funkcija; dok ne uspije, svako ponovno slanje ga pokušava opet
create or replace function public.paddle_kuendigung_offen(p_adjustment text)
 returns text
 language sql
 stable security definer
 set search_path to ''
as $function$
  select a.subscription_id from public.paddle_anpassungen a
   where a.adjustment_id = p_adjustment and a.kuendigung_noetig and a.kuendigung_am is null;
$function$;
create or replace function public.paddle_kuendigung_fertig(p_adjustment text)
 returns void
 language sql
 security definer
 set search_path to ''
as $function$
  update public.paddle_anpassungen set kuendigung_am = now() where adjustment_id = p_adjustment and kuendigung_am is null;
$function$;

drop function if exists public.paddle_ereignis(jsonb);
CREATE OR REPLACE FUNCTION public.paddle_ereignis(p jsonb, p_tx jsonb DEFAULT NULL::jsonb)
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
  a public.paddle_anpassungen;
  z public.paddle_zahlungen;
begin
  insert into public.paddle_events (event_id, event_type, occurred_at, subscription_id, payload)
  values (p->>'event_id', v_typ, v_zeit, case when v_typ like 'subscription.%' then v_sub else d->>'subscription_id' end, p)
  on conflict (event_id) do nothing;
  if not found then return 'doppelt'; end if;

  if v_typ = 'transaction.completed' then
    perform public.paddle_zahlung_speichern(d);   -- 105-02: stvarno plaćeno razdoblje i iznos (za povrat)
    v_preis := public.fs_text('paddle_paket_preis');
    select coalesce(sum(coalesce((i->>'quantity')::int, 1)), 0)::int into v_stueck
      from jsonb_array_elements(coalesce(d->'items', '[]'::jsonb)) i
     where v_preis <> '' and coalesce(i->'price'->>'id', i->>'price_id') = v_preis;
    if v_stueck = 0 then
      v_erg := case when d->>'subscription_id' is null then 'ignoriert' else 'zahlung' end;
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
  elsif v_typ in ('adjustment.created', 'adjustment.updated') then
    -- 105-02: povrat. Isti povrat stigne više puta (created + updated, ponovno slanje) – primjenjuje se najviše jednom (angewendet_am).
    insert into public.paddle_anpassungen as x (adjustment_id, transaction_id, subscription_id, aktion, voll, status, betrag, waehrung, am)
    values (v_sub, d->>'transaction_id', d->>'subscription_id', d->>'action',
      case when d->>'type' is not null then d->>'type' = 'full'
           else coalesce((select bool_and(i->>'type' = 'full') from jsonb_array_elements(coalesce(d->'items', '[]'::jsonb)) i), false) end,
      d->>'status', nullif(d->'totals'->>'total', '')::bigint, d->>'currency_code', v_zeit)
    on conflict (adjustment_id) do update set status = excluded.status, am = excluded.am,
      betrag = coalesce(excluded.betrag, x.betrag), waehrung = coalesce(excluded.waehrung, x.waehrung)
      where x.am <= excluded.am;
    select * into a from public.paddle_anpassungen x where x.adjustment_id = v_sub for update;
    if a.aktion is distinct from 'refund' or a.status is distinct from 'approved' then
      v_erg := 'vermerkt';                       -- zahtjev još nije odobren, odbijen, ili Chargeback: samo zapis
    elsif a.angewendet_am is not null then
      v_erg := 'doppelt';
    elsif a.subscription_id is null then
      v_erg := 'ignoriert';                      -- povrat bez pretplate (paket)
    else
      if p_tx is not null and p_tx->>'id' = a.transaction_id then perform public.paddle_zahlung_speichern(p_tx); end if;
      select * into z from public.paddle_zahlungen x where x.transaction_id = a.transaction_id;
      if not found then raise exception 'paddle:transaktion_fehlt'; end if;   -- Paddle šalje ponovno
      if a.voll and z.bis > now() then
        -- pun povrat za tekuće razdoblje: pristup prestaje odmah (Family: svima), pretplatu otkazuje Edge funkcija
        update public.entitlements set status = 'refunded', ends_at = least(ends_at, now()), updated_at = now()
         where external_subscription_id = a.subscription_id;
        update public.paddle_anpassungen set angewendet_am = now(), kuendigung_noetig = true where adjustment_id = a.adjustment_id;
        v_erg := 'erstattet';
      else
        update public.paddle_anpassungen set angewendet_am = now() where adjustment_id = a.adjustment_id;
        v_erg := case when a.voll then 'altes_zeitraum' else 'teilweise' end;   -- pristup i pretplata ostaju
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
    elsif v_alt.status = 'refunded' then
      -- 105-02: vraćena pretplata se ne oživljava (npr. subscription.updated prije otkaza)
      update public.entitlements set last_webhook_at = v_zeit where id = v_alt.id;
      v_erg := 'erstattet';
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
      if v_alt.id is null and exists (select 1 from public.paddle_anpassungen x where x.subscription_id = v_sub and x.kuendigung_noetig) then
        v_status := 'refunded'; v_bis := least(v_bis, now());   -- povrat je stigao prije pretplate
      end if;
      if v_alt.id is null then
        insert into public.entitlements (user_id, entitlement_key, status, starts_at, ends_at, source,
          external_customer_id, external_subscription_id, last_webhook_at, plan, cancel_at, note)
        values (v_uid, 'abo', v_status,
          coalesce((d->>'started_at')::timestamptz, (d->'current_billing_period'->>'starts_at')::timestamptz, v_zeit),
          v_bis, 'abo', d->>'customer_id', v_sub, v_zeit, v_plan, v_cancel, case when v_family then 'Paddle Family' else 'Paddle' end)
        returning id into v_neu;
        if v_family and v_status <> 'refunded' then perform public.familie_pretplata(v_uid, v_neu, d->'custom_data'->>'familie_id'); end if;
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

CREATE OR REPLACE FUNCTION public.admin_sperre_setzen(p_user uuid, p_stufe text, p_grund text, p_tage integer, p_notiz text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_notiz text := nullif(btrim(coalesce(p_notiz, '')), '');
  v_bis timestamptz := case when p_tage is null then null else now() + make_interval(days => p_tage) end;
  v_seit timestamptz;
  e public.entitlements;
  v jsonb;
  v_erstattung boolean := false;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.profiles p where p.id = p_user) then raise exception 'admin:unbekannt'; end if;
  if p_user = (select auth.uid()) then raise exception 'admin:selbst'; end if;
  if p_stufe is null or p_stufe not in ('still', 'hart') then raise exception 'admin:stufe'; end if;
  if p_grund is null or p_grund not in ('name', 'liga', 'antworten', 'betrug', 'missbrauch', 'sonstiges') then raise exception 'admin:grund'; end if;
  if p_tage is not null and (p_tage < 1 or p_tage > 365) then raise exception 'admin:dauer'; end if;
  if v_notiz is null and (p_grund = 'sonstiges' or p_tage is null) then raise exception 'admin:notiz'; end if;

  -- 105-02: produženje blokade koja još traje broji se od njezina početka
  select s.seit into v_seit from public.spieler_sperre s where s.user_id = p_user and s.stufe = 'hart' and (s.bis is null or s.bis > now());

  insert into public.spieler_sperre as s (user_id, stufe, grund, notiz, seit, bis, admin_id)
  values (p_user, p_stufe, p_grund, v_notiz, now(), v_bis, (select auth.uid()))
  on conflict (user_id) do update set
    stufe = excluded.stufe, grund = excluded.grund, notiz = excluded.notiz, seit = excluded.seit, bis = excluded.bis, admin_id = excluded.admin_id;

  perform public.admin_protokoll_schreiben('sperre', p_user, public.anzeige_name(p_user),
    jsonb_build_object('stufe', p_stufe, 'grund', p_grund, 'tage', p_tage, 'bis', v_bis, 'notiz', v_notiz));

  -- 105-02: igrač ne može igrati dulje od 7 dana, a ima plaćenu pretplatu → stavka za povrat neiskorištenog dijela (novac vraća admin u Paddleu)
  if p_stufe = 'hart' and (v_bis is null or v_bis > coalesce(v_seit, now()) + interval '7 days 1 hour') then
    begin
      select x.* into e from public.entitlements x
       where x.user_id = p_user and x.entitlement_key = 'abo' and x.source = 'abo' and x.status in ('active', 'grace') and x.ends_at > now()
       order by x.ends_at desc limit 1;
      if e.id is not null then
        v := public.erstattung_berechnen(e);
        if (v ->> 'tage_rest')::integer > 0 and coalesce((v ->> 'vorschlag_cent')::integer, 1) > 0 then
          perform public.erstattung_erfassen(e, 'sperre');
          v_erstattung := true;
        end if;
      end if;
    exception when others then
      perform public.fs_fehler(null, 'erstattung', sqlerrm);   -- evidencija povrata ne smije spriječiti blokadu
    end;
  end if;
  return jsonb_build_object('stufe', p_stufe, 'grund', p_grund, 'bis', v_bis, 'erstattung', v_erstattung);
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_loeschen_info(p_user uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  pr public.profiles;
  e public.entitlements;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into pr from public.profiles where id = p_user;
  if not found then return null; end if;
  select x.* into e from public.entitlements x
   where x.user_id = p_user and x.entitlement_key = 'abo' and x.source = 'abo' and x.status in ('active', 'grace') and x.ends_at > now()
   order by x.ends_at desc limit 1;
  return jsonb_build_object(
    'bestaetigung', coalesce(pr.spitzname, 'Gast-' || right(pr.fahrgast_nr, 6)),
    'selbst', p_user = (select auth.uid()),
    'ist_admin', exists (select 1 from public.admins a where a.user_id = p_user),
    'abo', case when e.id is not null then
             jsonb_build_object('plan', e.plan, 'bis', e.ends_at, 'gekuendigt', e.cancel_at is not null,
                                'paddle_kunde', e.external_customer_id, 'paddle_abo', e.external_subscription_id)
             || public.erstattung_berechnen(e) end,
    'paket_rest', (select coalesce(sum(f.rest), 0) from public.fahrscheine f where f.user_id = p_user and f.art = 'paket' and f.rest > 0));
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_spieler_loeschen(p_user uuid, p_bestaetigung text, p_grund text, p_abo_gekuendigt boolean, p_erstattung_cent integer, p_ref text, p_notiz text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  pr public.profiles;
  e public.entitlements;
  v_abo boolean;
  v_eingabe text := lower(btrim(coalesce(p_bestaetigung, '')));
  v_ref text := nullif(btrim(coalesce(p_ref, '')), '');
  v_notiz text := nullif(btrim(coalesce(p_notiz, '')), '');
  v jsonb;
  v_er bigint;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_user = (select auth.uid()) then raise exception 'admin:selbst'; end if;
  if exists (select 1 from public.admins a where a.user_id = p_user) then raise exception 'admin:ist_admin'; end if;
  if p_grund is null or p_grund not in ('wunsch', 'verstoss') then raise exception 'admin:grund'; end if;
  select * into pr from public.profiles where id = p_user for update;
  if not found then raise exception 'admin:unbekannt'; end if;
  -- potvrda: Spitzname, „Gast-123456“ ili cijeli Gast-broj (bez razlike velikih i malih slova)
  if v_eingabe = '' or not (v_eingabe = any (array[lower(coalesce(pr.spitzname, '')), 'gast-' || coalesce(right(pr.fahrgast_nr, 6), ''),
                                                 coalesce(pr.fahrgast_nr, '')])) then
    raise exception 'admin:bestaetigung';
  end if;

  select x.* into e from public.entitlements x
   where x.user_id = p_user and x.entitlement_key = 'abo' and x.source = 'abo' and x.status in ('active', 'grace') and x.ends_at > now()
   order by x.ends_at desc limit 1;
  v_abo := e.id is not null;
  if v_abo then
    -- pretplata koja nije otkazana nastavila bi se naplaćivati računu koji više ne postoji
    if e.cancel_at is null and not coalesce(p_abo_gekuendigt, false) then raise exception 'admin:abo_laeuft'; end if;
    if p_erstattung_cent is null or p_erstattung_cent < 0 then raise exception 'admin:erstattung'; end if;
    if p_erstattung_cent > 0 and v_ref is null then raise exception 'admin:erstattung_ref'; end if;
    -- 105-02: ista stavka kao kod blokade (ako je još otvorena), inače nova; iznos i valuta iz stvarne naplate
    v := public.erstattung_berechnen(e);
    v_er := public.erstattung_erfassen(e, 'admin');
    update public.erstattungen r
       set status = 'erledigt', betrag_cent = p_erstattung_cent, ref = v_ref, notiz = v_notiz, erledigt_am = now(), erledigt_von = (select auth.uid())
     where r.id = v_er;
  end if;

  -- DSGVO: dnevnik ne čuva osobne podatke obrisanog igrača (ostaje: kada, tko, koja radnja)
  update public.admin_protokoll a
     set ziel_user = null, ziel = 'gelöscht', daten = a.daten - 'alt' - 'neu'
   where a.ziel_user = p_user;
  perform public.admin_protokoll_schreiben('konto_geloescht', null, 'gelöscht',
    jsonb_build_object('grund', p_grund, 'abo', v_abo, 'erstattung_cent', case when v_abo then p_erstattung_cent end, 'waehrung', v ->> 'waehrung', 'ref', v_ref, 'notiz', v_notiz));

  delete from auth.users u where u.id = p_user;        -- kaskadno: profil, vožnje, Bahnpunkte, Erfolge, Fahrscheine, članstva
  delete from public.profiles p where p.id = p_user;   -- ako profil nije imao korisnika u auth
  return jsonb_build_object('geloescht', true, 'abo', v_abo);
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_erstattung_erledigen(p_id bigint, p_betrag_cent integer, p_ref text, p_notiz text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_ref text := nullif(btrim(coalesce(p_ref, '')), '');
  v_waehrung text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_betrag_cent is null or p_betrag_cent < 0 then raise exception 'admin:erstattung'; end if;
  if p_betrag_cent > 0 and v_ref is null then raise exception 'admin:erstattung_ref'; end if;
  update public.erstattungen r
     set status = 'erledigt', betrag_cent = p_betrag_cent, ref = v_ref, notiz = nullif(btrim(coalesce(p_notiz, '')), ''),
         erledigt_am = now(), erledigt_von = (select auth.uid())
   where r.id = p_id and r.status = 'offen'
  returning r.waehrung into v_waehrung;
  if not found then raise exception 'admin:unbekannt'; end if;
  perform public.admin_protokoll_schreiben('erstattung', null, 'Erstattung #' || p_id,
    jsonb_build_object('erstattung_cent', p_betrag_cent, 'waehrung', v_waehrung, 'ref', v_ref));
  return jsonb_build_object('erledigt', true);
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_erstattungen(p_alle boolean DEFAULT false)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (select coalesce(jsonb_agg(to_jsonb(x) order by (x.status = 'offen') desc, x.id desc), '[]'::jsonb)
            from (select r.id, r.am, r.quelle, r.plan, r.periode_bis, r.tage_rest, r.tage_periode, r.preis_cent, r.vorschlag_cent,
                         r.waehrung, r.familie, r.bereits_cent, r.paddle_kunde, r.paddle_abo, r.status,
                         -- 105-02: što je Paddle otad javio kao vraćeno i teče li pretplata još (nije otkazana)
                         (select sum(a.betrag) from public.paddle_anpassungen a
                           where a.subscription_id = r.paddle_abo and a.aktion = 'refund' and a.status = 'approved' and a.am >= r.am) as paddle_erstattet,
                         exists (select 1 from public.entitlements e where e.external_subscription_id = r.paddle_abo
                                    and e.status in ('active', 'grace') and e.ends_at > now() and e.cancel_at is null) as abo_laeuft, r.betrag_cent, r.ref, r.notiz, r.erledigt_am
                    from public.erstattungen r
                   where coalesce(p_alle, false) or r.status = 'offen' or r.am > now() - interval '30 days'
                   order by r.id desc limit 100) x);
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
              'quelle', a.source,
              -- 105-02: 14 dana od prve naplate – dan kupnje se ne broji, vrijedi do kraja 14. dana (Berlin); samo vlastita Paddle pretplata
              'widerruf_bis', case when a.source = 'abo' and a.external_subscription_id is not null and a.status in ('active', 'grace') and a.ends_at > now()
                                   then ((a.starts_at at time zone 'Europe/Berlin')::date + 15)::timestamp at time zone 'Europe/Berlin' - interval '1 second' end)
            from abo a),
    'probe', (select jsonb_build_object(
                'regio', null, 'seit', p.starts_at, 'bis', p.ends_at,
                'aktiv', p.status in ('active', 'grace') and (p.ends_at is null or p.ends_at > now()))
              from probe p),
    'probe_moeglich', (select angemeldet from konto)
                      and not exists (select 1 from probe)
                      and not public.recht((select id from u), 'premium'),
    -- 105-02: što pretplata daje (300 i 60 iz postavki; 20 liga kao u liga_grenzen)
    'umfang', jsonb_build_object('fahrscheine', public.fs_wert('abo_monat'), 'gruppe', public.fs_wert('abo_gruppe'), 'ligen', 20),
    'heimat', (select coalesce(heimat_region, heimat_station) from public.profiles, u where profiles.id = u.id),
    'heimat_regio', null,   -- 77-06c: Regio više ne postoji (ključevi ostaju)
    'fahrtenbuch', public.recht((select id from u), 'fahrtenbuch'),
    'premium', public.recht((select id from u), 'premium'),
    'spiele', '[]'::jsonb,        -- 77-06c: nema premium igara
    'regio_offen', '[]'::jsonb,   -- 77-06c: nema Regio liga
    'familie', public.familie_info((select id from u))   -- Sprint 104: Family Abo (null = nije u obitelji)
  );
$function$;

drop trigger if exists erstattung_abo on public.entitlements;
drop function if exists public.erstattung_trg_abo();
drop function if exists public.erstattung_vorschlag(text, timestamptz);
update public.fahrschein_einstellungen set bereich = 'alt', reihenfolge = 999, hinweis = 'do 105-02 za prijedlog povrata – sad se računa iz stvarne naplate'
 where schluessel in ('abo_preis_monat_cent', 'abo_preis_jahr_cent');

revoke all on function public.paddle_zahlung_speichern(jsonb), public.erstattung_berechnen(public.entitlements),
  public.erstattung_erfassen(public.entitlements, text) from public, anon, authenticated;
revoke all on function public.paddle_ereignis(jsonb, jsonb), public.paddle_kuendigung_offen(text), public.paddle_kuendigung_fertig(text) from public, anon, authenticated;
grant execute on function public.paddle_ereignis(jsonb, jsonb), public.paddle_kuendigung_offen(text), public.paddle_kuendigung_fertig(text) to service_role;

notify pgrst, 'reload schema';
commit;

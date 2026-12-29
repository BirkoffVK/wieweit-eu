-- Sprint 105-11 (24. 12. 2026): godišnja pretplata nakon produljenja uz mjesec dana (uvjeti 6), starost i način uplate uz povrat.
-- 1) Izjava „monatsfrist“ (Edge funkcija „vertrag“; produljenje je u Paddleu već isključeno) → pristup prestaje na taj dan, i Familyju,
--    a u adminu nastaje stavka povrata za vrijeme nakon tog dana. Poništi li se otkaz u Paddleu, oboje se vraća.
-- 2) Kad izjava nije prošla sama, isto radi gumb u adminu (samo ako je Paddle već javio otkaz).
-- 3) Uz svaku stavku datum i način uplate: Paddle vraća na karticu do 120 dana, na PayPal do 179; poslije doznaka.
-- Funkcije su složene iz stanja u bazi 24. 12. 2026. Ponovljivo.
begin;
alter table public.entitlements add column if not exists kuendigung_zum timestamptz;   -- dan prestanka uz mjesec dana
alter table public.entitlements add column if not exists kuendigung_am timestamptz;    -- kad je izjavljeno
alter table public.entitlements add column if not exists kuendigung_bis timestamptz;   -- ends_at prije skraćivanja (za izračun povrata)
alter table public.paddle_zahlungen add column if not exists zahlart text;             -- card, paypal … (Paddle method_details.type)
alter table public.erstattungen drop constraint if exists erstattungen_quelle_check;
alter table public.erstattungen add constraint erstattungen_quelle_check check (quelle in ('spieler', 'admin', 'sperre', 'kuendigung'));

CREATE OR REPLACE FUNCTION public.paddle_zahlung_speichern(p_tx jsonb)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_betrag bigint := coalesce(nullif(p_tx->'details'->'totals'->>'grand_total', ''), nullif(p_tx->'details'->'totals'->>'total', ''))::bigint;
  v_am timestamptz := coalesce((p_tx->>'billed_at')::timestamptz, (p_tx->>'created_at')::timestamptz, now());
  v_von timestamptz := coalesce((p_tx->'billing_period'->>'starts_at')::timestamptz, v_am);
  v_bis timestamptz := (p_tx->'billing_period'->>'ends_at')::timestamptz;
  c jsonb;
  v_art text;
begin
  if p_tx->>'subscription_id' is null or coalesce(v_betrag, 0) <= 0 then return; end if;   -- paket ili promjena načina plaćanja
  if v_bis is null then
    select i->'price'->'billing_cycle' into c from jsonb_array_elements(coalesce(p_tx->'items', '[]'::jsonb)) i
     where i->'price'->'billing_cycle'->>'interval' is not null limit 1;
    if c is null then return; end if;
    v_bis := v_von + (coalesce(c->>'frequency', '1') || ' ' || (c->>'interval'))::interval;
  end if;
  select x->'method_details'->>'type' into v_art from jsonb_array_elements(coalesce(p_tx->'payments', '[]'::jsonb)) x
   where x->>'status' = 'captured' order by x->>'captured_at' desc nulls last limit 1;
  insert into public.paddle_zahlungen as z (transaction_id, subscription_id, betrag, waehrung, von, bis, am, zahlart)
  values (p_tx->>'id', p_tx->>'subscription_id', v_betrag, p_tx->>'currency_code', v_von, v_bis, v_am, v_art)
  on conflict (transaction_id) do update set zahlart = excluded.zahlart where z.zahlart is null and excluded.zahlart is not null;
end;
$function$;

CREATE OR REPLACE FUNCTION public.erstattung_berechnen(e entitlements, p_art text DEFAULT 'rest'::text, p_von timestamp with time zone DEFAULT NULL::timestamp with time zone, p_bis timestamp with time zone DEFAULT NULL::timestamp with time zone)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  z public.paddle_zahlungen;
  v_bis timestamptz := coalesce(e.kuendigung_bis, e.ends_at) - interval '3 days';      -- 3 dana rezerve iz paddle_ereignis; 105-11: plaćeno razdoblje, ne skraćeni pristup
  v_von timestamptz;
  v_start timestamptz := p_von;
  v_periode integer;
  v_rest integer;
  v_tage integer;
  v_frei integer := 0;       -- dani koji su već vraćeni
  v_abzug bigint := 0;       -- iznosi koji su za isto već vraćeni
  v_bereits bigint := 0;
  tz constant text := 'Europe/Berlin';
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
  if v_start is null then     -- brisanje računa usred duge blokade: broji se od njezina početka
    select s.seit into v_start from public.spieler_sperre s
     where s.user_id = e.user_id and s.stufe = 'hart' and (s.bis is null or (s.bis > now() and s.bis > s.seit + interval '7 days 1 hour'));
    v_start := coalesce(v_start, now());
  end if;
  v_periode := greatest(1, (v_bis at time zone tz)::date - (v_von at time zone tz)::date);
  v_rest := case when v_bis <= now() then 0
                 else greatest(0, least(v_periode, (v_bis at time zone tz)::date - (v_start at time zone tz)::date)) end;
  if p_art = 'tage' then
    v_tage := case when v_bis <= now() then 0 else greatest(0, ceil((extract(epoch from p_bis - v_start) - 3600) / 86400))::integer end;   -- započeti dan se broji, do 1 h ne
    if e.cancel_at is not null then v_tage := least(v_tage, v_rest); end if;         -- otkazana: nakon kraja razdoblja nema više što vratiti
    if e.kuendigung_zum is not null then   -- 105-11: vrijeme nakon tog dana vraća se zasebno
      v_tage := least(v_tage, greatest(0, (e.kuendigung_zum at time zone tz)::date - (v_start at time zone tz)::date));
    end if;
    select coalesce(sum(r.betrag_cent), 0) into v_abzug from public.erstattungen r
     where r.paddle_abo = e.external_subscription_id and r.status = 'erledigt' and r.art = 'tage' and r.sperre_von = v_start;
  else
    v_tage := v_rest;
    select coalesce(sum(greatest(0, (least(r.sperre_bis, v_bis) at time zone tz)::date - (greatest(r.sperre_von, v_start) at time zone tz)::date)), 0)::integer
      into v_frei from public.erstattungen r
     where r.paddle_abo = e.external_subscription_id and r.status = 'erledigt' and r.art = 'tage' and r.betrag_cent > 0;
    select coalesce(sum(r.betrag_cent), 0) into v_abzug from public.erstattungen r
     where r.paddle_abo = e.external_subscription_id and r.status = 'erledigt' and r.art = 'rest' and r.periode_bis = v_bis;
  end if;
  return jsonb_build_object(
    'art', p_art, 'von', v_start, 'periode_bis', v_bis, 'tage_periode', v_periode, 'tage_rest', v_tage,
    'preis_cent', z.betrag, 'waehrung', z.waehrung, 'bereits_cent', v_bereits, 'zahlung_am', z.am, 'zahlart', z.zahlart,
    'vorschlag_cent', case when v_tage = 0 then 0 when z.betrag is null then null
      else greatest(0, least(z.betrag - v_bereits, ceil(z.betrag::numeric * greatest(0, v_tage - v_frei) / v_periode) - v_abzug))::integer end,
    'familie', exists (select 1 from public.familien f where f.pretplata = e.id) or coalesce(e.note, '') = 'Paddle Family');
end;
$function$;

CREATE OR REPLACE FUNCTION public.erstattung_erfassen(e entitlements, p_quelle text, p_art text DEFAULT 'rest'::text, p_von timestamp with time zone DEFAULT NULL::timestamp with time zone, p_bis timestamp with time zone DEFAULT NULL::timestamp with time zone)
 RETURNS bigint
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v jsonb := public.erstattung_berechnen(e, p_art, p_von, p_bis);
  v_id bigint;
  v_frist boolean := p_quelle = 'kuendigung';
begin
  -- 105-11: povrat nakon otkaza uz mjesec dana je svoja stavka; brisanje računa obuhvaća i nju
  if v_frist then
    select r.id into v_id from public.erstattungen r
     where r.paddle_abo = e.external_subscription_id and r.status = 'offen' and r.quelle <> 'kuendigung' and r.art = 'rest' limit 1;
    if v_id is not null then return v_id; end if;   -- cijeli ostatak se već vraća
  end if;
  select r.id into v_id from public.erstattungen r
   where r.paddle_abo = e.external_subscription_id and r.status = 'offen'
     and (r.sperre_bis is null or r.sperre_bis > now() or r.sperre_von = (v ->> 'von')::timestamptz)
     and (p_quelle = 'admin' or (r.quelle = 'kuendigung') = v_frist)
   order by r.id desc limit 1 for update;
  if v_id is null then
    insert into public.erstattungen (quelle, paddle_kunde, paddle_abo) values (p_quelle, e.external_customer_id, e.external_subscription_id)
    returning id into v_id;
  end if;
  update public.erstattungen r
     set quelle = p_quelle, plan = e.plan, periode_bis = (v ->> 'periode_bis')::timestamptz, tage_rest = (v ->> 'tage_rest')::integer,
         tage_periode = (v ->> 'tage_periode')::integer, preis_cent = (v ->> 'preis_cent')::integer, vorschlag_cent = (v ->> 'vorschlag_cent')::integer,
         waehrung = v ->> 'waehrung', bereits_cent = (v ->> 'bereits_cent')::bigint, familie = (v ->> 'familie')::boolean,
         art = p_art, sperre_von = case when p_quelle = 'sperre' then p_von end, sperre_bis = case when p_quelle = 'sperre' then p_bis end
   where r.id = v_id;
  if p_quelle = 'admin' or (p_quelle = 'sperre' and p_art = 'rest') then
    update public.erstattungen r set status = 'erledigt', betrag_cent = 0, erledigt_am = now(), erledigt_von = (select auth.uid())
     where r.paddle_abo = e.external_subscription_id and r.status = 'offen' and r.id <> v_id
       and (r.quelle = 'kuendigung' or p_quelle = 'admin' and (r.sperre_bis is null or r.sperre_bis > now() or r.sperre_von = (v ->> 'von')::timestamptz));
  end if;
  return v_id;
end;
$function$;

-- stavka za vrijeme nakon dana prestanka; već vraćeno se odbija, bez iznosa nema stavke
create or replace function public.erstattung_frist(e public.entitlements)
 returns void
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v jsonb;
begin
  if e.kuendigung_zum is null or e.external_subscription_id is null then return; end if;
  v := public.erstattung_berechnen(e, 'rest', e.kuendigung_zum);
  if (v ->> 'tage_rest')::integer > 0 and coalesce((v ->> 'vorschlag_cent')::integer, 1) > 0 then
    perform public.erstattung_erfassen(e, 'kuendigung', 'rest', e.kuendigung_zum);
  end if;
end;
$function$;

CREATE OR REPLACE FUNCTION public.erstattung_sperre(p_user uuid, p_von timestamp with time zone, p_bis timestamp with time zone, p_dauerhaft boolean, p_war_hart boolean)
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  e public.entitlements;
  v jsonb;
  v_art text := case when p_dauerhaft then 'rest' when p_bis > p_von + interval '7 days 1 hour' then 'tage' end;
begin
  if not p_war_hart then return null; end if;
  select x.* into e from public.entitlements x
   where x.user_id = p_user and x.entitlement_key = 'abo' and x.source = 'abo' and x.status in ('active', 'grace') and x.ends_at > now()
   order by x.ends_at desc limit 1;
  if e.id is null then return null; end if;
  if v_art is not null then
    v := public.erstattung_berechnen(e, v_art, p_von, p_bis);
    if (v ->> 'tage_rest')::integer > 0 and coalesce((v ->> 'vorschlag_cent')::integer, 1) > 0 then
      perform public.erstattung_erfassen(e, 'sperre', v_art, p_von, p_bis);
      if v_art = 'tage' then perform public.erstattung_frist(e); end if;   -- 105-11: trajna blokada pretvorena u kraću
      return v_art;
    end if;
  end if;
  -- blokada je ispala kratka ili je već sve vraćeno: otvorena stavka te blokade više ne vrijedi
  update public.erstattungen r set status = 'erledigt', betrag_cent = 0, erledigt_am = now(), erledigt_von = (select auth.uid())
   where r.paddle_abo = e.external_subscription_id and r.status = 'offen' and r.quelle = 'sperre' and r.sperre_von = p_von;
  perform public.erstattung_frist(e);   -- 105-11: ukinuta trajna blokada ne smije odnijeti povrat nakon otkaza
  return null;
exception when others then
  perform public.fs_fehler(null, 'erstattung', sqlerrm);
  return null;
end;
$function$;

-- pristup prestaje na p_zum (raniji već zabilježen dan ostaje). Vraća stvarni dan; null = pretplata nije nađena
create or replace function public.kuendigung_frist(p_abo text, p_zum timestamptz, p_am timestamptz)
 returns timestamptz
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  e public.entitlements;
begin
  select * into e from public.entitlements x
   where x.external_subscription_id = p_abo and x.source = 'abo' and x.plan = 'jahr' and x.status in ('active', 'grace')
     and coalesce(x.kuendigung_bis, x.ends_at) - interval '3 days' > p_zum for update;
  if not found then return null; end if;
  if e.kuendigung_zum is not null and e.kuendigung_zum <= p_zum then return e.kuendigung_zum; end if;
  update public.entitlements x
     set kuendigung_bis = coalesce(x.kuendigung_bis, x.ends_at), kuendigung_zum = p_zum, kuendigung_am = p_am,
         ends_at = p_zum, cancel_at = p_zum, updated_at = now()
   where x.id = e.id returning * into e;
  perform public.erstattung_frist(e);
  return e.kuendigung_zum;
end;
$function$;

-- vraća dan prestanka koji stvarno vrijedi (Edge funkcija ga piše u potvrdu)
drop function if exists public.vertrag_ergebnis(bigint, jsonb);
create function public.vertrag_ergebnis(p_id bigint, p jsonb)
 returns timestamptz
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v public.vertrag_erklaerungen;
  v_tag timestamptz;
begin
  update public.vertrag_erklaerungen v0
     set abos = coalesce(p -> 'abos', v0.abos),
         paddle_abo = coalesce(p ->> 'paddle_abo', v0.paddle_abo),
         ende = coalesce((p ->> 'ende')::timestamptz, v0.ende),
         ergebnis = coalesce(p ->> 'ergebnis', v0.ergebnis),
         mail_am = case when (p ->> 'mail')::boolean then now() else v0.mail_am end,
         status = case when (p ->> 'erledigt')::boolean then 'erledigt' else v0.status end,
         erledigt_am = case when (p ->> 'erledigt')::boolean then now() else v0.erledigt_am end
   where v0.id = p_id returning * into v;
  if p ->> 'ergebnis' = 'monatsfrist' then
    begin
      v_tag := public.kuendigung_frist(v.paddle_abo, v.ende, v.am);
      if v_tag <> v.ende then update public.vertrag_erklaerungen set ende = v_tag where id = p_id; end if;
    exception when others then
      v_tag := null;
      perform public.fs_fehler(null, 'erstattung', sqlerrm);   -- izjava i ishod ostaju zapisani, zadatak je otvoren
    end;
  end if;
  return coalesce(v_tag, v.ende);
end;
$function$;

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
  v_kbis timestamptz;   -- 105-11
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
      if v_alt.kuendigung_zum is not null then
        -- 105-11: otkaz uz mjesec dana skraćuje pristup; obavijest bez zakazanog otkaza (nakon izjave) znači da je otkaz poništen
        if v_status in ('active', 'grace') and v_cancel is null and v_zeit > v_alt.kuendigung_am + interval '1 minute' then
          v_alt.kuendigung_zum := null; v_alt.kuendigung_am := null;
          update public.erstattungen set status = 'erledigt', betrag_cent = 0, erledigt_am = now()
           where paddle_abo = v_sub and status = 'offen' and quelle = 'kuendigung';
        else
          v_kbis := case when v_status in ('active', 'grace') then v_bis else v_alt.kuendigung_bis end;
          v_bis := least(v_bis, v_alt.kuendigung_zum); v_cancel := v_alt.kuendigung_zum;
        end if;
      end if;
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
          kuendigung_zum = v_alt.kuendigung_zum, kuendigung_am = v_alt.kuendigung_am, kuendigung_bis = v_kbis,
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
                         r.waehrung, r.familie, r.bereits_cent, r.art, r.sperre_von, r.sperre_bis, r.paddle_kunde, r.paddle_abo, r.status,
                         b.am as zahlung_am, b.zahlart,   -- 105-11: ide li povrat još preko Paddlea
                         -- 105-02: što je Paddle otad javio kao vraćeno i teče li pretplata još (nije otkazana)
                         (select sum(a.betrag) from public.paddle_anpassungen a
                           where a.subscription_id = r.paddle_abo and a.aktion = 'refund' and a.status = 'approved' and a.am >= r.am) as paddle_erstattet,
                         exists (select 1 from public.entitlements e where e.external_subscription_id = r.paddle_abo
                                    and e.status in ('active', 'grace') and e.ends_at > now() and e.cancel_at is null) as abo_laeuft, r.betrag_cent, r.ref, r.notiz, r.erledigt_am
                    from public.erstattungen r
                    left join lateral (select x.am, x.zahlart from public.paddle_zahlungen x
                                        where x.subscription_id = r.paddle_abo and x.bis = r.periode_bis order by x.am desc limit 1) b on true
                   where coalesce(p_alle, false) or r.status = 'offen' or r.am > now() - interval '30 days'
                   order by r.id desc limit 100) x);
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
  v_quelle text;
  v_abo text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_betrag_cent is null or p_betrag_cent < 0 then raise exception 'admin:erstattung'; end if;
  if p_betrag_cent > 0 and v_ref is null then raise exception 'admin:erstattung_ref'; end if;
  update public.erstattungen r
     set status = 'erledigt', betrag_cent = p_betrag_cent, ref = v_ref, notiz = nullif(btrim(coalesce(p_notiz, '')), ''),
         erledigt_am = now(), erledigt_von = (select auth.uid())
   where r.id = p_id and r.status = 'offen'
  returning r.waehrung, r.quelle, r.paddle_abo into v_waehrung, v_quelle, v_abo;
  if not found then raise exception 'admin:unbekannt'; end if;
  if v_quelle = 'kuendigung' then   -- 105-11: povratom je riješena i izjava
    update public.vertrag_erklaerungen set status = 'erledigt', erledigt_am = now(), erledigt_von = (select auth.uid())
     where status = 'offen' and ergebnis = 'monatsfrist' and paddle_abo = v_abo;
  end if;
  perform public.admin_protokoll_schreiben('erstattung', null, 'Erstattung #' || p_id,
    jsonb_build_object('erstattung_cent', p_betrag_cent, 'waehrung', v_waehrung, 'ref', v_ref));
  return jsonb_build_object('erledigt', true);
end;
$function$;

-- godišnje pretplate nakon produljenja na koje se izjava može primijeniti (nije prošla sama)
create or replace function public.vertrag_frist_abos(v public.vertrag_erklaerungen)
 returns jsonb
 language sql
 stable security definer
 set search_path to ''
as $function$
  select coalesce(jsonb_agg(e.external_subscription_id order by e.id), '[]'::jsonb) from public.entitlements e
   where v.status = 'offen' and v.art = 'kuendigung' and v.weise = 'ordentlich' and v.zum = 'frueh' and v.ergebnis is distinct from 'monatsfrist'
     and (v.abos ? e.external_subscription_id or public.vertrag_abos(v.email) ? e.external_subscription_id)
     and e.source = 'abo' and e.plan = 'jahr' and e.status in ('active', 'grace') and e.kuendigung_zum is null
     and e.starts_at < e.ends_at - interval '3 days' - interval '1 year' - interval '1 day'
     and v.am + interval '1 month' < e.ends_at - interval '3 days';
$function$;

create or replace function public.admin_vertrag_frist(p_id bigint, p_abo text)
 returns jsonb
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v public.vertrag_erklaerungen;
  v_tag timestamptz;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into v from public.vertrag_erklaerungen where id = p_id for update;
  if v.id is null or not (public.vertrag_frist_abos(v) ? p_abo) then raise exception 'admin:unbekannt'; end if;
  if exists (select 1 from public.entitlements e where e.external_subscription_id = p_abo and e.cancel_at is null) then raise exception 'admin:abo_laeuft'; end if;
  v_tag := public.kuendigung_frist(p_abo, v.am + interval '1 month', v.am);
  if v_tag is null then raise exception 'admin:unbekannt'; end if;
  update public.vertrag_erklaerungen set ergebnis = 'monatsfrist', paddle_abo = p_abo, ende = v_tag where id = p_id;
  perform public.admin_protokoll_schreiben('vertrag', null, 'Erklärung #' || p_id, jsonb_build_object('bis', v_tag));
  return jsonb_build_object('ende', v_tag);
end;
$function$;

create or replace function public.admin_vertraege()
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (select coalesce(jsonb_agg(to_jsonb(x) order by (x.status = 'offen') desc, x.id desc), '[]'::jsonb)
            from (select v.id, v.am, v.art, v.weise, v.grund, v.name, v.email, v.plan, v.zum, v.zum_datum, v.sprache, v.abos, v.paddle_abo,
                         v.ende, v.ergebnis, v.mail_am, v.status, v.notiz, v.erledigt_am, public.vertrag_frist_abos(v) as frist_abos
                    from public.vertrag_erklaerungen v
                   where v.status = 'offen' or v.am > now() - interval '30 days'
                   order by (v.status = 'offen') desc, v.id desc limit 200) x);
end;
$function$;

revoke all on function public.vertrag_ergebnis(bigint, jsonb), public.kuendigung_frist(text, timestamptz, timestamptz),
  public.erstattung_frist(public.entitlements), public.vertrag_frist_abos(public.vertrag_erklaerungen) from public, anon, authenticated;
grant execute on function public.vertrag_ergebnis(bigint, jsonb) to service_role;
revoke all on function public.admin_vertrag_frist(bigint, text) from public, anon;
grant execute on function public.admin_vertrag_frist(bigint, text) to authenticated;
commit;

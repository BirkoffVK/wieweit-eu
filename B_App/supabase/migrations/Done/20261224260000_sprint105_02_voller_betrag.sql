-- Popravak 105-02 (24. 12. 2026, proba u Sandboxu): pun povrat napravljen u Paddleovoj ploči javlja se kao 'partial' (stavke 'full').
-- Zato pun povrat određuje iznos: zbroj odobrenih povrata te uplate ≥ plaćeno. Ostatak funkcije nepromijenjen. Ponovljivo.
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
      -- 24. 12.: pun povrat iz Paddleove ploče stiže kao type 'partial' – vrijedi iznos: vraćeno ukupno koliko je plaćeno
      if not a.voll and (select coalesce(sum(x.betrag), 0) from public.paddle_anpassungen x
                          where x.transaction_id = a.transaction_id and x.aktion = 'refund' and x.status = 'approved') >= z.betrag then
        a.voll := true;
        update public.paddle_anpassungen set voll = true where adjustment_id = a.adjustment_id;
      end if;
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

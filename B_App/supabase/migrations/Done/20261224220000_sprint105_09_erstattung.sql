-- Sprint 105-09: povrat prema konačnim tekstovima (uvjeti 7, pravila o povratu).
-- 1) Blokada dulja od 7 dana (na određeno): povrat za DANE blokade, pretplata teče dalje. Skraćena ili ukinuta blokada: samo stvarni dani;
--    ostane li ukupno do 7 dana, stavka se zatvori s 0. Trajna blokada i brisanje računa: povrat za ostatak plaćenog razdoblja.
-- 2) Isti dani se ne vraćaju dvaput (već potvrđeni dani blokade odbijaju se od ostatka). Zaokruženo u korist igrača.
-- 3) mein_status: bezahlt_bis – do tada platitelj ne može sam izbrisati račun.
-- Novac i dalje vraća admin u Paddleu. Ponovljivo.
begin;
alter table public.erstattungen add column if not exists art text not null default 'rest';
alter table public.erstattungen add column if not exists sperre_von timestamptz;
alter table public.erstattungen add column if not exists sperre_bis timestamptz;
alter table public.erstattungen drop constraint if exists erstattungen_art_check;
alter table public.erstattungen add constraint erstattungen_art_check check (art in ('rest', 'tage'));

drop function if exists public.erstattung_erfassen(public.entitlements, text);
drop function if exists public.erstattung_berechnen(public.entitlements);

-- p_art 'rest' = ostatak razdoblja (od početka trajne blokade ili od danas), 'tage' = dani od p_von do p_bis
create or replace function public.erstattung_berechnen(e public.entitlements, p_art text default 'rest', p_von timestamptz default null, p_bis timestamptz default null)
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
declare
  z public.paddle_zahlungen;
  v_bis timestamptz := e.ends_at - interval '3 days';      -- 3 dana rezerve iz paddle_ereignis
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
    'preis_cent', z.betrag, 'waehrung', z.waehrung, 'bereits_cent', v_bereits,
    'vorschlag_cent', case when v_tage = 0 then 0 when z.betrag is null then null
      else greatest(0, least(z.betrag - v_bereits, ceil(z.betrag::numeric * greatest(0, v_tage - v_frei) / v_periode) - v_abzug))::integer end,
    'familie', exists (select 1 from public.familien f where f.pretplata = e.id) or coalesce(e.note, '') = 'Paddle Family');
end;
$function$;

-- jedna otvorena stavka po slučaju: promjena blokade ili brisanje je osvježi; završena ranija blokada ostaje zasebna stavka
create or replace function public.erstattung_erfassen(e public.entitlements, p_quelle text, p_art text default 'rest', p_von timestamptz default null, p_bis timestamptz default null)
 returns bigint
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v jsonb := public.erstattung_berechnen(e, p_art, p_von, p_bis);
  v_id bigint;
begin
  select r.id into v_id from public.erstattungen r
   where r.paddle_abo = e.external_subscription_id and r.status = 'offen'
     and (r.sperre_bis is null or r.sperre_bis > now() or r.sperre_von = (v ->> 'von')::timestamptz)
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
  return v_id;
end;
$function$;

-- nakon svake promjene tvrde blokade; vraća 'tage', 'rest' ili null (nema povrata). Greška ne smije spriječiti blokadu.
create or replace function public.erstattung_sperre(p_user uuid, p_von timestamptz, p_bis timestamptz, p_dauerhaft boolean, p_war_hart boolean)
 returns text
 language plpgsql
 security definer
 set search_path to ''
as $function$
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
      return v_art;
    end if;
  end if;
  -- blokada je ispala kratka ili je već sve vraćeno: otvorena stavka te blokade više ne vrijedi
  update public.erstattungen r set status = 'erledigt', betrag_cent = 0, erledigt_am = now(), erledigt_von = (select auth.uid())
   where r.paddle_abo = e.external_subscription_id and r.status = 'offen' and r.quelle = 'sperre' and r.sperre_von = p_von;
  return null;
exception when others then
  perform public.fs_fehler(null, 'erstattung', sqlerrm);
  return null;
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
  v_erstattung text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.profiles p where p.id = p_user) then raise exception 'admin:unbekannt'; end if;
  if p_user = (select auth.uid()) then raise exception 'admin:selbst'; end if;
  if p_stufe is null or p_stufe not in ('still', 'hart') then raise exception 'admin:stufe'; end if;
  if p_grund is null or p_grund not in ('name', 'liga', 'antworten', 'betrug', 'missbrauch', 'sonstiges') then raise exception 'admin:grund'; end if;
  if p_tage is not null and (p_tage < 1 or p_tage > 365) then raise exception 'admin:dauer'; end if;
  if v_notiz is null and (p_grund = 'sonstiges' or p_tage is null) then raise exception 'admin:notiz'; end if;

  -- produženje blokade koja još traje broji se od njezina početka (105-09: i `seit` ostaje početak)
  select s.seit into v_seit from public.spieler_sperre s where s.user_id = p_user and s.stufe = 'hart' and (s.bis is null or s.bis > now());

  insert into public.spieler_sperre as s (user_id, stufe, grund, notiz, seit, bis, admin_id)
  values (p_user, p_stufe, p_grund, v_notiz, case when p_stufe = 'hart' then coalesce(v_seit, now()) else now() end, v_bis, (select auth.uid()))
  on conflict (user_id) do update set
    stufe = excluded.stufe, grund = excluded.grund, notiz = excluded.notiz, seit = excluded.seit, bis = excluded.bis, admin_id = excluded.admin_id;

  perform public.admin_protokoll_schreiben('sperre', p_user, public.anzeige_name(p_user),
    jsonb_build_object('stufe', p_stufe, 'grund', p_grund, 'tage', p_tage, 'bis', v_bis, 'notiz', v_notiz));

  -- 105-09: povrat za dane blokade ili (trajno) za ostatak razdoblja; i kad se blokada skrati, produži ili ublaži
  v_erstattung := public.erstattung_sperre(p_user, coalesce(v_seit, now()), case when p_stufe = 'hart' then v_bis else now() end, p_stufe = 'hart' and v_bis is null, v_seit is not null or p_stufe = 'hart');
  return jsonb_build_object('stufe', p_stufe, 'grund', p_grund, 'bis', v_bis, 'erstattung', v_erstattung);
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_sperre_aufheben(p_user uuid, p_notiz text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_alt public.spieler_sperre;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  delete from public.spieler_sperre s where s.user_id = p_user returning s.* into v_alt;
  if v_alt.user_id is null then raise exception 'admin:keine_sperre'; end if;
  if v_alt.stufe = 'hart' and (v_alt.bis is null or v_alt.bis > now()) then
    perform public.erstattung_sperre(p_user, v_alt.seit, now(), false, true);   -- 105-09: vrijede samo stvarni dani
  end if;
  perform public.admin_protokoll_schreiben('sperre_aufgehoben', p_user, public.anzeige_name(p_user),
    jsonb_build_object('stufe', v_alt.stufe, 'grund', v_alt.grund, 'notiz', nullif(btrim(coalesce(p_notiz, '')), '')));
  return jsonb_build_object('aufgehoben', true);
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
              -- 105-09: do kada je plaćeno (ends_at ima 3 dana rezerve); do tada platitelj ne može sam izbrisati račun
              'bezahlt_bis', case when a.source = 'abo' and a.status = 'active' and a.ends_at > now() then coalesce(a.cancel_at, a.ends_at - interval '3 days') end,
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

revoke all on function public.erstattung_berechnen(public.entitlements, text, timestamptz, timestamptz),
  public.erstattung_erfassen(public.entitlements, text, text, timestamptz, timestamptz),
  public.erstattung_sperre(uuid, timestamptz, timestamptz, boolean, boolean) from public, anon, authenticated;
notify pgrst, 'reload schema';
commit;

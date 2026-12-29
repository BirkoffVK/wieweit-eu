-- Sprint 105-10 (24. 12. 2026): otkaz (§ 312k BGB) i odustanak (§ 356a BGB) bez prijave.
-- Obrasce /cancel/ i /withdraw/ prikazuje Worker, izjavu prima Edge funkcija „vertrag“ (samo ona ima pristup ovim funkcijama).
-- Izjava se najprije upiše, tek onda se traži pretplata i šalje potvrda: ništa se ne gubi ako Paddle ili e-pošta ne odgovore.
-- IP adresa se ne sprema. Ponovno izvođenje ne mijenja podatke.

create table if not exists public.vertrag_erklaerungen (
  id bigint generated always as identity primary key,
  nr uuid not null unique,                      -- oznaka obrasca: isti obrazac poslan dvaput = jedna izjava
  am timestamptz not null default now(),
  art text not null check (art in ('kuendigung', 'widerruf')),
  weise text check (weise in ('ordentlich', 'ausserordentlich')),
  grund text,
  name text not null,
  email text not null,
  plan text not null check (plan in ('solo_monat', 'solo_jahr', 'family_monat', 'family_jahr', 'unbekannt')),
  zum text check (zum in ('frueh', 'periode', 'datum')),
  zum_datum date,
  sprache text not null,
  zone text not null default 'Europe/Berlin',
  abos jsonb not null default '[]'::jsonb,      -- nađene pretplate (Paddle oznake)
  paddle_abo text,                              -- točno jedna nađena
  ende timestamptz,                             -- dan prestanka, ako je poznat
  ergebnis text,                                -- beendet | schon_beendet | monatsfrist | kein_abo | mehrere | von_hand | paddle_fehler
  mail_am timestamptz,
  status text not null default 'offen' check (status in ('offen', 'erledigt')),
  notiz text,
  erledigt_am timestamptz,
  erledigt_von uuid
);
create index if not exists vertrag_erklaerungen_email on public.vertrag_erklaerungen (lower(email), am);
create index if not exists vertrag_erklaerungen_am on public.vertrag_erklaerungen (am);
alter table public.vertrag_erklaerungen enable row level security;
revoke all on public.vertrag_erklaerungen from public, anon, authenticated;

-- Upis. Vraća {id, am, neu, mail} ili {fehler:'zu_viele'}: najviše 5 izjava po e-pošti u 24 h i 300 ukupno u satu;
-- mail = false kad je u zadnjem satu već poslano 60 potvrda (izjava vrijedi, potvrdu šalje Kresimir).
create or replace function public.vertrag_neu(p jsonb)
returns jsonb language plpgsql security definer set search_path to '' as $f$
declare
  v public.vertrag_erklaerungen;
begin
  select * into v from public.vertrag_erklaerungen where nr = (p ->> 'nr')::uuid;
  if found then return to_jsonb(v) || jsonb_build_object('neu', false); end if;
  perform pg_advisory_xact_lock(hashtextextended('vertrag:' || lower(p ->> 'email'), 0));
  if (select count(*) from public.vertrag_erklaerungen where lower(email) = lower(p ->> 'email') and am > now() - interval '24 hours') >= 5
     or (select count(*) from public.vertrag_erklaerungen where am > now() - interval '1 hour') >= 300 then
    return jsonb_build_object('fehler', 'zu_viele');
  end if;
  insert into public.vertrag_erklaerungen (nr, art, weise, grund, name, email, plan, zum, zum_datum, sprache, zone)
  values ((p ->> 'nr')::uuid, p ->> 'art', p ->> 'weise', nullif(p ->> 'grund', ''), p ->> 'name', p ->> 'email', p ->> 'plan',
          p ->> 'zum', (p ->> 'zum_datum')::date, p ->> 'sprache', p ->> 'zone')
  on conflict (nr) do nothing
  returning * into v;
  if v.id is null then
    select * into v from public.vertrag_erklaerungen where nr = (p ->> 'nr')::uuid;
    return to_jsonb(v) || jsonb_build_object('neu', false);
  end if;
  return to_jsonb(v) || jsonb_build_object('neu', true, 'mail',
    (select count(*) from public.vertrag_erklaerungen where mail_am > now() - interval '1 hour') < 60);
end;
$f$;

-- Pretplate računa s tom e-poštom u igri (kad je u Paddleu plaćeno drugom adresom)
create or replace function public.vertrag_abos(p_email text)
returns jsonb language sql stable security definer set search_path to '' as $f$
  select coalesce(jsonb_agg(distinct e.external_subscription_id), '[]'::jsonb)
    from auth.users u
    join public.entitlements e on e.user_id = u.id
   where lower(u.email) = lower(p_email) and e.external_subscription_id is not null
     and e.status in ('active', 'grace') and e.ends_at > now();
$f$;

create or replace function public.vertrag_ergebnis(p_id bigint, p jsonb)
returns void language sql security definer set search_path to '' as $f$
  update public.vertrag_erklaerungen v
     set abos = coalesce(p -> 'abos', v.abos),
         paddle_abo = coalesce(p ->> 'paddle_abo', v.paddle_abo),
         ende = coalesce((p ->> 'ende')::timestamptz, v.ende),
         ergebnis = coalesce(p ->> 'ergebnis', v.ergebnis),
         mail_am = case when (p ->> 'mail')::boolean then now() else v.mail_am end,
         status = case when (p ->> 'erledigt')::boolean then 'erledigt' else v.status end,
         erledigt_am = case when (p ->> 'erledigt')::boolean then now() else v.erledigt_am end
   where v.id = p_id;
$f$;

create or replace function public.admin_vertraege()
returns jsonb language plpgsql stable security definer set search_path to '' as $f$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (select coalesce(jsonb_agg(to_jsonb(x) order by (x.status = 'offen') desc, x.id desc), '[]'::jsonb)
            from (select v.id, v.am, v.art, v.weise, v.grund, v.name, v.email, v.plan, v.zum, v.zum_datum, v.sprache, v.abos, v.paddle_abo,
                         v.ende, v.ergebnis, v.mail_am, v.status, v.notiz, v.erledigt_am
                    from public.vertrag_erklaerungen v
                   where v.status = 'offen' or v.am > now() - interval '30 days'
                   order by (v.status = 'offen') desc, v.id desc limit 200) x);
end;
$f$;

create or replace function public.admin_vertrag_erledigen(p_id bigint, p_notiz text default null)
returns jsonb language plpgsql security definer set search_path to '' as $f$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  update public.vertrag_erklaerungen
     set status = 'erledigt', notiz = nullif(btrim(coalesce(p_notiz, '')), ''), erledigt_am = now(), erledigt_von = (select auth.uid())
   where id = p_id and status = 'offen';
  if not found then raise exception 'admin:unbekannt'; end if;
  perform public.admin_protokoll_schreiben('vertrag', null, 'Erklärung #' || p_id, '{}'::jsonb); -- bez imena i e-pošte
  return jsonb_build_object('erledigt', true);
end;
$f$;

revoke all on function public.vertrag_neu(jsonb), public.vertrag_abos(text), public.vertrag_ergebnis(bigint, jsonb) from public, anon, authenticated;
grant execute on function public.vertrag_neu(jsonb), public.vertrag_abos(text), public.vertrag_ergebnis(bigint, jsonb) to service_role;
revoke all on function public.admin_vertraege(), public.admin_vertrag_erledigen(bigint, text) from public, anon;
grant execute on function public.admin_vertraege(), public.admin_vertrag_erledigen(bigint, text) to authenticated;

-- „Danas“ u adminu: otvorene izjave kao zadatak (ostatak funkcije nepromijenjen, stanje iz baze 24. 12. 2026)
CREATE OR REPLACE FUNCTION public.admin_heute(p_spiel text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_heute date := public.game_today();
  v_spiel text := coalesce(nullif(p_spiel, ''), public.standard_spiel()); -- plan dana i broj dana: izabrana ili glavna igra
  v_beginn timestamptz := (v_heute::timestamp at time zone public.standard_zone());
  v_cron jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;

  -- noćni poslovi (pg_cron): zadnje izvođenje svakog posla igre; bez pristupa shemi cron → null (ekran radi i bez semafora)
  begin
    execute $q$
      select coalesce(jsonb_agg(jsonb_build_object('job', j.jobname, 'status', d.status, 'start', d.start_time, 'ende', d.end_time)
                                order by j.jobname), '[]'::jsonb)
        from cron.job j
        left join lateral (select r.status, r.start_time, r.end_time from cron.job_run_details r
                            where r.jobid = j.jobid order by r.start_time desc limit 1) d on true
       where j.jobname like 'wieweit-%'
    $q$ into v_cron;
  exception when others then
    v_cron := null;
  end;

  return jsonb_build_object(
    'heute', v_heute,
    'spiel', v_spiel,
    'tag', (select o.day_no from public.daily_offers o where o.igra = v_spiel and o.game_date = v_heute),
    -- odgovori za pregled (samo igre koje admin smije)
    'antworten', (select jsonb_build_object(
                     'offen', count(*),
                     'sicher', count(*) filter (where r.vorschlag_sicher),
                     'aelteste', min(r.first_entered_at))
                    from public.answer_reviews r join public.daily_offers o on o.id = r.daily_offer_id
                   where r.status = 'pending' and public.admin_spiel_erlaubt(o.igra)
                     and (p_spiel is null or public.spiel_haupt(o.igra) = p_spiel)),
    -- plan dana: zadnji objavljeni dan izabrane / glavne igre
    'plan_bis', (select max(o.game_date) from public.daily_offers o where o.igra = v_spiel and o.status <> 'draft'),
    -- zakupi partnera koji završavaju u sljedećih 7 dana
    'partner_enden', coalesce((select jsonb_agg(jsonb_build_object('id', b.id, 'name', b.name, 'spiel', b.spiel, 'fahrzeug', b.fahrzeug, 'bis', b.bis)
                                                order by b.bis, b.name)
                                 from public.sponsor_buchungen b
                                where not b.storniert and not coalesce(b.test, false)
                                  and b.bis between v_heute and v_heute + 7
                                  and public.admin_spiel_erlaubt(b.spiel)
                                  and (p_spiel is null or public.spiel_haupt(b.spiel) = p_spiel)), '[]'::jsonb),
    -- 105-10: otvorene izjave o otkazu i odustanku (obrasci bez prijave)
    'erklaerungen', (select jsonb_build_object('offen', count(*), 'aelteste', min(v.am)) from public.vertrag_erklaerungen v where v.status = 'offen'),
    'cron', v_cron,
    -- brojke dana (uživo)
    'zahlen', jsonb_build_object(
       -- 45-K6d: iz brojača dana – vožnje, odgovori i duel-pitanja dana se ne čitaju.
       -- aktivni: sve igre = živi brojač dana (statistik_tag 'alle'); izabrana igra = različiti igrači iz male tablice aktivnosti dana
       'aktive', case when p_spiel is null
                      then coalesce((select (st.werte ->> 'aktive')::numeric from public.statistik_tag st
                                      where st.datum = v_heute and st.spiel = 'alle'), 0)
                      else (select count(distinct a.user_id) from public.aktiv_tag a
                             where a.datum = v_heute and a.spiel <> 'alle'
                               and (a.spiel = 'duell' or public.spiel_haupt(a.spiel) = p_spiel)) end,
       'fahrten', coalesce((select sum((st.werte ->> 'fahrten')::numeric) from public.statistik_tag st
                             where st.datum = v_heute and st.spiel <> 'alle'
                               and public.admin_spiel_erlaubt(st.spiel)
                               and (p_spiel is null or public.spiel_haupt(st.spiel) = p_spiel)), 0),
       'duelle', coalesce((select (st.werte ->> 'duelle_neu')::numeric from public.statistik_tag st
                            where st.datum = v_heute and st.spiel = 'alle'), 0),
       'antworten', coalesce((select sum(z.n_total) from public.frage_zaehler z join public.daily_offers o on o.id = z.daily_offer_id
                               where o.game_date = v_heute
                                 and public.admin_spiel_erlaubt(o.igra)
                                 and (p_spiel is null or public.spiel_haupt(o.igra) = p_spiel)), 0))
  );
end;
$function$;

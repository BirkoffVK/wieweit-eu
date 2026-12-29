-- Sprint 105-05 (25. 12. 2026): rokovi brisanja iz pravila privatnosti (odjeljak 7).
-- Smije se pokrenuti više puta. NE BRIŠE NIŠTA: sva tri roka nastaju isključena (aktiv = false), uključuje ih Kresimir u adminu.
--   gast     gostujući profil: 12 mjeseci bez korištenja
--   sperre   ograničenje i zapisi o njemu: 12 mjeseci nakon isteka
--   zahlung  Paddleove obavijesti, uplate, povrati i izjave: 3 godine nakon kraja godine u kojoj je pretplata završila

create table if not exists public.loesch_fristen (
  art text primary key check (art in ('gast', 'sperre', 'zahlung')),
  wert integer not null,
  versprochen integer not null,          -- što piše u pravilima privatnosti (admin upozori ako je rok dulji)
  wert_min integer not null,
  wert_max integer not null,
  aktiv boolean not null default false,
  fertig_am date,                        -- te noći više nema što brisati
  letzter_lauf timestamptz,
  letzte_anzahl integer not null default 0,
  gesamt bigint not null default 0,
  check (wert between wert_min and wert_max)
);
alter table public.loesch_fristen enable row level security;   -- bez pravila: samo preko admin funkcija
revoke all on table public.loesch_fristen from public, anon, authenticated;
insert into public.loesch_fristen (art, wert, versprochen, wert_min, wert_max) values
  ('gast', 12, 12, 3, 60), ('sperre', 12, 12, 1, 60), ('zahlung', 3, 3, 1, 10)
on conflict (art) do nothing;

-- brisanje računa traži sve retke igrača; ove tablice rastu, a nisu imale indeks po igraču
create index if not exists journeys_owner_idx on public.journeys (owner_id);
create index if not exists fahrscheine_user_idx on public.fahrscheine (user_id);
create index if not exists fahrschein_buchungen_user_idx on public.fahrschein_buchungen (user_id);
create index if not exists paddle_events_sub_idx on public.paddle_events (subscription_id);

-- dan od kojeg se zapis smije izbrisati
create or replace function public.loeschfrist_tag(p_art text, p_ende timestamptz, p_wert integer)
 returns timestamptz language sql stable set search_path to ''
as $function$
  select case when p_art = 'zahlung'
    then (date_trunc('year', p_ende at time zone 'Europe/Berlin') + make_interval(years => p_wert + 1)) at time zone 'Europe/Berlin'
    else p_ende + make_interval(months => p_wert) end
$function$;

-- zadnje korištenje gosta. Sesija je potrebna jer gost koji samo gleda ne ostavlja drugi trag, a last_sign_in_at je dan prvog dolaska.
create or replace function public.gast_letzte_nutzung(p_user uuid)
 returns timestamptz language sql stable security definer set search_path to ''
as $function$
  select greatest(u.created_at, u.last_sign_in_at,
    (select max(greatest(s.created_at, s.updated_at, s.refreshed_at at time zone 'UTC')) from auth.sessions s where s.user_id = u.id),
    (select p.zuletzt_online from public.profiles p where p.id = u.id),
    (select max(greatest(j.created_at, j.hin_completed_at, j.rueck_completed_at)) from public.journeys j where j.owner_id = u.id),
    (select max(a.datum + 1)::timestamptz from public.aktiv_tag a where a.user_id = u.id),
    (select max(l.aktualisiert) from public.lern_fortschritt l where l.user_id = u.id),
    (select max(greatest(d.erstellt, d.beendet)) from public.duelle d where d.spieler_a = u.id or d.spieler_b = u.id))
    from auth.users u where u.id = p_user
$function$;

-- kraj pretplate: iz računa; ako je račun obrisan, iz Paddleovih zapisa
create or replace function public.abo_ende(p_sub text)
 returns timestamptz language sql stable security definer set search_path to ''
as $function$
  select coalesce(
    (select max(e.ends_at) from public.entitlements e where e.external_subscription_id = p_sub),
    (select max((x.payload -> 'data' ->> 'canceled_at')::timestamptz) from public.paddle_events x where x.subscription_id = p_sub),
    greatest(
      (select max(z.bis) from public.paddle_zahlungen z where z.subscription_id = p_sub),
      (select max(greatest(x.occurred_at, (x.payload -> 'data' -> 'current_billing_period' ->> 'ends_at')::timestamptz))
         from public.paddle_events x where x.subscription_id = p_sub)))
$function$;

-- svi zapisi s rokom i njihov kraj (dospjeli i oni koji tek dolaze). Otvoreni povrati i izjave se ne diraju.
create or replace function public.loeschfrist_liste(p_art text)
 returns table (tabelle text, id text, gruppe text, name text, ende timestamptz)
 language plpgsql stable security definer set search_path to ''
as $function$
begin
  if p_art = 'gast' then
    return query
      select 'profiles'::text, u.id::text, u.id::text, coalesce(public.anzeige_name(u.id), '–'), public.gast_letzte_nutzung(u.id)
        from auth.users u
       where u.is_anonymous
         and not exists (select 1 from public.admins a where a.user_id = u.id)
         and not exists (select 1 from public.entitlements e where e.user_id = u.id and e.source = 'abo' and e.status in ('active', 'grace') and e.ends_at > now());
  elsif p_art = 'sperre' then
    return query
      select 'spieler_sperre'::text, s.user_id::text, s.user_id::text, coalesce(public.anzeige_name(s.user_id), '–'), s.bis
        from public.spieler_sperre s where s.bis is not null
      union all
      -- zapis u dnevniku: vrijedi do sljedeće radnje istom igraču, inače do kraja ograničenja; trajno ograničenje koje još stoji nema kraj
      select 'admin_protokoll', a.id::text, coalesce(a.ziel_user::text, 'p' || a.id), coalesce(public.anzeige_name(a.ziel_user), a.ziel, '–'),
             coalesce((select max(s.bis) from public.spieler_sperre s where s.user_id = a.ziel_user),
                      (select min(n.am) from public.admin_protokoll n
                        where n.ziel_user = a.ziel_user and n.aktion in ('sperre', 'sperre_aufgehoben') and n.id > a.id),
                      (a.daten ->> 'bis')::timestamptz, a.am)
        from public.admin_protokoll a
       where a.aktion in ('sperre', 'sperre_aufgehoben')
         and not exists (select 1 from public.spieler_sperre s where s.user_id = a.ziel_user and s.bis is null);
  elsif p_art = 'zahlung' then
    return query
      with roh as (
        select 'paddle_zahlungen'::text t, z.transaction_id i, z.subscription_id s, public.abo_ende(z.subscription_id) e, greatest(z.bis, z.am) am
          from public.paddle_zahlungen z
        union all
        select 'paddle_anpassungen', x.adjustment_id, x.subscription_id, public.abo_ende(x.subscription_id), x.am from public.paddle_anpassungen x
        union all
        select 'erstattungen', r.id::text, r.paddle_abo, coalesce(public.abo_ende(r.paddle_abo), r.periode_bis), r.am
          from public.erstattungen r where r.status <> 'offen'
        union all
        select 'vertrag_erklaerungen', v.id::text, v.paddle_abo,
               coalesce((select max(public.abo_ende(b.s)) from (select v.paddle_abo s union select jsonb_array_elements_text(
                           case when jsonb_typeof(v.abos) = 'array' then v.abos else '[]'::jsonb end)) b), v.ende), v.am
          from public.vertrag_erklaerungen v where v.status <> 'offen'
        union all
        select 'paddle_events', p.event_id, p.subscription_id, public.abo_ende(p.subscription_id), p.occurred_at from public.paddle_events p
      )
      select roh.t, roh.i, coalesce(roh.s, roh.t || ':' || roh.i),
             coalesce((select public.anzeige_name(n.user_id) from public.entitlements n where n.external_subscription_id = roh.s limit 1), '–'),
             coalesce(roh.e, roh.am)
        from roh;
  end if;
end;
$function$;

-- noćni posao: samo uključeni rokovi, mali obrok; kad te noći više nema ničega, ostali pozivi odmah završe
create or replace function public.loeschfristen_lauf(p_max integer default 50)
 returns integer
 language plpgsql security definer set search_path to ''
as $function$
declare
  f public.loesch_fristen;
  r record;
  v_max integer := least(greatest(coalesce(p_max, 0), 0), 500);
  v_n integer;
  v_weg integer;
  v_fehler integer;
  v_summe integer := 0;
  v_grenze timestamptz;
begin
  if not pg_try_advisory_xact_lock(hashtext('loeschfristen_lauf')) then return 0; end if;
  for f in select * from public.loesch_fristen where aktiv and fertig_am is distinct from (now() at time zone 'UTC')::date order by art loop
    v_n := 0;
    v_fehler := 0;
    if f.art = 'gast' then
      v_grenze := now() - make_interval(months => f.wert);
      for r in
        select u.id from auth.users u
         where u.is_anonymous and u.created_at < v_grenze and (u.last_sign_in_at is null or u.last_sign_in_at < v_grenze)
           and not exists (select 1 from public.admins a where a.user_id = u.id)
           and not exists (select 1 from public.entitlements e where e.user_id = u.id and e.source = 'abo' and e.status in ('active', 'grace') and e.ends_at > now())
           and public.gast_letzte_nutzung(u.id) < v_grenze
      loop
        exit when v_n >= v_max or v_fehler >= 20;
        begin
          -- ponovna provjera u trenutku brisanja: gost se mogao vratiti ili prijaviti
          delete from auth.users u where u.id = r.id and u.is_anonymous and public.gast_letzte_nutzung(u.id) < v_grenze;   -- kaskadno sve igračevo
          get diagnostics v_weg = row_count;
          v_n := v_n + v_weg;
        exception when others then
          v_fehler := v_fehler + 1;
          perform public.fs_fehler(null, 'loeschfrist', 'gast: ' || sqlerrm);
        end;
      end loop;
    else
      begin
        -- cijela pretplata zajedno, Paddleove obavijesti zadnje: iz njih se čita kraj pretplate
        for r in
          select l.tabelle, l.id from public.loeschfrist_liste(f.art) l
           where public.loeschfrist_tag(f.art, l.ende, f.wert) <= now()
           order by l.gruppe, l.tabelle in ('paddle_events', 'spieler_sperre'), l.id
           limit v_max * 10
        loop
          case r.tabelle
            when 'spieler_sperre' then delete from public.spieler_sperre s where s.user_id = r.id::uuid and s.bis < now();
            when 'admin_protokoll' then delete from public.admin_protokoll a where a.id = r.id::bigint;
            when 'paddle_zahlungen' then delete from public.paddle_zahlungen z where z.transaction_id = r.id;
            when 'paddle_anpassungen' then delete from public.paddle_anpassungen x where x.adjustment_id = r.id;
            when 'erstattungen' then delete from public.erstattungen e where e.id = r.id::bigint;
            when 'vertrag_erklaerungen' then delete from public.vertrag_erklaerungen v where v.id = r.id::bigint;
            when 'paddle_events' then delete from public.paddle_events p where p.event_id = r.id;
          end case;
          get diagnostics v_weg = row_count;
          v_n := v_n + v_weg;
        end loop;
      exception when others then
        v_n := 0;
        perform public.fs_fehler(null, 'loeschfrist', f.art || ': ' || sqlerrm);
      end;
    end if;
    update public.loesch_fristen set
      letzte_anzahl = case when letzter_lauf >= date_trunc('day', now(), 'UTC') then letzte_anzahl else 0 end + v_n,
      letzter_lauf = now(), gesamt = gesamt + v_n,
      fertig_am = case when v_n < v_max then (now() at time zone 'UTC')::date end
     where art = f.art;
    v_summe := v_summe + v_n;
  end loop;
  return v_summe;
end;
$function$;

-- ---------- admin ----------
create or replace function public.admin_loeschfristen()
 returns jsonb language plpgsql stable security definer set search_path to ''
as $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (select jsonb_agg(to_jsonb(f) - 'fertig_am' order by f.art) from public.loesch_fristen f);
end;
$function$;

-- popis: koliko je dospjelo, čije je i kada dolazi sljedeće (na gumb, jer čita sve goste)
create or replace function public.admin_loeschfristen_vorschau()
 returns jsonb language plpgsql stable security definer set search_path to ''
as $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (select jsonb_object_agg(f.art, (
    with l as materialized (select x.*, public.loeschfrist_tag(f.art, x.ende, f.wert) tag from public.loeschfrist_liste(f.art) x),
         g as (select l.name, max(l.ende) ende, count(*) n from l where l.tag <= now() group by l.gruppe, l.name order by 2 limit 50)
    select jsonb_build_object('alle', count(*), 'faellig', count(*) filter (where l.tag <= now()), 'naechste', min(l.tag) filter (where l.tag > now()),
             'liste', coalesce((select jsonb_agg(jsonb_build_object('name', g.name, 'ende', g.ende, 'n', g.n) order by g.ende) from g), '[]'::jsonb))
      from l)) from public.loesch_fristen f);
end;
$function$;

create or replace function public.admin_loeschfrist_setzen(p_art text, p_wert integer, p_aktiv boolean)
 returns jsonb language plpgsql security definer set search_path to ''
as $function$
declare
  f public.loesch_fristen;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into f from public.loesch_fristen where art = p_art for update;
  if not found or p_aktiv is null or p_wert is null or p_wert not between f.wert_min and f.wert_max then raise exception 'admin:frist'; end if;
  if f.wert <> p_wert or f.aktiv <> p_aktiv then
    update public.loesch_fristen set wert = p_wert, aktiv = p_aktiv, fertig_am = null where art = p_art;
    perform public.admin_protokoll_schreiben('loeschfrist', null, p_art, jsonb_build_object(
      'alt', f.wert || case when f.aktiv then ' ✓' else ' –' end, 'neu', p_wert || case when p_aktiv then ' ✓' else ' –' end));
  end if;
  return public.admin_loeschfristen();
end;
$function$;

revoke all on function public.loeschfrist_tag(text, timestamptz, integer), public.gast_letzte_nutzung(uuid), public.abo_ende(text), public.loeschfrist_liste(text),
  public.loeschfristen_lauf(integer), public.admin_loeschfristen(), public.admin_loeschfristen_vorschau(), public.admin_loeschfrist_setzen(text, integer, boolean)
  from public, anon, authenticated;
grant execute on function public.admin_loeschfristen(), public.admin_loeschfristen_vorschau(), public.admin_loeschfrist_setzen(text, integer, boolean) to authenticated;

-- između obroka od details_loeschen (*/10), noću
select cron.schedule('wieweit-loeschfristen', '5-55/10 1-4 * * *', $cron$ select public.loeschfristen_lauf(); $cron$);

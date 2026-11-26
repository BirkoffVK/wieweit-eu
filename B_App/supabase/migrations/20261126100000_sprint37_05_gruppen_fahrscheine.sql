-- Sprint 37-05 (odluke Kresimira 26. 11. 2026): Gruppenfahrscheine, vremenski prozori, nova besplatna dodjela, Abo 300/60 od
-- datuma pretplate, paket 2000/600, proba 7 dana, vremenska zona iz IP-a, postavke u adminu, pregledi.
-- Dokument: A_Doku/AC_Sprint/37-05_Sprint_Gruppenfahrscheine_Zeitfenster.md
-- Pokretanje: SQL Editor → cijela datoteka → Run (nakon 37-04 i 37-04b). Idempotentno.
--
-- Besplatno (prijavljen):
--   početak 5 običnih + 2 grupne · osnova +1 obična kad su odvežene sve službene vožnje dana (bilo kad)
--   Frühzug 05:00–05:09 (sve vožnje dana započete i završene u prozoru) → osnova ×3 · Pendlerzug 07:01–07:13 → osnova ×2
--   Mittagszug 12:31–12:43 i Feierabendzug 18:47–18:59: završen duel (ili grupni izazov) u prozoru → +1 grupna
--   „+1 za odigrani duel“ iz 37-04 izlazi · zaliha besplatnih najviše 10 običnih / 5 grupnih, rok 7 dana
--   vrijeme prozora = zona igrača prema IP adresi (Cloudflare → Worker → zeitzone_melden); bez nje Europe/Berlin
-- Abo: 300 običnih + 60 grupnih na dan sklapanja pretplate (i svakog mjeseca od tada) · paket: 2000 + 600, bez roka
-- Gruppenfahrschein: grupni izazov u Freundeslizi, 1 karta = do 5 protivnika, bez povrata, bez Elo; izazivač bira 2 teme × 5 pitanja
-- Proba: 7 dana, bez Paddlea; pokazuje preglede kao Abo, inače obični Konto (granice liga 3/10, bez karata iz Aboa)
-- Svi brojevi: fahrschein_einstellungen – admin → „Einstellungen“ (admin_einstellung_setzen), bez SQL-a i bez deploya.

-- ───────────────────────── postavke ─────────────────────────
alter table public.fahrschein_einstellungen add column if not exists typ text not null default 'zahl';
alter table public.fahrschein_einstellungen add column if not exists bereich text not null default 'frei';
alter table public.fahrschein_einstellungen add column if not exists reihenfolge integer not null default 100;
alter table public.fahrschein_einstellungen add column if not exists geaendert timestamptz;
alter table public.fahrschein_einstellungen drop constraint if exists fahrschein_einstellungen_typ_check;
alter table public.fahrschein_einstellungen add constraint fahrschein_einstellungen_typ_check check (typ in ('zahl', 'zeit', 'text'));

-- vrijednost (wert) se pri ponovnom pokretanju NE dira – mijenjaju se samo opis, vrsta, skupina i redoslijed
insert into public.fahrschein_einstellungen (schluessel, wert, typ, bereich, reihenfolge, hinweis) values
  ('start',                '5',     'zahl', 'frei',    10, 'obične pri prvom korištenju (prijavljen)'),
  ('start_gruppe',         '2',     'zahl', 'frei',    11, 'grupne pri prvom korištenju (prijavljen)'),
  ('tag_fahrten',          '1',     'zahl', 'frei',    20, 'osnova: obične kad su odvežene sve službene vožnje dana (Bundesliga + otvorene Regio lige), bilo kad'),
  ('frei_tage',            '7',     'zahl', 'frei',    30, 'rok besplatnih (dana), obične i grupne'),
  ('frei_max',             '10',    'zahl', 'frei',    31, 'najviše besplatnih običnih na zalihi'),
  ('gruppe_max',           '5',     'zahl', 'frei',    32, 'najviše besplatnih grupnih na zalihi'),
  ('fruehzug_von',         '05:00', 'zeit', 'fenster', 40, 'Frühzug od (lokalno vrijeme igrača)'),
  ('fruehzug_bis',         '05:09', 'zeit', 'fenster', 41, 'Frühzug do (isključivo: 05:09 = zadnja minuta 05:08)'),
  ('fruehzug_faktor',      '3',     'zahl', 'fenster', 42, 'Frühzug: osnova × (sve vožnje dana započete i završene u prozoru)'),
  ('pendlerzug_von',       '07:01', 'zeit', 'fenster', 43, 'Pendlerzug od'),
  ('pendlerzug_bis',       '07:13', 'zeit', 'fenster', 44, 'Pendlerzug do (isključivo)'),
  ('pendlerzug_faktor',    '2',     'zahl', 'fenster', 45, 'Pendlerzug: osnova ×'),
  ('mittagszug_von',       '12:31', 'zeit', 'fenster', 46, 'Mittagszug od'),
  ('mittagszug_bis',       '12:43', 'zeit', 'fenster', 47, 'Mittagszug do (isključivo)'),
  ('mittagszug_gruppe',    '1',     'zahl', 'fenster', 48, 'Mittagszug: grupne za završen duel u prozoru'),
  ('feierabendzug_von',    '18:47', 'zeit', 'fenster', 49, 'Feierabendzug od'),
  ('feierabendzug_bis',    '18:59', 'zeit', 'fenster', 50, 'Feierabendzug do (isključivo)'),
  ('feierabendzug_gruppe', '1',     'zahl', 'fenster', 51, 'Feierabendzug: grupne za završen duel u prozoru'),
  ('abo_monat',            '300',   'zahl', 'abo',     60, 'obične mjesečno uz Abo (od dana sklapanja pretplate)'),
  ('abo_gruppe',           '60',    'zahl', 'abo',     61, 'grupne mjesečno uz Abo'),
  ('paket',                '2000',  'zahl', 'paket',   70, 'obične u paketu (bez roka)'),
  ('paket_gruppe',         '600',   'zahl', 'paket',   71, 'grupne u paketu (bez roka)'),
  ('paket_ab_abo_unter',   '10',    'zahl', 'paket',   72, 'poveznica na paket: nema besplatnih i manje od ovoliko običnih iz Aboa'),
  ('paddle_paket_preis',   '',      'text', 'paket',   73, 'Paddle price ID paketa (pri_…); prazno = paket se ne prodaje'),
  ('gruppe_pro_karte',     '5',     'zahl', 'gruppe',  80, 'protivnika po jednoj grupnoj karti'),
  ('gruppe_themen',        '2',     'zahl', 'gruppe',  81, 'tema u grupnom izazovu (bira izazivač)'),
  ('gruppe_fragen',        '5',     'zahl', 'gruppe',  82, 'pitanja po temi'),
  ('gruppe_angebot',       '6',     'zahl', 'gruppe',  83, 'koliko tema se nudi za izbor'),
  ('gruppe_frist_h',       '24',    'zahl', 'gruppe',  84, 'rok (sati) za izazivača i zatim za izazvane'),
  ('probe_tage',           '7',     'zahl', 'probe',   90, 'trajanje probe (dana)'),
  ('tag_duell',            '0',     'zahl', 'alt',    999, '37-04: +1 za odigrani duel – od 37-05 se ne koristi')
on conflict (schluessel) do update set typ = excluded.typ, bereich = excluded.bereich, reihenfolge = excluded.reihenfolge, hinweis = excluded.hinweis;

create or replace function public.fs_text(p_schluessel text)
returns text
language sql stable security definer set search_path = public
as $$
  select coalesce((select wert from public.fahrschein_einstellungen where schluessel = p_schluessel), '');
$$;
revoke all on function public.fs_text(text) from public, anon, authenticated;

-- ───────────────────────── vremenska zona igrača (Cloudflare prema IP adresi) ─────────────────────────
alter table public.profiles add column if not exists zeitzone text;
alter table public.profiles add column if not exists zeitzone_am timestamptz;

-- tajna koju znaju samo baza i Worker (Worker šalje zonu uz token igrača; bez tajne igra ne može sama upisati zonu)
create table if not exists public.server_geheimnisse (
  schluessel text primary key,
  wert text not null,
  erstellt timestamptz not null default now()
);
alter table public.server_geheimnisse enable row level security;
revoke all on public.server_geheimnisse from anon, authenticated;
insert into public.server_geheimnisse (schluessel, wert)
values ('zone_worker', replace(gen_random_uuid()::text || gen_random_uuid()::text, '-', ''))
on conflict (schluessel) do nothing;

create or replace function public.zeitzone_melden(p_zone text, p_geheim text)
returns boolean
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
begin
  if v_uid is null then return false; end if;
  if p_geheim is null or p_geheim <> coalesce((select wert from public.server_geheimnisse where schluessel = 'zone_worker'), '-') then
    raise exception 'zone_geheim' using errcode = 'P0001';
  end if;
  if p_zone is null or not exists (select 1 from pg_timezone_names where name = p_zone) then return false; end if;
  update public.profiles set zeitzone = p_zone, zeitzone_am = now()
   where id = v_uid and zeitzone is distinct from p_zone;
  return true;
end;
$$;
revoke all on function public.zeitzone_melden(text, text) from public, anon;
grant execute on function public.zeitzone_melden(text, text) to authenticated;

create or replace function public.fs_zone(p_user uuid)
returns text
language sql stable security definer set search_path = public
as $$
  select coalesce((select zeitzone from public.profiles where id = p_user), 'Europe/Berlin');
$$;
revoke all on function public.fs_zone(uuid) from public, anon, authenticated;

-- je li trenutak u prozoru (lokalno vrijeme zone; „do“ isključivo)
create or replace function public.fs_im_fenster(p_ts timestamptz, p_tz text, p_fenster text)
returns boolean
language plpgsql stable security definer set search_path = public
as $$
declare
  v_von text := public.fs_text(p_fenster || '_von');
  v_bis text := public.fs_text(p_fenster || '_bis');
  v_t time;
begin
  if p_ts is null or v_von !~ '^\d{2}:\d{2}$' or v_bis !~ '^\d{2}:\d{2}$' then return false; end if;
  v_t := (p_ts at time zone p_tz)::time;
  return v_t >= v_von::time and v_t < v_bis::time;
end;
$$;
revoke all on function public.fs_im_fenster(timestamptz, text, text) from public, anon, authenticated;

-- ───────────────────────── grupni izazov: tablice (prije knjiženja, zbog stranog ključa) ─────────────────────────
create table if not exists public.gruppen_duelle (
  id uuid primary key default gen_random_uuid(),
  liga_id uuid not null references public.ligen (id) on delete cascade,
  herausforderer uuid references public.profiles (id) on delete set null,
  themen text[] not null,
  fragen text[] not null,                       -- id-ovi iz duell_fragen, redom (tema 1, zatim tema 2)
  mischung jsonb not null,                      -- po pitanju redoslijed prikaza [[2,0,3,1], …] (isti za sve)
  status text not null default 'laeuft' check (status in ('laeuft', 'beendet', 'abgelaufen')),
  kosten smallint not null default 0,           -- potrošeni Gruppenfahrscheini (bez povrata)
  frist timestamptz,
  erstellt timestamptz not null default now(),
  beendet timestamptz
);
create index if not exists gruppen_duelle_liga_idx on public.gruppen_duelle (liga_id, erstellt desc);

create table if not exists public.gruppen_teilnehmer (
  gruppe_id uuid not null references public.gruppen_duelle (id) on delete cascade,
  user_id uuid not null references public.profiles (id) on delete cascade,
  rolle text not null check (rolle in ('herausforderer', 'gast')),
  status text not null check (status in ('wartet', 'offen', 'spielt', 'fertig', 'abgelehnt', 'abgelaufen')),
  punkte smallint not null default 0,
  zeit_ms integer not null default 0,
  frist timestamptz,
  fertig_um timestamptz,
  primary key (gruppe_id, user_id)
);
create index if not exists gruppen_teilnehmer_user_idx on public.gruppen_teilnehmer (user_id, status);

create table if not exists public.gruppen_antworten (
  gruppe_id uuid not null,
  user_id uuid not null,
  pos smallint not null check (pos between 1 and 50),
  frage_id text not null,
  gezeigt_um timestamptz not null default now(),
  beantwortet_um timestamptz,
  antwort smallint check (antwort between 0 and 3),
  richtig boolean,
  zeit_ms integer,
  primary key (gruppe_id, user_id, pos),
  foreign key (gruppe_id, user_id) references public.gruppen_teilnehmer (gruppe_id, user_id) on delete cascade on update cascade
);

alter table public.gruppen_duelle enable row level security;
alter table public.gruppen_teilnehmer enable row level security;
alter table public.gruppen_antworten enable row level security;
revoke all on public.gruppen_duelle, public.gruppen_teilnehmer, public.gruppen_antworten from anon, authenticated;
grant all on public.gruppen_duelle, public.gruppen_teilnehmer, public.gruppen_antworten to service_role;

-- ───────────────────────── karte: obične i grupne ─────────────────────────
alter table public.fahrscheine add column if not exists gruppe boolean not null default false;
alter table public.fahrscheine add column if not exists fenster text;
alter table public.fahrscheine drop constraint if exists fahrscheine_grund_check;
alter table public.fahrscheine add constraint fahrscheine_grund_check
  check (grund in ('start', 'fahrten', 'duell', 'fenster', 'abo', 'paket', 'rueck', 'admin'));
drop index if exists public.fahrscheine_start_uidx;
create unique index if not exists fahrscheine_start2_uidx on public.fahrscheine (user_id, gruppe) where grund = 'start';
drop index if exists public.fahrscheine_tag_uidx;
create unique index if not exists fahrscheine_tag2_uidx on public.fahrscheine (user_id, gruppe, grund, datum) where grund in ('fahrten', 'duell');
create unique index if not exists fahrscheine_fenster_uidx on public.fahrscheine (user_id, datum, fenster) where grund = 'fenster';
create index if not exists fahrscheine_erstellt_idx on public.fahrscheine (erstellt);

alter table public.fahrschein_buchungen add column if not exists gruppe_duell_id uuid references public.gruppen_duelle (id) on delete set null;
create index if not exists fahrschein_buchungen_am_idx on public.fahrschein_buchungen (am);

-- besplatne na zalihi (vrsta)
create or replace function public.fs_frei_bestand(p_user uuid, p_gruppe boolean)
returns integer
language sql stable security definer set search_path = public
as $$
  select coalesce(sum(rest), 0)::integer from public.fahrscheine
   where user_id = p_user and gruppe = p_gruppe and art = 'frei' and rest > 0 and gueltig_bis > now();
$$;
revoke all on function public.fs_frei_bestand(uuid, boolean) from public, anon, authenticated;

create or replace function public.fs_frei_bestand(p_user uuid)
returns integer
language sql stable security definer set search_path = public
as $$
  select public.fs_frei_bestand(p_user, false);
$$;
revoke all on function public.fs_frei_bestand(uuid) from public, anon, authenticated;

create or replace function public.fahrscheine_anzahl(p_user uuid)
returns integer
language sql stable security definer set search_path = public
as $$
  select coalesce(sum(rest), 0)::integer from public.fahrscheine
   where user_id = p_user and not gruppe and rest > 0 and (gueltig_bis is null or gueltig_bis > now());
$$;
revoke all on function public.fahrscheine_anzahl(uuid) from public, anon, authenticated;

-- jesu li sve službene vožnje dana započete i završene u istom jutarnjem prozoru (vraća 'fruehzug' / 'pendlerzug' / null)
-- Početak vožnje šalje uređaj (journeys.hin_started_at), kraj bilježi server.
create or replace function public.fs_fahrten_fenster(p_user uuid, p_datum date, p_tz text)
returns text
language sql stable security definer set search_path = public
as $$
  with noetig as (
    select o.id from public.daily_offers o
     where o.game_date = p_datum and o.status <> 'draft'
       and (o.country = 'de' or o.country = any (public.regio_offen(p_datum)))),
  j as (
    select coalesce(j.hin_started_at, j.hin_completed_at) as s, j.hin_completed_at as e
      from public.journeys j join noetig n on n.id = j.daily_offer_id
     where j.owner_id = p_user and j.superseded_at is null)
  select f from unnest(array['fruehzug', 'pendlerzug']) f
   where public.fs_wert(f || '_faktor') > 0
     and exists (select 1 from j)
     and (select count(*) from j) = (select count(*) from noetig)
     and not exists (select 1 from j where not (public.fs_im_fenster(j.s, p_tz, f) and public.fs_im_fenster(j.e, p_tz, f)))
     and (select count(distinct d) from (select (s at time zone p_tz)::date d from j union select (e at time zone p_tz)::date from j) x) = 1
   limit 1;
$$;
revoke all on function public.fs_fahrten_fenster(uuid, date, text) from public, anon, authenticated;

-- je li danas (lokalno) u prozoru završen duel (zadnje, 15. pitanje) ili grupni izazov
create or replace function public.fs_duell_fenster(p_user uuid, p_fenster text, p_tz text)
returns boolean
language sql stable security definer set search_path = public
as $$
  select exists (select 1 from public.duell_antworten a
                  where a.user_id = p_user and a.runde = 5 and a.pos = 3 and a.beantwortet_um > now() - interval '1 day'
                    and public.fs_im_fenster(a.beantwortet_um, p_tz, p_fenster)
                    and (a.beantwortet_um at time zone p_tz)::date = (now() at time zone p_tz)::date)
      or exists (select 1 from public.gruppen_teilnehmer t
                  where t.user_id = p_user and t.status = 'fertig' and t.fertig_um > now() - interval '1 day'
                    and public.fs_im_fenster(t.fertig_um, p_tz, p_fenster)
                    and (t.fertig_um at time zone p_tz)::date = (now() at time zone p_tz)::date);
$$;
revoke all on function public.fs_duell_fenster(uuid, text, text) from public, anon, authenticated;

-- ───────────────────────── dodjela (lijeno: pri pogledu, prije trošenja, nakon vožnje / duela) ─────────────────────────
create or replace function public.fahrscheine_auffuellen(p_user uuid)
returns void
language plpgsql security definer set search_path = public
as $$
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
              v_ab + interval '1 month', 'abo:' || e.id || ':' || v_k)
      on conflict do nothing;
    end if;
    insert into public.fahrscheine (user_id, art, grund, gruppe, datum, menge, rest, gueltig_bis, bezug)
    values (p_user, 'abo', 'abo', true, v_heute, public.fs_wert('abo_gruppe'), public.fs_wert('abo_gruppe'),
            v_ab + interval '1 month', 'abo:' || e.id || ':' || v_k || ':g')
    on conflict do nothing;
  end if;
end;
$$;
revoke all on function public.fahrscheine_auffuellen(uuid) from public, anon, authenticated;

-- ───────────────────────── trošenje običnih (kao 37-04b, samo obične) ─────────────────────────
drop function if exists public.fahrschein_abbuchen(uuid, uuid, boolean);
create function public.fahrschein_abbuchen(p_user uuid, p_duell uuid, p_streng boolean)
returns uuid
language plpgsql security definer set search_path = public
as $$
declare
  v_posten uuid;
  v_id uuid;
begin
  if p_user is null then return null; end if;
  if not public.ist_angemeldet(p_user) then
    if p_streng then raise exception 'fs:konto' using errcode = 'P0001'; end if;
    return null;
  end if;
  perform public.fahrscheine_auffuellen(p_user);
  select id into v_posten from public.fahrscheine
   where user_id = p_user and not gruppe and rest > 0 and (gueltig_bis is null or gueltig_bis > now())
   order by case art when 'frei' then 0 when 'abo' then 1 else 2 end, gueltig_bis nulls last, erstellt
   limit 1 for update;
  if v_posten is null then
    if p_streng then raise exception 'fs:keine' using errcode = 'P0001'; end if;
    return null;
  end if;
  update public.fahrscheine set rest = rest - 1 where id = v_posten;
  insert into public.fahrschein_buchungen (user_id, posten_id, duell_id, delta) values (p_user, v_posten, p_duell, -1)
  returning id into v_id;
  return v_id;
end;
$$;
revoke all on function public.fahrschein_abbuchen(uuid, uuid, boolean) from public, anon, authenticated;

-- ───────────────────────── trošenje grupnih (bez povrata) ─────────────────────────
create or replace function public.fs_gruppe_abbuchen(p_user uuid, p_gruppe uuid, p_anzahl integer)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  v_rest integer := p_anzahl;
  p record;
  v_m integer;
begin
  if p_anzahl <= 0 then return; end if;
  perform public.fahrscheine_auffuellen(p_user);
  if (select coalesce(sum(rest), 0) from public.fahrscheine
       where user_id = p_user and gruppe and rest > 0 and (gueltig_bis is null or gueltig_bis > now())) < p_anzahl then
    raise exception 'fs:gruppe_keine' using errcode = 'P0001';
  end if;
  for p in select id, rest from public.fahrscheine
            where user_id = p_user and gruppe and rest > 0 and (gueltig_bis is null or gueltig_bis > now())
            order by case art when 'frei' then 0 when 'abo' then 1 else 2 end, gueltig_bis nulls last, erstellt
            for update
  loop
    exit when v_rest <= 0;
    v_m := least(p.rest, v_rest);
    update public.fahrscheine set rest = rest - v_m where id = p.id;
    insert into public.fahrschein_buchungen (user_id, posten_id, gruppe_duell_id, delta) values (p_user, p.id, p_gruppe, -v_m);
    v_rest := v_rest - v_m;
  end loop;
end;
$$;
revoke all on function public.fs_gruppe_abbuchen(uuid, uuid, integer) from public, anon, authenticated;

-- ───────────────────────── za igru: stanje ─────────────────────────
create or replace function public.fahrscheine_stand()
returns jsonb
language plpgsql volatile security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_heute date := public.game_today();
  v_tz text;
  v_frei integer; v_abo_n integer; v_paket integer;
  g_frei integer; g_abo integer; g_paket integer;
  v_ist_abo boolean;
  v_monat date := date_trunc('month', now() at time zone 'Europe/Berlin')::date;
begin
  if v_uid is null or not public.ist_angemeldet(v_uid) then
    return jsonb_build_object('angemeldet', false);
  end if;
  perform public.fahrscheine_auffuellen(v_uid);
  v_tz := public.fs_zone(v_uid);
  select coalesce(sum(rest) filter (where art = 'frei' and not gruppe), 0)::int,
         coalesce(sum(rest) filter (where art = 'abo' and not gruppe), 0)::int,
         coalesce(sum(rest) filter (where art = 'paket' and not gruppe), 0)::int,
         coalesce(sum(rest) filter (where art = 'frei' and gruppe), 0)::int,
         coalesce(sum(rest) filter (where art = 'abo' and gruppe), 0)::int,
         coalesce(sum(rest) filter (where art = 'paket' and gruppe), 0)::int
    into v_frei, v_abo_n, v_paket, g_frei, g_abo, g_paket
    from public.fahrscheine
   where user_id = v_uid and rest > 0 and (gueltig_bis is null or gueltig_bis > now());
  v_ist_abo := public.fs_abo(v_uid);
  return jsonb_build_object(
    'angemeldet', true,
    'gesamt', v_frei + v_abo_n + v_paket,
    'frei', v_frei,
    'abo', v_abo_n,
    'paket', v_paket,
    'gruppe', jsonb_build_object('gesamt', g_frei + g_abo + g_paket, 'frei', g_frei, 'abo', g_abo, 'paket', g_paket,
                                 'max', public.fs_wert('gruppe_max'), 'start', public.fs_wert('start_gruppe'),
                                 'pro_karte', greatest(public.fs_wert('gruppe_pro_karte'), 1)),
    'frei_max', public.fs_wert('frei_max'),
    'start', public.fs_wert('start'),
    'frei_tage', public.fs_wert('frei_tage'),
    'ist_abo', v_ist_abo,
    'abo_monat', public.fs_wert('abo_monat'),
    'abo_gruppe', public.fs_wert('abo_gruppe'),
    -- po vrsti, skupini i danu isteka (najraniji prvi; paket zadnji)
    'posten', coalesce((
      select jsonb_agg(jsonb_build_object('art', t.art, 'gruppe', t.gruppe, 'anzahl', t.anzahl, 'bis', t.bis)
                       order by t.gruppe, case t.art when 'frei' then 0 when 'abo' then 1 else 2 end, t.bis nulls last)
        from (select art, gruppe, sum(rest)::int as anzahl, max(gueltig_bis) as bis
                from public.fahrscheine
               where user_id = v_uid and rest > 0 and (gueltig_bis is null or gueltig_bis > now())
               group by art, gruppe, (gueltig_bis at time zone 'Europe/Berlin')::date) t), '[]'::jsonb),
    'heute', jsonb_build_object(
      'fahrten', exists (select 1 from public.fahrscheine where user_id = v_uid and not gruppe and grund = 'fahrten' and datum = v_heute),
      'fenster', (select fenster from public.fahrscheine where user_id = v_uid and not gruppe and grund = 'fahrten' and datum = v_heute limit 1),
      'plus', public.fs_wert('tag_fahrten'),
      'mittagszug', exists (select 1 from public.fahrscheine where user_id = v_uid and grund = 'fenster' and datum = v_heute and fenster = 'mittagszug'),
      'feierabendzug', exists (select 1 from public.fahrscheine where user_id = v_uid and grund = 'fenster' and datum = v_heute and fenster = 'feierabendzug')),
    -- prozori za prikaz (vrijeme u zoni igrača)
    'zone', v_tz,
    'fenster', jsonb_build_array(
      jsonb_build_object('id', 'fruehzug', 'von', public.fs_text('fruehzug_von'), 'bis', public.fs_text('fruehzug_bis'), 'art', 'fahrten', 'wert', public.fs_wert('fruehzug_faktor')),
      jsonb_build_object('id', 'pendlerzug', 'von', public.fs_text('pendlerzug_von'), 'bis', public.fs_text('pendlerzug_bis'), 'art', 'fahrten', 'wert', public.fs_wert('pendlerzug_faktor')),
      jsonb_build_object('id', 'mittagszug', 'von', public.fs_text('mittagszug_von'), 'bis', public.fs_text('mittagszug_bis'), 'art', 'gruppe', 'wert', public.fs_wert('mittagszug_gruppe')),
      jsonb_build_object('id', 'feierabendzug', 'von', public.fs_text('feierabendzug_von'), 'bis', public.fs_text('feierabendzug_bis'), 'art', 'gruppe', 'wert', public.fs_wert('feierabendzug_gruppe'))),
    -- pregled: ovaj mjesec (bez povrata kao „dobiveno“)
    'monat', jsonb_build_object(
      'erhalten', (select coalesce(sum(menge), 0) from public.fahrscheine
                    where user_id = v_uid and not gruppe and grund <> 'rueck' and (erstellt at time zone 'Europe/Berlin')::date >= v_monat),
      'verbraucht', (select coalesce(-sum(b.delta), 0) from public.fahrschein_buchungen b join public.fahrscheine p on p.id = b.posten_id
                      where b.user_id = v_uid and not p.gruppe and (b.am at time zone 'Europe/Berlin')::date >= v_monat),
      'gruppe_erhalten', (select coalesce(sum(menge), 0) from public.fahrscheine
                           where user_id = v_uid and gruppe and (erstellt at time zone 'Europe/Berlin')::date >= v_monat),
      'gruppe_verbraucht', (select coalesce(-sum(b.delta), 0) from public.fahrschein_buchungen b join public.fahrscheine p on p.id = b.posten_id
                             where b.user_id = v_uid and p.gruppe and (b.am at time zone 'Europe/Berlin')::date >= v_monat)),
    'paket_menge', public.fs_wert('paket'),
    'paket_gruppe', public.fs_wert('paket_gruppe'),
    'paket_kaufbar', v_ist_abo and v_frei = 0 and v_abo_n < public.fs_wert('paket_ab_abo_unter')
                     and public.fs_text('paddle_paket_preis') <> ''
  );
end;
$$;
revoke all on function public.fahrscheine_stand() from public, anon;
grant execute on function public.fahrscheine_stand() to authenticated;

-- ───────────────────────── Paddle: paket = obične + grupne (inače isto kao 37-04) ─────────────────────────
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
  v_preis text;
  v_stueck integer;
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

-- ───────────────────────── prava: „pregledi“ (Abo + proba) i „abo“ (samo pravi Abo) ─────────────────────────
-- 'premium' ostaje za preglede (Fahrtenbuch, povijest lige, statistike) – vrijedi i za probu;
-- 'abo' = samo pravi Abo: granice Freundesliga, karte iz Aboa, paket (odluka Kresimira 26. 11. 2026)
create or replace function public.recht(p_user uuid, p_was text, p_spiel text default null)
returns boolean
language sql stable security definer set search_path = public
as $$
  select case p_was
    when 'fahrtenbuch' then exists (
      select 1 from public.rechte_aktiv(p_user) r where r.entitlement_key in ('abo', 'probe', 'fahrtenbuch_archive'))
    when 'spiel' then
      not exists (select 1 from public.spiele s where s.id = coalesce(p_spiel, 'de') and s.premium)
      or (public.ist_angemeldet(p_user)
          and coalesce(p_spiel, 'de') = any (public.regio_offen()))
    when 'premium' then exists (
      select 1 from public.rechte_aktiv(p_user) r where r.entitlement_key in ('abo', 'probe'))
    when 'abo' then exists (
      select 1 from public.rechte_aktiv(p_user) r where r.entitlement_key = 'abo')
    else false
  end;
$$;
revoke all on function public.recht(uuid, text, text) from public, anon, authenticated;
grant execute on function public.recht(uuid, text, text) to service_role;

create or replace function public.liga_grenzen(p_user uuid)
returns jsonb
language sql stable security definer set search_path = public
as $$
  select case when public.recht(p_user, 'abo')
    then jsonb_build_object('erstellen', 20, 'mitglied', 50, 'mitglieder_pro_liga', 100, 'premium', true)
    else jsonb_build_object('erstellen', 3, 'mitglied', 10, 'mitglieder_pro_liga', 100, 'premium', false)
  end;
$$;
revoke all on function public.liga_grenzen(uuid) from public, anon, authenticated;
grant execute on function public.liga_grenzen(uuid) to service_role;

-- proba: 7 dana (postavka), bez izbora Regio lige (Regio je besplatan uz prijavu); p_regio se zanemaruje
create or replace function public.probe_starten(p_regio text default null)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
begin
  if v_uid is null or not public.ist_angemeldet(v_uid) then
    raise exception 'Für die Probe brauchst du ein Konto mit E-Mail.' using errcode = 'P0001';
  end if;
  if exists (select 1 from public.entitlements where user_id = v_uid and entitlement_key = 'probe') then
    raise exception 'Die Probe hast du schon genutzt.' using errcode = 'P0001';
  end if;
  if public.recht(v_uid, 'abo') then
    raise exception 'Du hast schon ein Abo.' using errcode = 'P0001';
  end if;
  insert into public.entitlements (user_id, entitlement_key, status, starts_at, ends_at, source, note)
  values (v_uid, 'probe', 'active', now(), now() + make_interval(days => greatest(public.fs_wert('probe_tage'), 1)), 'promo',
          'Probe ' || greatest(public.fs_wert('probe_tage'), 1) || ' Tage');
  return public.mein_status();
exception when unique_violation then
  raise exception 'Die Probe hast du schon genutzt.' using errcode = 'P0001';
end;
$$;
revoke all on function public.probe_starten(text) from public, anon;
grant execute on function public.probe_starten(text) to authenticated;

-- ───────────────────────── grupni izazov: funkcije ─────────────────────────
-- kraj izazova kad više nitko ne igra
create or replace function public.gruppe_ende_pruefen(p_gruppe uuid)
returns void
language sql security definer set search_path = public
as $$
  update public.gruppen_duelle g
     set status = case when exists (select 1 from public.gruppen_teilnehmer h
                                     where h.gruppe_id = g.id and h.rolle = 'herausforderer' and h.status <> 'fertig')
                       then 'abgelaufen' else 'beendet' end,
         beendet = now()
   where g.id = p_gruppe and g.status = 'laeuft'
     and not exists (select 1 from public.gruppen_teilnehmer t where t.gruppe_id = g.id and t.status in ('wartet', 'offen', 'spielt'));
$$;
revoke all on function public.gruppe_ende_pruefen(uuid) from public, anon, authenticated;

-- istek rokova (lijeno, pri svakom pogledu)
create or replace function public.gruppe_ablauf()
returns void
language plpgsql security definer set search_path = public
as $$
declare
  g uuid;
begin
  -- izazivač nije odigrao u roku → izazov ne stiže nikome
  update public.gruppen_teilnehmer set status = 'abgelaufen'
   where rolle = 'herausforderer' and status = 'spielt' and frist < now();
  update public.gruppen_teilnehmer t set status = 'abgelaufen'
   where t.status = 'wartet'
     and exists (select 1 from public.gruppen_teilnehmer h where h.gruppe_id = t.gruppe_id and h.rolle = 'herausforderer' and h.status = 'abgelaufen');
  -- izazvani nisu odigrali u roku
  update public.gruppen_teilnehmer set status = 'abgelaufen'
   where rolle = 'gast' and status in ('offen', 'spielt') and frist < now();
  for g in select id from public.gruppen_duelle where status = 'laeuft' loop
    perform public.gruppe_ende_pruefen(g);
  end loop;
end;
$$;
revoke all on function public.gruppe_ablauf() from public, anon, authenticated;

-- teme za izbor + cijena (izazivač)
create or replace function public.gruppe_angebot(p_liga uuid)
returns jsonb
language plpgsql volatile security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_pro integer := greatest(public.fs_wert('gruppe_fragen'), 1);
begin
  if v_uid is null or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'gruppe:liga' using errcode = 'P0001';
  end if;
  return jsonb_build_object(
    'angemeldet', public.ist_angemeldet(v_uid),
    'themen', coalesce((select jsonb_agg(t) from (
        select t from (select coalesce(f.thema, f.bereich) t, count(*) n from public.duell_fragen f where f.aktiv group by 1) x
         where n >= v_pro order by random() limit greatest(public.fs_wert('gruppe_angebot'), public.fs_wert('gruppe_themen'))) y), '[]'::jsonb),
    'anzahl_themen', greatest(public.fs_wert('gruppe_themen'), 1),
    'fragen_pro_thema', v_pro,
    'pro_karte', greatest(public.fs_wert('gruppe_pro_karte'), 1),
    'frist_h', public.fs_wert('gruppe_frist_h'),
    'gruppenfahrscheine', (select coalesce(sum(rest), 0) from public.fahrscheine
                            where user_id = v_uid and gruppe and rest > 0 and (gueltig_bis is null or gueltig_bis > now())),
    -- članovi koje smijem izazvati (bez mene i bez blokada u bilo kojem smjeru)
    'mitglieder', coalesce((select jsonb_agg(jsonb_build_object('user', m.user_id, 'name', public.anzeige_name(m.user_id)) order by public.anzeige_name(m.user_id))
                              from public.liga_mitglieder m
                             where m.liga_id = p_liga and m.user_id <> v_uid
                               and not exists (select 1 from public.blockiert b
                                                where (b.user_id = v_uid and b.blockiert = m.user_id) or (b.user_id = m.user_id and b.blockiert = v_uid))), '[]'::jsonb));
end;
$$;
revoke all on function public.gruppe_angebot(uuid) from public, anon;
grant execute on function public.gruppe_angebot(uuid) to authenticated;

-- novi grupni izazov: plaća izazivač ⌈n / 5⌉ Gruppenfahrscheina (bez povrata), zatim odmah igra
create or replace function public.gruppe_erstellen(p_liga uuid, p_gegner uuid[], p_themen text[])
returns uuid
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_ids uuid[];
  v_n integer;
  v_k integer;
  v_id uuid;
  v_t text;
  v_f text[];
  v_fragen text[] := '{}';
  v_pro integer := greatest(public.fs_wert('gruppe_fragen'), 1);
  v_frist timestamptz := now() + make_interval(hours => greatest(public.fs_wert('gruppe_frist_h'), 1));
  k jsonb := public.duell_konst();
begin
  if v_uid is null or not public.ist_angemeldet(v_uid) then raise exception 'fs:konto' using errcode = 'P0001'; end if;
  if not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'gruppe:liga' using errcode = 'P0001';
  end if;
  select coalesce(array_agg(distinct m.user_id), '{}') into v_ids
    from public.liga_mitglieder m
   where m.liga_id = p_liga and m.user_id = any (coalesce(p_gegner, '{}')) and m.user_id <> v_uid
     and not exists (select 1 from public.blockiert b
                      where (b.user_id = v_uid and b.blockiert = m.user_id) or (b.user_id = m.user_id and b.blockiert = v_uid));
  v_n := cardinality(v_ids);
  if v_n = 0 then raise exception 'gruppe:niemand' using errcode = 'P0001'; end if;
  if p_themen is null or cardinality(p_themen) <> greatest(public.fs_wert('gruppe_themen'), 1)
     or (select count(distinct x) from unnest(p_themen) x) <> cardinality(p_themen) then
    raise exception 'gruppe:themen' using errcode = 'P0001';
  end if;
  foreach v_t in array p_themen loop
    -- prvo pitanja koja izazivač nije vidio u zadnjih 60 dana, zatim nasumično
    select array_agg(id) into v_f from (
      select f.id from public.duell_fragen f
       where f.aktiv and coalesce(f.thema, f.bereich) = v_t and not (f.id = any (v_fragen))
       order by exists (select 1 from public.duell_gesehen g
                         where g.frage_id = f.id and g.user_id = v_uid
                           and g.am > now() - make_interval(days => (k->>'wiederholung_tage')::int)), random()
       limit v_pro) x;
    if coalesce(cardinality(v_f), 0) < v_pro then raise exception 'gruppe:fragen' using errcode = 'P0001'; end if;
    v_fragen := v_fragen || v_f;
  end loop;
  v_k := ceil(v_n::numeric / greatest(public.fs_wert('gruppe_pro_karte'), 1))::int;

  insert into public.gruppen_duelle (liga_id, herausforderer, themen, fragen, mischung, kosten, frist)
  values (p_liga, v_uid, p_themen, v_fragen,
          (select jsonb_agg(m order by g.n) from (
             select n, (select jsonb_agg(i order by random()) from generate_series(0, 3) i where s.n is not null) m
               from generate_series(1, cardinality(v_fragen)) s(n)) g),
          v_k, v_frist)
  returning id into v_id;
  perform public.fs_gruppe_abbuchen(v_uid, v_id, v_k);   -- premalo grupnih → greška, sve se poništava
  insert into public.gruppen_teilnehmer (gruppe_id, user_id, rolle, status, frist) values (v_id, v_uid, 'herausforderer', 'spielt', v_frist);
  insert into public.gruppen_teilnehmer (gruppe_id, user_id, rolle, status)
    select v_id, x, 'gast', 'wartet' from unnest(v_ids) x;
  return v_id;
end;
$$;
revoke all on function public.gruppe_erstellen(uuid, uuid[], text[]) from public, anon;
grant execute on function public.gruppe_erstellen(uuid, uuid[], text[]) to authenticated;

-- jedan odgovor (unutarnje; p_antwort null = isteklo vrijeme)
create or replace function public.gruppe_antwort_intern(p_gruppe uuid, p_uid uuid, p_pos integer, p_antwort integer)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  g public.gruppen_duelle;
  t public.gruppen_teilnehmer;
  a public.gruppen_antworten;
  f public.duell_fragen;
  k jsonb := public.duell_konst();
  v_ms integer;
  v_spaet boolean;
  v_ant integer := p_antwort;
  v_orig integer;
  v_richtig boolean;
  v_richtige integer;
  v_total integer;
  v_fertig boolean := false;
  v_frist timestamptz;
begin
  select * into g from public.gruppen_duelle where id = p_gruppe for update;
  select * into t from public.gruppen_teilnehmer where gruppe_id = p_gruppe and user_id = p_uid for update;
  select * into a from public.gruppen_antworten where gruppe_id = p_gruppe and user_id = p_uid and pos = p_pos for update;
  if a.gruppe_id is null or a.beantwortet_um is not null or t.status <> 'spielt' then
    raise exception 'gruppe:beantwortet' using errcode = 'P0001';
  end if;
  select * into f from public.duell_fragen where id = a.frage_id;
  v_ms := (extract(epoch from (now() - a.gezeigt_um)) * 1000)::int;
  v_spaet := coalesce((k->>'zeitlimit')::boolean, false)
             and v_ms > ((k->>'sekunden')::int + (k->>'toleranz_s')::int) * 1000;
  if v_spaet or v_ant is null or v_ant not between 0 and 3 then v_ant := null; end if;
  if v_ant is not null then
    v_orig := (g.mischung -> (p_pos - 1) ->> v_ant)::int;
    v_richtig := coalesce((f.antworten -> v_orig ->> 'richtig')::boolean, false);
  else
    v_richtig := false;
  end if;
  select i - 1 into v_richtige from generate_series(1, 4) i
   where coalesce((f.antworten -> ((g.mischung -> (p_pos - 1) ->> (i - 1))::int) ->> 'richtig')::boolean, false);
  update public.gruppen_antworten
     set beantwortet_um = now(), antwort = v_ant, richtig = v_richtig, zeit_ms = least(v_ms, 2000000000)
   where gruppe_id = p_gruppe and user_id = p_uid and pos = p_pos;
  update public.duell_fragen set gespielt = gespielt + 1, richtig_n = richtig_n + v_richtig::int where id = f.id;

  v_total := cardinality(g.fragen);
  if (select count(*) from public.gruppen_antworten where gruppe_id = p_gruppe and user_id = p_uid and beantwortet_um is not null) >= v_total then
    v_fertig := true;
    update public.gruppen_teilnehmer x
       set status = 'fertig', fertig_um = now(),
           punkte = (select count(*) from public.gruppen_antworten y where y.gruppe_id = p_gruppe and y.user_id = p_uid and y.richtig),
           zeit_ms = (select coalesce(sum(least(y.zeit_ms, ((k->>'sekunden')::int + (k->>'toleranz_s')::int) * 1000)), 0)
                        from public.gruppen_antworten y where y.gruppe_id = p_gruppe and y.user_id = p_uid)
     where x.gruppe_id = p_gruppe and x.user_id = p_uid;
    if t.rolle = 'herausforderer' then
      -- izazivač je gotov: sada izazov stiže ostalima (rok od sada)
      v_frist := now() + make_interval(hours => greatest(public.fs_wert('gruppe_frist_h'), 1));
      update public.gruppen_teilnehmer set status = 'offen', frist = v_frist where gruppe_id = p_gruppe and status = 'wartet';
      update public.gruppen_duelle set frist = v_frist where id = p_gruppe;
    end if;
    perform public.gruppe_ende_pruefen(p_gruppe);
  end if;

  return jsonb_build_object(
    'pos', p_pos, 'total', v_total, 'richtig', v_richtig, 'zu_spaet', v_spaet,
    'deine', v_ant, 'richtige', v_richtige, 'fertig', v_fertig,
    'erklaerungen', (select jsonb_agg(f.antworten -> ((g.mischung -> (p_pos - 1) ->> (i - 1))::int) ->> 'erklaerung' order by i)
                       from generate_series(1, 4) i));
end;
$$;
revoke all on function public.gruppe_antwort_intern(uuid, uuid, integer, integer) from public, anon, authenticated;

create or replace function public.gruppe_antworten(p_gruppe uuid, p_pos integer, p_antwort integer)
returns jsonb
language plpgsql security definer set search_path = public
as $$
begin
  return public.gruppe_antwort_intern(p_gruppe, public.duell_uid(), p_pos, p_antwort);
end;
$$;
revoke all on function public.gruppe_antworten(uuid, integer, integer) from public, anon;
grant execute on function public.gruppe_antworten(uuid, integer, integer) to authenticated;

-- detalji: sudionici i (kad sam gotov) pitanja s odgovorima svih koji su gotovi
create or replace function public.gruppe_detail(p_gruppe uuid)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  g public.gruppen_duelle;
  ich public.gruppen_teilnehmer;
  v_sehen boolean;
begin
  select * into g from public.gruppen_duelle where id = p_gruppe;
  select * into ich from public.gruppen_teilnehmer where gruppe_id = p_gruppe and user_id = v_uid;
  if g.id is null or ich.user_id is null then raise exception 'gruppe:gibt_es_nicht' using errcode = 'P0001'; end if;
  v_sehen := ich.status in ('fertig', 'abgelehnt', 'abgelaufen');
  return jsonb_build_object(
    'id', g.id, 'liga_id', g.liga_id, 'liga', (select name from public.ligen where id = g.liga_id),
    'von', public.anzeige_name(g.herausforderer), 'ich_herausforderer', g.herausforderer = v_uid,
    'status', g.status, 'erstellt', g.erstellt, 'themen', to_jsonb(g.themen), 'total', cardinality(g.fragen),
    'kosten', case when g.herausforderer = v_uid then g.kosten end,
    'mein_status', ich.status, 'meine_frist', ich.frist,
    'beantwortet', (select count(*) from public.gruppen_antworten where gruppe_id = p_gruppe and user_id = v_uid and beantwortet_um is not null),
    'teilnehmer', coalesce((
      select jsonb_agg(jsonb_build_object(
               'user', x.user_id, 'name', public.anzeige_name(x.user_id), 'ich', x.user_id = v_uid, 'rolle', x.rolle, 'status', x.status,
               'punkte', case when x.status = 'fertig' and (v_sehen or x.user_id = v_uid) then x.punkte end,
               'zeit_ms', case when x.status = 'fertig' and (v_sehen or x.user_id = v_uid) then x.zeit_ms end,
               'platz', case when x.status = 'fertig' and v_sehen then x.platz end)
             order by (x.status = 'fertig') desc, x.punkte desc, x.zeit_ms, x.name)
        from (select t.*, public.anzeige_name(t.user_id) as name,
                     rank() over (partition by (t.status = 'fertig') order by t.punkte desc, t.zeit_ms) as platz
                from public.gruppen_teilnehmer t where t.gruppe_id = p_gruppe) x), '[]'::jsonb),
    'fragen', case when v_sehen then coalesce((
      select jsonb_agg(jsonb_build_object(
               'pos', s.n, 'thema', coalesce(f.thema, f.bereich), 'frage', f.frage,
               'richtige', (select a->>'text' from jsonb_array_elements(f.antworten) a where (a->>'richtig')::boolean limit 1),
               'meine', (select case when y.antwort is null then null
                                     else f.antworten -> ((g.mischung -> (s.n - 1) ->> y.antwort::int)::int) ->> 'text' end
                           from public.gruppen_antworten y where y.gruppe_id = p_gruppe and y.user_id = v_uid and y.pos = s.n),
               'ergebnisse', (select coalesce(jsonb_agg(jsonb_build_object('user', y.user_id, 'richtig', y.richtig, 'zeit_ms', y.zeit_ms)), '[]'::jsonb)
                                from public.gruppen_antworten y join public.gruppen_teilnehmer t on t.gruppe_id = y.gruppe_id and t.user_id = y.user_id
                               where y.gruppe_id = p_gruppe and y.pos = s.n and t.status = 'fertig'))
             order by s.n)
        from generate_series(1, cardinality(g.fragen)) s(n)
        join public.duell_fragen f on f.id = g.fragen[s.n]), '[]'::jsonb) end);
end;
$$;
revoke all on function public.gruppe_detail(uuid) from public, anon;
grant execute on function public.gruppe_detail(uuid) to authenticated;

-- sljedeće pitanje (20 s kao u duelu); kad sam gotov → detalji
create or replace function public.gruppe_frage(p_gruppe uuid)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  k jsonb := public.duell_konst();
  v_zl boolean := coalesce((public.duell_konst()->>'zeitlimit')::boolean, false);
  g public.gruppen_duelle;
  t public.gruppen_teilnehmer;
  a public.gruppen_antworten;
  f public.duell_fragen;
  v_pos integer;
  v_total integer;
  v_rest numeric;
begin
  perform public.gruppe_ablauf();
  select * into g from public.gruppen_duelle where id = p_gruppe;
  select * into t from public.gruppen_teilnehmer where gruppe_id = p_gruppe and user_id = v_uid;
  if g.id is null or t.user_id is null then raise exception 'gruppe:gibt_es_nicht' using errcode = 'P0001'; end if;
  if t.status = 'wartet' then raise exception 'gruppe:wartet' using errcode = 'P0001'; end if;
  if t.status in ('fertig', 'abgelehnt', 'abgelaufen') then
    return jsonb_build_object('fertig', true, 'gruppe', public.gruppe_detail(p_gruppe));
  end if;
  if t.status = 'offen' then
    update public.gruppen_teilnehmer set status = 'spielt' where gruppe_id = p_gruppe and user_id = v_uid;
  end if;
  v_total := cardinality(g.fragen);
  loop
    select count(*) + 1 into v_pos from public.gruppen_antworten
     where gruppe_id = p_gruppe and user_id = v_uid and beantwortet_um is not null;
    if v_pos > v_total then
      return jsonb_build_object('fertig', true, 'gruppe', public.gruppe_detail(p_gruppe));
    end if;
    select * into a from public.gruppen_antworten where gruppe_id = p_gruppe and user_id = v_uid and pos = v_pos;
    if a.gruppe_id is not null then
      if not v_zl then v_rest := null; exit; end if;
      v_rest := (k->>'sekunden')::int - extract(epoch from (now() - a.gezeigt_um));
      if v_rest > -(k->>'toleranz_s')::int then exit; end if;
      perform public.gruppe_antwort_intern(p_gruppe, v_uid, v_pos, null);   -- vrijeme isteklo (npr. zatvoren preglednik)
      continue;
    end if;
    insert into public.gruppen_antworten (gruppe_id, user_id, pos, frage_id) values (p_gruppe, v_uid, v_pos, g.fragen[v_pos]);
    insert into public.duell_gesehen (user_id, frage_id) values (v_uid, g.fragen[v_pos])
      on conflict (user_id, frage_id) do update set am = now();
    v_rest := case when v_zl then (k->>'sekunden')::int end;
    exit;
  end loop;
  select * into f from public.duell_fragen where id = g.fragen[v_pos];
  return jsonb_build_object(
    'fertig', false, 'pos', v_pos, 'total', v_total, 'thema', coalesce(f.thema, f.bereich),
    'frage', f.frage, 'typ', f.typ,
    'antworten', (select jsonb_agg(f.antworten -> ((g.mischung -> (v_pos - 1) ->> (i - 1))::int) ->> 'text' order by i)
                    from generate_series(1, 4) i),
    'sekunden', case when v_rest is null then null else greatest(0, round(v_rest, 1)) end);
end;
$$;
revoke all on function public.gruppe_frage(uuid) from public, anon;
grant execute on function public.gruppe_frage(uuid) to authenticated;

create or replace function public.gruppe_ablehnen(p_gruppe uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
begin
  update public.gruppen_teilnehmer set status = 'abgelehnt'
   where gruppe_id = p_gruppe and user_id = v_uid and rolle = 'gast' and status in ('wartet', 'offen');
  perform public.gruppe_ende_pruefen(p_gruppe);
end;
$$;
revoke all on function public.gruppe_ablehnen(uuid) from public, anon;
grant execute on function public.gruppe_ablehnen(uuid) to authenticated;

-- popis grupnih izazova lige u kojima sudjelujem (Konto/gost: 30 dana; Abo i proba: svi)
create or replace function public.liga_gruppen(p_liga uuid)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  v_alle boolean;
begin
  if not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'gruppe:liga' using errcode = 'P0001';
  end if;
  perform public.gruppe_ablauf();
  v_alle := public.recht(v_uid, 'premium');
  return jsonb_build_object(
    'premium', v_alle,
    'liste', coalesce((
      select jsonb_agg(z order by z.dran desc, z.erstellt desc) from (
        select g.id, g.erstellt, g.status, to_jsonb(g.themen) as themen, cardinality(g.fragen) as total,
               public.anzeige_name(g.herausforderer) as von, g.herausforderer = v_uid as ich_herausforderer,
               (select count(*) from public.gruppen_teilnehmer x where x.gruppe_id = g.id) as n,
               (select count(*) from public.gruppen_teilnehmer x where x.gruppe_id = g.id and x.status = 'fertig') as fertig_n,
               t.status as mein_status, t.frist as meine_frist,
               case when t.status = 'fertig' then t.punkte end as meine_punkte,
               case when t.status = 'fertig' then (select count(*) + 1 from public.gruppen_teilnehmer x
                                                    where x.gruppe_id = g.id and x.status = 'fertig'
                                                      and (x.punkte > t.punkte or (x.punkte = t.punkte and x.zeit_ms < t.zeit_ms))) end as mein_platz,
               t.status in ('offen', 'spielt') as dran
          from public.gruppen_duelle g
          join public.gruppen_teilnehmer t on t.gruppe_id = g.id and t.user_id = v_uid
         where g.liga_id = p_liga and (v_alle or g.erstellt > now() - interval '30 days')
         order by g.erstellt desc
         limit case when v_alle then 200 else 60 end) z), '[]'::jsonb));
end;
$$;
revoke all on function public.liga_gruppen(uuid) from public, anon;
grant execute on function public.liga_gruppen(uuid) to authenticated;

-- statistika grupnih izazova lige: po članu (odigrano, pobjede, pogoci, vrijeme) i moje teme
create or replace function public.liga_gruppen_statistik(p_liga uuid)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  v_alle boolean;
begin
  if not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'gruppe:liga' using errcode = 'P0001';
  end if;
  v_alle := public.recht(v_uid, 'premium');
  return (
    with g as (select id, cardinality(fragen) as total from public.gruppen_duelle
                where liga_id = p_liga and (v_alle or erstellt > now() - interval '30 days')),
    t as (select t.user_id, t.gruppe_id, t.punkte, t.zeit_ms, g.total,
                 rank() over (partition by t.gruppe_id order by t.punkte desc, t.zeit_ms) as platz,
                 count(*) over (partition by t.gruppe_id) as n_fertig
            from public.gruppen_teilnehmer t join g on g.id = t.gruppe_id
           where t.status = 'fertig')
    select jsonb_build_object(
      'premium', v_alle,
      'anzahl', (select count(*) from g),
      'zeilen', coalesce((
        select jsonb_agg(jsonb_build_object(
                 'user', s.user_id, 'name', public.anzeige_name(s.user_id), 'ich', s.user_id = v_uid,
                 'spiele', s.spiele, 'siege', s.siege, 'treffer', s.treffer, 'zeit_s', s.zeit_s)
               order by s.siege desc, s.treffer desc nulls last, s.spiele desc)
          from (select user_id, count(*) as spiele,
                       count(*) filter (where platz = 1 and n_fertig > 1) as siege,
                       round(100.0 * sum(punkte) / nullif(sum(total), 0)) as treffer,
                       round(sum(zeit_ms)::numeric / nullif(sum(total), 0) / 1000, 1) as zeit_s
                  from t group by user_id) s
         where exists (select 1 from public.liga_mitglieder m where m.liga_id = p_liga and m.user_id = s.user_id)), '[]'::jsonb),
      'themen', coalesce((
        select jsonb_agg(jsonb_build_object('thema', x.thema, 'n', x.n, 'treffer', x.treffer) order by x.treffer desc, x.n desc)
          from (select coalesce(f.thema, f.bereich) as thema, count(*) as n, round(100.0 * count(*) filter (where y.richtig) / count(*)) as treffer
                  from public.gruppen_antworten y
                  join g on g.id = y.gruppe_id
                  join public.duell_fragen f on f.id = y.frage_id
                 where y.user_id = v_uid and y.beantwortet_um is not null
                 group by 1) x), '[]'::jsonb)));
end;
$$;
revoke all on function public.liga_gruppen_statistik(uuid) from public, anon;
grant execute on function public.liga_gruppen_statistik(uuid) to authenticated;

-- broj grupnih izazova u kojima sam na redu (za oznaku na „Freunde“)
create or replace function public.gruppe_dran()
returns integer
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
begin
  if v_uid is null then return 0; end if;
  perform public.gruppe_ablauf();
  return (select count(*) from public.gruppen_teilnehmer t join public.gruppen_duelle g on g.id = t.gruppe_id
           where t.user_id = v_uid and t.rolle = 'gast' and t.status in ('offen', 'spielt') and g.status = 'laeuft');
end;
$$;
revoke all on function public.gruppe_dran() from public, anon;
grant execute on function public.gruppe_dran() to authenticated;

-- grupni prozor: nakon završenog grupnog izazova odmah provjera (nikad ne smije srušiti igru)
create or replace function public.fs_nach_gruppe()
returns trigger
language plpgsql security definer set search_path = public
as $$
begin
  if old.status <> 'fertig' and new.status = 'fertig' then
    begin
      perform public.fahrscheine_auffuellen(new.user_id);
    exception when others then null;
    end;
  end if;
  return null;
end;
$$;
drop trigger if exists fs_nach_gruppe on public.gruppen_teilnehmer;
create trigger fs_nach_gruppe after update of status on public.gruppen_teilnehmer
  for each row execute function public.fs_nach_gruppe();

-- ───────────────────────── spajanje računa (gost → Konto): i grupni izazovi ─────────────────────────
create or replace function public.gruppe_merge(p_alt uuid, p_neu uuid)
returns void
language plpgsql security definer set search_path = public
as $$
begin
  update public.gruppen_duelle set herausforderer = p_neu where herausforderer = p_alt;
  update public.gruppen_teilnehmer t set user_id = p_neu        -- odgovori idu za njima (on update cascade)
   where t.user_id = p_alt
     and not exists (select 1 from public.gruppen_teilnehmer x where x.gruppe_id = t.gruppe_id and x.user_id = p_neu);
  delete from public.gruppen_teilnehmer where user_id = p_alt;
end;
$$;
revoke all on function public.gruppe_merge(uuid, uuid) from public, anon, authenticated;
grant execute on function public.gruppe_merge(uuid, uuid) to service_role;

-- ligen_merge (19c) + gruppe_merge
create or replace function public.ligen_merge(p_alt uuid, p_neu uuid)
returns integer
language plpgsql security definer set search_path = public
as $$
declare
  n integer;
begin
  update public.ligen set besitzer = p_neu where besitzer = p_alt;
  update public.liga_mitglieder m set user_id = p_neu
  where m.user_id = p_alt
    and not exists (select 1 from public.liga_mitglieder x where x.liga_id = m.liga_id and x.user_id = p_neu);
  get diagnostics n = row_count;
  update public.liga_mitglieder set rolle = 'mitglied' where user_id = p_alt;
  delete from public.liga_mitglieder where user_id = p_alt;
  update public.liga_mitglieder x set rolle = 'besitzer'
  where x.user_id = p_neu and exists (select 1 from public.ligen l where l.id = x.liga_id and l.besitzer = p_neu);
  insert into public.blockiert (user_id, blockiert, erstellt)
    select p_neu, b.blockiert, b.erstellt from public.blockiert b where b.user_id = p_alt and b.blockiert <> p_neu
    on conflict do nothing;
  insert into public.blockiert (user_id, blockiert, erstellt)
    select b.user_id, p_neu, b.erstellt from public.blockiert b where b.blockiert = p_alt and b.user_id <> p_neu
    on conflict do nothing;
  delete from public.blockiert where user_id = p_alt or blockiert = p_alt;
  perform public.duell_merge(p_alt, p_neu);
  perform public.gruppe_merge(p_alt, p_neu);   -- Sprint 37-05
  return n;
end;
$$;
revoke all on function public.ligen_merge(uuid, uuid) from public, anon, authenticated;
grant execute on function public.ligen_merge(uuid, uuid) to service_role;

-- ───────────────────────── admin: postavke ─────────────────────────
create or replace function public.admin_einstellungen()
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((select jsonb_agg(jsonb_build_object('schluessel', schluessel, 'wert', wert, 'typ', typ, 'bereich', bereich,
                                                       'hinweis', hinweis, 'geaendert', geaendert) order by reihenfolge, schluessel)
                     from public.fahrschein_einstellungen where bereich <> 'alt'), '[]'::jsonb);
end;
$$;
revoke all on function public.admin_einstellungen() from public, anon;
grant execute on function public.admin_einstellungen() to authenticated;

create or replace function public.admin_einstellung_setzen(p_schluessel text, p_wert text)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  e public.fahrschein_einstellungen;
  v_wert text := btrim(coalesce(p_wert, ''));
  v_fenster text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into e from public.fahrschein_einstellungen where schluessel = p_schluessel and bereich <> 'alt';
  if e.schluessel is null then raise exception 'einstellung_unbekannt' using errcode = 'P0001'; end if;
  if e.typ = 'zahl' and v_wert !~ '^\d{1,6}$' then raise exception 'einstellung_zahl' using errcode = 'P0001'; end if;
  if e.typ = 'zeit' and v_wert !~ '^([01]\d|2[0-3]):[0-5]\d$' then raise exception 'einstellung_zeit' using errcode = 'P0001'; end if;
  if e.typ = 'text' and length(v_wert) > 200 then raise exception 'einstellung_text' using errcode = 'P0001'; end if;
  update public.fahrschein_einstellungen set wert = v_wert, geaendert = now() where schluessel = p_schluessel;
  -- prozor: „od“ mora biti prije „do“
  if e.typ = 'zeit' then
    v_fenster := regexp_replace(p_schluessel, '_(von|bis)$', '');
    if public.fs_text(v_fenster || '_von')::time >= public.fs_text(v_fenster || '_bis')::time then
      raise exception 'einstellung_fenster' using errcode = 'P0001';
    end if;
  end if;
  return public.admin_einstellungen();
end;
$$;
revoke all on function public.admin_einstellung_setzen(text, text) from public, anon;
grant execute on function public.admin_einstellung_setzen(text, text) to authenticated;

-- ───────────────────────── admin: pregled karata (samo zbrojevi po danu) ─────────────────────────
create or replace function public.admin_fahrscheine(p_von date, p_bis date)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'tage', coalesce((
      select jsonb_agg(z order by z.tag) from (
        select d::date as tag,
               (select coalesce(sum(menge), 0) from public.fahrscheine f where (f.erstellt at time zone 'Europe/Berlin')::date = d and not f.gruppe and f.art = 'frei' and f.grund <> 'rueck') as frei,
               (select coalesce(sum(menge), 0) from public.fahrscheine f where (f.erstellt at time zone 'Europe/Berlin')::date = d and f.gruppe and f.art = 'frei') as frei_gruppe,
               (select coalesce(sum(menge), 0) from public.fahrscheine f where (f.erstellt at time zone 'Europe/Berlin')::date = d and f.art = 'abo' and not f.gruppe) as abo,
               (select coalesce(sum(menge), 0) from public.fahrscheine f where (f.erstellt at time zone 'Europe/Berlin')::date = d and f.art = 'abo' and f.gruppe) as abo_gruppe,
               (select count(*) from public.fahrscheine f where (f.erstellt at time zone 'Europe/Berlin')::date = d and f.art = 'paket' and not f.gruppe) as pakete,
               (select coalesce(-sum(b.delta) filter (where b.delta < 0), 0) from public.fahrschein_buchungen b join public.fahrscheine p on p.id = b.posten_id
                 where (b.am at time zone 'Europe/Berlin')::date = d and not p.gruppe) as verbraucht,
               (select coalesce(sum(b.delta) filter (where b.delta > 0), 0) from public.fahrschein_buchungen b join public.fahrscheine p on p.id = b.posten_id
                 where (b.am at time zone 'Europe/Berlin')::date = d and not p.gruppe) as zurueck,
               (select coalesce(-sum(b.delta), 0) from public.fahrschein_buchungen b join public.fahrscheine p on p.id = b.posten_id
                 where (b.am at time zone 'Europe/Berlin')::date = d and p.gruppe) as verbraucht_gruppe,
               (select count(*) from public.fahrscheine f where f.datum = d and f.grund = 'fahrten' and f.fenster = 'fruehzug') as fruehzug,
               (select count(*) from public.fahrscheine f where f.datum = d and f.grund = 'fahrten' and f.fenster = 'pendlerzug') as pendlerzug,
               (select count(*) from public.fahrscheine f where f.datum = d and f.grund = 'fenster' and f.fenster = 'mittagszug') as mittagszug,
               (select count(*) from public.fahrscheine f where f.datum = d and f.grund = 'fenster' and f.fenster = 'feierabendzug') as feierabendzug,
               (select count(*) from public.gruppen_duelle g where (g.erstellt at time zone 'Europe/Berlin')::date = d) as gruppen,
               (select count(*) from public.gruppen_teilnehmer t join public.gruppen_duelle g on g.id = t.gruppe_id
                 where (g.erstellt at time zone 'Europe/Berlin')::date = d and t.rolle = 'gast') as gruppen_eingeladen
          from generate_series(p_von, p_bis, interval '1 day') d) z), '[]'::jsonb),
    'bestand', (select jsonb_build_object(
        'frei', coalesce(sum(rest) filter (where art = 'frei' and not gruppe), 0),
        'abo', coalesce(sum(rest) filter (where art = 'abo' and not gruppe), 0),
        'paket', coalesce(sum(rest) filter (where art = 'paket' and not gruppe), 0),
        'frei_gruppe', coalesce(sum(rest) filter (where art = 'frei' and gruppe), 0),
        'abo_gruppe', coalesce(sum(rest) filter (where art = 'abo' and gruppe), 0),
        'paket_gruppe', coalesce(sum(rest) filter (where art = 'paket' and gruppe), 0),
        'spieler', count(distinct user_id))
      from public.fahrscheine where rest > 0 and (gueltig_bis is null or gueltig_bis > now())));
end;
$$;
revoke all on function public.admin_fahrscheine(date, date) from public, anon;
grant execute on function public.admin_fahrscheine(date, date) to authenticated;

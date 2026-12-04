-- Wie weit? – Sprint 20: Bahnpunkte i Erfolge (odluke Kresimira 23. 11. 2026, A_Doku/AC_Sprint/20_Sprint_Bodovi_Postignuca.md 5a):
--   - Bahnpunkte motiviraju i objektivno pokazuju znanje i upornost; ništa se ne kupuje i ništa se ne otključava
--   - izvori i iznosi iz tablice (content/erfolge.yaml → fortschritt_konfig): vožnja km÷10, cilj +20, svaki 7. dan
--     zaredom +50, Raketa +10, priznat predloženi odgovor +15, duel 30/15/5, dnevni pobjednik Freundeslige +10
--   - razine s nazivima vozila (zu Fuß … Rakete) iz ukupnog zbroja – vide ih i drugi igrači
--   - postignuća: scope 'liga' = svaka liga (Bundesliga i svaka Regio liga) svoj popis; 'global' = duel, Freundesligen;
--     tajna postignuća; do 3 značke uz ime; ukupan zbroj za sve lige + zbroj po ligi; mjesečna tablica u Freundesligi
--   - samo službene vožnje; geblitzt ne donosi bodove; bez računanja unazad (testni podaci se brišu prije objave)
-- Sve računa baza: public.fortschritt_berechnen(user) – idempotentno iz izvornih tablica (vožnje, dueli, lige,
-- moderacija); poziva se okidačima nakon vožnje/preračuna, duela, ulaska u ligu, odluke moderacije te noću (cron) za ono
-- što ovisi o zatvorenom danu (seltenste Antwort, Tagessieger). Greška u računanju nikad ne zaustavlja igru.
-- Popis postignuća i brojke: content/erfolge.yaml → `npm run supabase:erfolge` (web/).
-- Pokretanje: SQL Editor → Run (nakon …150000_regio_kostenlos.sql), zatim …160100_sprint20_zeitplan.sql. Idempotentno.

-- ───────────────────────── tablice ─────────────────────────
create table if not exists public.fortschritt_konfig (
  id integer primary key default 1 check (id = 1),
  stufen jsonb not null,
  punkte jsonb not null,
  geladen timestamptz not null default now()
);
insert into public.fortschritt_konfig (id, stufen, punkte) values (1,
  '[{"id":"fuss","name":"zu Fuß","emoji":"🚶","ab":0},{"id":"fahrrad","name":"Fahrrad","emoji":"🚲","ab":100},
    {"id":"bus","name":"Bus","emoji":"🚌","ab":300},{"id":"auto","name":"Auto","emoji":"🚗","ab":700},
    {"id":"zug","name":"Zug","emoji":"🚆","ab":1500},{"id":"schnellzug","name":"Schnellzug","emoji":"🚄","ab":3000},
    {"id":"flugzeug","name":"Flugzeug","emoji":"✈️","ab":6000},{"id":"rakete","name":"Rakete","emoji":"🚀","ab":12000}]',
  '{"fahrt_km_teiler":10,"ziel":20,"serie_7":50,"rakete":10,"antwort_anerkannt":15,"duell_sieg":30,"duell_remis":15,
    "duell_niederlage":5,"liga_tagessieg":10,"min_fahrten_tag":10}')
on conflict (id) do nothing;

create table if not exists public.erfolge (
  id text primary key,
  scope text not null check (scope in ('liga', 'global')),
  gruppe text not null,
  reihenfolge integer not null default 0,
  name text not null,
  text text not null,
  emoji text not null,
  stufe text not null default 'bronze' check (stufe in ('bronze', 'silber', 'gold')),
  metrik text not null,
  ab numeric not null,
  geheim boolean not null default false,
  punkte integer not null default 0,
  aktiv boolean not null default true
);

create table if not exists public.spiel_felder (
  spiel text not null references public.spiele (id) on delete cascade,
  id text not null,
  km2 numeric not null,
  bl text,
  primary key (spiel, id)
);

create table if not exists public.punkte_buchungen (
  user_id uuid not null references public.profiles (id) on delete cascade,
  spiel text not null,                 -- de | de-regio-… | global (duel)
  quelle text not null check (quelle in ('fahrt', 'ziel', 'serie', 'rakete', 'antwort', 'duell', 'liga', 'erfolg')),
  ref text not null,                   -- npr. id vožnje, id duela, liga:datum, erfolg
  punkte integer not null,
  am timestamptz not null,
  primary key (user_id, spiel, quelle, ref)
);
create index if not exists punkte_buchungen_am on public.punkte_buchungen (user_id, am);

create table if not exists public.erfolge_erreicht (
  user_id uuid not null references public.profiles (id) on delete cascade,
  erfolg_id text not null references public.erfolge (id) on delete cascade,
  spiel text not null,                 -- liga za scope 'liga', 'global' za scope 'global'
  am timestamptz not null default now(),
  primary key (user_id, erfolg_id, spiel)
);

create table if not exists public.fortschritt_stand (
  user_id uuid not null references public.profiles (id) on delete cascade,
  spiel text not null,
  werte jsonb not null,
  aktualisiert timestamptz not null default now(),
  primary key (user_id, spiel)
);

alter table public.profiles add column if not exists abzeichen text[] not null default '{}';   -- do 3: 'erfolg_id@spiel'

alter table public.fortschritt_konfig enable row level security;
alter table public.erfolge enable row level security;
alter table public.spiel_felder enable row level security;
alter table public.punkte_buchungen enable row level security;
alter table public.erfolge_erreicht enable row level security;
alter table public.fortschritt_stand enable row level security;
revoke all on public.fortschritt_konfig, public.erfolge, public.spiel_felder, public.punkte_buchungen,
  public.erfolge_erreicht, public.fortschritt_stand from anon, authenticated;
grant all on public.fortschritt_konfig, public.erfolge, public.spiel_felder, public.punkte_buchungen,
  public.erfolge_erreicht, public.fortschritt_stand to service_role;

-- ───────────────────────── pomoćne ─────────────────────────
create or replace function public.fs_konfig()
returns jsonb
language sql stable security definer set search_path = public
as $$ select jsonb_build_object('stufen', stufen, 'punkte', punkte) from public.fortschritt_konfig where id = 1; $$;
revoke all on function public.fs_konfig() from public, anon, authenticated;

-- razina iz zbroja: {id, name, emoji, ab, naechste: {name, emoji, ab} | null}
create or replace function public.fs_stufe(p_summe integer)
returns jsonb
language sql stable security definer set search_path = public
as $$
  with s as (select x, row_number() over (order by (x->>'ab')::int) n
               from jsonb_array_elements((select stufen from public.fortschritt_konfig where id = 1)) x),
       ich as (select x, n from s where (x->>'ab')::int <= greatest(coalesce(p_summe, 0), 0) order by n desc limit 1)
  select (select x from ich) || jsonb_build_object('naechste', (select s.x from s, ich where s.n = ich.n + 1));
$$;
revoke all on function public.fs_stufe(integer) from public, anon, authenticated;

create or replace function public.fs_summe(p_user uuid)
returns integer
language sql stable security definer set search_path = public
as $$ select coalesce(sum(punkte), 0)::int from public.punkte_buchungen where user_id = p_user; $$;
revoke all on function public.fs_summe(uuid) from public, anon, authenticated;

-- ───────────────────────── glavni izračun (idempotentno) ─────────────────────────
create or replace function public.fortschritt_berechnen(p_user uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  pk jsonb := (select punkte from public.fortschritt_konfig where id = 1);
  v_heute date := public.game_today();
  v_heimat text;
  r record;
  w jsonb;
  v_min integer;
begin
  if p_user is null or not exists (select 1 from public.profiles where id = p_user) then return; end if;
  if pk is null then return; end if;
  v_min := coalesce((pk->>'min_fahrten_tag')::int, 10);
  select heimat_station into v_heimat from public.profiles where id = p_user;

  -- 1) službene vožnje igrača
  create temp table if not exists _fs_j (
    id uuid, spiel text, offer bigint, datum date, origin text, destination text, stations text[], radar boolean,
    km numeric, proz numeric, roh numeric, station text, ids jsonb, start_ts timestamptz, ende_ts timestamptz,
    raketen integer, perfekt boolean) on commit drop;
  truncate _fs_j;
  insert into _fs_j
  select j.id, o.country, o.id, o.game_date, j.origin, j.destination, o.stations,
         coalesce((j.hin_result->>'radar')::boolean, false),
         coalesce((j.hin_result->>'km')::numeric, 0), coalesce((j.hin_result->>'proz')::numeric, 0),
         coalesce((j.hin_result->>'roh')::numeric, 0), j.hin_result->>'station',
         case when jsonb_typeof(j.hin_result->'ids') = 'array' then j.hin_result->'ids' else '[]'::jsonb end,
         coalesce(j.hin_started_at, j.hin_completed_at), j.hin_completed_at,
         (select count(*) from public.journey_answers a where a.journey_id = j.id and a.direction = 'hin' and a.vehicle = 'rakete')::int,
         (select count(*) >= 6 and count(*) = count(a.answer_index) from public.journey_answers a
           where a.journey_id = j.id and a.direction = 'hin')
    from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
   where j.owner_id = p_user and j.superseded_at is null;

  -- priznati predloženi odgovori (kandidat igrača prihvaćen u moderaciji)
  create temp table if not exists _fs_aa (journey uuid, spiel text, pos integer, am timestamptz) on commit drop;
  truncate _fs_aa;
  insert into _fs_aa
  select j.id, j.spiel, a.position, j.ende_ts
    from _fs_j j join public.journey_answers a on a.journey_id = j.id
   where a.candidate_no is not null and not a.candidate_auto
     and exists (select 1 from public.answer_entries e join public.answer_reviews rv on rv.id = e.review_id
                  where e.journey_id = a.journey_id and e.direction = a.direction and e.position = a.position
                    and e.attempt_no = a.candidate_no and rv.status in ('heute', 'dauerhaft', 'alias'));

  -- 2) metrike i postignuća po ligi
  for r in select distinct spiel from _fs_j loop
    w := (select jsonb_build_object(
            'fahrten', count(*) filter (where not radar),
            'ziele', count(*) filter (where not radar and station = destination),
            'km', round(coalesce(sum(km) filter (where not radar), 0)),
            'raketen', coalesce(sum(raketen) filter (where not radar), 0),
            'perfekt', count(*) filter (where not radar and perfekt),
            'geblitzt', count(*) filter (where radar),
            'mitternacht', count(*) filter (where (start_ts at time zone 'Europe/Berlin')::time >= time '23:55'
                                               or (start_ts at time zone 'Europe/Berlin')::time < time '00:05'),
            'fruehaufsteher', count(*) filter (where not radar and (ende_ts at time zone 'Europe/Berlin')::time >= time '04:00'
                                                  and (ende_ts at time zone 'Europe/Berlin')::time < time '06:00'),
            'punktlandung', count(*) filter (where not radar and station = destination and roh > 0 and roh <= km * 1.005),
            'knapp_daneben', count(*) filter (where not radar and station is distinct from destination and proz >= 95),
            'doppelrakete', count(*) filter (where not radar and raketen >= 2),
            'heimspiel', count(*) filter (where v_heimat is not null and origin = v_heimat),
            'heimat_dreieck', count(*) filter (where v_heimat is not null and v_heimat = any (stations)),
            'feiertag', count(*) filter (where to_char(datum, 'MM-DD') in ('12-24', '12-25', '12-26', '01-01')),
            'antworten_anerkannt', (select count(*) from _fs_aa x where x.spiel = r.spiel),
            'serie_max', (select coalesce(max(n), 0) from (
                            select count(*) n from (
                              select datum - (row_number() over (order by datum))::int as g
                                from (select distinct datum from _fs_j x where x.spiel = r.spiel and not x.radar) d) y
                             group by g) z))
          from _fs_j where spiel = r.spiel);

    -- karta: osvojena polja (unija), Bundesländer, kolodvori
    w := w || (
      with ids as (select distinct jsonb_array_elements_text(x.ids) as id from _fs_j x where x.spiel = r.spiel and not x.radar),
           f as (select * from public.spiel_felder sf where sf.spiel = r.spiel),
           b as (select f.bl, bool_and(f.id in (select id from ids)) as alle, bool_or(f.id in (select id from ids)) as eins
                   from f where f.bl is not null group by f.bl)
      select jsonb_build_object(
        'flaeche_proz', case when (select sum(km2) from f) > 0
                             then round(100.0 * coalesce((select sum(km2) from f where f.id in (select id from ids)), 0)
                                        / (select sum(km2) from f), 1) else 0 end,
        'bahnhoefe', (select count(*) from ids),
        'bahnhoefe_alle', case when (select count(*) from f) > 0
                               and (select count(*) from f where f.id in (select id from ids)) = (select count(*) from f) then 1 else 0 end,
        'laender_alle', case when (select count(*) from b) > 0 and (select bool_and(eins) from b) then 1 else 0 end,
        'land_ganz', case when coalesce((select bool_or(alle) from b), false) then 1 else 0 end));

    -- dani s dovoljno vožnji (zatvoreni): seltenste Antwort, Einsamer Wolf
    w := w || (
      with tage as (select x.offer, x.id from _fs_j x
                     where x.spiel = r.spiel and x.datum < v_heute and not x.radar
                       and (select count(*) from public.journeys q where q.daily_offer_id = x.offer and q.superseded_at is null) >= v_min),
           cnt as (select q.daily_offer_id as offer, a.question_id, a.answer_index, count(distinct q.owner_id) as n
                     from public.journey_answers a join public.journeys q on q.id = a.journey_id
                    where q.daily_offer_id in (select offer from tage) and q.superseded_at is null
                      and a.direction = 'hin' and a.answer_index is not null
                    group by 1, 2, 3),
           mine as (select t.offer, a.question_id, a.answer_index from tage t
                      join public.journey_answers a on a.journey_id = t.id and a.direction = 'hin' and a.answer_index is not null),
           m as (select mine.offer, c.n, (select min(c2.n) from cnt c2 where c2.offer = mine.offer) as mn
                   from mine join cnt c on c.offer = mine.offer and c.question_id = mine.question_id and c.answer_index = mine.answer_index)
      select jsonb_build_object('einsamer_wolf', count(distinct offer) filter (where n = 1),
                                'seltenste', count(distinct offer) filter (where n = mn))
        from m);

    insert into public.fortschritt_stand (user_id, spiel, werte, aktualisiert) values (p_user, r.spiel, w, now())
      on conflict (user_id, spiel) do update set werte = excluded.werte, aktualisiert = now();
    insert into public.erfolge_erreicht (user_id, erfolg_id, spiel)
      select p_user, e.id, r.spiel from public.erfolge e
       where e.aktiv and e.scope = 'liga' and coalesce((w->>e.metrik)::numeric, 0) >= e.ab
      on conflict do nothing;
  end loop;

  -- 3) globalno: duel i Freundesligen
  create temp table if not exists _fs_d (id uuid, beendet timestamptz, sieg boolean, remis boolean, ich integer, gegner integer) on commit drop;
  truncate _fs_d;
  insert into _fs_d
  select d.id, d.beendet,
         (d.ergebnis = 'a' and d.spieler_a = p_user) or (d.ergebnis = 'b' and d.spieler_b = p_user),
         d.ergebnis = 'remis',
         case when d.spieler_a = p_user then d.punkte_a else d.punkte_b end,
         case when d.spieler_a = p_user then d.punkte_b else d.punkte_a end
    from public.duelle d
   where d.status = 'beendet' and (d.spieler_a = p_user or d.spieler_b = p_user);

  create temp table if not exists _fs_ts (liga_id uuid, datum date) on commit drop;   -- dnevne pobjede u Freundeslizi
  truncate _fs_ts;
  insert into _fs_ts
  with meine as (select m.liga_id from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id and l.archiviert_at is null
                  where m.user_id = p_user),
       f as (select ml.liga_id, j.daily_offer_id as offer, o.game_date as datum, j.owner_id,
                    coalesce((j.hin_result->>'radar')::boolean, false) as radar, coalesce((j.hin_result->>'proz')::numeric, 0) as proz
               from meine ml
               join public.liga_mitglieder m on m.liga_id = ml.liga_id
               join public.journeys j on j.owner_id = m.user_id and j.superseded_at is null
               join public.daily_offers o on o.id = j.daily_offer_id and o.country = 'de' and o.game_date < v_heute),
       t as (select liga_id, offer, count(*) as n, max(proz) filter (where not radar) as mx from f group by 1, 2)
  select f.liga_id, f.datum from f join t on t.liga_id = f.liga_id and t.offer = f.offer
   where f.owner_id = p_user and not f.radar and t.n >= 3 and f.proz = t.mx and f.proz > 0;

  w := jsonb_build_object(
    'duell_siege', (select count(*) from _fs_d where sieg),
    'duell_remis', (select count(*) from _fs_d where remis),
    'duell_perfekt', (select count(*) from _fs_d where ich >= 15),
    'duell_serie_max', (select coalesce(max(n), 0) from (
                          select count(*) n from (
                            select sieg, sum(case when sieg then 0 else 1 end) over (order by beendet, id) as g from _fs_d) x
                           where sieg group by g) y),
    'aufholjagd', (select count(*) from _fs_d d where d.sieg
                     and (select count(*) from public.duell_antworten a where a.duell_id = d.id and a.user_id = p_user and a.runde <= 3 and a.richtig)
                       < (select count(*) from public.duell_antworten a where a.duell_id = d.id and a.user_id <> p_user and a.runde <= 3 and a.richtig)),
    'ligen', (select count(*) from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id and l.archiviert_at is null where m.user_id = p_user),
    'ligen_gegruendet', (select count(*) from public.ligen l where l.besitzer = p_user and l.archiviert_at is null),
    'mitspieler', (select count(distinct m2.user_id) from public.liga_mitglieder m1
                     join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id and m2.user_id <> p_user
                     join public.ligen l on l.id = m1.liga_id and l.archiviert_at is null
                    where m1.user_id = p_user),
    'liga_tagessiege', (select count(*) from _fs_ts));
  insert into public.fortschritt_stand (user_id, spiel, werte, aktualisiert) values (p_user, 'global', w, now())
    on conflict (user_id, spiel) do update set werte = excluded.werte, aktualisiert = now();
  insert into public.erfolge_erreicht (user_id, erfolg_id, spiel)
    select p_user, e.id, 'global' from public.erfolge e
     where e.aktiv and e.scope = 'global' and coalesce((w->>e.metrik)::numeric, 0) >= e.ab
    on conflict do nothing;

  -- 4) Bahnpunkte: željeno stanje → punkte_buchungen (ispravci i brisanja, npr. nakon preračuna)
  create temp table if not exists _fs_soll (spiel text, quelle text, ref text, punkte integer, am timestamptz) on commit drop;
  truncate _fs_soll;
  insert into _fs_soll
  select spiel, 'fahrt', id::text, round(km / greatest(coalesce((pk->>'fahrt_km_teiler')::numeric, 10), 1))::int, ende_ts
    from _fs_j where not radar and km > 0;
  insert into _fs_soll
  select spiel, 'ziel', id::text, (pk->>'ziel')::int, ende_ts from _fs_j where not radar and station = destination;
  insert into _fs_soll
  select spiel, 'rakete', id::text, raketen * (pk->>'rakete')::int, ende_ts from _fs_j where not radar and raketen > 0;
  insert into _fs_soll
  select spiel, 'serie', spiel || ':' || datum, (pk->>'serie_7')::int, (datum + time '12:00') at time zone 'Europe/Berlin'
    from (select spiel, datum, row_number() over (partition by spiel, g order by datum) as n
            from (select spiel, datum, datum - (row_number() over (partition by spiel order by datum))::int as g
                    from (select distinct spiel, datum from _fs_j where not radar) d) x) y
   where n % 7 = 0;
  insert into _fs_soll
  select spiel, 'antwort', journey || ':' || pos, (pk->>'antwort_anerkannt')::int, am from _fs_aa;
  insert into _fs_soll
  select 'global', 'duell', id::text,
         case when sieg then (pk->>'duell_sieg')::int when remis then (pk->>'duell_remis')::int else (pk->>'duell_niederlage')::int end,
         beendet
    from _fs_d;
  insert into _fs_soll
  select 'de', 'liga', liga_id || ':' || datum, (pk->>'liga_tagessieg')::int, (datum + time '23:00') at time zone 'Europe/Berlin'
    from _fs_ts;
  insert into _fs_soll
  select ee.spiel, 'erfolg', e.id, e.punkte, ee.am
    from public.erfolge_erreicht ee join public.erfolge e on e.id = ee.erfolg_id
   where ee.user_id = p_user and e.punkte > 0;

  delete from public.punkte_buchungen b
   where b.user_id = p_user
     and not exists (select 1 from _fs_soll s where s.spiel = b.spiel and s.quelle = b.quelle and s.ref = b.ref);
  insert into public.punkte_buchungen (user_id, spiel, quelle, ref, punkte, am)
  select p_user, spiel, quelle, ref, max(punkte), min(am) from _fs_soll group by spiel, quelle, ref
  on conflict (user_id, spiel, quelle, ref) do update set punkte = excluded.punkte, am = excluded.am
   where public.punkte_buchungen.punkte is distinct from excluded.punkte or public.punkte_buchungen.am is distinct from excluded.am;
end;
$$;
revoke all on function public.fortschritt_berechnen(uuid) from public, anon, authenticated;
grant execute on function public.fortschritt_berechnen(uuid) to service_role;

-- sigurno pozivanje iz okidača: greška se samo zapiše, igra ide dalje
create or replace function public.fortschritt_sicher(p_user uuid)
returns void
language plpgsql security definer set search_path = public
as $$
begin
  perform public.fortschritt_berechnen(p_user);
exception when others then
  raise warning 'fortschritt_berechnen(%) – %', p_user, sqlerrm;
end;
$$;
revoke all on function public.fortschritt_sicher(uuid) from public, anon, authenticated;

-- ───────────────────────── okidači ─────────────────────────
create or replace function public.fs_trg_journeys()
returns trigger
language plpgsql security definer set search_path = public
as $$
begin
  if tg_op in ('INSERT', 'UPDATE') then perform public.fortschritt_sicher(new.owner_id); end if;
  if tg_op = 'UPDATE' and old.owner_id is distinct from new.owner_id then perform public.fortschritt_sicher(old.owner_id); end if;
  return null;
end;
$$;
drop trigger if exists fs_journeys on public.journeys;
create trigger fs_journeys after insert or update of owner_id, hin_result, superseded_at on public.journeys
  for each row execute function public.fs_trg_journeys();

create or replace function public.fs_trg_duelle()
returns trigger
language plpgsql security definer set search_path = public
as $$
begin
  if new.status = 'beendet' and (old.status is distinct from 'beendet'
                                 or old.spieler_a is distinct from new.spieler_a or old.spieler_b is distinct from new.spieler_b) then
    perform public.fortschritt_sicher(new.spieler_a);
    perform public.fortschritt_sicher(new.spieler_b);
    if old.spieler_a is distinct from new.spieler_a then perform public.fortschritt_sicher(old.spieler_a); end if;
    if old.spieler_b is distinct from new.spieler_b then perform public.fortschritt_sicher(old.spieler_b); end if;
  end if;
  return null;
end;
$$;
drop trigger if exists fs_duelle on public.duelle;
create trigger fs_duelle after update of status, spieler_a, spieler_b on public.duelle
  for each row execute function public.fs_trg_duelle();

-- odgovori vožnje stižu nakon same vožnje (Rakete, Volltreffer) i mijenjaju se pri preračunu → ponovno za vlasnika
create or replace function public.fs_trg_answers()
returns trigger
language plpgsql security definer set search_path = public
as $$
declare
  u uuid;
begin
  for u in select distinct j.owner_id from neu n join public.journeys j on j.id = n.journey_id loop
    perform public.fortschritt_sicher(u);
  end loop;
  return null;
end;
$$;
drop trigger if exists fs_answers_ins on public.journey_answers;
create trigger fs_answers_ins after insert on public.journey_answers
  referencing new table as neu for each statement execute function public.fs_trg_answers();
drop trigger if exists fs_answers_upd on public.journey_answers;
create trigger fs_answers_upd after update on public.journey_answers
  referencing new table as neu for each statement execute function public.fs_trg_answers();

-- ulazak / izlazak iz lige: igrač i članovi lige (broj Mitspieler)
create or replace function public.fs_trg_liga()
returns trigger
language plpgsql security definer set search_path = public
as $$
declare
  v_liga uuid := coalesce(new.liga_id, old.liga_id);
  u uuid;
begin
  for u in select user_id from public.liga_mitglieder where liga_id = v_liga
           union select coalesce(new.user_id, old.user_id) loop
    perform public.fortschritt_sicher(u);
  end loop;
  return null;
end;
$$;
drop trigger if exists fs_liga on public.liga_mitglieder;
create trigger fs_liga after insert or delete on public.liga_mitglieder
  for each row execute function public.fs_trg_liga();

-- odluka moderacije: vlasnici vožnji s tim odgovorom
create or replace function public.fs_trg_review()
returns trigger
language plpgsql security definer set search_path = public
as $$
declare
  u uuid;
begin
  if new.status is distinct from old.status then
    for u in select distinct j.owner_id from public.answer_entries e join public.journeys j on j.id = e.journey_id
              where e.review_id = new.id loop
      perform public.fortschritt_sicher(u);
    end loop;
  end if;
  return null;
end;
$$;
drop trigger if exists fs_review on public.answer_reviews;
create trigger fs_review after update of status on public.answer_reviews
  for each row execute function public.fs_trg_review();

-- noću (cron): igrači koji su jučer vozili i članovi njihovih Freundesliga (dan je zatvoren → Tagessieger, Rarität …)
create or replace function public.fortschritt_nacht()
returns integer
language plpgsql security definer set search_path = public
as $$
declare
  u uuid;
  n integer := 0;
begin
  for u in
    with gestern as (select distinct j.owner_id as user_id from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
                      where o.game_date = public.game_today() - 1 and j.superseded_at is null)
    select user_id from gestern
    union
    select m2.user_id from gestern g join public.liga_mitglieder m1 on m1.user_id = g.user_id
      join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id
  loop
    perform public.fortschritt_sicher(u);
    n := n + 1;
  end loop;
  return n;
end;
$$;
revoke all on function public.fortschritt_nacht() from public, anon, authenticated;
grant execute on function public.fortschritt_nacht() to service_role;

-- ───────────────────────── za igru (RPC) ─────────────────────────
-- moj napredak: zbroj, razina, po ligi, ovaj mjesec, zadnje stavke, postignuća (s napretkom), značke
create or replace function public.mein_fortschritt()
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_summe integer;
  v_monat date := date_trunc('month', public.game_today())::date;
begin
  if v_uid is null then return null; end if;
  v_summe := public.fs_summe(v_uid);
  return jsonb_build_object(
    'summe', v_summe,
    'stufe', public.fs_stufe(v_summe),
    'monat', (select coalesce(sum(punkte), 0) from public.punkte_buchungen
               where user_id = v_uid and (am at time zone 'Europe/Berlin')::date >= v_monat),
    'pro_spiel', coalesce((select jsonb_object_agg(spiel, s) from (
                   select spiel, sum(punkte)::int s from public.punkte_buchungen where user_id = v_uid group by spiel) x), '{}'::jsonb),
    'letzte', coalesce((select jsonb_agg(jsonb_build_object('spiel', spiel, 'quelle', quelle, 'punkte', punkte, 'am', am,
                                                            'erfolg', case when quelle = 'erfolg' then ref end) order by am desc)
                          from (select * from public.punkte_buchungen where user_id = v_uid order by am desc limit 15) b), '[]'::jsonb),
    'spiele', coalesce((select jsonb_agg(spiel order by spiel <> 'de', spiel) from (
                 select distinct spiel from public.fortschritt_stand where user_id = v_uid and spiel <> 'global'
                 union select 'de') s), '["de"]'::jsonb),
    'erfolge', coalesce((
      select jsonb_agg(jsonb_build_object(
               'id', e.id, 'spiel', sp.spiel, 'gruppe', e.gruppe, 'stufe', e.stufe, 'punkte', e.punkte, 'ab', e.ab,
               'geheim', e.geheim,
               'name', case when e.geheim and ee.am is null then 'Geheimer Erfolg' else e.name end,
               'text', case when e.geheim and ee.am is null then 'Wird verraten, sobald du ihn erreichst.' else e.text end,
               'emoji', case when e.geheim and ee.am is null then '❓' else e.emoji end,
               'wert', case when e.geheim and ee.am is null then null else coalesce((st.werte->>e.metrik)::numeric, 0) end,
               'erreicht', ee.am) order by e.reihenfolge)
        from public.erfolge e
        cross join lateral (select s.spiel from (
                    select distinct spiel from public.fortschritt_stand where user_id = v_uid and spiel <> 'global'
                    union select 'de') s where e.scope = 'liga'
                  union all select 'global' where e.scope = 'global') sp
        left join public.erfolge_erreicht ee on ee.user_id = v_uid and ee.erfolg_id = e.id and ee.spiel = sp.spiel
        left join public.fortschritt_stand st on st.user_id = v_uid and st.spiel = sp.spiel
       where e.aktiv), '[]'::jsonb),
    'abzeichen', (select abzeichen from public.profiles where id = v_uid));
end;
$$;
revoke all on function public.mein_fortschritt() from public, anon;
grant execute on function public.mein_fortschritt() to authenticated;

-- do 3 značke uz ime (odluka E3): 'erfolg_id@spiel', samo postignuta
create or replace function public.abzeichen_setzen(p_liste text[])
returns text[]
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v text[];
begin
  if v_uid is null then raise exception 'Nicht angemeldet' using errcode = 'P0001'; end if;
  select coalesce(array_agg(x order by o), '{}') into v from (
    select distinct on (x) x, o from unnest(coalesce(p_liste, '{}')) with ordinality t(x, o) order by x, o) u
   where exists (select 1 from public.erfolge_erreicht ee
                  where ee.user_id = v_uid and ee.erfolg_id = split_part(x, '@', 1) and ee.spiel = split_part(x, '@', 2));
  if cardinality(v) > 3 then raise exception 'Höchstens 3 Abzeichen.' using errcode = 'P0001'; end if;
  update public.profiles set abzeichen = v where id = v_uid;
  return v;
end;
$$;
revoke all on function public.abzeichen_setzen(text[]) from public, anon;
grant execute on function public.abzeichen_setzen(text[]) to authenticated;

-- razina i značke drugih igrača (uz ime u Freundeslizi, Mitspieler, duelu) – samo igrači s kojima dijelim ligu ili duel
create or replace function public.spieler_info(p_users uuid[])
returns jsonb
language sql stable security definer set search_path = public
as $$
  with ich as (select (select auth.uid()) as id),
       erlaubt as (
         select u from unnest(coalesce(p_users, '{}')) u, ich
          where u = ich.id
             or exists (select 1 from public.liga_mitglieder m1 join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id
                         where m1.user_id = ich.id and m2.user_id = u)
             or exists (select 1 from public.duelle d
                         where (d.spieler_a = ich.id and d.spieler_b = u) or (d.spieler_b = ich.id and d.spieler_a = u)))
  select coalesce(jsonb_object_agg(e.u, jsonb_build_object(
           'summe', public.fs_summe(e.u),
           'stufe', public.fs_stufe(public.fs_summe(e.u)) - 'naechste',
           'abzeichen', coalesce((select jsonb_agg(jsonb_build_object('emoji', er.emoji, 'name', er.name) order by t.o)
                                    from public.profiles p, unnest(p.abzeichen) with ordinality t(x, o)
                                    join public.erfolge er on er.id = split_part(t.x, '@', 1)
                                   where p.id = e.u), '[]'::jsonb))), '{}'::jsonb)
    from erlaubt e;
$$;
revoke all on function public.spieler_info(uuid[]) from public, anon;
grant execute on function public.spieler_info(uuid[]) to authenticated;

-- mjesečna tablica Bahnpunkte u Freundeslizi (odluka 23. 11. 2026); p_monat = bilo koji dan u mjesecu, zadano ovaj mjesec
create or replace function public.liga_monat(p_liga uuid, p_monat date default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_von date := date_trunc('month', coalesce(p_monat, public.game_today()))::date;
  v_bis date := (date_trunc('month', coalesce(p_monat, public.game_today())) + interval '1 month')::date;
begin
  if not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'Diese Liga gibt es nicht oder du bist kein Mitglied.' using errcode = 'P0001';
  end if;
  return jsonb_build_object(
    'monat', v_von,
    'zeilen', coalesce((
      select jsonb_agg(jsonb_build_object('user', z.user_id, 'name', public.anzeige_name(z.user_id), 'ich', z.user_id = v_uid,
                                          'punkte', z.p, 'stufe', public.fs_stufe(public.fs_summe(z.user_id)) - 'naechste')
                       order by z.p desc, lower(public.anzeige_name(z.user_id)))
        from (select m.user_id, coalesce((select sum(b.punkte) from public.punkte_buchungen b
                                            where b.user_id = m.user_id
                                              and (b.am at time zone 'Europe/Berlin')::date >= v_von
                                              and (b.am at time zone 'Europe/Berlin')::date < v_bis), 0)::int as p
                from public.liga_mitglieder m where m.liga_id = p_liga) z), '[]'::jsonb));
end;
$$;
revoke all on function public.liga_monat(uuid, date) from public, anon;
grant execute on function public.liga_monat(uuid, date) to authenticated;

-- Tagesbilanz: Bahnpunkte za moju vožnju dana i novi postignuća (odluka: „+57 Bahnpunkte“, „Neuer Erfolg“)
create or replace function public.fahrt_punkte(p_spiel text, p_datum date)
returns jsonb
language sql stable security definer set search_path = public
as $$
  with ich as (select (select auth.uid()) as id),
       j as (select j.id, j.hin_completed_at from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id, ich
              where j.owner_id = ich.id and j.superseded_at is null and o.country = p_spiel and o.game_date = p_datum)
  select jsonb_build_object(
    'punkte', coalesce((select sum(b.punkte) from public.punkte_buchungen b, ich, j
                         where b.user_id = ich.id and b.spiel = p_spiel
                           and (b.ref = j.id::text or b.ref like j.id::text || ':%' or b.ref = p_spiel || ':' || p_datum)), 0),
    'posten', coalesce((select jsonb_agg(jsonb_build_object('quelle', b.quelle, 'punkte', b.punkte))
                          from public.punkte_buchungen b, ich, j
                         where b.user_id = ich.id and b.spiel = p_spiel
                           and (b.ref = j.id::text or b.ref like j.id::text || ':%' or b.ref = p_spiel || ':' || p_datum)), '[]'::jsonb),
    'neue_erfolge', coalesce((select jsonb_agg(jsonb_build_object('id', e.id, 'name', e.name, 'emoji', e.emoji, 'punkte', e.punkte))
                                from public.erfolge_erreicht ee join public.erfolge e on e.id = ee.erfolg_id, ich, j
                               where ee.user_id = ich.id and ee.spiel in (p_spiel, 'global')
                                 and ee.am >= j.hin_completed_at - interval '2 minutes'
                                 and ee.am <= j.hin_completed_at + interval '10 minutes'), '[]'::jsonb),
    'summe', public.fs_summe((select id from ich)),
    'stufe', public.fs_stufe(public.fs_summe((select id from ich))));
$$;
revoke all on function public.fahrt_punkte(text, date) from public, anon;
grant execute on function public.fahrt_punkte(text, date) to authenticated;

-- ───────────────────────── punjenje popisa (npm run supabase:erfolge, tajni ključ) ─────────────────────────
-- p: {stufen:[…], punkte:{…}, erfolge:[{id, scope, gruppe, name, text, emoji, stufe, metrik, ab, geheim, punkte}], felder:[{spiel, id, km2, bl}]}
create or replace function public.erfolge_laden(p jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  n_e integer := 0;
  n_f integer := 0;
  x jsonb;
  i integer := 0;
begin
  update public.fortschritt_konfig set stufen = coalesce(p->'stufen', stufen), punkte = coalesce(p->'punkte', punkte), geladen = now()
   where id = 1;
  update public.erfolge set aktiv = false;
  for x in select * from jsonb_array_elements(coalesce(p->'erfolge', '[]'::jsonb)) loop
    i := i + 1;
    insert into public.erfolge (id, scope, gruppe, reihenfolge, name, text, emoji, stufe, metrik, ab, geheim, punkte, aktiv)
    values (x->>'id', x->>'scope', x->>'gruppe', i, x->>'name', x->>'text', x->>'emoji', coalesce(x->>'stufe', 'bronze'),
            x->>'metrik', (x->>'ab')::numeric, coalesce((x->>'geheim')::boolean, false), coalesce((x->>'punkte')::int, 0), true)
    on conflict (id) do update set scope = excluded.scope, gruppe = excluded.gruppe, reihenfolge = excluded.reihenfolge,
      name = excluded.name, text = excluded.text, emoji = excluded.emoji, stufe = excluded.stufe, metrik = excluded.metrik,
      ab = excluded.ab, geheim = excluded.geheim, punkte = excluded.punkte, aktiv = true;
    n_e := n_e + 1;
  end loop;
  if p ? 'felder' then
    delete from public.spiel_felder where spiel in (select distinct f->>'spiel' from jsonb_array_elements(p->'felder') f);
    insert into public.spiel_felder (spiel, id, km2, bl)
    select f->>'spiel', f->>'id', (f->>'km2')::numeric, f->>'bl' from jsonb_array_elements(p->'felder') f
     where exists (select 1 from public.spiele s where s.id = f->>'spiel');
    get diagnostics n_f = row_count;
  end if;
  return jsonb_build_object('erfolge', n_e, 'felder', n_f);
end;
$$;
revoke all on function public.erfolge_laden(jsonb) from public, anon, authenticated;
grant execute on function public.erfolge_laden(jsonb) to service_role;

-- svima ponovno izračunati (nakon promjene popisa ili pragova; poziva supabase:erfolge)
create or replace function public.fortschritt_alle()
returns integer
language plpgsql security definer set search_path = public
as $$
declare
  u uuid;
  n integer := 0;
begin
  for u in select id from public.profiles loop
    perform public.fortschritt_sicher(u);
    n := n + 1;
  end loop;
  return n;
end;
$$;
revoke all on function public.fortschritt_alle() from public, anon, authenticated;
grant execute on function public.fortschritt_alle() to service_role;

-- ───────────────────────── DSGVO izvoz: + Bahnpunkte i Erfolge ─────────────────────────
create or replace function public.daten_export_fortschritt()
returns jsonb
language sql stable security definer set search_path = public
as $$
  select jsonb_build_object(
    'bahnpunkte', coalesce((select jsonb_agg(jsonb_build_object('spiel', spiel, 'quelle', quelle, 'punkte', punkte, 'am', am) order by am)
                              from public.punkte_buchungen where user_id = (select auth.uid())), '[]'::jsonb),
    'erfolge', coalesce((select jsonb_agg(jsonb_build_object('erfolg', erfolg_id, 'spiel', spiel, 'am', am) order by am)
                           from public.erfolge_erreicht where user_id = (select auth.uid())), '[]'::jsonb),
    'abzeichen', (select abzeichen from public.profiles where id = (select auth.uid())));
$$;
revoke all on function public.daten_export_fortschritt() from public, anon;
grant execute on function public.daten_export_fortschritt() to authenticated;

-- Wie weit? – Sprint 10a: Regio-spremno (izdanja igre)
-- Pokretanje: Supabase → SQL Editor → zalijepiti cijelu datoteku → Run (jednom, nakon 05b).
--
-- Odluke Kresimira (19. 11. 2026, A_Doku/AC_Sprint/10_Regio.md):
-- - izdanje igre = daily_offers.country (stupac se ne preimenuje): "de" = glavna igra, Regio igre "de-regio-<ime>"
-- - URL /de/… (glavna) i /de/regio/<ime>/… (Regio); statistika po igri + ukupno (Fahrgast, kasnije)
-- Ova migracija ništa ne mijenja za igrače: postoji samo "de". Dodaje:
--   1. tablicu public.spiele (popis izdanja) i strani ključ daily_offers.country → spiele.id
--   2. javnim funkcijama (Worker) parametar p_spiel default 'de' (stari pozivi bez parametra rade kao prije)

-- ───────────────────────── izdanja igre ─────────────────────────
create table if not exists public.spiele (
  id text primary key check (id ~ '^[a-z]{2}(-regio-[a-z0-9]+(-[a-z0-9]+)*)?$'),
  name text not null,
  art text not null check (art in ('haupt', 'regio')),
  premium boolean not null default false,      -- samo uz pretplatu (provjera dolazi sa Sprintom 06)
  aktiv boolean not null default true,
  reihenfolge integer not null default 0,
  pfad text not null,                          -- URL: /de/ ili /de/regio/<ime>/
  created_at timestamptz not null default now()
);
comment on table public.spiele is 'Izdanja igre (Sprint 10a): de = glavna igra, de-regio-<ime> = Regio (paket pretplate)';

insert into public.spiele (id, name, art, premium, aktiv, reihenfolge, pfad)
values ('de', 'Wie weit?', 'haupt', false, true, 0, '/de/')
on conflict (id) do nothing;

alter table public.spiele enable row level security;
drop policy if exists spiele_lesen on public.spiele;
create policy spiele_lesen on public.spiele for select to anon, authenticated using (aktiv);
grant select on public.spiele to anon, authenticated;
grant all on public.spiele to service_role;

do $$
begin
  if not exists (select 1 from pg_constraint where conname = 'daily_offers_spiel_fk') then
    alter table public.daily_offers
      add constraint daily_offers_spiel_fk foreign key (country) references public.spiele (id);
  end if;
end $$;
comment on column public.daily_offers.country is 'izdanje igre = spiele.id (de, de-regio-<ime>) – Sprint 10a';

-- ───────────────────────── javne funkcije s p_spiel ─────────────────────────
-- novi potpis = nova funkcija: stare (bez p_spiel) se brišu, nove imaju p_spiel default 'de'
drop function if exists public.reisen_uebersicht();
drop function if exists public.reisen_tag(date);
drop function if exists public.reisen_archiv(text);
drop function if exists public.bahnhof_seite(text);
drop function if exists public.bahnhof_liste();

create or replace function public.reisen_tag(p_datum date, p_spiel text default 'de')
returns jsonb
language plpgsql
stable
security definer
set search_path = ''
as $$
declare
  v_o public.daily_offers;
  v_n integer;
  v_ok boolean;
  v_fragen jsonb;
  v_stat jsonb;
  v_stand timestamptz;
begin
  if not public.reisen_offen(p_datum) then return null; end if;
  select * into v_o from public.daily_offers
   where country = p_spiel and game_date = p_datum and status = 'published';
  if not found then return null; end if;

  v_n := public.reisen_fahrten(v_o.id);
  v_ok := v_n >= (public.reisen_konst() ->> 'min_tag')::int;
  v_fragen := public.reisen_fragen(v_o.id, v_ok);
  select computed_at into v_stand from public.daily_summary where daily_offer_id = v_o.id;

  if v_ok then
    select jsonb_build_object(
             'rueck', count(*) filter (where j.rueck_result is not null),
             'meister', public.reisen_zelle(count(*) filter (where (j.rueck_result ->> 'meister')::boolean)),
             'radar_hin', public.reisen_zelle(count(*) filter (where (j.hin_result ->> 'radar')::boolean)),
             'radar_rueck', public.reisen_zelle(count(*) filter (where (j.rueck_result ->> 'radar')::boolean)),
             'richtungen', (select coalesce(jsonb_object_agg(x.r, public.reisen_zelle(x.n)), '{}'::jsonb)
                              from (select j2.origin || '>' || j2.destination as r, count(*) as n
                                      from public.journeys j2
                                     where j2.daily_offer_id = v_o.id and j2.superseded_at is null
                                     group by 1) x),
             'hin', public.reisen_histogramm(v_o.id, 'hin'),
             'rueck_hist', case when count(*) filter (where j.rueck_result is not null) >= (public.reisen_konst() ->> 'min_tag')::int
                                then public.reisen_histogramm(v_o.id, 'rueck') end)
      into v_stat
      from public.journeys j
     where j.daily_offer_id = v_o.id and j.superseded_at is null;
  end if;

  return jsonb_build_object(
    'datum', p_datum,
    'tag', v_o.day_no,
    'stationen', to_jsonb(v_o.stations),
    'trassen', v_o.public_day -> 'trassen',
    'endgueltig', p_datum < public.game_today() - 1,  -- od dana +2 se više ništa ne preračunava
    'stand', coalesce(v_stand, now()),
    'fahrten', v_n,
    'statistik_ok', v_ok,
    'statistik', v_stat,
    'fragen', v_fragen,
    'schwerste', case when v_ok then public.reisen_schwerste(v_fragen) end,
    'vortag', (select max(o2.game_date) from public.daily_offers o2
                where o2.country = p_spiel and o2.status = 'published' and o2.game_date < p_datum),
    'folgetag', (select min(o2.game_date) from public.daily_offers o2
                  where o2.country = p_spiel and o2.status = 'published' and o2.game_date > p_datum
                    and public.reisen_offen(o2.game_date)),
    'konst', public.reisen_konst()
  );
end;
$$;

create or replace function public.reisen_archiv(p_monat text default null, p_spiel text default 'de')
returns jsonb
language sql
stable
security definer
set search_path = ''
as $$
  select coalesce(jsonb_agg(jsonb_build_object(
           'datum', x.game_date,
           'tag', x.day_no,
           'stationen', to_jsonb(x.stations),
           'fahrten', case when x.n >= (public.reisen_konst() ->> 'min_tag')::int then x.n end,
           'index', x.n >= (public.reisen_konst() ->> 'min_tag')::int)
         order by x.game_date desc), '[]'::jsonb)
    from (
      select o.game_date, o.day_no, o.stations, public.reisen_fahrten(o.id) as n
        from public.daily_offers o
       where o.country = p_spiel and o.status = 'published'
         and public.reisen_offen(o.game_date)
         and (p_monat is null or to_char(o.game_date, 'YYYY-MM') = p_monat)
    ) x
$$;

create or replace function public.reisen_uebersicht(p_spiel text default 'de')
returns jsonb
language plpgsql
stable
security definer
set search_path = ''
as $$
declare
  v_heute public.daily_offers;
  v_gestern date;
  v_g jsonb;
begin
  select * into v_heute from public.daily_offers
   where country = p_spiel and status = 'published' and game_date = public.game_today();

  select max(o.game_date) into v_gestern from public.daily_offers o
   where o.country = p_spiel and o.status = 'published' and public.reisen_offen(o.game_date);
  v_g := public.reisen_tag(v_gestern, p_spiel);

  return jsonb_build_object(
    'heute', case when v_heute.id is not null then
               jsonb_build_object('datum', v_heute.game_date, 'tag', v_heute.day_no, 'stationen', to_jsonb(v_heute.stations)) end,
    'gestern', case when v_g is not null then
                 jsonb_build_object('datum', v_g -> 'datum', 'tag', v_g -> 'tag', 'stationen', v_g -> 'stationen',
                                    'fahrten', case when (v_g ->> 'statistik_ok')::boolean then v_g -> 'fahrten' end,
                                    'statistik_ok', v_g -> 'statistik_ok', 'schwerste', v_g -> 'schwerste') end,
    'letzte', (select coalesce(jsonb_agg(e order by e ->> 'datum' desc), '[]'::jsonb)
                 from (select e from jsonb_array_elements(public.reisen_archiv(null, p_spiel)) e limit 7) z),
    'monate', (select coalesce(jsonb_agg(jsonb_build_object('monat', m.monat, 'tage', m.n) order by m.monat desc), '[]'::jsonb)
                 from (select to_char(o.game_date, 'YYYY-MM') as monat, count(*) as n
                         from public.daily_offers o
                        where o.country = p_spiel and o.status = 'published' and public.reisen_offen(o.game_date)
                        group by 1) m),
    'konst', public.reisen_konst()
  );
end;
$$;

create or replace function public.bahnhof_seite(p_id text, p_spiel text default 'de')
returns jsonb
language plpgsql
stable
security definer
set search_path = ''
as $$
declare
  v_min integer := (public.reisen_konst() ->> 'min_tag')::int;
  v_tage jsonb;
  v_heute boolean;
  v_stat jsonb;
  v_heimat bigint;
  v_fragen jsonb := '[]'::jsonb;
  r record;
begin
  if p_id is null or p_id !~ '^[a-z0-9_]{2,40}$' then return null; end if;

  -- dani u trokutu (samo zatvoreni)
  select coalesce(jsonb_agg(jsonb_build_object('datum', o.game_date, 'tag', o.day_no, 'stationen', to_jsonb(o.stations))
                            order by o.game_date desc), '[]'::jsonb)
    into v_tage
    from public.daily_offers o
   where o.country = p_spiel and o.status = 'published' and p_id = any (o.stations) and public.reisen_offen(o.game_date);

  select exists (select 1 from public.daily_offers o
                  where o.country = p_spiel and o.status = 'published' and o.game_date = public.game_today()
                    and p_id = any (o.stations))
    into v_heute;

  -- službene vožnje zatvorenih dana
  select jsonb_build_object(
           'start', public.reisen_zelle(count(*) filter (where j.origin = p_id)),
           'ziel', public.reisen_zelle(count(*) filter (where j.destination = p_id)),
           'durch', public.reisen_zelle(count(*) filter (
              where j.origin <> p_id and j.destination <> p_id
                and (coalesce(j.hin_result -> 'ids', '[]'::jsonb) ? p_id or coalesce(j.rueck_result -> 'ids', '[]'::jsonb) ? p_id))),
           'endstation', public.reisen_zelle(count(*) filter (
              where j.hin_result ->> 'station' = p_id and not coalesce((j.hin_result ->> 'radar')::boolean, false))))
    into v_stat
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
   where j.superseded_at is null and o.country = p_spiel and public.reisen_offen(o.game_date);

  select count(*) into v_heimat from public.profiles where heimat_station = p_id;

  -- lokalna pitanja ove stanice koja su se već pojavila (zadnjih 30 dana s takvim pitanjem)
  for r in
    select distinct o.id, o.game_date, public.reisen_fahrten(o.id) >= v_min as ok,
           o.public_day -> 'routenfrage' -> 'je_ort' -> p_id as codes
      from public.daily_offers o
      join public.journeys j on j.daily_offer_id = o.id and j.superseded_at is null
      join public.journey_answers a on a.journey_id = j.id
     where o.country = p_spiel and o.status = 'published' and public.reisen_offen(o.game_date)
       and a.question_id in (
         select lower(replace(x, '-', '_'))
           from jsonb_array_elements_text(coalesce(o.public_day -> 'routenfrage' -> 'je_ort' -> p_id, '[]'::jsonb)) x)
     order by o.game_date desc
     limit 30
  loop
    v_fragen := v_fragen || (
      select coalesce(jsonb_agg(f || jsonb_build_object('datum', r.game_date)), '[]'::jsonb)
        from jsonb_array_elements(public.reisen_fragen(r.id, r.ok)) f
       where (f ->> 'lokal')::boolean
         and f ->> 'id' in (select lower(replace(x, '-', '_')) from jsonb_array_elements_text(coalesce(r.codes, '[]'::jsonb)) x));
  end loop;

  return jsonb_build_object(
    'id', p_id,
    'heute', v_heute,
    'tage', v_tage,
    'trokut', jsonb_array_length(v_tage),
    'statistik', v_stat,
    'heimat', public.reisen_zelle(v_heimat),
    'fragen', v_fragen,
    'index', jsonb_array_length(v_tage) > 0,
    'stand', now(),
    'konst', public.reisen_konst()
  );
end;
$$;

create or replace function public.bahnhof_liste(p_spiel text default 'de')
returns jsonb
language sql
stable
security definer
set search_path = ''
as $$
  select jsonb_build_object(
    'stationen', coalesce((
      select jsonb_object_agg(x.s, jsonb_build_object('trokut', x.n, 'zuletzt', x.z))
        from (select unnest(o.stations) as s, count(*) as n, max(o.game_date) as z
                from public.daily_offers o
               where o.country = p_spiel and o.status = 'published' and public.reisen_offen(o.game_date)
               group by 1) x), '{}'::jsonb),
    'heute', coalesce((
      select to_jsonb(o.stations) from public.daily_offers o
       where o.country = p_spiel and o.status = 'published' and o.game_date = public.game_today()), '[]'::jsonb),
    'stand', now()
  )
$$;

-- ───────────────────────── prava: javno (anon ključ, Worker) ─────────────────────────
grant execute on function public.reisen_tag(date, text), public.reisen_archiv(text, text), public.reisen_uebersicht(text),
  public.bahnhof_seite(text, text), public.bahnhof_liste(text)
  to anon, authenticated, service_role;

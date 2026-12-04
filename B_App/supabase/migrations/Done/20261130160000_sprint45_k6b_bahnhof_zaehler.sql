-- Sprint 45-K6b (odluka Kresimira 29. 11. 2026: brojači): stranice kolodvora – brojač po danu i kolodvoru.
-- Do sada: bahnhof_seite (252 stranice, javno) za svaku stranicu čita SVE vožnje lige svih zatvorenih dana (polasci, dolasci, prolazi,
-- Endstation), a za dane u trokutu još i vožnje tih dana.
-- Ovaj korak (samo dodaje, čitanje se NE mijenja – to je K6c): tablica bahnhof_tag – jedan redak po danu i kolodvoru koji je taj dan
-- dotaknula barem jedna službena vožnja:
--   start (polazak), ziel (odredište), durch (prolaz: u poljima vožnje, a nije ni polazak ni odredište), endstation (vlak stao, bez geblitzt).
--   Redak postoji = kolodvor je taj dan „befahren“ (i kad su sve četiri brojke 0, npr. stajanje uz geblitzt).
-- bahnhof_fahrt(vožnja) – pri kraju vožnje, čita samo tu vožnju; sedmi blok okidača, vlastiti exception. Retci se zaključavaju po šifri kolodvora.
-- Mjerila doslovno kao u bahnhof_seite (Sprint 16). Zbroj po zatvorenim danima radi stranica (K6c) – današnji dan se ne otkriva.
-- Svjesno: vožnje koje nestanu naknadno ostaju u brojaču (kao K2 / K5); preračun vožnje ne mijenja prolaze.
-- Punjenje iz povijesti u ovoj migraciji (završene vožnje). Ponovno pokretanje briše tablicu i puni je iznova.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run.

create table if not exists public.bahnhof_tag (
  daily_offer_id bigint not null references public.daily_offers (id) on delete cascade,
  station text not null,
  start integer not null default 0,
  ziel integer not null default 0,
  durch integer not null default 0,
  endstation integer not null default 0,
  primary key (daily_offer_id, station)
);
create index if not exists bahnhof_tag_station on public.bahnhof_tag (station);
alter table public.bahnhof_tag enable row level security;
revoke all on table public.bahnhof_tag from public, anon, authenticated;
comment on table public.bahnhof_tag is '45-K6b: brojač po danu i kolodvoru (polazak, odredište, prolaz, Endstation) – stranice kolodvora bez čitanja vožnji';

-- kolodvori jedne vožnje s onim što im ta vožnja donosi (isti izraz služi kraju vožnje i punjenju iz povijesti)
create or replace function public.bahnhof_fahrt_werte(p_journey uuid)
returns table (offer bigint, bhf text, n_start integer, n_ziel integer, n_durch integer, n_end integer)
language sql stable security definer set search_path = ''
as $$
  select j.daily_offer_id, s.id,
         coalesce((s.id = j.origin)::int, 0),
         coalesce((s.id = j.destination)::int, 0),
         coalesce((s.id <> j.origin and s.id <> j.destination and s.in_ids)::int, 0),
         coalesce((s.id = j.hin_result ->> 'station' and not coalesce((j.hin_result ->> 'radar')::boolean, false))::int, 0)
    from public.journeys j
    cross join lateral (
      select x.id, bool_or(x.in_ids) as in_ids
        from (
          select j.origin as id, false as in_ids
          union all select j.destination, false
          union all select j.hin_result ->> 'station', false
          union all select t.v, true from jsonb_array_elements_text(coalesce(j.hin_result -> 'ids', '[]'::jsonb)) t(v)
          union all select t.v, true from jsonb_array_elements_text(coalesce(j.rueck_result -> 'ids', '[]'::jsonb)) t(v)
        ) x
       where x.id is not null and x.id <> ''
       group by x.id
    ) s
   where j.id = p_journey and j.superseded_at is null and j.hin_result is not null
$$;

create or replace function public.bahnhof_fahrt(p_journey uuid)
returns void
language plpgsql security definer set search_path = public
as $$
begin
  insert into public.bahnhof_tag as b (daily_offer_id, station, start, ziel, durch, endstation)
  select w.offer, w.bhf, w.n_start, w.n_ziel, w.n_durch, w.n_end
    from public.bahnhof_fahrt_werte(p_journey) w
   order by w.bhf
  on conflict (daily_offer_id, station) do update set
    start = b.start + excluded.start,
    ziel = b.ziel + excluded.ziel,
    durch = b.durch + excluded.durch,
    endstation = b.endstation + excluded.endstation;
end;
$$;

revoke all on function public.bahnhof_fahrt_werte(uuid), public.bahnhof_fahrt(uuid) from public, anon, authenticated;

-- Izvor: 20261130120000_sprint45_k4b1_spieler_wissen.sql (fs_trg_answers) – doslovna kopija + blok 45-K6b.
create or replace function public.fs_trg_answers()
returns trigger
language plpgsql security definer set search_path = public
as $$
declare
  v_j uuid;
begin
  for v_j in select distinct n.journey_id from neu n where n.direction = 'hin' loop
    begin
      perform public.fortschritt_fahrt(v_j);
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'fahrt ' || v_j, sqlerrm);
    end;
    begin
      perform public.statistik_fahrt(v_j); -- 45-K1a
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'statistik fahrt ' || v_j, sqlerrm);
    end;
    begin
      perform public.fahrt_hist_fahrt(v_j); -- 45-K2
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'histogramm fahrt ' || v_j, sqlerrm);
    end;
    begin
      perform public.antwort_zaehler_fahrt(v_j); -- 45-K5a
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'antwort zaehler ' || v_j, sqlerrm);
    end;
    begin
      perform public.summary_fahrt(v_j); -- 45-K5b
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'summary fahrt ' || v_j, sqlerrm);
    end;
    begin
      perform public.wissen_fahrt(v_j); -- 45-K4b
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'wissen fahrt ' || v_j, sqlerrm);
    end;
    begin
      perform public.bahnhof_fahrt(v_j); -- 45-K6b
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'bahnhof fahrt ' || v_j, sqlerrm);
    end;
  end loop;
  return null;
end;
$$;

-- ---------- prijelaz (jednom): sve dosadašnje završene vožnje ----------
set statement_timeout = '15min';
delete from public.bahnhof_tag;
insert into public.bahnhof_tag (daily_offer_id, station, start, ziel, durch, endstation)
select w.offer, w.bhf, sum(w.n_start)::integer, sum(w.n_ziel)::integer, sum(w.n_durch)::integer, sum(w.n_end)::integer
  from public.journeys j
  cross join lateral public.bahnhof_fahrt_werte(j.id) w
 where j.superseded_at is null and j.hin_result is not null
 group by w.offer, w.bhf;
reset statement_timeout;

-- provjera (mora dati 0 redaka): zbroj po kolodvoru i ligi = mjerila iz bahnhof_seite (sve završene vožnje)
--   with alt as (
--     select o.country, s.station,
--            count(*) filter (where j.origin = s.station) as n_start,
--            count(*) filter (where j.destination = s.station) as n_ziel,
--            count(*) filter (where j.origin <> s.station and j.destination <> s.station
--                               and (coalesce(j.hin_result -> 'ids', '[]'::jsonb) ? s.station or coalesce(j.rueck_result -> 'ids', '[]'::jsonb) ? s.station)) as n_durch,
--            count(*) filter (where j.hin_result ->> 'station' = s.station and not coalesce((j.hin_result ->> 'radar')::boolean, false)) as n_end
--       from (select distinct b.station from public.bahnhof_tag b) s
--       cross join public.journeys j
--       join public.daily_offers o on o.id = j.daily_offer_id
--      where j.superseded_at is null and j.hin_result is not null
--      group by 1, 2),
--   neu as (
--     select o.country, b.station, sum(b.start) as n_start, sum(b.ziel) as n_ziel, sum(b.durch) as n_durch, sum(b.endstation) as n_end
--       from public.bahnhof_tag b join public.daily_offers o on o.id = b.daily_offer_id group by 1, 2)
--   select a.country, a.station, a.n_start, n.n_start, a.n_ziel, n.n_ziel, a.n_durch, n.n_durch, a.n_end, n.n_end
--     from alt a left join neu n on n.country = a.country and n.station = a.station
--    where (a.n_start, a.n_ziel, a.n_durch, a.n_end) is distinct from
--          (coalesce(n.n_start, 0), coalesce(n.n_ziel, 0), coalesce(n.n_durch, 0), coalesce(n.n_end, 0));
--   (upit je težak – križa kolodvore i vožnje; uz današnjih 12.000 vožnji traje nekoliko sekundi, kasnije ga ne pokretati)
-- pogled:  select station, sum(start) as start, sum(ziel) as ziel, sum(durch) as durch, sum(endstation) as endstation
--            from public.bahnhof_tag group by 1 order by 2 desc limit 10;
-- greške:  select * from public.fortschritt_fehler order by id desc limit 5;

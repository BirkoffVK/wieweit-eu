-- Sprint 45-K7d (odluka Kresimira 29. 11. 2026): detalji odgovora čuvaju se 15 dana.
-- Rezultat vožnje (journeys: km, %, polja) ostaje trajno; detalji (journey_answers i kaskadno answer_entries) brišu se kad je dan igre
-- stariji od 15 dana. Time veličina baze ovisi o broju aktivnih igrača, ne o vremenu.
-- PREDUVJETI (izvesti i provjeriti PRIJE ove datoteke):
--   K4b1 / K4b2 / K4c – Statistik igrača iz brojača;  K6a / K6c – Reisen i kolodvori iz brojača;
--   K7a – fahrt_merkmale i puni izračun Erfolga otporan na brisanje;  K7b – „anerkannt“ bez answer_entries;
--   K7c – Edge `fahrt` (deploy): Fahrtenbuch za stariju vožnju javlja „details_abgelaufen“ umjesto praznih pitanja.
-- Kako radi:
--   details_loeschen(p_max) – jedan obrok: dani stariji od 15 dana koji još nisu označeni kao očišćeni (details_geloescht), redom od najstarijeg;
--   briše odgovore najviše p_max vožnji po pozivu; dan bez preostalih redaka dobiva oznaku i više se ne gleda.
--   Odgovori s prijavom koja još čeka odluku moderacije (pending) se ne brišu.
--   Granica nikad nije manja od 15 dana (ugrađeno, ne ovisi o parametru).
--   pg_cron: svakih 10 minuta između 01:00 i 04:59 UTC (do 24 obroka noću), nikad danju.
-- Brisanje je NEPOVRATNO. Ova datoteka sama ništa ne briše – prvo brisanje je prvi poziv funkcije (ručno ili noću).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create table if not exists public.details_geloescht (
  daily_offer_id bigint primary key references public.daily_offers (id) on delete cascade,
  am timestamptz not null default now()
);
alter table public.details_geloescht enable row level security;
revoke all on table public.details_geloescht from public, anon, authenticated;
comment on table public.details_geloescht is '45-K7d: dani igre čiji su detalji odgovora obrisani (stariji od 15 dana) – brisanje ih više ne gleda';

-- jedan obrok; vraća broj obrisanih redaka odgovora
create or replace function public.details_loeschen(p_max integer default 20000)
returns integer
language plpgsql security definer set search_path = ''
as $$
declare
  c_tage constant integer := 15;
  v_grenze date := public.game_today() - c_tage;
  v_rest integer := greatest(coalesce(p_max, 0), 0);   -- još toliko vožnji u ovom obroku
  v_fahrten integer;
  v_zeilen integer;
  v_summe integer := 0;
  r record;
begin
  for r in
    select d.id
      from public.daily_offers d
     where d.game_date < v_grenze
       and not exists (select 1 from public.details_geloescht g where g.daily_offer_id = d.id)
     order by d.game_date, d.id
  loop
    exit when v_rest <= 0;
    with weg as (
      select j.id
        from public.journeys j
       where j.daily_offer_id = r.id
         and exists (select 1 from public.journey_answers a where a.journey_id = j.id)
         and not exists (select 1 from public.answer_entries e
                           join public.answer_reviews rv on rv.id = e.review_id
                          where e.journey_id = j.id and rv.status = 'pending')
       limit v_rest
    ), geloescht as (
      delete from public.journey_answers a using weg where a.journey_id = weg.id
      returning a.journey_id
    )
    select count(distinct g.journey_id)::integer, count(*)::integer into v_fahrten, v_zeilen from geloescht g;
    v_summe := v_summe + v_zeilen;
    v_rest := v_rest - v_fahrten;
    if v_fahrten = 0 then
      insert into public.details_geloescht (daily_offer_id) values (r.id) on conflict do nothing;
    end if;
  end loop;
  return v_summe;
end;
$$;

revoke all on function public.details_loeschen(integer) from public, anon, authenticated;

-- raspored: samo noću; ponovno pokretanje zamjenjuje raspored istog imena
select cron.schedule('wieweit-details-loeschen', '*/10 1-4 * * *', $job$ select public.details_loeschen(); $job$);

-- provjera i prvo brisanje:
-- 1. koliko čeka brisanje (prije):
--   select count(*) as zeilen, count(distinct j.id) as fahrten
--     from public.journey_answers a join public.journeys j on j.id = a.journey_id
--     join public.daily_offers o on o.id = j.daily_offer_id
--    where o.game_date < public.game_today() - 15;
-- 2. ručno, obrok po obrok (ponavljati dok ne vrati 0; ili pričekati noć):
--   select public.details_loeschen();
-- 3. nakon toga upit 1 mora dati 0 (osim odgovora s prijavom koja čeka moderaciju), a rezultati vožnji ostaju:
--   select count(*) from public.journeys;
-- 4. raspored:  select jobname, schedule, active from cron.job where jobname like 'wieweit-%' order by jobname;
-- 5. veličina:  select pg_size_pretty(pg_total_relation_size('public.journey_answers'));   (prostor se oslobađa za nove retke, datoteka se ne smanjuje)

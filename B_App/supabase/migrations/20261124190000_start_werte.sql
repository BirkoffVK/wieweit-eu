-- Wie weit? – rezultat u trenutku dolaska na cilj ostaje spremljen (odluka Kresimira 24. 11. 2026, transparentnost).
-- Km i rezultat se preračunaju nakon ponoći (konačna rijetkost) i kad se prizna prijavljeni odgovor. Igra tada pokazuje
-- oba stanja: „Bei Ankunft 312 km · 74 % → endgültig 298 km · 71 %“ i po pitanju „+70 km (vorher +84)“.
-- Stupci *_start upisuju se jednom pri spremanju vožnje (okidač) i više se ne mijenjaju (apply_recalc ih ne dira).
-- Pokretanje: SQL Editor → Run (nakon 20261124180000_regio_dreieck.sql). Idempotentno.

alter table public.journeys add column if not exists hin_result_start jsonb;
alter table public.journey_answers add column if not exists km_start numeric;
alter table public.journey_answers add column if not exists vehicle_start text;

create or replace function public.journeys_start_werte()
returns trigger
language plpgsql set search_path = ''
as $$
begin
  new.hin_result_start := coalesce(new.hin_result_start, new.hin_result);
  return new;
end;
$$;
drop trigger if exists journeys_start_werte on public.journeys;
create trigger journeys_start_werte before insert on public.journeys
  for each row execute function public.journeys_start_werte();

create or replace function public.journey_answers_start_werte()
returns trigger
language plpgsql set search_path = ''
as $$
begin
  new.km_start := coalesce(new.km_start, new.km);
  new.vehicle_start := coalesce(new.vehicle_start, new.vehicle);
  return new;
end;
$$;
drop trigger if exists journey_answers_start_werte on public.journey_answers;
create trigger journey_answers_start_werte before insert on public.journey_answers
  for each row execute function public.journey_answers_start_werte();

-- postojeće vožnje: rezultat pri dolasku iz prvog zapisa o preračunu („alt“ – km, %, Endstation), inače sadašnji rezultat;
-- km po pitanju prije prvog preračuna nisu nigdje zapisani – za stare redke vrijedi sadašnja vrijednost.
-- Popravak 24. 11. 2026: okidači na journey_answers (napredak/Bahnpunkte, provjera upisa) pokrenuli bi se za svaki od
-- desetaka tisuća redaka (testni podaci) i SQL Editor prekine na vremenskom ograničenju. Zato se za dopunu okidači
-- isključe – u jednom bloku: ako bilo što pukne, sve se vraća (i okidači ostaju uključeni).
do $$
begin
  alter table public.journeys disable trigger user;
  alter table public.journey_answers disable trigger user;

  update public.journeys j
     set hin_result_start = coalesce(
           (select e.data -> 'alt' -> 'hin' from public.journey_events e
             where e.journey_id = j.id and e.event = 'recalculated' and e.data -> 'alt' -> 'hin' is not null
             order by e.created_at limit 1),
           j.hin_result)
   where j.hin_result_start is null;
  update public.journey_answers set km_start = km, vehicle_start = vehicle where km_start is null;

  alter table public.journeys enable trigger user;
  alter table public.journey_answers enable trigger user;
end;
$$;

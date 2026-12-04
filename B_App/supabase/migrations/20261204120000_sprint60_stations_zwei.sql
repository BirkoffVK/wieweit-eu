-- Sprint 60 (odluke Kresimira 4. 12. 2026): dan ima jednu trasu Von → cilj – daily_offers.stations = [von, ziel] (2 kolodvora).
-- Staro pravilo (Sprint 02, Tagesdreieck) tražilo je točno 3 kolodvora. Ponovno pokretanje je bezopasno.
alter table public.daily_offers drop constraint if exists daily_offers_stations_check;
alter table public.daily_offers add constraint daily_offers_stations_check check (cardinality(stations) between 2 and 3);

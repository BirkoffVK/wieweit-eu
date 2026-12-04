-- Sprint 61-03a (dopuna, 4. 12. 2026): stari dani Sprinta 60 imaju vožnje (3. 12.: 1 vožnja – Kresimirova testna).
-- !!! NEPOVRATNO – pokrenuti tek uz Kresimirovu potvrdu. !!!
-- Briše vožnje na starim danima (day_no ≠ datum − 1. 11. + 1) i zatim te dane. Odgovori, događaji, prijave i oznake vožnje idu s njom
-- (on delete cascade); statistike dana idu s danom. Zbirni brojači (bodovi, Erfolgi, Fahrgast-statistika) ostaju kakvi jesu –
-- testni podaci (61-06) ionako slažu novo stanje.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run; zatim tage_erzeugen (dno).

begin;

delete from public.journeys j
 using public.daily_offers o
 where j.daily_offer_id = o.id
   and o.country = 'de' and o.day_no <> (o.game_date - date '2026-11-01' + 1);

delete from public.daily_offers
 where country = 'de' and day_no <> (game_date - date '2026-11-01' + 1);

commit;

-- zatim novi raspored:
-- select public.tage_erzeugen('de', '2026-11-01', public.game_today() + 30, true);

-- Sprint 61-03a (4. 12. 2026): stari dani iz Sprinta 60 (supabase:tage, brojanje od 16. 11.) smetaju novom rasporedu (Tag 1 = 1. 11.):
-- broj dana (day_no) je jedinstven po igri, pa novi „Tag 1“ ne može nastati dok postoji stari „Tag 1“ na drugom datumu.
-- Briše dane igre de čiji broj ne odgovara novom rasporedu (day_no ≠ datum − 1. 11. + 1). Ovisne tablice idu s njima (on delete cascade).
-- Dan sa službenim vožnjama se NE briše: ako takav postoji, skripta stane i ništa ne mijenja (javi Claudeu – vožnje treba posebno obrisati).
-- Sadržaj (paketi, trase, Katalog) ostaje; novi dani nastaju odmah nakon toga s tage_erzeugen.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run.

begin;

do $$
declare
  v_n int;
  v_tage text;
begin
  select count(*), string_agg(distinct o.game_date::text, ', ')
    into v_n, v_tage
    from public.daily_offers o
    join public.journeys j on j.daily_offer_id = o.id
   where o.country = 'de' and o.day_no <> (o.game_date - date '2026-11-01' + 1);
  if v_n > 0 then
    raise exception 'stari dani imaju % vožnji (datumi: %) – ništa nije obrisano; javi Claudeu', v_n, v_tage;
  end if;
end $$;

delete from public.daily_offers
 where country = 'de' and day_no <> (game_date - date '2026-11-01' + 1);

commit;

-- zatim novi raspored:
-- select public.tage_erzeugen('de', '2026-11-01', public.game_today() + 30, true);

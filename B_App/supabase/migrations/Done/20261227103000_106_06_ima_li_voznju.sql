-- Sprint 106-06, korak a (P13, Kresimir 27. 12. 2026: „da, izravno iz baze“): ima li igrač službenu vožnju za igru i dan – samo da / ne.
-- Otvaranje igre bez današnje vožnje (najčešće) više ne poziva Edge funkciju `fahrt`. Rješenja dana ovdje se nikad ne vraćaju.
create or replace function public.voznja_postoji(p_igra text, p_datum date)
returns boolean
language sql stable security definer set search_path to ''
as $f$
  select exists (
    select 1
      from public.daily_offers o
      join public.journeys j on j.daily_offer_id = o.id
     where o.igra = p_igra and o.game_date = p_datum
       and j.owner_id = (select auth.uid()) and j.superseded_at is null);
$f$;
revoke all on function public.voznja_postoji(text, date) from public, anon;
grant execute on function public.voznja_postoji(text, date) to authenticated;

-- korak c: jezici izvora (zielgruppen) dio su podataka igre – i njihova promjena diže verziju područja „igre“
drop trigger if exists inhalt_verzija_zielgruppen on public.zielgruppen;
create trigger inhalt_verzija_zielgruppen after insert or update or delete or truncate on public.zielgruppen
  for each statement execute function public.inhalt_verzija_hoch('igre');

-- Pospremanje 10. 12. 2026 (Kresimir): hr-HR je od 57-06 na svojoj karti (hr) – skupina = jedna karta.
-- Brišu se ostaci hr-HR na njemačkoj karti: 31 dan pitanja (9. 12. – 8. 1.) u daily_offer_gruppe (+ _content kaskadno)
-- i 37 paketa u tag_pakete. Provjereno prije brisanja: 0 vožnji s hr-HR na karti de.
begin;

delete from public.daily_offer_gruppe g
 using public.daily_offers o
 where o.id = g.daily_offer_id and o.country = 'de' and g.zielgruppe = 'hr-HR';

delete from public.tag_pakete where spiel = 'de' and zielgruppe = 'hr-HR';

commit;

-- provjera: oba 0
-- select (select count(*) from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id where o.country = 'de' and g.zielgruppe = 'hr-HR'),
--        (select count(*) from public.tag_pakete where spiel = 'de' and zielgruppe = 'hr-HR');

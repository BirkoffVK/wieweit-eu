-- 27. 12. 2026 (pokreće Kresimir): briše ŠEST nacionalnih karata koje nisu aktivirane –
-- Belize, Dominikanska Republika, Gvajana, Haiti, Portoriko, Surinam. Venezuela OSTAJE (Kresimir ju je naknadno aktivirao).
-- S kartom kaskadno odlaze kolodvori (32), veze (46) i tekstovi (31). Obris u obrisi_zemalja ostaje (površina, kao Brazil).
-- Kopija svega i povrat: B_App/_arhiva/karte_sedam_izbacenih_2026-12-27.sql
-- Ako je neka od karata u međuvremenu aktivirana, dobila igru ili joj se promijenio broj kolodvora, ne briše se ništa.
do $m$
declare
  z text[] := array['BZ', 'DO', 'GY', 'HT', 'PR', 'SR'];
begin
  if (select count(*) from public.karte where kod = any (z) and not aktiv) <> 6 then
    raise exception 'neka od šest karata je aktivna ili je već obrisana';
  end if;
  if exists (select 1 from public.igre where karta = any (z) or zemlja = any (z)) then
    raise exception 'neka od šest karata ima igru';
  end if;
  if (select count(*) from public.netz_orte where karta = any (z)) <> 32 then
    raise exception 'broj kolodvora razlikuje se od kopije';
  end if;
  delete from public.karte where kod = any (z);
end $m$;

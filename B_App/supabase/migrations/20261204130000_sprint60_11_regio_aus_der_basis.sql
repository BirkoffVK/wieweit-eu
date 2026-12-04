-- Sprint 60-11 (odluka Kresimira 4. 12. 2026): Regio lige ukinute – brisanje 5 Regio igara iz public.spiele.
-- Stari dani, vožnje, lige i duelovi već su obrisani (60-09); ovdje ostaju samo veze na igre.
-- Strani ključevi na public.spiele: daily_offers, ligen, duelle, duell_suche, duell_wertung (prazni nakon 60-09),
-- spiel_felder (on delete cascade), entitlements.regio (proba – stari izbor lige → null), sponsor_buchungen (provjera niže).
-- Erfolg „Regio-Reisender“ (regio_reisender) se isključuje (aktiv = false) – maknut je i iz content/erfolge.yaml.
-- Funkcije koje još spominju Regio (regio_offen, liga_tabelle …) uz praznu listu Regio igara ne rade ništa;
-- prepisuju se u Sprintu 61 zajedno s funkcijama koje čitaju public_day.trassen.
-- Sve u jednoj transakciji: ako nešto ne uspije, ništa se ne mijenja.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run.

begin;

do $$
begin
  if exists (select 1 from public.sponsor_buchungen b join public.spiele s on s.id = b.spiel where s.art = 'regio') then
    raise exception 'sponsor_buchungen ima zakupe u Regio ligama – javi Claudeu prije brisanja (ništa nije promijenjeno)';
  end if;
end $$;

update public.entitlements set regio = null where regio in (select id from public.spiele where art = 'regio');
update public.erfolge set aktiv = false where id = 'regio_reisender';
delete from public.spiele where art = 'regio';

commit;

-- provjera: samo glavne igre (de)
-- select id, art, aktiv from public.spiele order by reihenfolge;

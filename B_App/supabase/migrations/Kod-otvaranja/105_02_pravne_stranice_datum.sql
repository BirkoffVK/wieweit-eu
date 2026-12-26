-- IZVESTI NA DAN PRAVOG OTVARANJA IGRE (Kresimir 25. 12. 2026): do tada je sve verzija 1, koliko god se puta mijenjala; rokovi i datum teku od otvaranja.
-- Datum „vrijedi od“ = dan izvođenja; brišu se samo probni zapisi o prikazanim uvjetima i potvrdama 16+ (testni računi). Prije izvođenja pokazati koliko ih je.
begin;
do $x$
begin
  if exists (select 1 from public.recht_verzije where verzija <> 1) then raise exception 'postoji verzija različita od 1 – najprije srediti'; end if;
  if (select count(*) from public.recht_verzije where verzija = 1 and objavljeno_am is not null) <> 5 then raise exception 'nije objavljeno svih pet stranica'; end if;
end $x$;
update public.recht_verzije set vrijedi_od = (now() at time zone 'Europe/Berlin')::date, objavljeno_am = now() where verzija = 1;
delete from public.recht_bestaetigung;
commit;

-- 15. 12. 2026 (Kresimir: „da promijeni“): šifra kolodvora Петровец nastala iz ćiriličnog naziva (o_ na karti MK, o_x na IR-EXYU) → petrovec.
-- Veze, tekstovi i polazište / cilj rute prate preko ON UPDATE CASCADE; popisi kolodvora rute (ids, ueber) i polje karte (spiel_felder) ručno.
-- Objavljena mreža (karta_geometrie) obnavlja se u adminu: Nova karta › 8 Objava mreže (MK i IR-EXYU). Slika (bild_datei) ostaje ista datoteka.
begin;

do $$
declare x record;
begin
  for x in select * from (values ('MK', 'o_'), ('IR-EXYU', 'o_x')) v(karta, stara) loop
    if exists (select 1 from public.netz_orte where karta = x.karta and id = 'petrovec') then
      raise exception 'petrovec već postoji na %', x.karta;
    end if;
    update public.netz_orte set id = 'petrovec', geaendert = now() where karta = x.karta and id = x.stara;
    update public.rute set ids = array_replace(ids, x.stara, 'petrovec'), ueber = array_replace(ueber, x.stara, 'petrovec')
     where karta = x.karta and (x.stara = any (ids) or x.stara = any (ueber));
    update public.spiel_felder set id = 'petrovec' where karta = x.karta and id = x.stara;
  end loop;
end $$;

commit;

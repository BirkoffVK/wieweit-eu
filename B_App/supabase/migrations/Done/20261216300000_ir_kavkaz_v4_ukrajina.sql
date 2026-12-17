-- 16. 12. 2026 (Kresimir): IR-ISTOK bez Ukrajine = samo Kavkaz (AZ, GE, AM; osnovni jezik az); Ukrajina ide u IR-V4
-- („Srednja Europa i Ukrajina“). Šifre regija ostaju (IR-ISTOK, IR-V4). Skupina pitanja uk-ISTOK → az-ISTOK
-- (161 pitanje ostaje, ka/hy/az tekstovi ostaju; uk tekstovi arhivirani u B_App/_arhiva/ir_istok_uk_2026-12-16/ i obrisani).
-- Obris i kolodvori obje IR karte slažu se nanovo u adminu (Karta › 2. Obris, 3. Preuzmi kolodvore s karata država).

begin;

update public.ir_regije set
  dijelovi = '{AZ,GE,AM}', jezici = '{az,ka,hy}', stanovnika = 17,
  naziv = '{"de":"Kaukasus","en":"Caucasus","hr":"Kavkaz"}'::jsonb
where sifra = 'IR-ISTOK';

update public.ir_regije set
  dijelovi = '{PL,CZ,SK,HU,UA}', jezici = '{pl,cs,sk,hu,uk}', stanovnika = 100,
  naziv = '{"de":"Mitteleuropa und Ukraine","en":"Central Europe and Ukraine","hr":"Srednja Europa i Ukrajina"}'::jsonb
where sifra = 'IR-V4';

update public.karte set naziv = 'Caucasus', jezik = 'az', zeitzone = 'Asia/Baku' where kod = 'IR-ISTOK';
update public.karte set naziv = 'Central Europe and Ukraine' where kod = 'IR-V4';

-- skupina: uk-ISTOK → az-ISTOK (složeni FK-ovi kaskadiraju s katalog_fragen na tekstove i odgovore)
insert into public.zielgruppen (id, sprache, gebiet, name, sortierung, dodatni_jezici)
select 'az-ISTOK', 'az', gebiet, 'Interrail – Kavkaz', sortierung, '{ka,hy}'
  from public.zielgruppen where id = 'uk-ISTOK';
update public.katalog_fragen set zielgruppe = 'az-ISTOK' where zielgruppe = 'uk-ISTOK';
delete from public.katalog_fragen_text where zielgruppe = 'az-ISTOK' and sprache = 'uk';
delete from public.katalog_antworten_text where zielgruppe = 'az-ISTOK' and sprache = 'uk';
delete from public.zielgruppen where id = 'uk-ISTOK';

update public.zielgruppen set name = 'Interrail – Srednja Europa i Ukrajina' where id = 'pl-V4';

commit;

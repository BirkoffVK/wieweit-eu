-- 14. 12. 2026 provjera IR prijevoda: što je nedostajalo
-- 1) IR-DACH: austrijski (at) nije imao vlastite tekstove – austrijski njemački = njemački tekst (kao kod ostalih at sadržaja bez razlika)
insert into public.katalog_fragen_text (zielgruppe, edition, code, sprache, frage, grenzen, qa, version)
select zielgruppe, edition, code, 'at', frage, grenzen, qa, version from public.katalog_fragen_text where zielgruppe = 'de-DACH' and sprache = 'de'
on conflict do nothing;
insert into public.katalog_antworten_text (zielgruppe, edition, code, sprache, name, aliase, pv_monat, pv_quelle, pv_hinweis, qa, version)
select zielgruppe, edition, code, 'at', name, aliase, pv_monat, pv_quelle, pv_hinweis, qa, version from public.katalog_antworten_text where zielgruppe = 'de-DACH' and sprache = 'de'
on conflict do nothing;
-- 2) IR-EXYU sq: jedan odgovor bez prijevoda
insert into public.katalog_antworten_text (zielgruppe, edition, code, sprache, name, aliase, pv_monat, pv_quelle, pv_hinweis, qa, version)
select zielgruppe, edition, code, 'sq', 'Filozofi', array['Filozofia'], pv_monat, pv_quelle, pv_hinweis, qa, version
from public.katalog_antworten_text where zielgruppe = 'hr-EXYU' and code = '15.01.70_025' and sprache = 'hr'
on conflict do nothing;
-- 3) IR-NORD: norveški je u tablici jezici „nb“ (ne „no“)
update public.ir_regije set jezici = array_replace(jezici, 'no', 'nb') where sifra = 'IR-NORD';

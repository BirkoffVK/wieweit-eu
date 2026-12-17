-- Kavkaz (az-ISTOK) 13.01.220 (autor krimića/trilera iz GE/AM/AZ): +5 provjerenih autora (Claude + web, 2026-12-17)
begin;
insert into public.katalog_antworten (edition, zielgruppe, code, frage_code, status, jackpot, version, qa, aktiv, quelle_sprache)
select '03', 'az-ISTOK', c, '13.01.220', 'Aktivno', false, 1, '00', true, 'az'
from unnest(array['13.01.220_007','13.01.220_008','13.01.220_009','13.01.220_010','13.01.220_011']) c on conflict do nothing;
insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, pv_hinweis, version, qa)
select '03', 'az-ISTOK', v.c, v.s, v.n, v.a, v.pv, 'schaetzung', 'Dopuna 13.01.220 (Claude, web provjera), 2026-12-17 az-ISTOK', 1, '00' from (values
 ('13.01.220_007','az','Cəmşid Əmirov',array['Jamshid Amirov','Джамшид Амиров'],5400),
 ('13.01.220_007','ka','ჯამშიდ ამიროვი',array['Jamshid Amirov','Cəmşid Əmirov'],5400),
 ('13.01.220_007','hy','Ջամշիդ Ամիրով',array['Jamshid Amirov','Cəmşid Əmirov'],5400),
 ('13.01.220_008','az','Elxan Elatlı',array['Elkhan Elatli','Elxan Əhmədov'],3400),
 ('13.01.220_008','ka','ელხან ელათლი',array['Elkhan Elatli','Elxan Elatlı'],3400),
 ('13.01.220_008','hy','Էլխան Էլաթլի',array['Elkhan Elatli','Elxan Elatlı'],3400),
 ('13.01.220_009','az','Mixail Giqolaşvili',array['Mikhail Gigolashvili','Михаил Гиголашвили'],2400),
 ('13.01.220_009','ka','მიხეილ გიგოლაშვილი',array['Mikhail Gigolashvili','Михаил Гиголашвили'],2400),
 ('13.01.220_009','hy','Միխայիլ Գիգոլաշվիլի',array['Mikhail Gigolashvili','Михаил Гиголашвили'],2400),
 ('13.01.220_010','az','Laşa İmedaşvili',array['Lasha Imedashvili'],2400),
 ('13.01.220_010','ka','ლაშა იმედაშვილი',array['Lasha Imedashvili'],2400),
 ('13.01.220_010','hy','Լաշա Իմեդաշվիլի',array['Lasha Imedashvili'],2400),
 ('13.01.220_011','az','Anna Davtyan',array['Anna Davtian'],900),
 ('13.01.220_011','ka','ანა დავთიანი',array['Anna Davtyan'],900),
 ('13.01.220_011','hy','Աննա Դավթյան',array['Anna Davtyan'],900)
) v(c, s, n, a, pv)
on conflict (edition, zielgruppe, code, sprache) do nothing;
update public.katalog_antworten_text set aliase = array_append(aliase, 'Qriqori Çxartişvili'), geaendert = now()
 where edition='03' and zielgruppe='az-ISTOK' and code='13.01.220_001' and sprache='az' and not ('Qriqori Çxartişvili' = any(aliase));
update public.katalog_antworten_text set aliase = array_append(aliase, 'გრიგოლ ჩხარტიშვილი'), geaendert = now()
 where edition='03' and zielgruppe='az-ISTOK' and code='13.01.220_001' and sprache='ka' and not ('გრიგოლ ჩხარტიშვილი' = any(aliase));
commit;

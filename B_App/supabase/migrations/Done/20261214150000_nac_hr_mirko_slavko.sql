-- 87-11 HR ed_03 (Kresimir 14. 12.: „Mirko i Slavko – općepoznata stvar u HR“): odgovor vraćen u 13.02.HR02 (pogled igrača, ne pedantno)
with n as (select '13.02.HR02_' || lpad((max(split_part(code, '_', 2)::int) + 1)::text, 3, '0') as code
             from public.katalog_antworten where zielgruppe = 'hr-HR' and edition = '03' and frage_code = '13.02.HR02'),
     a as (insert into public.katalog_antworten (zielgruppe, edition, code, frage_code, status, aktiv, jackpot, qa, version, quelle_sprache)
           select 'hr-HR', '03', n.code, '13.02.HR02', 'Aktivno', true, false, '00', 1, 'hr' from n returning code)
insert into public.katalog_antworten_text (zielgruppe, edition, code, sprache, name, aliase, pv_monat, pv_quelle, pv_hinweis, qa, version)
select 'hr-HR', '03', a.code, 'hr', 'Mirko i Slavko', array['Mirko', 'Slavko', 'Mirko i Slavko strip'], 30000, 'schaetzung', 'Kresimir 14. 12. 2026', '00', 1 from a;

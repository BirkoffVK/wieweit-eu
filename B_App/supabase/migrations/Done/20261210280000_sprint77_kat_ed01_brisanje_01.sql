-- Sprint 77 (10. 12. 2026, Kresimir: „ed_01 van iz baze“): katalog Vožnje ed_01, grupa 01 – sačuvano u content/katalog-ed01/katalog_ed01_01.json
-- (kontrola: brojevi = baza, uzorak 15/15). Šifre odgovora ed_01 ne dijeli ništa drugo; šifre pitanja samo ako ih ne koristi duel ni drugo izdanje.
begin;
delete from public.answer_rules r using public.katalog_fragen f where f.edition = '01' and f.gruppe = '01' and r.question_id = f.kat_id;
delete from public.katalog_stufen s using public.katalog_fragen f where f.edition = '01' and f.gruppe = '01' and s.kat_id = f.kat_id;
delete from public.inhalt_codes c using public.katalog_antworten a join public.katalog_fragen f on f.edition = a.edition and f.zielgruppe = a.zielgruppe and f.code = a.frage_code
 where f.edition = '01' and f.gruppe = '01' and c.code = a.code;
delete from public.inhalt_codes c using public.katalog_fragen f
 where f.edition = '01' and f.gruppe = '01' and c.code = f.code
   and not exists (select 1 from public.katalog_fragen o where o.edition <> '01' and o.code = f.code)
   and not exists (select 1 from public.duell_fragen d where d.katalog_code = f.code);
delete from public.katalog_fragen where edition = '01' and gruppe = '01'; -- tekstovi pitanja, odgovori i tekstovi odgovora kaskadno
commit;

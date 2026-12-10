-- Sprint 77-01 (10. 12. 2026): duel ed_01 tema 24 iz baze – sačuvano u content/duell-ed01/duell_ed01_24.json (kontrola 20/20).
-- Šifre 'D-…' koristi samo ed_01 (provjereno: 408.110 šifri = 81.622 × 5, nijedan odgovor ed_02 ne dijeli šifru).
begin;
delete from public.duell_gesehen where frage_id like 'D-24-%';
delete from public.duell_texte where code like 'D-24-%';
delete from public.duell_optionen where frage_id like 'D-24-%';
delete from public.duell_fragen where edition = 'ed_01' and thema = '24';
delete from public.inhalt_codes where code like 'D-24-%';
commit;

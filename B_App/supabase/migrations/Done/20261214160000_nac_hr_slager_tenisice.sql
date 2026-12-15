-- 87-11 HR ed_03 (Kresimir 14. 12.): šlager (žanr i izraz u HR) i tenisice (i žargon) ponovno aktivni – pogled igrača, ne pedantno
update public.katalog_antworten a set aktiv = true, status = 'Aktivno'
  from public.katalog_antworten_text t
 where t.zielgruppe = a.zielgruppe and t.edition = a.edition and t.code = a.code and t.sprache = 'hr'
   and a.zielgruppe = 'hr-HR' and a.edition = '03'
   and ((a.frage_code = '14.03.HR01' and t.name = 'šlager') or (a.frage_code = '12.03.HR01' and t.name = 'tenisice'));

-- Duel ed_02 en-GB: izvoz Kataloga en-GB ed_02 (aktivna pitanja i odgovori, en tekstovi) – samo čitanje
select f.code frage_code, ft.frage, ft.grenzen, a.code, t.name, t.aliase, t.pv_monat
  from public.katalog_fragen f
  join public.katalog_fragen_text ft on ft.edition = f.edition and ft.zielgruppe = f.zielgruppe and ft.code = f.code and ft.sprache = 'en'
  join public.katalog_antworten a on a.edition = f.edition and a.zielgruppe = f.zielgruppe and a.frage_code = f.code and a.aktiv
  join public.katalog_antworten_text t on t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = 'en'
 where f.zielgruppe = 'en-GB' and f.edition = '02' and f.aktiv
 order by f.code, t.pv_monat desc nulls last, a.code

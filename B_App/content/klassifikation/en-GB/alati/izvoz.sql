-- en-GB: izvoz de-DE ed_02 s en tekstovima (samo čitanje) → alati/izvoz.mjs → _izvoz/<grupa>.tsv
select f.code frage_code, f.untergruppe, f.leichtigkeit, f.geltung, f.typ, f.komplett, f.kurzliste,
       fd.frage de_frage, fe.frage en_frage, fd.grenzen de_grenzen, fe.grenzen en_grenzen,
       a.code, a.aktiv, d.name de_name, array_to_string(d.aliase, '|') de_al, d.pv_monat, e.name en_name, array_to_string(e.aliase, '|') en_al
  from public.katalog_fragen f
  join public.katalog_fragen_text fd on fd.edition = f.edition and fd.zielgruppe = f.zielgruppe and fd.code = f.code and fd.sprache = 'de'
  left join public.katalog_fragen_text fe on fe.edition = f.edition and fe.zielgruppe = f.zielgruppe and fe.code = f.code and fe.sprache = 'en'
  join public.katalog_antworten a on a.edition = f.edition and a.zielgruppe = f.zielgruppe and a.frage_code = f.code
  join public.katalog_antworten_text d on d.edition = a.edition and d.zielgruppe = a.zielgruppe and d.code = a.code and d.sprache = 'de'
  left join public.katalog_antworten_text e on e.edition = a.edition and e.zielgruppe = a.zielgruppe and e.code = a.code and e.sprache = 'en'
 where f.zielgruppe = 'de-DE' and f.edition = '02'
 order by f.code, a.code

select f.code, f.gruppe, ft.frage, ft.grenzen,
  (select json_agg(json_build_object('c', a.code, 'n', t.name, 'al', t.aliase, 'pv', t.pv_monat) order by t.pv_monat desc nulls last)
     from katalog_antworten a join katalog_antworten_text t on t.zielgruppe = a.zielgruppe and t.edition = a.edition and t.code = a.code and t.sprache = 'en'
    where a.zielgruppe = f.zielgruppe and a.edition = f.edition and a.frage_code = f.code and a.aktiv) ant
from katalog_fragen f join katalog_fragen_text ft on ft.zielgruppe = f.zielgruppe and ft.edition = f.edition and ft.code = f.code and ft.sprache = 'en'
where f.zielgruppe = 'en-GB' and f.razina = 'zajednicko' order by f.code;

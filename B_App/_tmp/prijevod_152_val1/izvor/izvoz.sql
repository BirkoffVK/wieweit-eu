select f.code, t.frage,
  (select json_agg(json_build_array(a.code, x.name, x.aliase, x.pv_monat) order by a.code)
     from katalog_antworten a join katalog_antworten_text x on x.edition=a.edition and x.zielgruppe=a.zielgruppe and x.code=a.code and x.sprache='en'
    where a.edition='02' and a.zielgruppe='en-GB' and a.frage_code=f.code and a.aktiv and a.status='Aktivno') ant
from katalog_fragen f join katalog_fragen_text t on t.edition=f.edition and t.zielgruppe=f.zielgruppe and t.code=f.code and t.sprache='en'
where f.edition='02' and f.zielgruppe='en-GB' and f.razina='zajednicko' order by f.code

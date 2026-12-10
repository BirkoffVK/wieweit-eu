-- ed_01 duel (de) za odgovore Kataloga de-DE ed_02 s istom šifrom (katalog_code + '_' + zadnje 3 znamenke id-a)
with k as (
  select a.code, a.frage_code, t.name, t.pv_monat from katalog_antworten a
  join katalog_antworten_text t on t.edition=a.edition and t.zielgruppe=a.zielgruppe and t.code=a.code and t.sprache='de'
  where a.zielgruppe='de-DE' and a.edition='02' and a.aktiv
)
select k.code, k.frage_code, kt.frage kat_frage, k.name, k.pv_monat pv, f.id, f.typ, f.schwierigkeit,
       ft.text frage, (select json_agg(json_build_object('r', o.richtig, 't', ot.text, 'e', ot.erklaerung) order by o.richtig desc, o.nr)
                         from duell_optionen o join duell_texte ot on ot.code=o.code and ot.sprache='de' where o.frage_id=f.id) opt
from k
join katalog_fragen_text kt on kt.edition='02' and kt.zielgruppe='de-DE' and kt.code=k.frage_code and kt.sprache='de'
join duell_fragen f on f.edition='ed_01' and f.katalog_code || '_' || right(f.id,3) = k.code
join duell_texte ft on ft.code=f.id and ft.sprache='de'
order by k.code;

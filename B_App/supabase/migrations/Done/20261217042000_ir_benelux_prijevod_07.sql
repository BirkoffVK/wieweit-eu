-- IR nl-BENELUX: prijevod dopune (Haiku Batch + pregled Claude) i pv s nl na ostale jezike. Generira _tmp/dopuna_ir/prijevod_ir.py
begin;
update public.katalog_antworten_text t set pv_monat = i.pv_monat, pv_quelle = i.pv_quelle, pv_hinweis = i.pv_hinweis, geaendert = now()
from public.katalog_antworten_text i where i.edition = t.edition and i.zielgruppe = t.zielgruppe and i.code = t.code and i.sprache = 'nl'
and t.edition = '03' and t.zielgruppe = 'nl-BENELUX' and t.sprache = 'fr' and t.pv_monat is distinct from i.pv_monat;
update public.katalog_antworten_text t set pv_monat = i.pv_monat, pv_quelle = i.pv_quelle, pv_hinweis = i.pv_hinweis, geaendert = now()
from public.katalog_antworten_text i where i.edition = t.edition and i.zielgruppe = t.zielgruppe and i.code = t.code and i.sprache = 'nl'
and t.edition = '03' and t.zielgruppe = 'nl-BENELUX' and t.sprache = 'de' and t.pv_monat is distinct from i.pv_monat;
update public.katalog_antworten_text t set pv_monat = i.pv_monat, pv_quelle = i.pv_quelle, pv_hinweis = i.pv_hinweis, geaendert = now()
from public.katalog_antworten_text i where i.edition = t.edition and i.zielgruppe = t.zielgruppe and i.code = t.code and i.sprache = 'nl'
and t.edition = '03' and t.zielgruppe = 'nl-BENELUX' and t.sprache = 'lb' and t.pv_monat is distinct from i.pv_monat;
commit;

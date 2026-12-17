-- IR tr-SIMPLON: at = kopija de (novi odgovori dopune + pv s tr), Claude 2026-12-17
begin;
insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, pv_hinweis, version, qa)
select d.edition, d.zielgruppe, d.code, 'at', d.name, d.aliase, d.pv_monat, d.pv_quelle, d.pv_hinweis, 1, '00'
from public.katalog_antworten_text d
where d.edition = '03' and d.zielgruppe = 'tr-SIMPLON' and d.sprache = 'de'
on conflict (edition, zielgruppe, code, sprache) do nothing;
update public.katalog_antworten_text t set pv_monat = i.pv_monat, pv_quelle = i.pv_quelle, pv_hinweis = i.pv_hinweis, geaendert = now()
from public.katalog_antworten_text i where i.edition = t.edition and i.zielgruppe = t.zielgruppe and i.code = t.code and i.sprache = 'tr'
and t.edition = '03' and t.zielgruppe = 'tr-SIMPLON' and t.sprache = 'at' and t.pv_monat is distinct from i.pv_monat;
commit;

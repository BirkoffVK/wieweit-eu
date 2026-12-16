-- IR de-DACH: kopije novih odgovora dopune (15. 12.) na at (= de) i chd (= de, ß → ss). Pravilo provjereno na 11.892 postojeća retka.
begin;
insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, pv_hinweis, version, qa)
select d.edition, d.zielgruppe, d.code, 'at', d.name, d.aliase, d.pv_monat, d.pv_quelle, d.pv_hinweis, 1, '00'
from public.katalog_antworten_text d
where d.zielgruppe = 'de-DACH' and d.edition = '02' and d.sprache = 'de'
  and not exists (select 1 from public.katalog_antworten_text x where x.edition = d.edition and x.zielgruppe = d.zielgruppe and x.code = d.code and x.sprache = 'at')
on conflict (edition, zielgruppe, code, sprache) do nothing;
insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, pv_hinweis, version, qa)
select d.edition, d.zielgruppe, d.code, 'chd', replace(d.name, 'ß', 'ss'),
       coalesce((select array_agg(replace(x, 'ß', 'ss')) from unnest(d.aliase) x), '{}'), d.pv_monat, d.pv_quelle, d.pv_hinweis, 1, '00'
from public.katalog_antworten_text d
where d.zielgruppe = 'de-DACH' and d.edition = '02' and d.sprache = 'de'
  and not exists (select 1 from public.katalog_antworten_text x where x.edition = d.edition and x.zielgruppe = d.zielgruppe and x.code = d.code and x.sprache = 'chd')
on conflict (edition, zielgruppe, code, sprache) do nothing;
commit;

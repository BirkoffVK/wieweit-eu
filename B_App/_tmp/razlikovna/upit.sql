set statement_timeout = '300s'; set enable_nestloop = off;  -- nove skupine bez statistike: inače nested loop i 524
with a as (select a.edition || ':' || a.frage_code q, t.code, lower(t.name) n
             from public.katalog_antworten_text t
             join public.katalog_antworten a on a.zielgruppe = t.zielgruppe and a.edition = t.edition and a.code = t.code and a.aktiv
            where t.zielgruppe = 'ru-RU' and t.sprache = 'ru'),
     w as (select a.q, a.code, x.w, x.i from a, regexp_split_to_table(a.n, '[^[:alnum:]]+') with ordinality x(w, i) where x.w <> ''),
     wd as (select distinct q, code, w from w),
     cnt as (select q, w, count(*) c from wd group by 1, 2),
     per as (select wd.code, count(*) nw, bool_or(c.c > 1) teilt, bool_or(c.c = 1 and length(wd.w) >= 5) r5, bool_or(c.c = 1 and length(wd.w) >= 4) r4
               from wd join cnt c on c.q = wd.q and c.w = wd.w group by 1)
select json_build_object(
  'n', (select count(*) from a), 'pitanja', (select count(distinct q) from a),
  'vise', (select count(*) from per where nw > 1),
  'vise_teilt', (select count(*) from per where nw > 1 and teilt),
  'r5', (select count(*) from per where nw > 1 and r5),
  'r4', (select count(*) from per where nw > 1 and r4 and not r5),
  'bez', (select count(*) from per where nw > 1 and not r4),
  'rijeci_r5', (select count(*) from wd join cnt c on c.q = wd.q and c.w = wd.w where c.c = 1 and length(wd.w) >= 5),
  'kratke', (select json_agg(x) from (select w || ' ' || count(*) x from w where length(w) <= 3 and w !~ '^[0-9]+$' group by w order by count(*) desc limit 50) s),
  'pocetci', (select json_agg(x) from (select w || ' ' || count(*) x from w where i = 1 and code in (select code from per where nw > 1) group by w order by count(*) desc limit 20) s)) r

set enable_nestloop = off;
          select a.edition || ':' || a.frage_code q, t.code c, t.name n, coalesce(t.aliase, '{}') a
            from public.katalog_antworten_text t
            join public.katalog_antworten a on a.zielgruppe = t.zielgruppe and a.edition = t.edition and a.code = t.code and a.aktiv
           where t.zielgruppe = 'uk-UA' and t.sprache = 'uk' and t.code > '21.06.07_102' order by t.code limit 8000

      select f.id, f.bereich, f.thema, q.text frage,
        (select json_agg(json_build_object('nr', o.nr, 'r', o.richtig, 't', x.text) order by o.nr)
           from public.duell_optionen o join public.duell_texte x on x.code = o.code and x.sprache = f.sprache
          where o.frage_id = f.id) opt
        from public.duell_fragen f
        join public.weiche_fragen w on w.frage_id = f.id and w.grund is null
        join public.duell_texte q on q.code = f.id and q.sprache = f.sprache
       where f.zielgruppe = 'hr-HR' and f.edition = 'ed_02' and f.aktiv and f.thema = '24'
       order by f.id;
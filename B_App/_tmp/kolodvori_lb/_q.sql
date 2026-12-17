select d.karta, d.ort, coalesce(s.sprache, '') izv, coalesce(s.text, '') t, coalesce(s.gruss, '') g, coalesce(s.name, '') n
      from (select karta, ort from netz_texte group by 1, 2 having bool_and(sprache <> 'lb')) d
      left join lateral (select x.sprache, x.text, x.gruss, x.name from netz_texte x where x.karta = d.karta and x.ort = d.ort
        and x.sprache in ('de', 'en') and coalesce(x.text, '') <> '' order by (x.sprache = 'de') desc limit 1) s on true
-- 16. 12. 2026: uz 20261216180000 na IR/KO karte prenesene su i varijante (at, chd) s karata AT/CH – te karte ih ne igraju
-- (igrač at/chd dobiva de preko orte_sprache), a u koraku 5 bi se prikazale kao rupe. Brišu se varijante koje nijedna igra karte ne koristi.
delete from public.netz_texte t
 using public.jezici j
 where t.karta ~ '^(IR|KO)-' and j.kod = t.sprache
   and exists (select 1 from public.jezici b where b.kod = split_part(j.ui_sprache, '-', 1) and b.kod <> j.kod)
   and not exists (select 1 from public.igre g where g.karta = t.karta and g.jezik = t.sprache)
   and t.sprache not in ('chf', 'chi');

-- 15. 12. 2026 (Kresimir: „da, ispravi“): broj stanovnika kolodvora s krivim podatkom u Wikidati (najnoviji P1082) – prijedlog kolodvora
-- (razmak po veličini grada) ih je izostavljao. Provjera svih 1.286 kolodvora karata zemalja s Wikidatom (novi podatak ≪ stariji ili decimala):
--   Malatya (Q165995): 750 @2020 (krivo) → 426.381 @2012; Kulu (Q1948486): „44.004“ (decimalna točka) → 44.004; Петровец (Q3087537): 121 @2021 → 2.659 @2002.
-- Ispravak na svim kartama s tim kolodvorom (karta zemlje i IR karte – ista Wikidata).
begin;

update public.netz_orte o
   set einwohner = x.e, einwohner_tsd = round(x.e / 1000.0)::int, einwohner_stand = x.d, geaendert = now()
  from (values ('Q165995', 426381, date '2012-01-01'),
               ('Q1948486', 44004, date '2018-01-01'),
               ('Q3087537', 2659, date '2002-01-01')) x(q, e, d)
 where o.wikidata = x.q;

commit;

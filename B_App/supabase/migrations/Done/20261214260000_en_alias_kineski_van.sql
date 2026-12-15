-- 14. 12. 2026: alias s kineskim znakovima („Digital行李 tag“) kod 05.01.08_165 u en skupinama – greška izvora, van.
update public.katalog_antworten_text as t
   set aliase = array_remove(aliase, 'Digital行李 tag'), version = t.version + 1, geaendert = now()
 where code = '05.01.08_165' and 'Digital行李 tag' = any(aliase);

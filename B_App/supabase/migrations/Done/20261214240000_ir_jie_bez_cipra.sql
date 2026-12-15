-- 14. 12. 2026 (Kresimir): Cipar van iz IR-JIE – „Cipar nema vlak barem što se nas tiče“. Manjinski tr bio je za sjeverni Cipar.
update public.ir_regije
   set dijelovi = array_remove(dijelovi, 'CY'), manjinski = array_remove(manjinski, 'tr'), stanovnika = 51
 where sifra = 'IR-JIE';

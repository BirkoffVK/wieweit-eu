-- Švicarska (de-CH, sva jezika chd/chf/chi/de/en/hr): 4 Vožnja pitanja iz pregleda neutralnosti uklonjena (Kresimir 11. 12. 2026).
-- 01.02.17 Tessin, 01.02.18 Wallis (regionalna), 02.01.01 i 04.01.04 (austrijske teme). Nisu objavljena (katalog_objave 0).
-- Kopija svih redaka: B_App/_tmp/schweiz_pregled/voznja_4_obrisano_kopija.json. Tekstovi i odgovori brišu se kaskadno.
delete from public.katalog_fragen
 where zielgruppe = 'de-CH' and code in ('01.02.17','01.02.18','02.01.01','04.01.04');

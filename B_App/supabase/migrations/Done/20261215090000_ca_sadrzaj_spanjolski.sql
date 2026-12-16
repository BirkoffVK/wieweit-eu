-- 15. 12. 2026 (Kresimir): „katalonski ok za sučelje, ali sadržaj ide španjolski“.
-- ca ostaje jezik sučelja (ui_sprachen ca-ES); igra s katalonskim sučeljem dobiva španjolski sadržaj (igra_jezik_za pada na igre.jezik = es).
-- IR Iberija i es-IBER više ne nude ca kao jezik sadržaja; postojeći ca tekstovi (154 pitanja, 10.345 odgovora) ostaju u bazi neiskorišteni.
update public.ir_regije set jezici = array_remove(jezici, 'ca') where 'ca' = any (jezici);
update public.zielgruppen set dodatni_jezici = array_remove(dodatni_jezici, 'ca') where 'ca' = any (dodatni_jezici);

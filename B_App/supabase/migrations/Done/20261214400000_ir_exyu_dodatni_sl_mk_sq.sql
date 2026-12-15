-- 87-12: jezici sl, mk, sq su od 14. 12. u tablici jezici → izvor IR-EXYU dobiva ih kao dodatne (tekstovi su upisani 13. 12.)
update public.zielgruppen set dodatni_jezici = array['sr', 'bs', 'sl', 'mk', 'sq'] where id = 'hr-EXYU';

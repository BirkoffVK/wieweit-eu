-- 16. 12. 2026 (Kresimir): ipak bez Kazahstana – poništava 20261216180000_ir_istok_kazahstan.sql (IR-ISTOK = AZ, GE, AM).
begin;
update public.ir_regije set dijelovi = '{AZ,GE,AM}', stanovnika = 17 where sifra = 'IR-ISTOK';
commit;

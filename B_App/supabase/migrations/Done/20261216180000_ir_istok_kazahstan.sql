-- 16. 12. 2026 (Kresimir): Kazahstan ide u IR-ISTOK zajedno s Azerbajdžanom, Gruzijom i Armenijom.
-- Samo sastav regije (dijelovi, stanovnici ≈ 17 + 20 mil.). Naziv („Kavkaz“), jezici regije, karta KZ (mreža/kolodvori), obris IR-ISTOK
-- i provjera 161 pitanja za cijelu regiju – zasebno (odluke Kresimira / admin › Karta).
begin;
update public.ir_regije set dijelovi = '{AZ,GE,AM,KZ}', stanovnika = 37 where sifra = 'IR-ISTOK';
commit;

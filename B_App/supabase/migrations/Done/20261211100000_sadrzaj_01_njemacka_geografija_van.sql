-- Njemačka geografija (Rajna, Dunav, Isar/Inn, Sjeverno/Baltičko more) van iz varijanti kojima ne pripada – 11 pitanja Vožnje ed_02.
-- Odgovori i tekstovi idu kaskadno. pakete su prazne (provjereno 11. 12.), pa ništa ne visi o tim pitanjima. de-DE ostaje netaknut.
-- Generira B_App/_tmp/sql_upis_2026-12-11.py – ne uređivati ručno.
begin;
delete from public.katalog_fragen where edition = '02' and ((zielgruppe = 'en-GB' and code in ('01.01.11', '01.01.13', '01.05.11', '01.05.12')) or (zielgruppe = 'de-AT' and code in ('01.01.10', '01.01.11', '01.01.13')) or (zielgruppe = 'de-CH' and code in ('01.01.10', '01.01.11', '01.01.13')) or (zielgruppe = 'hr-HR' and code in ('01.01.13')) or (zielgruppe = 'sr-RS' and code in ('01.01.13')) or (zielgruppe = 'bs-BA' and code in ('01.01.13')));
do $$ begin if (select count(*) from public.katalog_fragen where edition = '02' and ((zielgruppe = 'en-GB' and code in ('01.01.11', '01.01.13', '01.05.11', '01.05.12')) or (zielgruppe = 'de-AT' and code in ('01.01.10', '01.01.11', '01.01.13')) or (zielgruppe = 'de-CH' and code in ('01.01.10', '01.01.11', '01.01.13')) or (zielgruppe = 'hr-HR' and code in ('01.01.13')) or (zielgruppe = 'sr-RS' and code in ('01.01.13')) or (zielgruppe = 'bs-BA' and code in ('01.01.13')))) > 0 then raise exception 'ostalo'; end if; end $$;
commit;

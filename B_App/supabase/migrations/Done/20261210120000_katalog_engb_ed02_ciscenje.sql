-- Katalog ed_02 en-GB: čišćenje nakon prijevoda (9. 12. 2026).
-- 1) Aliasi s "|" (ostatak parsiranja izlaza agenata: "| <njemački naziv>" ili ponovljeno ime) – 1.215 kom.
-- 2) Nazivi s viškom " |" na kraju – 30 kom.
-- 3) Duplikat "needle threader": 12.04.07_032 (Nadeleinfädler) neaktivan, ostaje 12.04.07_031.
begin;
update public.katalog_antworten_text
   set aliase = array(select x from unnest(aliase) x where x not like '%|%'), version = version + 1, geaendert = now()
 where edition = '02' and zielgruppe = 'en-GB' and sprache = 'en' and exists (select 1 from unnest(aliase) x where x like '%|%');
update public.katalog_antworten_text
   set name = btrim(regexp_replace(name, '\s*\|+\s*$', '')), version = version + 1, geaendert = now()
 where edition = '02' and zielgruppe = 'en-GB' and sprache = 'en' and name like '%|%';
update public.katalog_antworten
   set aktiv = false, status = 'Neaktivno', version = version + 1, geaendert = now()
 where edition = '02' and zielgruppe = 'en-GB' and code = '12.04.07_032';
select public.katalog_stufen_aktualisieren();
commit;

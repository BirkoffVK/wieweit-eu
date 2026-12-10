-- Sprint 77 (10. 12. 2026): izdanje 01 kataloga (nazivi grupa, status izdanja) – pitanja su već obrisana po grupama
begin;
delete from public.katalog_izdanje_status where edition = '01';
delete from public.katalog_gruppen where edition = '01';
delete from public.katalog_editionen where edition = '01';
commit;

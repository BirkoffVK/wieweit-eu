-- 87-11 (Kresimir 14. 12. 2026): nacionalna pitanja u izdanju 03, posebno za svaku zemlju. Pilot HR: izdanje 03; nova pitanja _01 … _04.
-- 6 postojećih hrvatskih nac:HR pitanja ostaje u hr-HR ed_02 (šifra je jedinstvena po izvoru – katalog_fragen_code_uidx; paketi aktivne igre ih koriste):
-- nacionalna igra HR uzima izvore hr-HR 02 + 03, a 87-13 iz ed_02 pušta samo nac:HR → 174 + 6 = 180.
insert into public.katalog_editionen (edition, name, status)
select '03', 'ed_03', status from public.katalog_editionen where edition = '02'
on conflict (edition) do nothing;

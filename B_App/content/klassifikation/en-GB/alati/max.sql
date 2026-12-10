-- najveći broj šifre pitanja po podgrupi i šifre odgovora po pitanju (sve skupine, sva izdanja) – za nove šifre en-GB (samo čitanje)
select 'f' art, f.untergruppe k, max(split_part(f.code, '.', 3)::int) n from public.katalog_fragen f where f.code ~ '^\d{2}\.\d{2}\.\d{2}$' group by f.untergruppe
union all
select 'a', a.frage_code, max(split_part(a.code, '_', 2)::int) from public.katalog_antworten a where a.code ~ '_\d+$' group by a.frage_code

-- Sprint 74-05c (9. 12. 2026): admin poziv (uloga authenticated preko PostgREST-a) ima pg-safeupdate – „DELETE requires a WHERE clause“.
-- katalog_stufen_aktualisieren je brisao tablicu bez uvjeta → Plan pitanja (i stari „Zamijeni buduće pakete“) padao iz admina;
-- noćno slaganje (pg_cron, postgres) nije pogođeno. Isto ponašanje, samo s izričitim uvjetom.
begin;

create or replace function public.katalog_stufen_aktualisieren()
returns integer
language plpgsql security definer set search_path = '' as $$
declare
  v_n int;
begin
  delete from public.katalog_stufen where true;
  insert into public.katalog_stufen (kat_id, stufe) select kat_id, stufe from public.katalog_fragen_spiel;
  get diagnostics v_n = row_count;
  return v_n;
end;
$$;

commit;

-- 87 (15. 12. 2026): rute Interrail karte – šifra rute = šifra karte + -R00001 (IR-DACH-R00001). Do sada je šifra rute pretpostavljala kartu
-- od 2 slova (provjera '^[A-Z]{2}-R…', left(kod, 2) = karta, substr(kod, 5)) → „Složi rute“ za IR-DACH: rute_kod_check.
begin;

alter table public.rute drop constraint rute_kod_check;
alter table public.rute add constraint rute_kod_check check (kod ~ '^([A-Z]{2}|IR-[A-Z0-9-]+)-R\d{5}$');

alter table public.rute drop constraint rute_kod_karta;
alter table public.rute add constraint rute_kod_karta check (left(kod, length(karta) + 2) = karta || '-R');

create or replace function public.rute_kod_naechster(p_karta text, p_pomak integer default 0)
 returns text
 language sql
 stable security definer
 set search_path to ''
as $function$
  select upper(p_karta) || '-R' || lpad((coalesce(max(substr(kod, length(karta) + 3)::int), 0) + 1 + p_pomak)::text, 5, '0')
    from public.rute where karta = upper(p_karta);
$function$;

commit;

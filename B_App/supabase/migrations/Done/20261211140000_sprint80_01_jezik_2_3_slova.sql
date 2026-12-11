-- Sprint 80-01 (Kresimir 11. 12. 2026): oznake jezika sadržaja 2 ili 3 slova (ch → chd slijedi u 80-03). Samo provjere, podaci se ne mijenjaju.

alter table public.jezici drop constraint jezici_kod_check;
alter table public.jezici add constraint jezici_kod_check check (kod ~ '^[a-z]{2,3}$');

alter table public.netz_texte drop constraint netz_texte_sprache_check;
alter table public.netz_texte add constraint netz_texte_sprache_check check (sprache ~ '^[a-z]{2,3}$');

alter table public.pakete drop constraint pakete_kod_check;
alter table public.pakete add constraint pakete_kod_check check (kod ~ '^[a-z]{2,3}-P\d{5}$');
alter table public.pakete drop constraint pakete_kod_jezik;
alter table public.pakete add constraint pakete_kod_jezik check (split_part(kod, '-P', 1) = jezik);

-- 11 funkcija: provjera jezika sadržaja '^[a-z]{2}$' → '^[a-z]{2,3}$' (provjere oznaka sučelja xx-YY ostaju)
do $$
declare
  f regprocedure;
  d text;
begin
  for f in
    select p.oid::regprocedure from pg_proc p join pg_namespace n on n.oid = p.pronamespace
     where n.nspname = 'public'
       and p.proname in ('admin_netz_text_speichern', 'admin_netz_namen_speichern', 'admin_netz_uebersetzung_speichern', 'admin_netz_offen',
                         'admin_netz_offen_karta', 'complete_hin', 'admin_izvor_neu', 'admin_uebersetzen_offen', 'admin_uebersetzung_speichern',
                         'admin_lernen_speichern', 'admin_lernen_offen')
  loop
    d := pg_get_functiondef(f);
    if position('''^[a-z]{2}$''' in d) = 0 then raise exception '80-01: % bez provjere 2 slova', f; end if;
    execute replace(d, '''^[a-z]{2}$''', '''^[a-z]{2,3}$''');
  end loop;
end $$;

-- broj iz šifre paketa neovisno o duljini jezika (prije substr(kod, 5))
create or replace function public.pakete_kod_naechster(p_jezik text, p_pomak integer default 0)
returns text
language sql stable security definer set search_path = ''
as $$
  select lower(p_jezik) || '-P' || lpad((coalesce(max(split_part(kod, '-P', 2)::int), 0) + 1 + p_pomak)::text, 5, '0')
    from public.pakete where jezik = lower(p_jezik);
$$;

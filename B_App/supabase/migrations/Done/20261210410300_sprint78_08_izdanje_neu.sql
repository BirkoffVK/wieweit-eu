-- Sprint 78-08 (Č5 Novo izdanje, B5; 10. 12. 2026): novo izdanje (globalno – katalog_editionen, sljedeći broj) i u stanju izvora broj pitanja
-- bez aktivnog odgovora. Pitanja se u izdanje premještaju u Editoru (admin_ed_umziehen) ili ih dodaje Claude (uvoz po metodi).
begin;

create or replace function public.admin_izdanje_neu(p_name text default null)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare v_ed text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select lpad((coalesce(max(edition::int), 0) + 1)::text, 2, '0') into v_ed from public.katalog_editionen where edition ~ '^\d+$';
  insert into public.katalog_editionen (edition, name, status) values (v_ed, coalesce(nullif(btrim(p_name), ''), 'ed_' || v_ed), 'aktiv');
  perform public.admin_protokoll_schreiben('izdanje_neu', null, v_ed, jsonb_build_object('name', p_name));
  return (select to_jsonb(e) from public.katalog_editionen e where e.edition = v_ed);
end;
$$;
revoke all on function public.admin_izdanje_neu(text) from public, anon;
grant execute on function public.admin_izdanje_neu(text) to authenticated;

-- stanje izvora: + pitanja bez aktivnog odgovora; + sva globalna izdanja (i prazna – novo izdanje)
do $m$
declare d text := pg_get_functiondef('public.admin_izvor_stand'::regproc);
begin
  d := replace(d, '''odobreno'', (select count(*) from public.katalog_fragen f where f.zielgruppe = z.id and f.edition = e.edition and f.aktiv and f.freigabe),',
                  '''odobreno'', (select count(*) from public.katalog_fragen f where f.zielgruppe = z.id and f.edition = e.edition and f.aktiv and f.freigabe),
        ''ohne_antworten'', (select count(*) from public.katalog_fragen f where f.zielgruppe = z.id and f.edition = e.edition and f.aktiv
                              and not exists (select 1 from public.katalog_antworten a where a.zielgruppe = f.zielgruppe and a.edition = f.edition and a.frage_code = f.code and a.aktiv)),');
  d := replace(d, 'from (select distinct edition from public.katalog_fragen where zielgruppe = z.id',
                  'from (select edition from public.katalog_editionen union select distinct edition from public.katalog_fragen where zielgruppe = z.id');
  if d not like '%ohne_antworten%' or d not like '%from public.katalog_editionen union%' then raise exception 'zamjena nije uspjela'; end if;
  execute d;
end $m$;

commit;

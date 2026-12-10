-- Sprint 78-07b: stanje izvora – Duel ima oznaku izdanja 'ed_02', Vožnja '02' → spojeno po broju izdanja; duel ukupno i aktivno.
begin;
do $m$
declare d text := pg_get_functiondef('public.admin_izvor_stand'::regproc);
begin
  d := replace(d, 'union select distinct edition from public.duell_fragen where zielgruppe = z.id and edition is not null) e',
                  'union select distinct replace(edition, ''ed_'', '''') from public.duell_fragen where zielgruppe = z.id and edition is not null) e');
  d := replace(d, 'where s.zielgruppe = z.id and s.edition = e.edition), ''in_arbeit''),
        ''duel'',',
                  'where s.zielgruppe = z.id and s.edition = ''ed_'' || e.edition), ''in_arbeit''),
        ''duel_aktiv'', (select count(*) from public.duell_fragen d where d.zielgruppe = z.id and d.edition = ''ed_'' || e.edition and d.aktiv),
        ''duel'',');
  d := replace(d, 'where d.zielgruppe = z.id and d.edition = e.edition and d.aktiv))', 'where d.zielgruppe = z.id and d.edition = ''ed_'' || e.edition))');
  if d not like '%duel_aktiv%' or d like '%d.edition = e.edition%' then raise exception 'zamjena nije uspjela'; end if;
  execute d;
end $m$;
commit;

-- Sprint 81-09 (Kresimir 11. 12. 2026): Worker – nazivi i rečenice kolodvora za jezike od 3 slova (chd, chf, chi) pod oznakom sučelja
-- tog jezika (chf → fr-CH), jer Worker traži po jeziku sučelja zahtjeva (puna oznaka, pa 2 slova). Jezici od 2 slova kao do sada.
do $$
declare d text := pg_get_functiondef('public.worker_daten'::regproc);
begin
  if position('select x.sprache, jsonb_object_agg(x.ort, jsonb_strip_nulls(' in d) = 0 or position('group by x.sprache) j)' in d) = 0 then
    raise exception '81-09: worker_daten nije u očekivanom obliku';
  end if;
  d := replace(d, 'select x.sprache, jsonb_object_agg(x.ort, jsonb_strip_nulls(',
               'select case when length(x.sprache) = 3 then coalesce((select jz.ui_sprache from public.jezici jz where jz.kod = x.sprache), x.sprache) else x.sprache end as sprache /* 81-09 */, jsonb_object_agg(x.ort, jsonb_strip_nulls(');
  d := replace(d, 'group by x.sprache) j)', 'group by 1) j)');
  execute d;
end $$;

-- Sprint 81-09b (11. 12. 2026): isto pravilo i za našu oznaku od 2 slova koja nije oznaka jezika (at → de-AT): ključ = jezik sučelja
-- kad se oznaka razlikuje od prva dva slova njezina jezika sučelja (at, chd, chf, chi); de, hr, en … ostaju.
do $$
declare d text := pg_get_functiondef('public.worker_daten'::regproc);
  alt text := 'case when length(x.sprache) = 3 then coalesce((select jz.ui_sprache from public.jezici jz where jz.kod = x.sprache), x.sprache) else x.sprache end';
begin
  if position(alt in d) = 0 then raise exception '81-09b: worker_daten bez 81-09'; end if;
  execute replace(d, alt,
    'coalesce((select jz.ui_sprache from public.jezici jz where jz.kod = x.sprache and left(jz.ui_sprache, 2) <> x.sprache), x.sprache)');
end $$;

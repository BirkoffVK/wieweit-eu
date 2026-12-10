-- Sprint 74-05e (9. 12. 2026): tekst pregleda – dani iza plana ostaju nepromijenjeni. de / hr / en; zrcalo usklađeno.
begin;
insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'admin', 'admin.pl_v_danach', v.s, to_jsonb(v.w), case when v.s = 'de-DE' then 'quelle' else 'ki' end, false, now()
  from (values
    ('de-DE', 'Nach {bis} bleiben die vorhandenen Tage unverändert (bis {zadnji}).'),
    ('hr-HR', 'Nakon {bis} postojeći dani ostaju nepromijenjeni (do {zadnji}).'),
    ('en-GB', 'After {bis} the existing days stay unchanged (until {zadnji}).')
  ) as v(s, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, veraltet = false, geaendert = now();
commit;

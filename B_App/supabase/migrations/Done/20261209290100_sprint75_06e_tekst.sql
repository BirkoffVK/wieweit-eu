-- Sprint 75-06e (9. 12. 2026): tekst admina – vrsta „Erfolgi“ u Übersetzung › Batch. de / hr / en; zrcalo usklađeno.
begin;
insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'admin', 'admin.app_ue_art_ui_erfolge', v.s, to_jsonb(v.w), case when v.s = 'de-DE' then 'quelle' else 'ki' end, false, now()
  from (values ('de-DE', 'Erfolge'), ('hr-HR', 'Erfolgi'), ('en-GB', 'Achievements')) as v(s, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, veraltet = false, geaendert = now();
commit;

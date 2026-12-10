-- Sprint 73-10 (8. 12. 2026): tekstovi admina – Plan igre „od toga u označenim izdanjima“, Brojevi „još nema podataka“. de / hr / en; zrcalo usklađeno.
begin;

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'admin', v.k, 'de-DE', v.w::jsonb, 'quelle', false, now()
  from (values
    ('admin.app_gen_pk_davon', '"davon in den angehakten Ausgaben: {n}"'),
    ('admin.noch_keine_daten', '"noch keine Daten"')
  ) as v(k, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = t.qa, veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'admin', v.k, 'hr-HR', v.w::jsonb, 'ki', false, now()
  from (values
    ('admin.app_gen_pk_davon', '"od toga u označenim izdanjima: {n}"'),
    ('admin.noch_keine_daten', '"još nema podataka"')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'admin' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'admin', v.k, 'en-GB', v.w::jsonb, 'ki', false, now()
  from (values
    ('admin.app_gen_pk_davon', '"of which in the ticked editions: {n}"'),
    ('admin.noch_keine_daten', '"no data yet"')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'admin' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

commit;

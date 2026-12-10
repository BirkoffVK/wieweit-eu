-- Sprint 74-05d (9. 12. 2026): čarobnjak Plan pitanja – trag izbora iznad koraka, „Danas: …“ uz datum. de / hr / en; zrcalo usklađeno.
begin;
insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'admin', v.k, v.s, to_jsonb(v.w), case when v.s = 'de-DE' then 'quelle' else 'ki' end, false, now()
  from (values
    ('admin.pl_izabrano', 'de-DE', 'Auswahl'), ('admin.pl_izabrano', 'hr-HR', 'Odabrano'), ('admin.pl_izabrano', 'en-GB', 'Selection'),
    ('admin.pl_heute', 'de-DE', 'Heute: {datum}'), ('admin.pl_heute', 'hr-HR', 'Danas: {datum}'), ('admin.pl_heute', 'en-GB', 'Today: {datum}')
  ) as v(k, s, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, veraltet = false, geaendert = now();
commit;

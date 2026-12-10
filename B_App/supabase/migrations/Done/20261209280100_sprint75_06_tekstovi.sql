-- Sprint 75-06 (9. 12. 2026): tekst igre – duel samo unutar iste ciljne skupine (greška duell:andere_gruppe). de / hr / en; ostali jezici kroz Übersetzung › Batch.
begin;
insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', 'db.duell_andere_gruppe', v.s, to_jsonb(v.w), case when v.s = 'de-DE' then 'quelle' else 'ki' end, false, now()
  from (values
    ('de-DE', 'Duelle gibt es nur zwischen Spielern derselben Sprache und Region.'),
    ('hr-HR', 'Duel je moguć samo između igrača istog jezika i područja.'),
    ('en-GB', 'Duels are only possible between players of the same language and region.')
  ) as v(s, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, veraltet = false, geaendert = now();
commit;

-- Sprint 75-02 (9. 12. 2026): tekstovi igre – skupina bez pitanja za dan (bez zamjene). de / hr / en; ostali jezici kroz Übersetzung › Batch.
-- Novi ključevi su u web/texte/de-DE.json; hr i en zrcalo prepisuje build iz baze.
begin;
insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, v.s, to_jsonb(v.w), case when v.s = 'de-DE' then 'quelle' else 'ki' end, false, now()
  from (values
    ('spiel.keine_fragen_gruppe', 'de-DE', 'Für {gruppe} gibt es heute noch keine Fragen.'),
    ('spiel.keine_fragen_gruppe', 'hr-HR', 'Za {gruppe} danas još nema pitanja.'),
    ('spiel.keine_fragen_gruppe', 'en-GB', 'There are no questions for {gruppe} today yet.'),
    ('server.keine_fragen_gruppe', 'de-DE', 'Für deine Sprache und Region gibt es heute noch keine Fragen.'),
    ('server.keine_fragen_gruppe', 'hr-HR', 'Za tvoj jezik i područje danas još nema pitanja.'),
    ('server.keine_fragen_gruppe', 'en-GB', 'There are no questions for your language and region today yet.')
  ) as v(k, s, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, veraltet = false, geaendert = now();
commit;

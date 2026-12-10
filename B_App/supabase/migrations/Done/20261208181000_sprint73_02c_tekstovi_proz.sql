-- Sprint 73-02c (8. 12. 2026): tekstovi uz postotak vožnje – od 73-02 postotak = % prijeđene trase po km (ne površina, ne polja).
-- Ključevi: tipp.prozent, bilanz.proz_oznaka, bilanz.erobert, teilen.erobert, klient.erobert, fahrtenbuch.der_moeglichen_flaeche,
-- regeln.r3, stat.schnitt_tag. „N Felder erobert“ (polja) i „Deutschland erobert“ (površina) ostaju.
-- de-DE (izvor), hr-HR i en-GB upisani ovdje; svi ostali jezici → veraltet = true (prevesti u adminu: Übersetzung › Batch).
-- Datoteke web/texte/{de-DE,hr-HR,en-GB}.json su usklađene (zrcalo).
begin;

update public.ui_texte t set wert = to_jsonb(v.w), veraltet = false, geaendert = now()
  from (values
    ('tipp.prozent', 'So viel deiner heutigen Strecke hast du geschafft – gemessen in km.'),
    ('bilanz.proz_oznaka', 'der Strecke geschafft'),
    ('bilanz.erobert', '{proz} der Strecke'),
    ('teilen.erobert', '🗺️ {proz} der Strecke'),
    ('klient.erobert', '{proz} der Strecke'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} der Strecke'),
    ('regeln.r3', 'Jedes Feld auf deiner Strecke gehört dir. Gewertet wird, wie viel der Strecke du schaffst – in km.'),
    ('stat.schnitt_tag', 'Ø Strecke pro Tag')
  ) as v(k, w)
 where t.bereich = 'spiel' and t.sprache = 'de-DE' and t.schluessel = v.k;

-- ostali jezici: izvor promijenjen → zastarjelo (kao admin_ui_text_setzen)
update public.ui_texte t set veraltet = true
 where t.bereich = 'spiel' and t.sprache not in ('de-DE', 'hr-HR', 'en-GB')
   and t.schluessel in ('tipp.prozent', 'bilanz.proz_oznaka', 'bilanz.erobert', 'teilen.erobert', 'klient.erobert',
                        'fahrtenbuch.der_moeglichen_flaeche', 'regeln.r3', 'stat.schnitt_tag');

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'hr-HR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Koliki je dio današnje trase prijeđen – mjereno u km.'),
    ('bilanz.proz_oznaka', 'trase prijeđeno'),
    ('bilanz.erobert', '{proz} trase'),
    ('teilen.erobert', '🗺️ {proz} trase'),
    ('klient.erobert', '{proz} trase'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} trase'),
    ('regeln.r3', 'Svako polje na tvojoj trasi pripada tebi. Boduje se koliko trase prijeđeš – u km.'),
    ('stat.schnitt_tag', 'Ø trase po danu')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'en-GB', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'How much of today’s route you covered – measured in km.'),
    ('bilanz.proz_oznaka', 'of the route covered'),
    ('bilanz.erobert', '{proz} of the route'),
    ('teilen.erobert', '🗺️ {proz} of the route'),
    ('klient.erobert', '{proz} of the route'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} of the route'),
    ('regeln.r3', 'Every square on your route is yours. Your score is how much of the route you cover – in km.'),
    ('stat.schnitt_tag', 'Ø route per day')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

commit;

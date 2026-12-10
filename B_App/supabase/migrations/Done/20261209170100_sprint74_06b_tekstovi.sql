-- Sprint 74-06b (9. 12. 2026): tekstovi admina – Rute po danima. de / hr / en; zrcalo usklađeno.
begin;
insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'admin', v.k, v.s, to_jsonb(v.w), case when v.s = 'de-DE' then 'quelle' else 'ki' end, false, now()
  from (values
    ('admin.rt_liste_titel', 'de-DE', 'Strecken nach Tagen'),
    ('admin.rt_liste_titel', 'hr-HR', 'Rute po danima'),
    ('admin.rt_liste_titel', 'en-GB', 'Routes by day'),
    ('admin.rt_frueher', 'de-DE', '← {n} Tage'),
    ('admin.rt_frueher', 'hr-HR', '← {n} dana'),
    ('admin.rt_frueher', 'en-GB', '← {n} days'),
    ('admin.rt_spaeter', 'de-DE', '{n} Tage →'),
    ('admin.rt_spaeter', 'hr-HR', '{n} dana →'),
    ('admin.rt_spaeter', 'en-GB', '{n} days →'),
    ('admin.rt_tag', 'de-DE', 'Tag'),
    ('admin.rt_tag', 'hr-HR', 'Dan'),
    ('admin.rt_tag', 'en-GB', 'Day'),
    ('admin.rt_datum', 'de-DE', 'Datum'),
    ('admin.rt_datum', 'hr-HR', 'Datum'),
    ('admin.rt_datum', 'en-GB', 'Date'),
    ('admin.rt_strecke', 'de-DE', 'Strecke'),
    ('admin.rt_strecke', 'hr-HR', 'Ruta'),
    ('admin.rt_strecke', 'en-GB', 'Route'),
    ('admin.rt_bahnhoefe', 'de-DE', 'Bahnhöfe'),
    ('admin.rt_bahnhoefe', 'hr-HR', 'Kolodvori'),
    ('admin.rt_bahnhoefe', 'en-GB', 'Stations'),
    ('admin.rt_km', 'de-DE', 'km'),
    ('admin.rt_km', 'hr-HR', 'km'),
    ('admin.rt_km', 'en-GB', 'km'),
    ('admin.rt_fahrten', 'de-DE', 'Fahrten'),
    ('admin.rt_fahrten', 'hr-HR', 'Vožnje'),
    ('admin.rt_fahrten', 'en-GB', 'Journeys'),
    ('admin.rt_heute', 'de-DE', 'heute'),
    ('admin.rt_heute', 'hr-HR', 'danas'),
    ('admin.rt_heute', 'en-GB', 'today'),
    ('admin.rt_ohne_tag', 'de-DE', 'noch kein Spieltag'),
    ('admin.rt_ohne_tag', 'hr-HR', 'još nema dana igre'),
    ('admin.rt_ohne_tag', 'en-GB', 'no game day yet'),
    ('admin.rt_leer', 'de-DE', 'Keine Strecken in diesem Zeitraum.'),
    ('admin.rt_leer', 'hr-HR', 'U ovom razdoblju nema ruta.'),
    ('admin.rt_leer', 'en-GB', 'No routes in this period.')
  ) as v(k, s, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, veraltet = false, geaendert = now();
commit;

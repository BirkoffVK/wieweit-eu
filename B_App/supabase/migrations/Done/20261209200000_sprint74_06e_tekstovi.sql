-- Sprint 74-06e (9. 12. 2026): tekstovi admina – prozor s kartom za promjenu rute. de / hr / en; zrcalo usklađeno.
begin;
insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'admin', v.k, v.s, to_jsonb(v.w), case when v.s = 'de-DE' then 'quelle' else 'ki' end, false, now()
  from (values
    ('admin.rt_karte_titel', 'de-DE', 'Strecke für {datum}'),
    ('admin.rt_karte_titel', 'hr-HR', 'Ruta za {datum}'),
    ('admin.rt_karte_titel', 'en-GB', 'Route for {datum}'),
    ('admin.rt_karte_hinweis', 'de-DE', 'Auf der Karte zuerst den Start, dann das Ziel anklicken (ein dritter Klick beginnt neu). Dann „Vorschlag“.'),
    ('admin.rt_karte_hinweis', 'hr-HR', 'Na karti klikni najprije polazište, zatim cilj (treći klik počinje iznova). Zatim „Prijedlog“.'),
    ('admin.rt_karte_hinweis', 'en-GB', 'On the map click the start first, then the destination (a third click starts over). Then “Suggestion”.')
  ) as v(k, s, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, veraltet = false, geaendert = now();
commit;

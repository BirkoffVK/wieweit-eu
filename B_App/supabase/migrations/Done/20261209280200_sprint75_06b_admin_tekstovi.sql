-- Sprint 75-06b (9. 12. 2026): tekstovi admina – izdanja duela po skupini (potvrde, poruka, opis). de / hr / en; zrcalo prepisuje build.
begin;
insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'admin', v.k, v.s, to_jsonb(v.w), case when v.s = 'de-DE' then 'quelle' else 'ki' end, false, now()
  from (values
    ('admin.izd_duell_frage_an', 'de-DE', 'Duell-Ausgabe {ed} für {zg} als fertig markieren? Die Fragen gehen damit ins Duell dieser Zielgruppe.'),
    ('admin.izd_duell_frage_an', 'hr-HR', 'Označiti izdanje duela {ed} za {zg} kao gotovo? Pitanja time ulaze u duel te skupine.'),
    ('admin.izd_duell_frage_an', 'en-GB', 'Mark duel edition {ed} for {zg} as finished? Its questions then go into this group''s duels.'),
    ('admin.izd_duell_frage_aus', 'de-DE', 'Duell-Ausgabe {ed} für {zg} aus dem Spiel nehmen? Die Fragen sind dann im Duell nicht mehr aktiv.'),
    ('admin.izd_duell_frage_aus', 'hr-HR', 'Izdanje duela {ed} za {zg} maknuti iz igre? Pitanja tada više nisu aktivna u duelu.'),
    ('admin.izd_duell_frage_aus', 'en-GB', 'Take duel edition {ed} for {zg} out of the game? Its questions are then no longer active in duels.'),
    ('admin.izd_duell_ok', 'de-DE', 'Gespeichert: {zg} · {ed} → {status} ({n} Fragen geändert)'),
    ('admin.izd_duell_ok', 'hr-HR', 'Spremljeno: {zg} · {ed} → {status} (promijenjeno pitanja: {n})'),
    ('admin.izd_duell_ok', 'en-GB', 'Saved: {zg} · {ed} → {status} ({n} questions changed)'),
    ('admin.izd_duell_hinweis', 'de-DE', 'Duell je Zielgruppe: Fragen nur aus der Gruppe des Spielers, der das Duell startet; Duelle nur zwischen Spielern derselben Zielgruppe. „fertig“ nimmt die Fragen ins Duell.'),
    ('admin.izd_duell_hinweis', 'hr-HR', 'Duel po ciljnoj skupini: pitanja samo iz skupine igrača koji pokreće duel; duel samo između igrača iste skupine. „gotovo“ uključuje pitanja u duel.'),
    ('admin.izd_duell_hinweis', 'en-GB', 'Duel per target group: questions only from the group of the player who starts the duel; duels only between players of the same group. “finished” puts the questions into duels.')
  ) as v(k, s, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, veraltet = false, geaendert = now();
commit;

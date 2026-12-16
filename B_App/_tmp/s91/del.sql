delete from public.ui_texte where bereich = 'spiel' and sprache <> 'de-DE' and schluessel in
 ('duell.red_titel','duell.red_neu','duell.themen_waehlen','duell.red_fertig','db.duell_red_weg','db.duell_themen_anzahl',
  'duell.z_offen_dran','duell.z_laeuft_dran','duell.runde_von','duell.spielt_runde','duell.meta','vodic.k7','vodic.duel1')
 and qa = 'import' and geaendert > now() - interval '1 hour';

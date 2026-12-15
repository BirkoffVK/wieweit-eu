-- 90-16 / 88-02 (Kresimir 14. 12. 2026: „obriši što je višak“): ključevi teksta koje igra, Worker i admin više ne koriste (provjereno grep-om).
delete from public.ui_texte where schluessel in (
  'antwort.legende', 'bilanz.statistik_link', 'liga.bundesliga', 'stat.nicht_offiziell', 'mehr.werben', 'fahrt.gefahren',
  'fahrgast.ui_wie_spiel', 'fahrgast.sprache_mehr', 'fahrgast.meine_spiele', 'tipp.ui_sprache', 'tipp.meine_spiele',
  'fahrgast.mutter_wie_ui', 'fahrgast.fragen_wie_ui', 'tipp.fragen_sprache_wahl', 'fahrgast.fragen_sprache', 'tipp.fragen_sprache',
  'tipp.fragen_sprache_ui', 'spiel.keine_fragen_gruppe', 'bahnhof.einwohner', 'bahnhof.im_spiel', 'bahnhof.mit',
  'intro.titel', 'intro.p1', 'intro.p2', 'intro.p3', 'intro.verstanden', 'intro.los');

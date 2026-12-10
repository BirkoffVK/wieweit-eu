-- Sprint 75-05 (9. 12. 2026): tekstovi admina – spremnost po ciljnoj skupini. de / hr / en; zrcalo usklađeno.
begin;
insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'admin', v.k, v.s, to_jsonb(v.w), case when v.s = 'de-DE' then 'quelle' else 'ki' end, false, now()
  from (values
    ('admin.zb_titel', 'de-DE', 'Bereitschaft je Zielgruppe'),
    ('admin.zb_titel', 'hr-HR', 'Spremnost po ciljnoj skupini'),
    ('admin.zb_titel', 'en-GB', 'Readiness per target group'),
    ('admin.zb_hinweis', 'de-DE', 'Was jede Zielgruppe (Sprache + Gebiet) hat: Oberfläche, Fahren (fertige Ausgaben, Tage bis), Gruppennamen, Duell, Bahnhöfe, Erfolge und Lernen in ihrer Sprache. „Im Spiel“ setzt der Fragenplan. Ohne Ersatz aus einer anderen Sprache.'),
    ('admin.zb_hinweis', 'hr-HR', 'Što svaka ciljna skupina (jezik + područje) ima: sučelje, Vožnja (gotova izdanja, dani do), nazivi grupa, duel, kolodvori, Erfolgi i Lernen na njenom jeziku. „U igri“ postavlja Plan pitanja. Bez zamjene iz drugog jezika.'),
    ('admin.zb_hinweis', 'en-GB', 'What each target group (language + area) has: interface, Drive (finished editions, days until), group names, duel, stations, achievements and learning in its language. “In the game” is set by the question plan. No fallback from another language.'),
    ('admin.zb_im_spiel', 'de-DE', 'Im Spiel'),
    ('admin.zb_im_spiel', 'hr-HR', 'U igri'),
    ('admin.zb_im_spiel', 'en-GB', 'In game'),
    ('admin.zb_ui', 'de-DE', 'Oberfläche'),
    ('admin.zb_ui', 'hr-HR', 'Sučelje'),
    ('admin.zb_ui', 'en-GB', 'Interface'),
    ('admin.zb_fahren', 'de-DE', 'Fahren'),
    ('admin.zb_fahren', 'hr-HR', 'Vožnja'),
    ('admin.zb_fahren', 'en-GB', 'Drive'),
    ('admin.zb_duell', 'de-DE', 'Duell'),
    ('admin.zb_duell', 'hr-HR', 'Duel'),
    ('admin.zb_duell', 'en-GB', 'Duel'),
    ('admin.zb_netz', 'de-DE', 'Bahnhöfe'),
    ('admin.zb_netz', 'hr-HR', 'Kolodvori'),
    ('admin.zb_netz', 'en-GB', 'Stations'),
    ('admin.zb_erfolge', 'de-DE', 'Erfolge'),
    ('admin.zb_erfolge', 'hr-HR', 'Erfolgi'),
    ('admin.zb_erfolge', 'en-GB', 'Achievements'),
    ('admin.zb_lernen', 'de-DE', 'Lernen'),
    ('admin.zb_lernen', 'hr-HR', 'Lernen'),
    ('admin.zb_lernen', 'en-GB', 'Learning'),
    ('admin.zb_bis', 'de-DE', 'Tage bis {datum}'),
    ('admin.zb_bis', 'hr-HR', 'dani do {datum}'),
    ('admin.zb_bis', 'en-GB', 'days until {datum}')
  ) as v(k, s, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, veraltet = false, geaendert = now();
commit;

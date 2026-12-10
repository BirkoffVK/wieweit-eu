-- Sprint 74-06 (9. 12. 2026): tekstovi admina – Plan igre (Stanje igre, Za testove i ispravke), kartica Rute. de / hr / en; zrcalo usklađeno.
begin;
insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'admin', v.k, v.s, to_jsonb(v.w), case when v.s = 'de-DE' then 'quelle' else 'ki' end, false, now()
  from (values
    ('admin.app_gen_stand_titel', 'de-DE', 'Stand des Spiels'),
    ('admin.app_gen_stand_titel', 'hr-HR', 'Stanje igre'),
    ('admin.app_gen_stand_titel', 'en-GB', 'Game status'),
    ('admin.app_gen_stand_hinweis', 'de-DE', 'Bis wann Tage zusammengestellt sind und ob etwas fehlt. Neue Tage stellt die Datenbank jede Nacht 30 Tage im Voraus zusammen – mit den Ausgaben aus dem Fragenplan. Jeder Hinweis hat einen Knopf, der ihn behebt.'),
    ('admin.app_gen_stand_hinweis', 'hr-HR', 'Do kada su dani složeni i nedostaje li nešto. Nove dane baza slaže svake noći 30 dana unaprijed – s izdanjima iz Plana pitanja. Svako upozorenje ima gumb koji ga rješava.'),
    ('admin.app_gen_stand_hinweis', 'en-GB', 'Until when days are planned and whether anything is missing. The database builds new days every night 30 days ahead – with the editions from the question plan. Each warning has a button that fixes it.'),
    ('admin.app_gen_tage_bis', 'de-DE', 'Tage bis'),
    ('admin.app_gen_tage_bis', 'hr-HR', 'Dani složeni do'),
    ('admin.app_gen_tage_bis', 'en-GB', 'Days planned until'),
    ('admin.app_gen_nacht', 'de-DE', 'jede Nacht {n} Tage im Voraus'),
    ('admin.app_gen_nacht', 'hr-HR', 'svake noći {n} dana unaprijed'),
    ('admin.app_gen_nacht', 'en-GB', 'every night {n} days ahead'),
    ('admin.app_gen_test_titel', 'de-DE', 'Für Tests und Korrekturen'),
    ('admin.app_gen_test_titel', 'hr-HR', 'Za testove i ispravke'),
    ('admin.app_gen_test_titel', 'en-GB', 'For tests and fixes'),
    ('admin.rt_netz', 'de-DE', 'Netz'),
    ('admin.rt_netz', 'hr-HR', 'Mreža'),
    ('admin.rt_netz', 'en-GB', 'Network'),
    ('admin.rt_hinweis', 'de-DE', 'Eine Strecke ist die Reihenfolge von 8 verbundenen Bahnhöfen für einen Tag – unabhängig von den Fragen. „Strecken ergänzen“ füllt zuerst fehlende Tage ab Tag 1 und hängt dann neue Tage an. Vorhandene Strecken bleiben.'),
    ('admin.rt_hinweis', 'hr-HR', 'Trasa je redoslijed 8 povezanih kolodvora za jedan dan – neovisno o pitanjima. Dopuna ruta najprije popuni dane koji nedostaju od Dana 1, zatim doda nove dane. Postojeće trase ostaju.'),
    ('admin.rt_hinweis', 'en-GB', 'A route is the order of 8 connected stations for one day – independent of the questions. Adding routes first fills missing days from day 1, then appends new days. Existing routes stay.')
  ) as v(k, s, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, veraltet = false, geaendert = now();
commit;

-- Sprint 84-04: upozorenje u adminu (Übersetzung › Jezici u igri) – jezik sučelja aktivne igre nije preveden
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($$admin.sp_igra_fehlt$$, $$de-DE$$, $$admin$$, to_jsonb($$Spiel {igra}: Oberfläche {sprache} nur zu {p} % übersetzt – Spieler sehen den Rest auf Deutsch.$$::text), $$quelle$$),
($$admin.sp_igra_fehlt$$, $$en-GB$$, $$admin$$, to_jsonb($$Game {igra}: interface {sprache} only {p} % translated – players see the rest in German.$$::text), $$import$$),
($$admin.sp_igra_fehlt$$, $$hr-HR$$, $$admin$$, to_jsonb($$Igra {igra}: sučelje {sprache} prevedeno samo {p} % – igrači ostatak vide na njemačkom.$$::text), $$import$$)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

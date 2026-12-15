-- Sprint 90-04: Statistika – izbornik ostalih igara (s vožnjama, izvan „mojih“)
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($$stat2.ostale$$, $$de-DE$$, $$spiel$$, to_jsonb($$Weitere Spiele$$::text), $$quelle$$),
($$stat2.ostale$$, $$en-GB$$, $$spiel$$, to_jsonb($$Other games$$::text), $$import$$),
($$stat2.ostale$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Ostale igre$$::text), $$import$$)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

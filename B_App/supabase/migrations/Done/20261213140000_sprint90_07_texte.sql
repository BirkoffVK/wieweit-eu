-- Sprint 90-07: Heute – tri kartice vožnji (stanje dana, nazivi razina za 87-09)
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($$liga.heute_stand$$, $$de-DE$$, $$spiel$$, to_jsonb($${n} / {m} heute gefahren$$::text), $$quelle$$),
($$liga.heute_stand$$, $$en-GB$$, $$spiel$$, to_jsonb($${n} / {m} driven today$$::text), $$import$$),
($$liga.heute_stand$$, $$hr-HR$$, $$spiel$$, to_jsonb($${n} / {m} danas odvoženo$$::text), $$import$$),
($$razina.zajednicko$$, $$de-DE$$, $$spiel$$, to_jsonb($$Gemeinsam$$::text), $$quelle$$),
($$razina.zajednicko$$, $$en-GB$$, $$spiel$$, to_jsonb($$Shared$$::text), $$import$$),
($$razina.zajednicko$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Zajednička$$::text), $$import$$),
($$razina.ir$$, $$de-DE$$, $$spiel$$, to_jsonb($$Interrail$$::text), $$quelle$$),
($$razina.ir$$, $$en-GB$$, $$spiel$$, to_jsonb($$Interrail$$::text), $$import$$),
($$razina.ir$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Interrail$$::text), $$import$$),
($$razina.nac$$, $$de-DE$$, $$spiel$$, to_jsonb($$Land$$::text), $$quelle$$),
($$razina.nac$$, $$en-GB$$, $$spiel$$, to_jsonb($$Country$$::text), $$import$$),
($$razina.nac$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Zemlja$$::text), $$import$$)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

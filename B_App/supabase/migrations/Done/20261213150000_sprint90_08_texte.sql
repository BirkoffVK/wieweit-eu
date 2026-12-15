-- Sprint 90-08: Tagesbilanz – glavni gumb „Sljedeća vožnja“ (prva neodvožena od mojih igara)
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($$bilanz.naechste_fahrt$$, $$de-DE$$, $$spiel$$, to_jsonb($$Nächste Fahrt: {znak} {naziv}$$::text), $$quelle$$),
($$bilanz.naechste_fahrt$$, $$en-GB$$, $$spiel$$, to_jsonb($$Next ride: {znak} {naziv}$$::text), $$import$$),
($$bilanz.naechste_fahrt$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Sljedeća vožnja: {znak} {naziv}$$::text), $$import$$)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

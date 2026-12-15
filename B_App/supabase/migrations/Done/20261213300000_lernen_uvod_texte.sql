-- Kresimir 13. 12. 2026: uvod u Lernen (materinji jezik → jezik koji učim → kako se uči) i „Uvod ponovno“. Ostali jezici kroz Übersetzung (kasnije).
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($$lernen_uvod.mutter$$, $$de-DE$$, $$spiel$$, to_jsonb($$Welche Sprache sprichst du?$$::text), $$quelle$$),
($$lernen_uvod.mutter$$, $$en-GB$$, $$spiel$$, to_jsonb($$Which language do you speak?$$::text), $$import$$),
($$lernen_uvod.mutter$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Koji jezik govoriš?$$::text), $$import$$),
($$lernen_uvod.ziel$$, $$de-DE$$, $$spiel$$, to_jsonb($$Welche Sprache lernst du?$$::text), $$quelle$$),
($$lernen_uvod.ziel$$, $$en-GB$$, $$spiel$$, to_jsonb($$Which language are you learning?$$::text), $$import$$),
($$lernen_uvod.ziel$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Koji jezik učiš?$$::text), $$import$$),
($$lernen_uvod.wie$$, $$de-DE$$, $$spiel$$, to_jsonb($$So lernst du$$::text), $$quelle$$),
($$lernen_uvod.wie$$, $$en-GB$$, $$spiel$$, to_jsonb($$How you learn$$::text), $$import$$),
($$lernen_uvod.wie$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Kako učiš$$::text), $$import$$),
($$lernen_uvod.t1$$, $$de-DE$$, $$spiel$$, to_jsonb($$Jede Linie ist ein Thema – von einfach bis schwer.$$::text), $$quelle$$),
($$lernen_uvod.t1$$, $$en-GB$$, $$spiel$$, to_jsonb($$Each line is a topic – from easy to hard.$$::text), $$import$$),
($$lernen_uvod.t1$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Svaka linija je jedna tema – od lakšeg prema težem.$$::text), $$import$$),
($$lernen_uvod.t2$$, $$de-DE$$, $$spiel$$, to_jsonb($$Jede Station bringt neue Wörter. Eine Fahrt = kurze Fragen dazu.$$::text), $$quelle$$),
($$lernen_uvod.t2$$, $$en-GB$$, $$spiel$$, to_jsonb($$Each station brings new words. A ride = short questions about them.$$::text), $$import$$),
($$lernen_uvod.t2$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Svaka stanica donosi nove riječi. Vožnja = kratka pitanja o njima.$$::text), $$import$$),
($$lernen_uvod.t3$$, $$de-DE$$, $$spiel$$, to_jsonb($$Am Ende einer Zone prüft dich ein Kontrollbahnhof.$$::text), $$quelle$$),
($$lernen_uvod.t3$$, $$en-GB$$, $$spiel$$, to_jsonb($$At the end of a zone a checkpoint station tests you.$$::text), $$import$$),
($$lernen_uvod.t3$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Na kraju zone provjerava te kontrolni kolodvor.$$::text), $$import$$),
($$lernen_uvod.neu$$, $$de-DE$$, $$spiel$$, to_jsonb($$Einführung noch einmal$$::text), $$quelle$$),
($$lernen_uvod.neu$$, $$en-GB$$, $$spiel$$, to_jsonb($$Show the introduction again$$::text), $$import$$),
($$lernen_uvod.neu$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Uvod ponovno$$::text), $$import$$)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

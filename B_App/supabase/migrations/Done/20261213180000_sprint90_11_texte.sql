-- Sprint 90-11: izbornici igara po skupinama (Moje - Zajedničke - Interrail - Zemlje)
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($$liga.gruppe_meine$$, $$de-DE$$, $$spiel$$, to_jsonb($$Meine Spiele$$::text), $$quelle$$),
($$liga.gruppe_meine$$, $$en-GB$$, $$spiel$$, to_jsonb($$My games$$::text), $$import$$),
($$liga.gruppe_meine$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Moje igre$$::text), $$import$$),
($$liga.gruppe_laender$$, $$de-DE$$, $$spiel$$, to_jsonb($$Länder$$::text), $$quelle$$),
($$liga.gruppe_laender$$, $$en-GB$$, $$spiel$$, to_jsonb($$Countries$$::text), $$import$$),
($$liga.gruppe_laender$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Zemlje$$::text), $$import$$)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

-- Sprint 89: „Moje igre“ na vrhu Putnika
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($$fahrgast.moje_igre$$, $$de-DE$$, $$spiel$$, to_jsonb($$Meine Spiele$$::text), $$quelle$$),
($$fahrgast.moje_igre$$, $$en-GB$$, $$spiel$$, to_jsonb($$My games$$::text), $$import$$),
($$fahrgast.moje_igre$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Moje igre$$::text), $$import$$),
($$tipp.moje_igre$$, $$de-DE$$, $$spiel$$, to_jsonb($$Deine drei Länder – oben als Flaggen, ein Tipp wechselt Spiel, Karte und Sprache. Alle Länder unter ▾.$$::text), $$quelle$$),
($$tipp.moje_igre$$, $$en-GB$$, $$spiel$$, to_jsonb($$Your three countries – flags at the top; one tap switches game, map and language. All countries under ▾.$$::text), $$import$$),
($$tipp.moje_igre$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Tvoje tri zemlje – gore kao zastave; jedan dodir mijenja igru, kartu i jezik. Sve zemlje pod ▾.$$::text), $$import$$)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

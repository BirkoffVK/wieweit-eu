-- Sprint 89: izbornik zemalja u zaglavlju, „izaberi svoje igre“ na naslovnici
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($$liga.spiele_waehlen$$, $$de-DE$$, $$spiel$$, to_jsonb($$Deine Spiele wählen$$::text), $$quelle$$),
($$liga.spiele_waehlen$$, $$en-GB$$, $$spiel$$, to_jsonb($$Choose your games$$::text), $$import$$),
($$liga.spiele_waehlen$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Izaberi svoje igre$$::text), $$import$$),
($$kopf.alle_spiele$$, $$de-DE$$, $$spiel$$, to_jsonb($$Alle Länder$$::text), $$quelle$$),
($$kopf.alle_spiele$$, $$en-GB$$, $$spiel$$, to_jsonb($$All countries$$::text), $$import$$),
($$kopf.alle_spiele$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Sve zemlje$$::text), $$import$$)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

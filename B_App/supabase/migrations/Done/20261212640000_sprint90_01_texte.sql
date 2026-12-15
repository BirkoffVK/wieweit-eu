-- Sprint 90-01: Putnik u 6 blokova – naslovi blokova i „Ändern“ (Profil)
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($$fahrgast.napredak$$, $$de-DE$$, $$spiel$$, to_jsonb($$Mein Fortschritt$$::text), $$quelle$$),
($$fahrgast.napredak$$, $$en-GB$$, $$spiel$$, to_jsonb($$My progress$$::text), $$import$$),
($$fahrgast.napredak$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Moj napredak$$::text), $$import$$),
($$fahrgast.profil$$, $$de-DE$$, $$spiel$$, to_jsonb($$Profil$$::text), $$quelle$$),
($$fahrgast.profil$$, $$en-GB$$, $$spiel$$, to_jsonb($$Profile$$::text), $$import$$),
($$fahrgast.profil$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Profil$$::text), $$import$$),
($$fahrgast.profil_aendern$$, $$de-DE$$, $$spiel$$, to_jsonb($$Ändern$$::text), $$quelle$$),
($$fahrgast.profil_aendern$$, $$en-GB$$, $$spiel$$, to_jsonb($$Edit$$::text), $$import$$),
($$fahrgast.profil_aendern$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Uredi$$::text), $$import$$),
($$fahrgast.postavke$$, $$de-DE$$, $$spiel$$, to_jsonb($$Einstellungen$$::text), $$quelle$$),
($$fahrgast.postavke$$, $$en-GB$$, $$spiel$$, to_jsonb($$Settings$$::text), $$import$$),
($$fahrgast.postavke$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Postavke$$::text), $$import$$)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

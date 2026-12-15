-- Prvo pokretanje (Kresimir 13. 12. 2026): ekran dobrodošlice – zemlja i jezik. Ostali jezici kroz Übersetzung (kasnije).
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($$willkommen.titel$$, $$de-DE$$, $$spiel$$, to_jsonb($$Willkommen bei WieWeit?$$::text), $$quelle$$),
($$willkommen.titel$$, $$en-GB$$, $$spiel$$, to_jsonb($$Welcome to WieWeit?$$::text), $$import$$),
($$willkommen.titel$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Dobro došli u WieWeit?$$::text), $$import$$),
($$willkommen.zemlja$$, $$de-DE$$, $$spiel$$, to_jsonb($$Wo spielst du? Wähle dein Land.$$::text), $$quelle$$),
($$willkommen.zemlja$$, $$en-GB$$, $$spiel$$, to_jsonb($$Where do you play? Choose your country.$$::text), $$import$$),
($$willkommen.zemlja$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Gdje igraš? Odaberi svoju zemlju.$$::text), $$import$$),
($$willkommen.jezik$$, $$de-DE$$, $$spiel$$, to_jsonb($$In welcher Sprache spielst du in {zemlja}?$$::text), $$quelle$$),
($$willkommen.jezik$$, $$en-GB$$, $$spiel$$, to_jsonb($$Which language do you play in, in {zemlja}?$$::text), $$import$$),
($$willkommen.jezik$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Na kojem jeziku igraš u zemlji {zemlja}?$$::text), $$import$$),
($$willkommen.natrag$$, $$de-DE$$, $$spiel$$, to_jsonb($$Zurück$$::text), $$quelle$$),
($$willkommen.natrag$$, $$en-GB$$, $$spiel$$, to_jsonb($$Back$$::text), $$import$$),
($$willkommen.natrag$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Natrag$$::text), $$import$$)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

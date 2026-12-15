-- Sprint 85-09: tekstovi statistike Skretnice
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($$duell.w_siege$$, $$de-DE$$, $$spiel$$, to_jsonb($$Siege$$::text), $$quelle$$),
($$duell.w_siege$$, $$en-GB$$, $$spiel$$, to_jsonb($$Wins$$::text), $$import$$),
($$duell.w_siege$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Pobjede$$::text), $$import$$),
($$duell.w_best$$, $$de-DE$$, $$spiel$$, to_jsonb($$Rekord$$::text), $$quelle$$),
($$duell.w_best$$, $$en-GB$$, $$spiel$$, to_jsonb($$Best$$::text), $$import$$),
($$duell.w_best$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Rekord$$::text), $$import$$),
($$duell.w_schnitt$$, $$de-DE$$, $$spiel$$, to_jsonb($$Schnitt richtig$$::text), $$quelle$$),
($$duell.w_schnitt$$, $$en-GB$$, $$spiel$$, to_jsonb($$Average right$$::text), $$import$$),
($$duell.w_schnitt$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Prosjek točnih$$::text), $$import$$),
($$duell.w_rangliste$$, $$de-DE$$, $$spiel$$, to_jsonb($$Rangliste Weiche$$::text), $$quelle$$),
($$duell.w_rangliste$$, $$en-GB$$, $$spiel$$, to_jsonb($$Switch ranking$$::text), $$import$$),
($$duell.w_rangliste$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Ljestvica Skretnice$$::text), $$import$$),
($$duell.w_rang_min$$, $$de-DE$$, $$spiel$$, to_jsonb($$Ab {n} Weiche-Duellen in der Rangliste.$$::text), $$quelle$$),
($$duell.w_rang_min$$, $$en-GB$$, $$spiel$$, to_jsonb($$In the ranking from {n} Switch duels.$$::text), $$import$$),
($$duell.w_rang_min$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Na ljestvici od {n} Skretnica.$$::text), $$import$$)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

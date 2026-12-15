-- Sprint 90-02: Putnik › Moj napredak – nazivi redaka
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($$fahrgast.np_erfolge$$, $$de-DE$$, $$spiel$$, to_jsonb($$Erfolge & Punkte$$::text), $$quelle$$),
($$fahrgast.np_erfolge$$, $$en-GB$$, $$spiel$$, to_jsonb($$Achievements & points$$::text), $$import$$),
($$fahrgast.np_erfolge$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Postignuća i bodovi$$::text), $$import$$),
($$fahrgast.np_dnevnik$$, $$de-DE$$, $$spiel$$, to_jsonb($$Fahrtenbuch$$::text), $$quelle$$),
($$fahrgast.np_dnevnik$$, $$en-GB$$, $$spiel$$, to_jsonb($$Travel log$$::text), $$import$$),
($$fahrgast.np_dnevnik$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Putni dnevnik$$::text), $$import$$)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

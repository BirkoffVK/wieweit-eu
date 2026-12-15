-- 14. 12. 2026: tekst greške Editora – IR i zajedničke liste zaključane nakon objave
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($$admin.ed_fehler_lista_zakljucana$$, $$de-DE$$, $$admin$$, to_jsonb($$Interrail- und gemeinsame Listen sind nach der Veröffentlichung gesperrt: keine neuen Antworten, Häufigkeit unverändert (Name und Aliase dürfen korrigiert werden).$$::text), $$quelle$$),
($$admin.ed_fehler_lista_zakljucana$$, $$en-GB$$, $$admin$$, to_jsonb($$Interrail and shared lists are locked after publication: no new answers, frequency unchanged (name and aliases may be corrected).$$::text), $$import$$),
($$admin.ed_fehler_lista_zakljucana$$, $$hr-HR$$, $$admin$$, to_jsonb($$Interrail i zajedničke liste zaključane su nakon objave: nema novih odgovora, učestalost se ne mijenja (naziv i aliasi smiju se ispraviti).$$::text), $$import$$)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

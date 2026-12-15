-- 14. 12. 2026: tekst greške – novi trajni odgovor samo u nacionalnim pitanjima
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($$admin.app_fehler_samo_nacionalno$$, $$de-DE$$, $$admin$$, to_jsonb($$Neue Antworten (dauerhaft) nur bei nationalen Fragen – bei gemeinsamen und Interrail-Fragen würden große Sprachgruppen die kleinen überstimmen. Bitte „nur heute“ oder Alias wählen.$$::text), $$quelle$$),
($$admin.app_fehler_samo_nacionalno$$, $$en-GB$$, $$admin$$, to_jsonb($$New answers (permanent) only for national questions – in shared and Interrail questions large language groups would outweigh small ones. Please choose “today only” or alias.$$::text), $$import$$),
($$admin.app_fehler_samo_nacionalno$$, $$hr-HR$$, $$admin$$, to_jsonb($$Novi odgovori (trajno) samo u nacionalnim pitanjima – u zajedničkim i Interrail pitanjima velike jezične skupine nadjačale bi male. Izaberi „samo danas“ ili alias.$$::text), $$import$$)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

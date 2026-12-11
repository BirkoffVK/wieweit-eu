-- 20261211100400_sprint79_texte_izbor: tekstovi admina (de/en/hr)
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.start_s_quellen', 'de-DE', 'admin', to_jsonb('Quellen'::text), 'quelle'),
('admin.start_s_quellen', 'en-GB', 'admin', to_jsonb('Sources'::text), 'import'),
('admin.start_s_quellen', 'hr-HR', 'admin', to_jsonb('Izvori'::text), 'import'),
('admin.zk_s_fahrzeug', 'de-DE', 'admin', to_jsonb('Fahrzeug'::text), 'quelle'),
('admin.zk_s_fahrzeug', 'en-GB', 'admin', to_jsonb('Vehicle'::text), 'import'),
('admin.zk_s_fahrzeug', 'hr-HR', 'admin', to_jsonb('Vozilo'::text), 'import'),
('admin.iz_potvrda', 'de-DE', 'admin', to_jsonb('Übersetzung ist korrekt ({sprache}) – weiter'::text), 'quelle'),
('admin.iz_potvrda', 'en-GB', 'admin', to_jsonb('Translation is correct ({sprache}) – continue'::text), 'import'),
('admin.iz_potvrda', 'hr-HR', 'admin', to_jsonb('Prijevod je ispravan ({sprache}) – idemo dalje'::text), 'import'),
('admin.iz_potvrda_h', 'de-DE', 'admin', to_jsonb('Die Übersetzung wurde außerhalb gemacht (z. B. in einer anderen Sitzung). Häkchen = alle Fragen und Antworten in der Sprache der Quelle gelten als geprüft; Häkchen entfernen macht das rückgängig.'::text), 'quelle'),
('admin.iz_potvrda_h', 'en-GB', 'admin', to_jsonb('The translation was done outside (e.g. in another session). Tick = all questions and answers in the source language count as reviewed; untick undoes it.'::text), 'import'),
('admin.iz_potvrda_h', 'hr-HR', 'admin', to_jsonb('Prijevod je napravljen izvana (npr. u drugoj sesiji). Kvačica = sva pitanja i odgovori na jeziku izvora vrijede kao pregledani; skidanje kvačice to poništava.'::text), 'import'),
('admin.iz_potvrda_ok', 'de-DE', 'admin', to_jsonb('Übersetzung bestätigt: {fragen} Fragen, {antworten} Antworten geprüft.'::text), 'quelle'),
('admin.iz_potvrda_ok', 'en-GB', 'admin', to_jsonb('Translation confirmed: {fragen} questions, {antworten} answers reviewed.'::text), 'import'),
('admin.iz_potvrda_ok', 'hr-HR', 'admin', to_jsonb('Prijevod potvrđen: {fragen} pitanja, {antworten} odgovora pregledano.'::text), 'import'),
('admin.iz_potvrda_off', 'de-DE', 'admin', to_jsonb('Bestätigung zurückgenommen: {fragen} Fragen, {antworten} Antworten wieder offen.'::text), 'quelle'),
('admin.iz_potvrda_off', 'en-GB', 'admin', to_jsonb('Confirmation withdrawn: {fragen} questions, {antworten} answers open again.'::text), 'import'),
('admin.iz_potvrda_off', 'hr-HR', 'admin', to_jsonb('Potvrda povučena: {fragen} pitanja, {antworten} odgovora ponovno otvoreno.'::text), 'import'),
('admin.iz_prompt_ovdje', 'de-DE', 'admin', to_jsonb('Oder hier übersetzen bzw. anpassen (Prompt)'::text), 'quelle'),
('admin.iz_prompt_ovdje', 'en-GB', 'admin', to_jsonb('Or translate / adapt here (prompt)'::text), 'import'),
('admin.iz_prompt_ovdje', 'hr-HR', 'admin', to_jsonb('Ili prevedi odnosno prilagodi ovdje (prompt)'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

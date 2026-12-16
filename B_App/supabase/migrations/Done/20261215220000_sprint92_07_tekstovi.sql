-- 92-07 (Sprint 92, 15. 12. 2026): tekstovi admina za generator razlikovnih riječi (Inhalte › Izdanja); de-DE iz web/texte-admin/de-DE.json (build).
insert into public.ui_texte (bereich, schluessel, sprache, wert, qa) values
  ('admin', 'admin.rr_titel', 'hr-HR', to_jsonb('Razlikovne riječi'::text), 'import'),
  ('admin', 'admin.rr_titel', 'en-GB', to_jsonb('Distinctive words'::text), 'import'),
  ('admin', 'admin.rr_hinweis', 'hr-HR', to_jsonb('Riječi koje se kod pitanja pojavljuju samo u jednom odgovoru („Garda“ u „Lago di Garda“). Kad igrač napiše samo tu riječ, igra pita „Meinst du …?“. Nakon svake dopune odgovora generirati ponovo; ručno izmijenjene ostaju.'::text), 'import'),
  ('admin', 'admin.rr_hinweis', 'en-GB', to_jsonb('Words that appear in only one answer of a question (“Garda” in “Lago di Garda”). If a player writes only that word, the game asks “Did you mean …?”. Generate again after every addition of answers; manually edited ones stay.'::text), 'import'),
  ('admin', 'admin.rr_stand', 'hr-HR', to_jsonb('{sprache}: {gen} / {n} generirano, {mit} s riječima, {rucno} ručno'::text), 'import'),
  ('admin', 'admin.rr_stand', 'en-GB', to_jsonb('{sprache}: {gen} / {n} generated, {mit} with words, {rucno} manual'::text), 'import'),
  ('admin', 'admin.rr_knopf', 'hr-HR', to_jsonb('Generiraj'::text), 'import'),
  ('admin', 'admin.rr_knopf', 'en-GB', to_jsonb('Generate'::text), 'import'),
  ('admin', 'admin.rr_laeuft', 'hr-HR', to_jsonb('{sprache}: {fragen} pitanja, {geaendert} promijenjeno …'::text), 'import'),
  ('admin', 'admin.rr_laeuft', 'en-GB', to_jsonb('{sprache}: {fragen} questions, {geaendert} changed …'::text), 'import'),
  ('admin', 'admin.rr_ok', 'hr-HR', to_jsonb('{sprache}: gotovo – {fragen} pitanja, {antworten} odgovora, {geaendert} promijenjeno'::text), 'import'),
  ('admin', 'admin.rr_ok', 'en-GB', to_jsonb('{sprache}: done – {fragen} questions, {antworten} answers, {geaendert} changed'::text), 'import')
on conflict do nothing;

-- Sprint 106-01 (27. 12. 2026): druga greška iza spore funkcije – klasični duel ima 5 pitanja po temi (duel_fragen_tema, 91-03),
-- a tablica odgovora dopuštala je samo položaj 1–3, pa bi duel stao na četvrtom pitanju. Proba u poništenoj transakciji to je pokazala.
alter table public.duell_antworten drop constraint duell_antworten_pos_check;
alter table public.duell_antworten add constraint duell_antworten_pos_check check (pos between 1 and 10);

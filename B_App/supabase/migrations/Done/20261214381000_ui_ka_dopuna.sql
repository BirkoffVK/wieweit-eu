-- ka-GE: jedan ključ (zamjena {eine} nedostajala u prijevodu)
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values ($$bilanz.kandidat_hinweis$$, $$ka-GE$$, $$spiel$$, $$"✋ შუაღამემდე თითო კითხვაზე {eine} პასუხი შესამოწმებლად ({n} კითხვა)."$$::jsonb, $$import$$) on conflict (bereich, schluessel, sprache) do nothing;

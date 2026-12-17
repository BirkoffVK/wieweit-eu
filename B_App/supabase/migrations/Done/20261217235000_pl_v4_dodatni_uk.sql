-- pl-V4: ukrajinski kao dodatni jezik (Ukrajina u IR-V4 od 16. 12. 2026, O13); sadržaj uk već u bazi (167 pitanja, svi odgovori)
update public.zielgruppen set dodatni_jezici = array_append(dodatni_jezici, 'uk') where id = 'pl-V4' and not ('uk' = any(coalesce(dodatni_jezici, '{}')));

-- Sprint 86-03: prekidač animacije pozadine u Putniku
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('fahrgast.animation', 'de-DE', 'spiel', to_jsonb('Animation'::text), 'quelle'),
('fahrgast.animation', 'en-GB', 'spiel', to_jsonb('Animation'::text), 'import'),
('fahrgast.animation', 'hr-HR', 'spiel', to_jsonb('Animacija'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

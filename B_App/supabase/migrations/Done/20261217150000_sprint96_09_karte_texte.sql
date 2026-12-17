-- Sprint 96-09 (Kresimir 17. 12. 2026): pan i zoom na kartama – gumb „početni pogled“ (de / en / hr; ostali jezici: prevedi.py)
begin;
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($q$karte.pogled_reset$q$, 'de-DE', 'spiel', to_jsonb($q$Ausgangsansicht$q$::text), 'quelle'),
($q$karte.pogled_reset$q$, 'en-GB', 'spiel', to_jsonb($q$Reset view$q$::text), 'import'),
($q$karte.pogled_reset$q$, 'hr-HR', 'spiel', to_jsonb($q$Početni pogled$q$::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;
commit;

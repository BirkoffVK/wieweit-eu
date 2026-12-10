-- Sprint 72-10 (8. 12. 2026): admin Odgovori – polje „Razlog kod „Krivo““, a gumb se zove „Netočno“: jedan pojam (kao de „Falsch“ / en „Wrong“).
update public.ui_texte
   set wert = to_jsonb('Razlog kod „Netočno“'::text), qa = 'mensch', veraltet = false, geaendert = now()
 where bereich = 'admin' and schluessel = 'admin.grund_falsch' and sprache = 'hr-HR';

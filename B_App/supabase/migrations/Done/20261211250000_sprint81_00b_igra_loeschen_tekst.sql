-- Sprint 81-00b (Kresimir 11. 12. 2026: „koja je šifra igre“): potvrda brisanja – šifra igre na kraju teksta, odmah iznad polja za upis.
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.ig_lo_frage', 'de-DE', 'admin', to_jsonb('Spiel endgültig löschen? Dabei werden {fahrten} Fahrten von Spielern gelöscht. Das lässt sich nicht rückgängig machen. Zur Bestätigung diesen Code eingeben: {kod}'::text), 'quelle'),
('admin.ig_lo_frage', 'en-GB', 'admin', to_jsonb('Delete the game permanently? This deletes {fahrten} rides of players. This cannot be undone. To confirm, enter this code: {kod}'::text), 'import'),
('admin.ig_lo_frage', 'hr-HR', 'admin', to_jsonb('Trajno obrisati igru? Pritom se briše {fahrten} vožnji igrača. To se ne može poništiti. Za potvrdu upiši ovu šifru: {kod}'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

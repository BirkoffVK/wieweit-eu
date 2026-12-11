-- 20261210423200_sprint79_07_texte: tekstovi admina (de/en/hr)
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.kz_titel', 'de-DE', 'admin', to_jsonb('Heimat der Spieler (Fahrgast)'::text), 'quelle'),
('admin.kz_titel', 'en-GB', 'admin', to_jsonb('Players’ home region (passenger)'::text), 'import'),
('admin.kz_titel', 'hr-HR', 'admin', to_jsonb('Zavičaj igrača (Fahrgast)'::text), 'import'),
('admin.kz_stand', 'de-DE', 'admin', to_jsonb('{n} Orte mit PLZ für {land} – Spieler können ihre Heimat wählen.'::text), 'quelle'),
('admin.kz_stand', 'en-GB', 'admin', to_jsonb('{n} places with postcode for {land} – players can choose their home.'::text), 'import'),
('admin.kz_stand', 'hr-HR', 'admin', to_jsonb('{n} mjesta s poštanskim brojem za {land} – igrači mogu izabrati zavičaj.'::text), 'import'),
('admin.kz_nema', 'de-DE', 'admin', to_jsonb('Für {land} gibt es noch keine Orte – Spieler aus diesem Land finden ihre Heimat nicht.'::text), 'quelle'),
('admin.kz_nema', 'en-GB', 'admin', to_jsonb('No places for {land} yet – players from this country cannot find their home.'::text), 'import'),
('admin.kz_nema', 'hr-HR', 'admin', to_jsonb('Za {land} još nema mjesta – igrači iz te zemlje ne nalaze svoj zavičaj.'::text), 'import'),
('admin.kz_knopf', 'de-DE', 'admin', to_jsonb('Orte aus GeoNames laden'::text), 'quelle'),
('admin.kz_knopf', 'en-GB', 'admin', to_jsonb('Load places from GeoNames'::text), 'import'),
('admin.kz_knopf', 'hr-HR', 'admin', to_jsonb('Učitaj mjesta iz GeoNamesa'::text), 'import'),
('admin.kz_ok', 'de-DE', 'admin', to_jsonb('{orte} Orte in {regionen} Regionen gespeichert.'::text), 'quelle'),
('admin.kz_ok', 'en-GB', 'admin', to_jsonb('{orte} places in {regionen} regions saved.'::text), 'import'),
('admin.kz_ok', 'hr-HR', 'admin', to_jsonb('Spremljeno {orte} mjesta u {regionen} pokrajina.'::text), 'import'),
('admin.kz_h', 'de-DE', 'admin', to_jsonb('Postleitzahlen-Verzeichnis von GeoNames (CC BY 4.0) – nur Orte mit Region, PLZ nur zur Suche. Neu laden ergänzt und aktualisiert, löscht nichts. Wirkt sofort im Spiel (ohne Build).'::text), 'quelle'),
('admin.kz_h', 'en-GB', 'admin', to_jsonb('GeoNames postcode directory (CC BY 4.0) – only places with region, postcode only for search. Reloading adds and updates, deletes nothing. Takes effect in the game immediately (no build).'::text), 'import'),
('admin.kz_h', 'hr-HR', 'admin', to_jsonb('Popis poštanskih brojeva GeoNames (CC BY 4.0) – samo mjesta s pokrajinom, poštanski broj samo za pretragu. Ponovno učitavanje dodaje i osvježava, ništa ne briše. Odmah u igri (bez builda).'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

-- 77-09: tekst greške rute – pravila rute su na karti (kartica Igre i karte)
begin;
update public.ui_texte set wert = to_jsonb('Mit den Streckenregeln dieser Karte findet der Generator nicht genug Strecken – unter „Spiele und Karten“ die Mindest-Luftlinie oder den km-Bereich der Karte verkleinern.'::text), geaendert = now() where bereich = 'admin' and schluessel = 'admin.rt_fehler_regeln_zu_streng' and sprache = 'de-DE';
update public.ui_texte set wert = to_jsonb('The generator cannot find enough routes with this map’s route rules – under “Games and maps”, lower the map’s minimum straight-line distance or km range.'::text), geaendert = now() where bereich = 'admin' and schluessel = 'admin.rt_fehler_regeln_zu_streng' and sprache = 'en-GB';
update public.ui_texte set wert = to_jsonb('Generator po pravilima rute ove karte ne nalazi dovoljno ruta – u kartici „Igre i karte“ smanji najmanju zračnu liniju ili raspon km karte.'::text), geaendert = now() where bereich = 'admin' and schluessel = 'admin.rt_fehler_regeln_zu_streng' and sprache = 'hr-HR';
commit;

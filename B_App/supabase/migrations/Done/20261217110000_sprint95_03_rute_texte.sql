-- Sprint 95-03 (Kresimir 17. 12. 2026): tekstovi admina za dva gumba ruta (Obriši rute / Složi rute) i plan karte.
-- Stare funkcije gumba „Obriši rute bez vožnji“ / „Buduće trase iznova“ (16. 12.) više nitko ne zove.
begin;

drop function if exists public.admin_raspored_rute_zamijeni(text, date, text[]);
drop function if exists public.admin_rute_nekoristene_brisati(text, text[]);
drop function if exists public.admin_rute_bez_voznji(text);
drop function if exists public.admin_raspored_bez_voznji(text);

insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($q$admin.rt_bez_rute$q$, 'de-DE', 'admin', to_jsonb($q$ohne Strecke$q$::text), 'quelle'),
($q$admin.rt_bez_rute$q$, 'en-GB', 'admin', to_jsonb($q$no route$q$::text), 'import'),
($q$admin.rt_bez_rute$q$, 'hr-HR', 'admin', to_jsonb($q$bez rute$q$::text), 'import'),
($q$admin.rt_hinweis_plan$q$, 'de-DE', 'admin', to_jsonb($q$Eine Strecke sind 8 verbundene Bahnhöfe auf einer Karte. Jedes Datum bekommt eine Strecke – gleich für alle Sprachen der Karte. „Strecken löschen“ löscht alle Strecken der Karte (Tage mit Fahrten behalten ihre). „Strecken erzeugen“ legt ab einem Datum für jeden Tag eine neue Strecke an; die Fragen bleiben.$q$::text), 'quelle'),
($q$admin.rt_hinweis_plan$q$, 'en-GB', 'admin', to_jsonb($q$A route is 8 connected stations on a map. Each date gets one route – the same for all languages of the map. “Delete routes” deletes all routes of the map (days with journeys keep theirs). “Generate routes” creates a new route for each day from a date; the questions stay.$q$::text), 'import'),
($q$admin.rt_hinweis_plan$q$, 'hr-HR', 'admin', to_jsonb($q$Ruta je 8 povezanih kolodvora na karti. Svaki datum dobiva jednu rutu – istu za sve jezike karte. „Obriši rute“ briše sve rute karte (dani s vožnjama zadržavaju svoje). „Složi rute“ od datuma slaže novu rutu za svaki dan; pitanja ostaju.$q$::text), 'import'),
($q$admin.rt_plan$q$, 'de-DE', 'admin', to_jsonb($q$Streckenplan$q$::text), 'quelle'),
($q$admin.rt_plan$q$, 'en-GB', 'admin', to_jsonb($q$Route plan$q$::text), 'import'),
($q$admin.rt_plan$q$, 'hr-HR', 'admin', to_jsonb($q$Plan ruta$q$::text), 'import'),
($q$admin.rt_plan_h$q$, 'de-DE', 'admin', to_jsonb($q$ab heute ({heute}): {n} Tage$q$::text), 'quelle'),
($q$admin.rt_plan_h$q$, 'en-GB', 'admin', to_jsonb($q$from today ({heute}): {n} days$q$::text), 'import'),
($q$admin.rt_plan_h$q$, 'hr-HR', 'admin', to_jsonb($q$od danas ({heute}): {n} dana$q$::text), 'import'),
($q$admin.rt_plan_leer$q$, 'de-DE', 'admin', to_jsonb($q$noch leer$q$::text), 'quelle'),
($q$admin.rt_plan_leer$q$, 'en-GB', 'admin', to_jsonb($q$still empty$q$::text), 'import'),
($q$admin.rt_plan_leer$q$, 'hr-HR', 'admin', to_jsonb($q$još prazno$q$::text), 'import'),
($q$admin.rt_loeschen_knopf$q$, 'de-DE', 'admin', to_jsonb($q$Strecken löschen$q$::text), 'quelle'),
($q$admin.rt_loeschen_knopf$q$, 'en-GB', 'admin', to_jsonb($q$Delete routes$q$::text), 'import'),
($q$admin.rt_loeschen_knopf$q$, 'hr-HR', 'admin', to_jsonb($q$Obriši rute$q$::text), 'import'),
($q$admin.rt_loeschen_frage$q$, 'de-DE', 'admin', to_jsonb($q$Alle Strecken der Karte {karta} löschen? Es bleiben nur Strecken von Tagen mit Fahrten. Tage ohne Fahrten haben danach keine Strecke, bis neue erzeugt werden.$q$::text), 'quelle'),
($q$admin.rt_loeschen_frage$q$, 'en-GB', 'admin', to_jsonb($q$Delete all routes of map {karta}? Only routes of days with journeys stay. Days without journeys then have no route until new ones are generated.$q$::text), 'import'),
($q$admin.rt_loeschen_frage$q$, 'hr-HR', 'admin', to_jsonb($q$Obrisati sve rute karte {karta}? Ostaju samo rute dana s vožnjama. Dani bez vožnji zatim nemaju rutu dok se ne slože nove.$q$::text), 'import'),
($q$admin.rt_loeschen_ok$q$, 'de-DE', 'admin', to_jsonb($q${rute} Strecken gelöscht, {dana} Tage ohne Strecke.$q$::text), 'quelle'),
($q$admin.rt_loeschen_ok$q$, 'en-GB', 'admin', to_jsonb($q${rute} routes deleted, {dana} days without a route.$q$::text), 'import'),
($q$admin.rt_loeschen_ok$q$, 'hr-HR', 'admin', to_jsonb($q${rute} ruta obrisano, {dana} dana bez rute.$q$::text), 'import'),
($q$admin.rt_od$q$, 'de-DE', 'admin', to_jsonb($q$Ab Datum$q$::text), 'quelle'),
($q$admin.rt_od$q$, 'en-GB', 'admin', to_jsonb($q$From date$q$::text), 'import'),
($q$admin.rt_od$q$, 'hr-HR', 'admin', to_jsonb($q$Od datuma$q$::text), 'import'),
($q$admin.rt_dana$q$, 'de-DE', 'admin', to_jsonb($q$Tage$q$::text), 'quelle'),
($q$admin.rt_dana$q$, 'en-GB', 'admin', to_jsonb($q$Days$q$::text), 'import'),
($q$admin.rt_dana$q$, 'hr-HR', 'admin', to_jsonb($q$Broj dana$q$::text), 'import'),
($q$admin.rt_pregazi$q$, 'de-DE', 'admin', to_jsonb($q$Tage ohne Fahrten überschreiben$q$::text), 'quelle'),
($q$admin.rt_pregazi$q$, 'en-GB', 'admin', to_jsonb($q$Overwrite days without journeys$q$::text), 'import'),
($q$admin.rt_pregazi$q$, 'hr-HR', 'admin', to_jsonb($q$Pregazi dane bez vožnji$q$::text), 'import'),
($q$admin.rt_pregazi_tipp$q$, 'de-DE', 'admin', to_jsonb($q$Ohne Haken bekommen nur Daten ohne Strecke eine neue. Mit Haken bekommen auch Daten mit Strecke eine neue, wenn an dem Tag noch niemand gefahren ist. Tage mit Fahrten bleiben immer.$q$::text), 'quelle'),
($q$admin.rt_pregazi_tipp$q$, 'en-GB', 'admin', to_jsonb($q$Unticked, only dates without a route get a new one. Ticked, dates with a route also get a new one if nobody has played that day yet. Days with journeys always stay.$q$::text), 'import'),
($q$admin.rt_pregazi_tipp$q$, 'hr-HR', 'admin', to_jsonb($q$Bez kvačice novu rutu dobivaju samo datumi bez rute. S kvačicom novu dobivaju i datumi s rutom, ako taj dan još nitko nije vozio. Dani s vožnjama uvijek ostaju.$q$::text), 'import'),
($q$admin.rt_erzeugen_laeuft$q$, 'de-DE', 'admin', to_jsonb($q$Strecken: {n} / {von} Tage …$q$::text), 'quelle'),
($q$admin.rt_erzeugen_laeuft$q$, 'en-GB', 'admin', to_jsonb($q$Routes: {n} / {von} days …$q$::text), 'import'),
($q$admin.rt_erzeugen_laeuft$q$, 'hr-HR', 'admin', to_jsonb($q$Rute: {n} / {von} dana …$q$::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

commit;

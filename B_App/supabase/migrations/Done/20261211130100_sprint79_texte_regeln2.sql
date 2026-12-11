-- 20261211130100_sprint79_texte_regeln2: tekstovi admina (de/en/hr)
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.rg_alle', 'de-DE', 'admin', to_jsonb('Regeln für alle Spiele'::text), 'quelle'),
('admin.rg_alle', 'en-GB', 'admin', to_jsonb('Rules for all games'::text), 'import'),
('admin.rg_alle', 'hr-HR', 'admin', to_jsonb('Pravila za sve igre'::text), 'import'),
('admin.rg_alle_h', 'de-DE', 'admin', to_jsonb('Ein Regelsatz für alle Spiele (Zeit, Wertung, Radar, Seltenheit, Fahrzeuge). Je Karte unterschiedlich sind nur die Entfernungen für den Streckengenerator – Assistent „Neue Karte“ › Streckenregeln oder Spiele und Karten.'::text), 'quelle'),
('admin.rg_alle_h', 'en-GB', 'admin', to_jsonb('One rule set for all games (time, scoring, radar, rarity, vehicles). Only the distances for the route generator differ per map – “New map” wizard › Route rules or Games and maps.'::text), 'import'),
('admin.rg_alle_h', 'hr-HR', 'admin', to_jsonb('Jedan skup pravila za sve igre (vrijeme, bodovanje, radar, rijetkost, vozila). Po karti se razlikuju samo udaljenosti za generator ruta – čarobnjak „Nova karta“ › Pravila rute ili Igre i karte.'::text), 'import'),
('admin.rg_tipp', 'de-DE', 'admin', to_jsonb('Zeit, Wertung, Radar, Seltenheit und Fahrzeuge – ein Satz für alle Spiele, aus der Datenbank. Die Wertung gilt ab der nächsten Fahrt.'::text), 'quelle'),
('admin.rg_tipp', 'en-GB', 'admin', to_jsonb('Time, scoring, radar, rarity and vehicles – one set for all games, from the database. Scoring applies from the next ride.'::text), 'import'),
('admin.rg_tipp', 'hr-HR', 'admin', to_jsonb('Vrijeme, bodovanje, radar, rijetkost i vozila – jedan skup za sve igre, iz baze. Bodovanje vrijedi od sljedeće vožnje.'::text), 'import'),
('admin.start_pr_zajednicka', 'de-DE', 'admin', to_jsonb('Die Regeln (Zeit, Wertung, Radar, Fahrzeuge) gelten gemeinsam für alle Spiele – hier nichts zu tun. Je Karte nur die Entfernungen für den Streckengenerator (Schritt 2 › Streckenregeln).'::text), 'quelle'),
('admin.start_pr_zajednicka', 'en-GB', 'admin', to_jsonb('The rules (time, scoring, radar, vehicles) apply to all games together – nothing to do here. Per map only the distances for the route generator (step 2 › route rules).'::text), 'import'),
('admin.start_pr_zajednicka', 'hr-HR', 'admin', to_jsonb('Pravila (vrijeme, bodovanje, radar, vozila) zajednička su za sve igre – ovdje nema posla. Po karti samo udaljenosti za generator ruta (korak 2 › pravila rute).'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

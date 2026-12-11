-- 20261211100200_sprint79_texte_zona: tekstovi admina (de/en/hr)
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.ka_fehler_zona_ungueltig', 'de-DE', 'admin', to_jsonb('Unbekannte Zeitzone – bitte aus der Liste wählen.'::text), 'quelle'),
('admin.ka_fehler_zona_ungueltig', 'en-GB', 'admin', to_jsonb('Unknown time zone – please choose from the list.'::text), 'import'),
('admin.ka_fehler_zona_ungueltig', 'hr-HR', 'admin', to_jsonb('Nepoznata vremenska zona – izaberi s popisa.'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

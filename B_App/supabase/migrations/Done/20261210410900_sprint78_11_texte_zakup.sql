-- 78-11: tekstovi čarobnjaka Novi zakup partnera (Č9)
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.zk_tab', 'de-DE', 'admin', to_jsonb('Neue Buchung'::text), 'quelle'),
('admin.zk_tab', 'en-GB', 'admin', to_jsonb('New booking'::text), 'import'),
('admin.zk_tab', 'hr-HR', 'admin', to_jsonb('Novi zakup'::text), 'import'),
('admin.zk_titel', 'de-DE', 'admin', to_jsonb('Neue Partner-Buchung'::text), 'quelle'),
('admin.zk_titel', 'en-GB', 'admin', to_jsonb('New partner booking'::text), 'import'),
('admin.zk_titel', 'hr-HR', 'admin', to_jsonb('Novi zakup partnera'::text), 'import'),
('admin.zk_tipp', 'de-DE', 'admin', to_jsonb('Spiel, Fahrzeug, freie Wochen, Partner mit Logo, Preis/TKP/Garantie, Übersicht, speichern. Die Datenbank verhindert Überschneidungen; nichts wird gelöscht.'::text), 'quelle'),
('admin.zk_tipp', 'en-GB', 'admin', to_jsonb('Game, vehicle, free weeks, partner with logo, price/CPM/guarantee, overview, save. The database prevents overlaps; nothing is deleted.'::text), 'import'),
('admin.zk_tipp', 'hr-HR', 'admin', to_jsonb('Igra, vozilo, slobodni tjedni, partner s logom, cijena/TKP/garancija, pregled, spremanje. Baza sprječava preklapanja; ništa se ne briše.'::text), 'import'),
('admin.zk_wochen_h', 'de-DE', 'admin', to_jsonb('Erste Woche wählen (✕ = belegt), dann Anzahl der Wochen.'::text), 'quelle'),
('admin.zk_wochen_h', 'en-GB', 'admin', to_jsonb('Choose the first week (✕ = booked), then the number of weeks.'::text), 'import'),
('admin.zk_wochen_h', 'hr-HR', 'admin', to_jsonb('Izaberi prvi tjedan (✕ = zauzeto), zatim broj tjedana.'::text), 'import'),
('admin.zk_belegt', 'de-DE', 'admin', to_jsonb('belegt: {name}'::text), 'quelle'),
('admin.zk_belegt', 'en-GB', 'admin', to_jsonb('booked: {name}'::text), 'import'),
('admin.zk_belegt', 'hr-HR', 'admin', to_jsonb('zauzeto: {name}'::text), 'import'),
('admin.zk_nicht_frei', 'de-DE', 'admin', to_jsonb('Nicht alle gewählten Wochen sind frei.'::text), 'quelle'),
('admin.zk_nicht_frei', 'en-GB', 'admin', to_jsonb('Not all selected weeks are free.'::text), 'import'),
('admin.zk_nicht_frei', 'hr-HR', 'admin', to_jsonb('Nisu svi izabrani tjedni slobodni.'::text), 'import')
on conflict do nothing;

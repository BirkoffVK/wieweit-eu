-- 78-01: tekstovi admina za postavke e-poruke o odgovorima (područje „betrieb“)
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.es_bereich_betrieb', 'de-DE', 'admin', to_jsonb('Betrieb – E-Mail an den Admin'::text), 'quelle'),
('admin.es_h_mail_antworten_schwelle', 'de-DE', 'admin', to_jsonb('E-Mail zu offenen Antworten erst ab so vielen (0 = nie); höchstens eine pro Tag'::text), 'quelle'),
('admin.es_h_mail_antworten_zeit', 'de-DE', 'admin', to_jsonb('Uhrzeit (Europe/Berlin), ab der die E-Mail gesendet werden darf'::text), 'quelle'),
('admin.es_bereich_betrieb', 'en-GB', 'admin', to_jsonb('Operations – e-mail to the admin'::text), 'import'),
('admin.es_h_mail_antworten_schwelle', 'en-GB', 'admin', to_jsonb('E-mail about open answers only from this many (0 = never); at most one per day'::text), 'import'),
('admin.es_h_mail_antworten_zeit', 'en-GB', 'admin', to_jsonb('Time (Europe/Berlin) from which the e-mail may be sent'::text), 'import'),
('admin.es_bereich_betrieb', 'hr-HR', 'admin', to_jsonb('Rad – e-pošta adminu'::text), 'import'),
('admin.es_h_mail_antworten_schwelle', 'hr-HR', 'admin', to_jsonb('E-pošta o otvorenim odgovorima tek od ovoliko (0 = nikad); najviše jedna dnevno'::text), 'import'),
('admin.es_h_mail_antworten_zeit', 'hr-HR', 'admin', to_jsonb('Vrijeme (Europe/Berlin) od kojega se e-pošta smije poslati'::text), 'import')
on conflict do nothing;

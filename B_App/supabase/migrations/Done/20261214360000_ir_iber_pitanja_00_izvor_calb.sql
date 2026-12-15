-- 14. 12.: IR Iberija i Benelux dobivaju katalonski i luksemburški
update public.zielgruppen set dodatni_jezici = array['pt', 'en', 'ca'] where id = 'es-IBER';
update public.zielgruppen set dodatni_jezici = array['fr', 'de', 'lb'] where id = 'nl-BENELUX';

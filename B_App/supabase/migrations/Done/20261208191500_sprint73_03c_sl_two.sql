-- Sprint 73-03 (dopuna): slovenski dvojina konto.nicht_offiziell.two bez muškog roda (73-03b je spojio one/few/other, two je ostao star)
update public.ui_texte set wert = wert || jsonb_build_object('two', '{n} vožnji sta zdaj označeni kot „neuradni“, ker je bila isti dan že opravljena prejšnja vožnja.'), qa = 'ki', veraltet = false, geaendert = now()
 where bereich = 'spiel' and sprache = 'sl-SI' and schluessel = 'konto.nicht_offiziell';

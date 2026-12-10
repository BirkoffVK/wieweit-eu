-- Sprint 73-02c (dopuna, 8. 12. 2026): prijevod 8 ključeva postotka (% trase po km) za sve ostale jezike sučelja igre
-- (32 jezika + ⓘ za es-MX i sr-ME). Prijevodi: qa = 'ki', veraltet = false. Zrcalo web/texte/*.json usklađeno.
begin;

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'bg-BG', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Такава част от днешното трасе е измината – измерено в км.'),
    ('bilanz.proz_oznaka', 'от трасето изминато'),
    ('bilanz.erobert', '{proz} от трасето'),
    ('teilen.erobert', '🗺️ {proz} от трасето'),
    ('klient.erobert', '{proz} от трасето'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} от трасето'),
    ('regeln.r3', 'Всяко поле по маршрута ти е твое. Брои се колко от трасето изминаваш – в км.'),
    ('stat.schnitt_tag', 'Ø трасе на ден')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'cs-CZ', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Taková část dnešní trasy je ujetá – měřeno v km.'),
    ('bilanz.proz_oznaka', 'trasy ujeto'),
    ('bilanz.erobert', '{proz} trasy'),
    ('teilen.erobert', '🗺️ {proz} trasy'),
    ('klient.erobert', '{proz} trasy'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} trasy'),
    ('regeln.r3', 'Každé políčko na tvé trase je tvoje. Hodnotí se, kolik trasy ujedeš – v km.'),
    ('stat.schnitt_tag', 'Ø trasy za den')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'da-DK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Så meget af dagens strækning har du klaret – målt i km.'),
    ('bilanz.proz_oznaka', 'af strækningen klaret'),
    ('bilanz.erobert', '{proz} af strækningen'),
    ('teilen.erobert', '🗺️ {proz} af strækningen'),
    ('klient.erobert', '{proz} af strækningen'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} af strækningen'),
    ('regeln.r3', 'Hvert felt på din strækning er dit. Det tæller, hvor meget af strækningen du klarer – i km.'),
    ('stat.schnitt_tag', 'Ø strækning pr. dag')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'el-GR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Τόσο μέρος της σημερινής διαδρομής κάλυψες – μετρημένο σε km.'),
    ('bilanz.proz_oznaka', 'της διαδρομής καλύφθηκε'),
    ('bilanz.erobert', '{proz} της διαδρομής'),
    ('teilen.erobert', '🗺️ {proz} της διαδρομής'),
    ('klient.erobert', '{proz} της διαδρομής'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} της διαδρομής'),
    ('regeln.r3', 'Κάθε τετράγωνο στη διαδρομή σου είναι δικό σου. Μετράει πόσο από τη διαδρομή καλύπτεις – σε km.'),
    ('stat.schnitt_tag', 'Ø διαδρομής ανά ημέρα')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'es-ES', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'La parte del trayecto de hoy que has recorrido, medida en km.'),
    ('bilanz.proz_oznaka', 'del trayecto recorrido'),
    ('bilanz.erobert', '{proz} del trayecto'),
    ('teilen.erobert', '🗺️ {proz} del trayecto'),
    ('klient.erobert', '{proz} del trayecto'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} del trayecto'),
    ('regeln.r3', 'Cada casilla de tu ruta es tuya. Cuenta cuánto del trayecto recorres, en km.'),
    ('stat.schnitt_tag', 'Ø trayecto por día')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'et-EE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Nii suure osa tänasest teekonnast oled läbinud – mõõdetuna km-des.'),
    ('bilanz.proz_oznaka', 'teekonnast läbitud'),
    ('bilanz.erobert', '{proz} teekonnast'),
    ('teilen.erobert', '🗺️ {proz} teekonnast'),
    ('klient.erobert', '{proz} teekonnast'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} teekonnast'),
    ('regeln.r3', 'Iga ruut sinu teekonnal kuulub sulle. Arvesse läheb, kui suure osa teekonnast läbid – km-des.'),
    ('stat.schnitt_tag', 'Ø teekonda päevas')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'fi-FI', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Näin suuren osan tämän päivän reitistä kuljit – kilometreinä.'),
    ('bilanz.proz_oznaka', 'reitistä kuljettu'),
    ('bilanz.erobert', '{proz} reitistä'),
    ('teilen.erobert', '🗺️ {proz} reitistä'),
    ('klient.erobert', '{proz} reitistä'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} reitistä'),
    ('regeln.r3', 'Jokainen ruutu reitilläsi on sinun. Pisteet tulevat siitä, kuinka suuren osan reitistä kuljet – kilometreinä.'),
    ('stat.schnitt_tag', 'Ø reittiä päivässä')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'fr-FR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'La part du trajet du jour que tu as parcourue, mesurée en km.'),
    ('bilanz.proz_oznaka', 'du trajet parcouru'),
    ('bilanz.erobert', '{proz} du trajet'),
    ('teilen.erobert', '🗺️ {proz} du trajet'),
    ('klient.erobert', '{proz} du trajet'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} du trajet'),
    ('regeln.r3', 'Chaque case de ton parcours t''appartient. C''est la part du trajet parcourue qui compte, en km.'),
    ('stat.schnitt_tag', 'Ø trajet par jour')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'ga-IE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'An méid de bhealach an lae inniu atá curtha díot agat – tomhaiste i km.'),
    ('bilanz.proz_oznaka', 'den bhealach curtha díot'),
    ('bilanz.erobert', '{proz} den bhealach'),
    ('teilen.erobert', '🗺️ {proz} den bhealach'),
    ('klient.erobert', '{proz} den bhealach'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} den bhealach'),
    ('regeln.r3', 'Is leatsa gach cearnóg ar do bhealach. Is é an méid den bhealach a chuireann tú díot a áirítear – i km.'),
    ('stat.schnitt_tag', 'Ø bealach in aghaidh an lae')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'hu-HU', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'A mai útvonal ekkora részét tetted meg – km-ben mérve.'),
    ('bilanz.proz_oznaka', 'az útvonalból megtéve'),
    ('bilanz.erobert', '{proz} az útvonalból'),
    ('teilen.erobert', '🗺️ {proz} az útvonalból'),
    ('klient.erobert', '{proz} az útvonalból'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} az útvonalból'),
    ('regeln.r3', 'Az útvonalad minden mezője a tiéd. Az számít, mekkora részét teszed meg az útvonalnak – km-ben.'),
    ('stat.schnitt_tag', 'Ø útvonal naponta')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'is-IS', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Svona stóran hluta af leið dagsins hefur þú farið – mælt í km.'),
    ('bilanz.proz_oznaka', 'af leiðinni farið'),
    ('bilanz.erobert', '{proz} af leiðinni'),
    ('teilen.erobert', '🗺️ {proz} af leiðinni'),
    ('klient.erobert', '{proz} af leiðinni'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} af leiðinni'),
    ('regeln.r3', 'Hver reitur á leiðinni þinni er þinn. Það sem gildir er hversu stóran hluta leiðarinnar þú ferð – í km.'),
    ('stat.schnitt_tag', 'Ø leið á dag')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'it-IT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'La parte del percorso di oggi che hai coperto, misurata in km.'),
    ('bilanz.proz_oznaka', 'del percorso coperto'),
    ('bilanz.erobert', '{proz} del percorso'),
    ('teilen.erobert', '🗺️ {proz} del percorso'),
    ('klient.erobert', '{proz} del percorso'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} del percorso'),
    ('regeln.r3', 'Ogni casella sul tuo percorso è tua. Conta quanta parte del percorso copri, in km.'),
    ('stat.schnitt_tag', 'Ø percorso al giorno')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'la-VA', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Tantam partem itineris hodierni confecisti – in chiliometris.'),
    ('bilanz.proz_oznaka', 'itineris confectum'),
    ('bilanz.erobert', '{proz} itineris'),
    ('teilen.erobert', '🗺️ {proz} itineris'),
    ('klient.erobert', '{proz} itineris'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} itineris'),
    ('regeln.r3', 'Quisque ager in itinere tuo tuus est. Aestimatur quantum itineris conficias – in chiliometris.'),
    ('stat.schnitt_tag', 'Ø itineris in singulos dies')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'lt-LT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Tokia šiandienos maršruto dalis įveikta – matuojant km.'),
    ('bilanz.proz_oznaka', 'maršruto įveikta'),
    ('bilanz.erobert', '{proz} maršruto'),
    ('teilen.erobert', '🗺️ {proz} maršruto'),
    ('klient.erobert', '{proz} maršruto'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} maršruto'),
    ('regeln.r3', 'Kiekvienas langelis tavo maršrute priklauso tau. Vertinama, kiek maršruto įveiki – km.'),
    ('stat.schnitt_tag', 'Ø maršruto per dieną')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'lv-LV', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Tik liela daļa no šodienas maršruta ir veikta – mērot km.'),
    ('bilanz.proz_oznaka', 'no maršruta veikts'),
    ('bilanz.erobert', '{proz} no maršruta'),
    ('teilen.erobert', '🗺️ {proz} no maršruta'),
    ('klient.erobert', '{proz} no maršruta'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} no maršruta'),
    ('regeln.r3', 'Katrs lauciņš tavā maršrutā pieder tev. Vērtē, cik lielu maršruta daļu tu veic – km.'),
    ('stat.schnitt_tag', 'Ø maršruta dienā')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'mk-MK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Толкав дел од денешната траса е поминат – мерено во км.'),
    ('bilanz.proz_oznaka', 'од трасата поминато'),
    ('bilanz.erobert', '{proz} од трасата'),
    ('teilen.erobert', '🗺️ {proz} од трасата'),
    ('klient.erobert', '{proz} од трасата'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} од трасата'),
    ('regeln.r3', 'Секое поле на твојата траса е твое. Се брои колку од трасата поминуваш – во км.'),
    ('stat.schnitt_tag', 'Ø траса по ден')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'mt-MT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Is-sehem tar-rotta tal-lum li għamilt – imkejjel f''km.'),
    ('bilanz.proz_oznaka', 'tar-rotta magħmula'),
    ('bilanz.erobert', '{proz} tar-rotta'),
    ('teilen.erobert', '🗺️ {proz} tar-rotta'),
    ('klient.erobert', '{proz} tar-rotta'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} tar-rotta'),
    ('regeln.r3', 'Kull kaxxa fuq ir-rotta tiegħek hija tiegħek. Jgħodd kemm tagħmel mir-rotta – f''km.'),
    ('stat.schnitt_tag', 'Ø rotta kuljum')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'nb-NO', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Så mye av dagens strekning har du klart – målt i km.'),
    ('bilanz.proz_oznaka', 'av strekningen klart'),
    ('bilanz.erobert', '{proz} av strekningen'),
    ('teilen.erobert', '🗺️ {proz} av strekningen'),
    ('klient.erobert', '{proz} av strekningen'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} av strekningen'),
    ('regeln.r3', 'Hver rute på strekningen din er din. Det som teller, er hvor mye av strekningen du klarer – i km.'),
    ('stat.schnitt_tag', 'Ø strekning per dag')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'nl-NL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Zoveel van het traject van vandaag heb je afgelegd – gemeten in km.'),
    ('bilanz.proz_oznaka', 'van het traject afgelegd'),
    ('bilanz.erobert', '{proz} van het traject'),
    ('teilen.erobert', '🗺️ {proz} van het traject'),
    ('klient.erobert', '{proz} van het traject'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} van het traject'),
    ('regeln.r3', 'Elk vakje op je route is van jou. Het telt hoeveel van het traject je aflegt – in km.'),
    ('stat.schnitt_tag', 'Ø traject per dag')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pl-PL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Taka część dzisiejszej trasy została przejechana – mierzona w km.'),
    ('bilanz.proz_oznaka', 'trasy przejechano'),
    ('bilanz.erobert', '{proz} trasy'),
    ('teilen.erobert', '🗺️ {proz} trasy'),
    ('klient.erobert', '{proz} trasy'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} trasy'),
    ('regeln.r3', 'Każde pole na twojej trasie należy do ciebie. Liczy się, ile trasy przejedziesz – w km.'),
    ('stat.schnitt_tag', 'Ø trasy dziennie')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pt-BR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'A parte do trajeto de hoje que você percorreu, medida em km.'),
    ('bilanz.proz_oznaka', 'do trajeto percorrido'),
    ('bilanz.erobert', '{proz} do trajeto'),
    ('teilen.erobert', '🗺️ {proz} do trajeto'),
    ('klient.erobert', '{proz} do trajeto'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} do trajeto'),
    ('regeln.r3', 'Cada casa no seu trajeto é sua. O que conta é quanto do trajeto você percorre, em km.'),
    ('stat.schnitt_tag', 'Ø trajeto por dia')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pt-PT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'A parte do percurso de hoje que percorreste, medida em km.'),
    ('bilanz.proz_oznaka', 'do percurso feito'),
    ('bilanz.erobert', '{proz} do percurso'),
    ('teilen.erobert', '🗺️ {proz} do percurso'),
    ('klient.erobert', '{proz} do percurso'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} do percurso'),
    ('regeln.r3', 'Cada casa no teu percurso é tua. Conta quanto do percurso fazes, em km.'),
    ('stat.schnitt_tag', 'Ø percurso por dia')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'ro-RO', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Atât din traseul de azi ai parcurs – măsurat în km.'),
    ('bilanz.proz_oznaka', 'din traseu parcurs'),
    ('bilanz.erobert', '{proz} din traseu'),
    ('teilen.erobert', '🗺️ {proz} din traseu'),
    ('klient.erobert', '{proz} din traseu'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} din traseu'),
    ('regeln.r3', 'Fiecare căsuță de pe traseul tău e a ta. Contează cât din traseu parcurgi – în km.'),
    ('stat.schnitt_tag', 'Ø traseu pe zi')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sk-SK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Taká časť dnešnej trasy je prejdená – merané v km.'),
    ('bilanz.proz_oznaka', 'z trasy prejdené'),
    ('bilanz.erobert', '{proz} trasy'),
    ('teilen.erobert', '🗺️ {proz} trasy'),
    ('klient.erobert', '{proz} trasy'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} trasy'),
    ('regeln.r3', 'Každé políčko na tvojej trase je tvoje. Hodnotí sa, koľko trasy prejdeš – v km.'),
    ('stat.schnitt_tag', 'Ø trasy za deň')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sl-SI', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Tolikšen del današnje proge je prevožen – merjeno v km.'),
    ('bilanz.proz_oznaka', 'proge prevoženo'),
    ('bilanz.erobert', '{proz} proge'),
    ('teilen.erobert', '🗺️ {proz} proge'),
    ('klient.erobert', '{proz} proge'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} proge'),
    ('regeln.r3', 'Vsako polje na tvoji progi je tvoje. Šteje, koliko proge prevoziš – v km.'),
    ('stat.schnitt_tag', 'Ø proge na dan')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sq-AL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Kaq nga rruga e sotme është përshkuar – e matur në km.'),
    ('bilanz.proz_oznaka', 'e rrugës e përshkuar'),
    ('bilanz.erobert', '{proz} e rrugës'),
    ('teilen.erobert', '🗺️ {proz} e rrugës'),
    ('klient.erobert', '{proz} e rrugës'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} e rrugës'),
    ('regeln.r3', 'Çdo kuti në rrugën tënde është e jotja. Llogaritet sa nga rruga përshkon – në km.'),
    ('stat.schnitt_tag', 'Ø rrugë në ditë')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sr-RS', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Koliki je deo današnje trase pređen – mereno u km.'),
    ('bilanz.proz_oznaka', 'trase pređeno'),
    ('bilanz.erobert', '{proz} trase'),
    ('teilen.erobert', '🗺️ {proz} trase'),
    ('klient.erobert', '{proz} trase'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} trase'),
    ('regeln.r3', 'Svako polje na tvojoj trasi pripada tebi. Boduje se koliko trase pređeš – u km.'),
    ('stat.schnitt_tag', 'Ø trase po danu')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sv-SE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Så stor del av dagens sträcka har du klarat – mätt i km.'),
    ('bilanz.proz_oznaka', 'av sträckan klarat'),
    ('bilanz.erobert', '{proz} av sträckan'),
    ('teilen.erobert', '🗺️ {proz} av sträckan'),
    ('klient.erobert', '{proz} av sträckan'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} av sträckan'),
    ('regeln.r3', 'Varje ruta på din sträcka blir din. Det som räknas är hur mycket av sträckan du klarar – i km.'),
    ('stat.schnitt_tag', 'Ø sträcka per dag')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'tr-TR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Bugünkü güzergâhın ne kadarını katettiğin – km olarak.'),
    ('bilanz.proz_oznaka', 'güzergâhın katedildi'),
    ('bilanz.erobert', 'güzergâhın {proz}'),
    ('teilen.erobert', '🗺️ güzergâhın {proz}'),
    ('klient.erobert', 'güzergâhın {proz}'),
    ('fahrtenbuch.der_moeglichen_flaeche', 'güzergâhın {proz}'),
    ('regeln.r3', 'Rotandaki her kare senindir. Puanı, güzergâhın ne kadarını katettiğin belirler – km olarak.'),
    ('stat.schnitt_tag', 'Ø günlük güzergâh')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'uk-UA', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Таку частину сьогоднішнього маршруту пройдено – у км.'),
    ('bilanz.proz_oznaka', 'маршруту пройдено'),
    ('bilanz.erobert', '{proz} маршруту'),
    ('teilen.erobert', '🗺️ {proz} маршруту'),
    ('klient.erobert', '{proz} маршруту'),
    ('fahrtenbuch.der_moeglichen_flaeche', '{proz} маршруту'),
    ('regeln.r3', 'Кожна клітинка на твоєму маршруті – твоя. Рахується, скільки маршруту ти проходиш – у км.'),
    ('stat.schnitt_tag', 'Ø маршруту за день')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'es-MX', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'La parte del trayecto de hoy que recorriste, medida en km.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sr-ME', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.prozent', 'Koliki je dio današnje trase pređen – mjereno u km.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

commit;

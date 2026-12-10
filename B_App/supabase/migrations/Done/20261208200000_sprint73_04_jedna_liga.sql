-- Sprint 73-04 (8. 12. 2026): jedna liga – bez „Bundesliga“ / „Regio-Liga“ i „Tagesdreieck“ / „dnevni trokut“ u igri i na
-- stranicama Reisen / Bahnhof (odluka Kresimira 8. 12.); „Jetzt spielen“ → „Zur heutigen Fahrt“ (statične stranice); novi natpisi
-- Steckbriefa (bahnhof.einwohner_label, bahnhof.hoehe_label). Svi jezici sučelja igre; zrcalo web/texte/*.json usklađeno.
begin;

-- 1) u svakom jeziku ukloniti dio s ligama (opis igre, uvod popisa kolodvora)
update public.ui_texte set wert = to_jsonb(regexp_replace(wert #>> '{}', '\s*[–:]\s*Bundesliga[^.]*\.', '.')), veraltet = false, geaendert = now()
 where bereich = 'spiel' and schluessel = 'meta.beschreibung' and jsonb_typeof(wert) = 'string';
update public.ui_texte set wert = to_jsonb(regexp_replace(wert #>> '{}', '\s*B\s*=\s*Bundesliga.*$', '')), veraltet = false, geaendert = now()
 where bereich = 'spiel' and schluessel = 'bahnhof.liste_intro' and jsonb_typeof(wert) = 'string';

-- 2) njemački izvor (uklj. nove ključeve)

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'de-DE', to_jsonb(v.w), 'quelle', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · heute auf der Strecke des Tages.'),
    ('bahnhof.mal_im_dreieck', '× auf der Strecke des Tages'),
    ('bahnhof.im_dreieck', 'Auf der Strecke des Tages'),
    ('bahnhof.noch_nicht_im_dreieck', 'Dieser Bahnhof war noch nicht auf der Strecke des Tages – sobald es so weit ist, erscheint der Tag hier.'),
    ('bahnhof.n_mal_dreieck', '{n}× auf der Strecke'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Heute auf der Strecke des Tages'),
    ('bahnhof.liste_beschreibung', 'Alle Bahnhöfe von WieWeit? nach Bundesländern – mit Geschichten, Statistik aus dem Spiel und den Tagen auf der Strecke des Tages.'),
    ('worker.bahnhoefe_alle', 'Alle {n} Bahnhöfe von WieWeit? – mit Geschichten, Statistik und den Tagen auf der Strecke des Tages.'),
    ('worker.reisen_beschreibung', 'Alle Tage von WieWeit?: die Strecke des Tages, die Fragen und die häufigsten Antworten jedes Tages.'),
    ('server.von_nach_falsch', 'Von/Nach gehören nicht zur Strecke des Tages'),
    ('worker.jetzt_spielen', 'Zur heutigen Fahrt'),
    ('spiel.zur_bundesliga', 'Zum Spiel'),
    ('tipp.liga_zusammen', 'Alle Felder, die ihr an diesem Tag zusammen erobert habt – als Anteil der ganzen Karte.'),
    ('liga.wahl_aria', 'Liga wählen'),
    ('ligen.spiel_auswahl', 'Liga dieses Tages'),
    ('ligen.spiel_auswahl_statistik', 'Statistik je Liga'),
    ('bahnhof.einwohner_label', 'Einwohner'),
    ('bahnhof.hoehe_label', 'Höhe'),
    ('worker.heute_spielen', 'Zur heutigen Fahrt')
  ) as v(k, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = t.qa, veraltet = false, geaendert = now();

-- 3) prijevodi

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'hr-HR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · danas na ruti dana.'),
    ('bahnhof.mal_im_dreieck', '× na ruti dana'),
    ('bahnhof.im_dreieck', 'Na ruti dana'),
    ('bahnhof.noch_nicht_im_dreieck', 'Ovaj kolodvor još nije bio na ruti dana – kad dođe na red, dan će se pojaviti ovdje.'),
    ('bahnhof.n_mal_dreieck', '{n}× na ruti'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Danas na ruti dana'),
    ('bahnhof.liste_beschreibung', 'Svi kolodvori igre WieWeit? po saveznim zemljama – s pričama, statistikom iz igre i danima na ruti dana.'),
    ('worker.bahnhoefe_alle', 'Svih {n} kolodvora igre WieWeit? – s pričama, statistikom i danima na ruti dana.'),
    ('worker.reisen_beschreibung', 'Svi dani igre WieWeit?: ruta dana, pitanja i najčešći odgovori svakog dana.'),
    ('server.von_nach_falsch', 'Polazište/odredište ne pripadaju ruti dana'),
    ('worker.jetzt_spielen', 'Na današnju vožnju'),
    ('spiel.zur_bundesliga', 'Na igru'),
    ('tipp.liga_zusammen', 'Sva polja koja ste tog dana zajedno osvojili – kao udio cijele karte.'),
    ('liga.wahl_aria', 'Odaberi ligu'),
    ('ligen.spiel_auswahl', 'Liga ovog dana'),
    ('ligen.spiel_auswahl_statistik', 'Statistika po ligi'),
    ('bahnhof.einwohner_label', 'Stanovnika'),
    ('bahnhof.hoehe_label', 'Nadmorska visina'),
    ('worker.heute_spielen', 'Na današnju vožnju')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'en-GB', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · on today’s route.'),
    ('bahnhof.mal_im_dreieck', '× on the route of the day'),
    ('bahnhof.im_dreieck', 'On the route of the day'),
    ('bahnhof.noch_nicht_im_dreieck', 'This station hasn’t been on the route of the day yet – once it is, the day will appear here.'),
    ('bahnhof.n_mal_dreieck', '{n}× on the route'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 On today’s route'),
    ('bahnhof.liste_beschreibung', 'All WieWeit? stations by federal state – with stories, game statistics and the days on the route of the day.'),
    ('worker.bahnhoefe_alle', 'All {n} WieWeit? stations – with stories, statistics and the days on the route of the day.'),
    ('worker.reisen_beschreibung', 'Every WieWeit? day: the route of the day, the questions and the most common answers.'),
    ('server.von_nach_falsch', 'Start/destination are not part of the route of the day'),
    ('worker.jetzt_spielen', 'To today’s trip'),
    ('spiel.zur_bundesliga', 'To the game'),
    ('tipp.liga_zusammen', 'All squares you captured together that day – as a share of the whole map.'),
    ('liga.wahl_aria', 'Choose league'),
    ('ligen.spiel_auswahl', 'League of this day'),
    ('ligen.spiel_auswahl_statistik', 'Statistics per league'),
    ('bahnhof.einwohner_label', 'Population'),
    ('bahnhof.hoehe_label', 'Elevation'),
    ('worker.heute_spielen', 'To today’s trip')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'bg-BG', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · днес по маршрута на деня.'),
    ('bahnhof.mal_im_dreieck', '× по маршрута на деня'),
    ('bahnhof.im_dreieck', 'По маршрута на деня'),
    ('bahnhof.noch_nicht_im_dreieck', 'Тази гара още не е била по маршрута на деня – щом стане, денят ще се появи тук.'),
    ('bahnhof.n_mal_dreieck', '{n}× по маршрута'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Днес по маршрута на деня'),
    ('bahnhof.liste_beschreibung', 'Всички гари на WieWeit? по провинции – с истории, статистика от играта и дните по маршрута на деня.'),
    ('worker.bahnhoefe_alle', 'Всички {n} гари на WieWeit? – с истории, статистика и дните по маршрута на деня.'),
    ('worker.reisen_beschreibung', 'Всички дни на WieWeit?: маршрутът на деня, въпросите и най-честите отговори за всеки ден.'),
    ('server.von_nach_falsch', 'Начало/цел не са част от маршрута на деня'),
    ('worker.jetzt_spielen', 'Към днешното пътуване'),
    ('spiel.zur_bundesliga', 'Към играта'),
    ('tipp.liga_zusammen', 'Всички полета, които сте завладели заедно този ден – като дял от цялата карта.'),
    ('liga.wahl_aria', 'Избери лига'),
    ('ligen.spiel_auswahl', 'Лига на деня'),
    ('ligen.spiel_auswahl_statistik', 'Статистика по лиги'),
    ('bahnhof.einwohner_label', 'Жители'),
    ('bahnhof.hoehe_label', 'Надморска височина'),
    ('worker.heute_spielen', 'Към днешното пътуване')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'cs-CZ', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · dnes na trase dne.'),
    ('bahnhof.mal_im_dreieck', '× na trase dne'),
    ('bahnhof.im_dreieck', 'Na trase dne'),
    ('bahnhof.noch_nicht_im_dreieck', 'Toto nádraží ještě nebylo na trase dne – jakmile bude, objeví se tu ten den.'),
    ('bahnhof.n_mal_dreieck', '{n}× na trase'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Dnes na trase dne'),
    ('bahnhof.liste_beschreibung', 'Všechna nádraží WieWeit? podle spolkových zemí – s příběhy, statistikou ze hry a dny na trase dne.'),
    ('worker.bahnhoefe_alle', 'Všech {n} nádraží WieWeit? – s příběhy, statistikou a dny na trase dne.'),
    ('worker.reisen_beschreibung', 'Všechny dny WieWeit?: trasa dne, otázky a nejčastější odpovědi každého dne.'),
    ('server.von_nach_falsch', 'Start/cíl nepatří k trase dne'),
    ('worker.jetzt_spielen', 'K dnešní jízdě'),
    ('spiel.zur_bundesliga', 'Ke hře'),
    ('tipp.liga_zusammen', 'Všechna políčka, která jste ten den spolu dobyli – jako podíl celé mapy.'),
    ('liga.wahl_aria', 'Vyber ligu'),
    ('ligen.spiel_auswahl', 'Liga tohoto dne'),
    ('ligen.spiel_auswahl_statistik', 'Statistika podle ligy'),
    ('bahnhof.einwohner_label', 'Obyvatelé'),
    ('bahnhof.hoehe_label', 'Nadmořská výška'),
    ('worker.heute_spielen', 'K dnešní jízdě')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'da-DK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · på dagens rute i dag.'),
    ('bahnhof.mal_im_dreieck', '× på dagens rute'),
    ('bahnhof.im_dreieck', 'På dagens rute'),
    ('bahnhof.noch_nicht_im_dreieck', 'Denne station har endnu ikke været på dagens rute – når den er, vises dagen her.'),
    ('bahnhof.n_mal_dreieck', '{n}× på ruten'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 I dag på dagens rute'),
    ('bahnhof.liste_beschreibung', 'Alle WieWeit?-stationer efter delstat – med historier, statistik fra spillet og dagene på dagens rute.'),
    ('worker.bahnhoefe_alle', 'Alle {n} WieWeit?-stationer – med historier, statistik og dagene på dagens rute.'),
    ('worker.reisen_beschreibung', 'Alle dage i WieWeit?: dagens rute, spørgsmålene og de mest almindelige svar hver dag.'),
    ('server.von_nach_falsch', 'Start/mål hører ikke til dagens rute'),
    ('worker.jetzt_spielen', 'Til dagens tur'),
    ('spiel.zur_bundesliga', 'Til spillet'),
    ('tipp.liga_zusammen', 'Alle felter, I erobrede sammen den dag – som andel af hele kortet.'),
    ('liga.wahl_aria', 'Vælg liga'),
    ('ligen.spiel_auswahl', 'Dagens liga'),
    ('ligen.spiel_auswahl_statistik', 'Statistik pr. liga'),
    ('bahnhof.einwohner_label', 'Indbyggere'),
    ('bahnhof.hoehe_label', 'Højde over havet'),
    ('worker.heute_spielen', 'Til dagens tur')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'el-GR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · σήμερα στη διαδρομή της ημέρας.'),
    ('bahnhof.mal_im_dreieck', '× στη διαδρομή της ημέρας'),
    ('bahnhof.im_dreieck', 'Στη διαδρομή της ημέρας'),
    ('bahnhof.noch_nicht_im_dreieck', 'Αυτός ο σταθμός δεν έχει ακόμα βρεθεί στη διαδρομή της ημέρας – μόλις γίνει, η ημέρα θα εμφανιστεί εδώ.'),
    ('bahnhof.n_mal_dreieck', '{n}× στη διαδρομή'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Σήμερα στη διαδρομή της ημέρας'),
    ('bahnhof.liste_beschreibung', 'Όλοι οι σταθμοί του WieWeit? ανά ομόσπονδο κρατίδιο – με ιστορίες, στατιστικά από το παιχνίδι και τις ημέρες στη διαδρομή της ημέρας.'),
    ('worker.bahnhoefe_alle', 'Όλοι οι {n} σταθμοί του WieWeit? – με ιστορίες, στατιστικά και τις ημέρες στη διαδρομή της ημέρας.'),
    ('worker.reisen_beschreibung', 'Όλες οι ημέρες του WieWeit?: η διαδρομή της ημέρας, οι ερωτήσεις και οι πιο συχνές απαντήσεις κάθε ημέρας.'),
    ('server.von_nach_falsch', 'Αφετηρία/προορισμός δεν ανήκουν στη διαδρομή της ημέρας'),
    ('worker.jetzt_spielen', 'Στη σημερινή διαδρομή'),
    ('spiel.zur_bundesliga', 'Στο παιχνίδι'),
    ('tipp.liga_zusammen', 'Όλα τα τετράγωνα που κατακτήσατε μαζί εκείνη την ημέρα – ως ποσοστό ολόκληρου του χάρτη.'),
    ('liga.wahl_aria', 'Επίλεξε λίγκα'),
    ('ligen.spiel_auswahl', 'Λίγκα της ημέρας'),
    ('ligen.spiel_auswahl_statistik', 'Στατιστικά ανά λίγκα'),
    ('bahnhof.einwohner_label', 'Κάτοικοι'),
    ('bahnhof.hoehe_label', 'Υψόμετρο'),
    ('worker.heute_spielen', 'Στη σημερινή διαδρομή')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'es-ES', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · hoy en el trayecto del día.'),
    ('bahnhof.mal_im_dreieck', '× en el trayecto del día'),
    ('bahnhof.im_dreieck', 'En el trayecto del día'),
    ('bahnhof.noch_nicht_im_dreieck', 'Esta estación aún no ha estado en el trayecto del día; cuando lo esté, el día aparecerá aquí.'),
    ('bahnhof.n_mal_dreieck', '{n}× en el trayecto'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Hoy en el trayecto del día'),
    ('bahnhof.liste_beschreibung', 'Todas las estaciones de WieWeit? por estados federados, con historias, estadísticas del juego y los días en el trayecto del día.'),
    ('worker.bahnhoefe_alle', 'Las {n} estaciones de WieWeit?, con historias, estadísticas y los días en el trayecto del día.'),
    ('worker.reisen_beschreibung', 'Todos los días de WieWeit?: el trayecto del día, las preguntas y las respuestas más frecuentes de cada día.'),
    ('server.von_nach_falsch', 'Salida/destino no pertenecen al trayecto del día'),
    ('worker.jetzt_spielen', 'Al viaje de hoy'),
    ('spiel.zur_bundesliga', 'Al juego'),
    ('tipp.liga_zusammen', 'Todas las casillas que conquistasteis juntos ese día, como parte del mapa entero.'),
    ('liga.wahl_aria', 'Elige liga'),
    ('ligen.spiel_auswahl', 'Liga de este día'),
    ('ligen.spiel_auswahl_statistik', 'Estadísticas por liga'),
    ('bahnhof.einwohner_label', 'Habitantes'),
    ('bahnhof.hoehe_label', 'Altitud'),
    ('worker.heute_spielen', 'Al viaje de hoy')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'et-EE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · täna päeva marsruudil.'),
    ('bahnhof.mal_im_dreieck', '× päeva marsruudil'),
    ('bahnhof.im_dreieck', 'Päeva marsruudil'),
    ('bahnhof.noch_nicht_im_dreieck', 'See jaam pole veel päeva marsruudil olnud – kui on, ilmub päev siia.'),
    ('bahnhof.n_mal_dreieck', '{n}× marsruudil'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Täna päeva marsruudil'),
    ('bahnhof.liste_beschreibung', 'Kõik WieWeit? jaamad liidumaade kaupa – lugude, mängu statistika ja päevadega päeva marsruudil.'),
    ('worker.bahnhoefe_alle', 'Kõik {n} WieWeit? jaama – lugude, statistika ja päevadega päeva marsruudil.'),
    ('worker.reisen_beschreibung', 'Kõik WieWeit? päevad: päeva marsruut, küsimused ja iga päeva levinumad vastused.'),
    ('server.von_nach_falsch', 'Algus/sihtkoht ei kuulu päeva marsruuti'),
    ('worker.jetzt_spielen', 'Tänase sõidu juurde'),
    ('spiel.zur_bundesliga', 'Mängu juurde'),
    ('tipp.liga_zusammen', 'Kõik ruudud, mille te sel päeval koos vallutasite – osana kogu kaardist.'),
    ('liga.wahl_aria', 'Vali liiga'),
    ('ligen.spiel_auswahl', 'Selle päeva liiga'),
    ('ligen.spiel_auswahl_statistik', 'Statistika liigade kaupa'),
    ('bahnhof.einwohner_label', 'Elanikud'),
    ('bahnhof.hoehe_label', 'Kõrgus merepinnast'),
    ('worker.heute_spielen', 'Tänase sõidu juurde')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'fi-FI', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · tänään päivän reitillä.'),
    ('bahnhof.mal_im_dreieck', '× päivän reitillä'),
    ('bahnhof.im_dreieck', 'Päivän reitillä'),
    ('bahnhof.noch_nicht_im_dreieck', 'Tämä asema ei ole vielä ollut päivän reitillä – kun on, päivä näkyy tässä.'),
    ('bahnhof.n_mal_dreieck', '{n}× reitillä'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Tänään päivän reitillä'),
    ('bahnhof.liste_beschreibung', 'Kaikki WieWeit?-asemat osavaltioittain – tarinoita, pelin tilastoja ja päivät päivän reitillä.'),
    ('worker.bahnhoefe_alle', 'Kaikki {n} WieWeit?-asemaa – tarinoita, tilastoja ja päivät päivän reitillä.'),
    ('worker.reisen_beschreibung', 'Kaikki WieWeit?-päivät: päivän reitti, kysymykset ja kunkin päivän yleisimmät vastaukset.'),
    ('server.von_nach_falsch', 'Lähtö/määränpää eivät kuulu päivän reittiin'),
    ('worker.jetzt_spielen', 'Tämän päivän matkaan'),
    ('spiel.zur_bundesliga', 'Peliin'),
    ('tipp.liga_zusammen', 'Kaikki ruudut, jotka valloititte sinä päivänä yhdessä – osuutena koko kartasta.'),
    ('liga.wahl_aria', 'Valitse liiga'),
    ('ligen.spiel_auswahl', 'Päivän liiga'),
    ('ligen.spiel_auswahl_statistik', 'Tilastot liigoittain'),
    ('bahnhof.einwohner_label', 'Asukkaat'),
    ('bahnhof.hoehe_label', 'Korkeus merenpinnasta'),
    ('worker.heute_spielen', 'Tämän päivän matkaan')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'fr-FR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · aujourd''hui sur le trajet du jour.'),
    ('bahnhof.mal_im_dreieck', '× sur le trajet du jour'),
    ('bahnhof.im_dreieck', 'Sur le trajet du jour'),
    ('bahnhof.noch_nicht_im_dreieck', 'Cette gare n''a pas encore été sur le trajet du jour – dès que ce sera le cas, le jour apparaîtra ici.'),
    ('bahnhof.n_mal_dreieck', '{n}× sur le trajet'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Aujourd''hui sur le trajet du jour'),
    ('bahnhof.liste_beschreibung', 'Toutes les gares de WieWeit? par Land – avec des histoires, des statistiques du jeu et les jours sur le trajet du jour.'),
    ('worker.bahnhoefe_alle', 'Les {n} gares de WieWeit? – avec des histoires, des statistiques et les jours sur le trajet du jour.'),
    ('worker.reisen_beschreibung', 'Tous les jours de WieWeit? : le trajet du jour, les questions et les réponses les plus fréquentes de chaque jour.'),
    ('server.von_nach_falsch', 'Départ/arrivée ne font pas partie du trajet du jour'),
    ('worker.jetzt_spielen', 'Vers le trajet du jour'),
    ('spiel.zur_bundesliga', 'Vers le jeu'),
    ('tipp.liga_zusammen', 'Toutes les cases que vous avez conquises ensemble ce jour-là – en part de la carte entière.'),
    ('liga.wahl_aria', 'Choisir la ligue'),
    ('ligen.spiel_auswahl', 'Ligue du jour'),
    ('ligen.spiel_auswahl_statistik', 'Statistiques par ligue'),
    ('bahnhof.einwohner_label', 'Habitants'),
    ('bahnhof.hoehe_label', 'Altitude'),
    ('worker.heute_spielen', 'Vers le trajet du jour')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'ga-IE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · ar líne an lae inniu.'),
    ('bahnhof.mal_im_dreieck', '× ar líne an lae'),
    ('bahnhof.im_dreieck', 'Ar líne an lae'),
    ('bahnhof.noch_nicht_im_dreieck', 'Ní raibh an stáisiún seo ar líne an lae fós – nuair a bheidh, beidh an lá le feiceáil anseo.'),
    ('bahnhof.n_mal_dreieck', '{n}× ar an líne'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Inniu ar líne an lae'),
    ('bahnhof.liste_beschreibung', 'Stáisiúin uile WieWeit? de réir stáit – le scéalta, staitisticí ón gcluiche agus na laethanta ar líne an lae.'),
    ('worker.bahnhoefe_alle', 'Na {n} stáisiún uile de chuid WieWeit? – le scéalta, staitisticí agus na laethanta ar líne an lae.'),
    ('worker.reisen_beschreibung', 'Laethanta uile WieWeit?: líne an lae, na ceisteanna agus na freagraí is coitianta gach lae.'),
    ('server.von_nach_falsch', 'Ní cuid de líne an lae iad tús/ceann scríbe'),
    ('worker.jetzt_spielen', 'Chuig turas an lae inniu'),
    ('spiel.zur_bundesliga', 'Chuig an gcluiche'),
    ('tipp.liga_zusammen', 'Na cearnóga uile a ghabh sibh le chéile an lá sin – mar sciar den léarscáil iomlán.'),
    ('liga.wahl_aria', 'Roghnaigh sraith'),
    ('ligen.spiel_auswahl', 'Sraith an lae seo'),
    ('ligen.spiel_auswahl_statistik', 'Staitisticí de réir sraithe'),
    ('bahnhof.einwohner_label', 'Daonra'),
    ('bahnhof.hoehe_label', 'Airde'),
    ('worker.heute_spielen', 'Chuig turas an lae inniu')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'hu-HU', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · ma a nap útvonalán.'),
    ('bahnhof.mal_im_dreieck', '× a nap útvonalán'),
    ('bahnhof.im_dreieck', 'A nap útvonalán'),
    ('bahnhof.noch_nicht_im_dreieck', 'Ez az állomás még nem volt a nap útvonalán – amint lesz, a nap itt megjelenik.'),
    ('bahnhof.n_mal_dreieck', '{n}× az útvonalon'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Ma a nap útvonalán'),
    ('bahnhof.liste_beschreibung', 'A WieWeit? összes állomása tartományonként – történetekkel, játékstatisztikával és a nap útvonalán töltött napokkal.'),
    ('worker.bahnhoefe_alle', 'A WieWeit? mind a {n} állomása – történetekkel, statisztikával és a nap útvonalán töltött napokkal.'),
    ('worker.reisen_beschreibung', 'A WieWeit? összes napja: a nap útvonala, a kérdések és minden nap leggyakoribb válaszai.'),
    ('server.von_nach_falsch', 'Az indulás/cél nem része a nap útvonalának'),
    ('worker.jetzt_spielen', 'A mai úthoz'),
    ('spiel.zur_bundesliga', 'A játékhoz'),
    ('tipp.liga_zusammen', 'Az összes mező, amelyet azon a napon együtt hódítottatok meg – az egész térkép arányában.'),
    ('liga.wahl_aria', 'Liga választása'),
    ('ligen.spiel_auswahl', 'A nap ligája'),
    ('ligen.spiel_auswahl_statistik', 'Statisztika ligánként'),
    ('bahnhof.einwohner_label', 'Lakosok'),
    ('bahnhof.hoehe_label', 'Tengerszint feletti magasság'),
    ('worker.heute_spielen', 'A mai úthoz')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'is-IS', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · á leið dagsins í dag.'),
    ('bahnhof.mal_im_dreieck', '× á leið dagsins'),
    ('bahnhof.im_dreieck', 'Á leið dagsins'),
    ('bahnhof.noch_nicht_im_dreieck', 'Þessi stöð hefur ekki enn verið á leið dagsins – þegar hún verður það birtist dagurinn hér.'),
    ('bahnhof.n_mal_dreieck', '{n}× á leiðinni'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Í dag á leið dagsins'),
    ('bahnhof.liste_beschreibung', 'Allar stöðvar WieWeit? eftir sambandslöndum – með sögum, tölfræði úr leiknum og dögunum á leið dagsins.'),
    ('worker.bahnhoefe_alle', 'Allar {n} stöðvar WieWeit? – með sögum, tölfræði og dögunum á leið dagsins.'),
    ('worker.reisen_beschreibung', 'Allir dagar WieWeit?: leið dagsins, spurningarnar og algengustu svörin hvers dags.'),
    ('server.von_nach_falsch', 'Upphaf/áfangastaður tilheyra ekki leið dagsins'),
    ('worker.jetzt_spielen', 'Í ferð dagsins'),
    ('spiel.zur_bundesliga', 'Í leikinn'),
    ('tipp.liga_zusammen', 'Allir reitir sem þið unnuð saman þann dag – sem hlutfall af öllu kortinu.'),
    ('liga.wahl_aria', 'Veldu deild'),
    ('ligen.spiel_auswahl', 'Deild dagsins'),
    ('ligen.spiel_auswahl_statistik', 'Tölfræði eftir deild'),
    ('bahnhof.einwohner_label', 'Íbúar'),
    ('bahnhof.hoehe_label', 'Hæð yfir sjó'),
    ('worker.heute_spielen', 'Í ferð dagsins')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'it-IT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · oggi sulla tratta del giorno.'),
    ('bahnhof.mal_im_dreieck', '× sulla tratta del giorno'),
    ('bahnhof.im_dreieck', 'Sulla tratta del giorno'),
    ('bahnhof.noch_nicht_im_dreieck', 'Questa stazione non è ancora stata sulla tratta del giorno – appena succede, il giorno comparirà qui.'),
    ('bahnhof.n_mal_dreieck', '{n}× sulla tratta'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Oggi sulla tratta del giorno'),
    ('bahnhof.liste_beschreibung', 'Tutte le stazioni di WieWeit? per Land – con storie, statistiche del gioco e i giorni sulla tratta del giorno.'),
    ('worker.bahnhoefe_alle', 'Tutte le {n} stazioni di WieWeit? – con storie, statistiche e i giorni sulla tratta del giorno.'),
    ('worker.reisen_beschreibung', 'Tutti i giorni di WieWeit?: la tratta del giorno, le domande e le risposte più frequenti di ogni giorno.'),
    ('server.von_nach_falsch', 'Partenza/arrivo non fanno parte della tratta del giorno'),
    ('worker.jetzt_spielen', 'Al viaggio di oggi'),
    ('spiel.zur_bundesliga', 'Al gioco'),
    ('tipp.liga_zusammen', 'Tutte le caselle che avete conquistato insieme quel giorno – come quota dell''intera mappa.'),
    ('liga.wahl_aria', 'Scegli lega'),
    ('ligen.spiel_auswahl', 'Lega del giorno'),
    ('ligen.spiel_auswahl_statistik', 'Statistiche per lega'),
    ('bahnhof.einwohner_label', 'Abitanti'),
    ('bahnhof.hoehe_label', 'Altitudine'),
    ('worker.heute_spielen', 'Al viaggio di oggi')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'la-VA', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · hodie in via diei.'),
    ('bahnhof.mal_im_dreieck', '× in via diei'),
    ('bahnhof.im_dreieck', 'In via diei'),
    ('bahnhof.noch_nicht_im_dreieck', 'Haec statio nondum in via diei fuit – cum fuerit, dies hic apparebit.'),
    ('bahnhof.n_mal_dreieck', '{n}× in via'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Hodie in via diei'),
    ('bahnhof.liste_beschreibung', 'Omnes stationes WieWeit? per regiones – cum fabulis, statisticis ex ludo et diebus in via diei.'),
    ('worker.bahnhoefe_alle', 'Omnes {n} stationes WieWeit? – cum fabulis, statisticis et diebus in via diei.'),
    ('worker.reisen_beschreibung', 'Omnes dies WieWeit?: via diei, quaestiones et responsa cuiusque diei frequentissima.'),
    ('server.von_nach_falsch', 'Initium/finis ad viam diei non pertinent'),
    ('worker.jetzt_spielen', 'Ad iter hodiernum'),
    ('spiel.zur_bundesliga', 'Ad ludum'),
    ('tipp.liga_zusammen', 'Omnes agri quos illo die una occupavistis – ut pars totius tabulae.'),
    ('liga.wahl_aria', 'Elige foedus'),
    ('ligen.spiel_auswahl', 'Foedus huius diei'),
    ('ligen.spiel_auswahl_statistik', 'Statistica per foedus'),
    ('bahnhof.einwohner_label', 'Incolae'),
    ('bahnhof.hoehe_label', 'Altitudo'),
    ('worker.heute_spielen', 'Ad iter hodiernum')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'lt-LT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · šiandien dienos maršrute.'),
    ('bahnhof.mal_im_dreieck', '× dienos maršrute'),
    ('bahnhof.im_dreieck', 'Dienos maršrute'),
    ('bahnhof.noch_nicht_im_dreieck', 'Ši stotis dar nebuvo dienos maršrute – kai bus, diena atsiras čia.'),
    ('bahnhof.n_mal_dreieck', '{n}× maršrute'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Šiandien dienos maršrute'),
    ('bahnhof.liste_beschreibung', 'Visos WieWeit? stotys pagal žemes – su istorijomis, žaidimo statistika ir dienomis dienos maršrute.'),
    ('worker.bahnhoefe_alle', 'Visos {n} WieWeit? stotys – su istorijomis, statistika ir dienomis dienos maršrute.'),
    ('worker.reisen_beschreibung', 'Visos WieWeit? dienos: dienos maršrutas, klausimai ir dažniausi kiekvienos dienos atsakymai.'),
    ('server.von_nach_falsch', 'Pradžia/tikslas nepriklauso dienos maršrutui'),
    ('worker.jetzt_spielen', 'Į šiandienos kelionę'),
    ('spiel.zur_bundesliga', 'Į žaidimą'),
    ('tipp.liga_zusammen', 'Visi langeliai, kuriuos tą dieną užkariavote kartu – kaip viso žemėlapio dalis.'),
    ('liga.wahl_aria', 'Pasirink lygą'),
    ('ligen.spiel_auswahl', 'Šios dienos lyga'),
    ('ligen.spiel_auswahl_statistik', 'Statistika pagal lygą'),
    ('bahnhof.einwohner_label', 'Gyventojai'),
    ('bahnhof.hoehe_label', 'Aukštis virš jūros lygio'),
    ('worker.heute_spielen', 'Į šiandienos kelionę')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'lv-LV', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · šodien dienas maršrutā.'),
    ('bahnhof.mal_im_dreieck', '× dienas maršrutā'),
    ('bahnhof.im_dreieck', 'Dienas maršrutā'),
    ('bahnhof.noch_nicht_im_dreieck', 'Šī stacija vēl nav bijusi dienas maršrutā – kad būs, diena parādīsies šeit.'),
    ('bahnhof.n_mal_dreieck', '{n}× maršrutā'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Šodien dienas maršrutā'),
    ('bahnhof.liste_beschreibung', 'Visas WieWeit? stacijas pa federālajām zemēm – ar stāstiem, spēles statistiku un dienām dienas maršrutā.'),
    ('worker.bahnhoefe_alle', 'Visas {n} WieWeit? stacijas – ar stāstiem, statistiku un dienām dienas maršrutā.'),
    ('worker.reisen_beschreibung', 'Visas WieWeit? dienas: dienas maršruts, jautājumi un katras dienas biežākās atbildes.'),
    ('server.von_nach_falsch', 'Sākums/galamērķis nepieder dienas maršrutam'),
    ('worker.jetzt_spielen', 'Uz šodienas braucienu'),
    ('spiel.zur_bundesliga', 'Uz spēli'),
    ('tipp.liga_zusammen', 'Visi lauciņi, ko jūs tajā dienā iekarojāt kopā – kā daļa no visas kartes.'),
    ('liga.wahl_aria', 'Izvēlies līgu'),
    ('ligen.spiel_auswahl', 'Šīs dienas līga'),
    ('ligen.spiel_auswahl_statistik', 'Statistika pa līgām'),
    ('bahnhof.einwohner_label', 'Iedzīvotāji'),
    ('bahnhof.hoehe_label', 'Augstums virs jūras'),
    ('worker.heute_spielen', 'Uz šodienas braucienu')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'mk-MK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · денес на патот на денот.'),
    ('bahnhof.mal_im_dreieck', '× на патот на денот'),
    ('bahnhof.im_dreieck', 'На патот на денот'),
    ('bahnhof.noch_nicht_im_dreieck', 'Оваа станица сè уште не била на патот на денот – штом биде, денот ќе се појави тука.'),
    ('bahnhof.n_mal_dreieck', '{n}× на патот'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Денес на патот на денот'),
    ('bahnhof.liste_beschreibung', 'Сите станици на WieWeit? по сојузни покраини – со приказни, статистика од играта и деновите на патот на денот.'),
    ('worker.bahnhoefe_alle', 'Сите {n} станици на WieWeit? – со приказни, статистика и деновите на патот на денот.'),
    ('worker.reisen_beschreibung', 'Сите денови на WieWeit?: патот на денот, прашањата и најчестите одговори за секој ден.'),
    ('server.von_nach_falsch', 'Почеток/цел не се дел од патот на денот'),
    ('worker.jetzt_spielen', 'Кон денешното возење'),
    ('spiel.zur_bundesliga', 'Кон играта'),
    ('tipp.liga_zusammen', 'Сите полиња што заедно ги освоивте тој ден – како дел од целата карта.'),
    ('liga.wahl_aria', 'Избери лига'),
    ('ligen.spiel_auswahl', 'Лига на денот'),
    ('ligen.spiel_auswahl_statistik', 'Статистика по лига'),
    ('bahnhof.einwohner_label', 'Жители'),
    ('bahnhof.hoehe_label', 'Надморска височина'),
    ('worker.heute_spielen', 'Кон денешното возење')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'mt-MT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · illum fuq ir-rotta tal-ġurnata.'),
    ('bahnhof.mal_im_dreieck', '× fuq ir-rotta tal-ġurnata'),
    ('bahnhof.im_dreieck', 'Fuq ir-rotta tal-ġurnata'),
    ('bahnhof.noch_nicht_im_dreieck', 'Din l-istazzjon għadha ma kinitx fuq ir-rotta tal-ġurnata – meta tkun, il-ġurnata tidher hawn.'),
    ('bahnhof.n_mal_dreieck', '{n}× fuq ir-rotta'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Illum fuq ir-rotta tal-ġurnata'),
    ('bahnhof.liste_beschreibung', 'L-istazzjonijiet kollha ta'' WieWeit? skont l-istat – bi stejjer, statistika mil-logħba u l-jiem fuq ir-rotta tal-ġurnata.'),
    ('worker.bahnhoefe_alle', 'L-istazzjonijiet kollha ({n}) ta'' WieWeit? – bi stejjer, statistika u l-jiem fuq ir-rotta tal-ġurnata.'),
    ('worker.reisen_beschreibung', 'Il-jiem kollha ta'' WieWeit?: ir-rotta tal-ġurnata, il-mistoqsijiet u t-tweġibiet l-aktar komuni ta'' kull jum.'),
    ('server.von_nach_falsch', 'It-tluq/id-destinazzjoni mhumiex parti mir-rotta tal-ġurnata'),
    ('worker.jetzt_spielen', 'Għall-vjaġġ tal-lum'),
    ('spiel.zur_bundesliga', 'Għal-logħba'),
    ('tipp.liga_zusammen', 'Il-kaxxi kollha li rbaħtu flimkien dak il-jum – bħala sehem tal-mappa kollha.'),
    ('liga.wahl_aria', 'Agħżel lega'),
    ('ligen.spiel_auswahl', 'Il-lega ta'' din il-ġurnata'),
    ('ligen.spiel_auswahl_statistik', 'Statistika skont il-lega'),
    ('bahnhof.einwohner_label', 'Abitanti'),
    ('bahnhof.hoehe_label', 'Għoli'),
    ('worker.heute_spielen', 'Għall-vjaġġ tal-lum')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'nb-NO', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · på dagens strekning i dag.'),
    ('bahnhof.mal_im_dreieck', '× på dagens strekning'),
    ('bahnhof.im_dreieck', 'På dagens strekning'),
    ('bahnhof.noch_nicht_im_dreieck', 'Denne stasjonen har ennå ikke vært på dagens strekning – når den er det, vises dagen her.'),
    ('bahnhof.n_mal_dreieck', '{n}× på strekningen'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 I dag på dagens strekning'),
    ('bahnhof.liste_beschreibung', 'Alle WieWeit?-stasjoner etter delstat – med historier, statistikk fra spillet og dagene på dagens strekning.'),
    ('worker.bahnhoefe_alle', 'Alle {n} WieWeit?-stasjoner – med historier, statistikk og dagene på dagens strekning.'),
    ('worker.reisen_beschreibung', 'Alle dager i WieWeit?: dagens strekning, spørsmålene og de vanligste svarene hver dag.'),
    ('server.von_nach_falsch', 'Start/mål hører ikke til dagens strekning'),
    ('worker.jetzt_spielen', 'Til dagens tur'),
    ('spiel.zur_bundesliga', 'Til spillet'),
    ('tipp.liga_zusammen', 'Alle rutene dere erobret sammen den dagen – som andel av hele kartet.'),
    ('liga.wahl_aria', 'Velg liga'),
    ('ligen.spiel_auswahl', 'Dagens liga'),
    ('ligen.spiel_auswahl_statistik', 'Statistikk per liga'),
    ('bahnhof.einwohner_label', 'Innbyggere'),
    ('bahnhof.hoehe_label', 'Høyde over havet'),
    ('worker.heute_spielen', 'Til dagens tur')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'nl-NL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · vandaag op de route van de dag.'),
    ('bahnhof.mal_im_dreieck', '× op de route van de dag'),
    ('bahnhof.im_dreieck', 'Op de route van de dag'),
    ('bahnhof.noch_nicht_im_dreieck', 'Dit station was nog niet op de route van de dag – zodra dat zo is, verschijnt de dag hier.'),
    ('bahnhof.n_mal_dreieck', '{n}× op de route'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Vandaag op de route van de dag'),
    ('bahnhof.liste_beschreibung', 'Alle stations van WieWeit? per deelstaat – met verhalen, statistieken uit het spel en de dagen op de route van de dag.'),
    ('worker.bahnhoefe_alle', 'Alle {n} stations van WieWeit? – met verhalen, statistieken en de dagen op de route van de dag.'),
    ('worker.reisen_beschreibung', 'Alle dagen van WieWeit?: de route van de dag, de vragen en de meest gegeven antwoorden van elke dag.'),
    ('server.von_nach_falsch', 'Start/bestemming horen niet bij de route van de dag'),
    ('worker.jetzt_spielen', 'Naar de rit van vandaag'),
    ('spiel.zur_bundesliga', 'Naar het spel'),
    ('tipp.liga_zusammen', 'Alle vakjes die jullie die dag samen hebben veroverd – als deel van de hele kaart.'),
    ('liga.wahl_aria', 'Kies competitie'),
    ('ligen.spiel_auswahl', 'Competitie van deze dag'),
    ('ligen.spiel_auswahl_statistik', 'Statistiek per competitie'),
    ('bahnhof.einwohner_label', 'Inwoners'),
    ('bahnhof.hoehe_label', 'Hoogte'),
    ('worker.heute_spielen', 'Naar de rit van vandaag')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pl-PL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · dziś na trasie dnia.'),
    ('bahnhof.mal_im_dreieck', '× na trasie dnia'),
    ('bahnhof.im_dreieck', 'Na trasie dnia'),
    ('bahnhof.noch_nicht_im_dreieck', 'Ta stacja nie była jeszcze na trasie dnia – gdy będzie, dzień pojawi się tutaj.'),
    ('bahnhof.n_mal_dreieck', '{n}× na trasie'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Dziś na trasie dnia'),
    ('bahnhof.liste_beschreibung', 'Wszystkie stacje WieWeit? według krajów związkowych – z historiami, statystykami z gry i dniami na trasie dnia.'),
    ('worker.bahnhoefe_alle', 'Wszystkie {n} stacje WieWeit? – z historiami, statystykami i dniami na trasie dnia.'),
    ('worker.reisen_beschreibung', 'Wszystkie dni WieWeit?: trasa dnia, pytania i najczęstsze odpowiedzi każdego dnia.'),
    ('server.von_nach_falsch', 'Start/cel nie należą do trasy dnia'),
    ('worker.jetzt_spielen', 'Do dzisiejszego przejazdu'),
    ('spiel.zur_bundesliga', 'Do gry'),
    ('tipp.liga_zusammen', 'Wszystkie pola, które tego dnia zdobyliście razem – jako część całej mapy.'),
    ('liga.wahl_aria', 'Wybierz ligę'),
    ('ligen.spiel_auswahl', 'Liga tego dnia'),
    ('ligen.spiel_auswahl_statistik', 'Statystyki według ligi'),
    ('bahnhof.einwohner_label', 'Mieszkańcy'),
    ('bahnhof.hoehe_label', 'Wysokość n.p.m.'),
    ('worker.heute_spielen', 'Do dzisiejszego przejazdu')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pt-BR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · hoje no trajeto do dia.'),
    ('bahnhof.mal_im_dreieck', '× no trajeto do dia'),
    ('bahnhof.im_dreieck', 'No trajeto do dia'),
    ('bahnhof.noch_nicht_im_dreieck', 'Esta estação ainda não esteve no trajeto do dia – quando estiver, o dia aparecerá aqui.'),
    ('bahnhof.n_mal_dreieck', '{n}× no trajeto'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Hoje no trajeto do dia'),
    ('bahnhof.liste_beschreibung', 'Todas as estações do WieWeit? por estado – com histórias, estatísticas do jogo e os dias no trajeto do dia.'),
    ('worker.bahnhoefe_alle', 'Todas as {n} estações do WieWeit? – com histórias, estatísticas e os dias no trajeto do dia.'),
    ('worker.reisen_beschreibung', 'Todos os dias do WieWeit?: o trajeto do dia, as perguntas e as respostas mais comuns de cada dia.'),
    ('server.von_nach_falsch', 'Partida/destino não fazem parte do trajeto do dia'),
    ('worker.jetzt_spielen', 'Para a viagem de hoje'),
    ('spiel.zur_bundesliga', 'Para o jogo'),
    ('tipp.liga_zusammen', 'Todas as casas que vocês conquistaram juntos naquele dia – como parte do mapa inteiro.'),
    ('liga.wahl_aria', 'Escolher liga'),
    ('ligen.spiel_auswahl', 'Liga deste dia'),
    ('ligen.spiel_auswahl_statistik', 'Estatísticas por liga'),
    ('bahnhof.einwohner_label', 'Habitantes'),
    ('bahnhof.hoehe_label', 'Altitude'),
    ('worker.heute_spielen', 'Para a viagem de hoje')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pt-PT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · hoje no percurso do dia.'),
    ('bahnhof.mal_im_dreieck', '× no percurso do dia'),
    ('bahnhof.im_dreieck', 'No percurso do dia'),
    ('bahnhof.noch_nicht_im_dreieck', 'Esta estação ainda não esteve no percurso do dia – quando estiver, o dia aparecerá aqui.'),
    ('bahnhof.n_mal_dreieck', '{n}× no percurso'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Hoje no percurso do dia'),
    ('bahnhof.liste_beschreibung', 'Todas as estações do WieWeit? por estado federado – com histórias, estatísticas do jogo e os dias no percurso do dia.'),
    ('worker.bahnhoefe_alle', 'Todas as {n} estações do WieWeit? – com histórias, estatísticas e os dias no percurso do dia.'),
    ('worker.reisen_beschreibung', 'Todos os dias do WieWeit?: o percurso do dia, as perguntas e as respostas mais comuns de cada dia.'),
    ('server.von_nach_falsch', 'Partida/destino não fazem parte do percurso do dia'),
    ('worker.jetzt_spielen', 'Para a viagem de hoje'),
    ('spiel.zur_bundesliga', 'Para o jogo'),
    ('tipp.liga_zusammen', 'Todas as casas que conquistaram juntos nesse dia – como parte do mapa inteiro.'),
    ('liga.wahl_aria', 'Escolher liga'),
    ('ligen.spiel_auswahl', 'Liga deste dia'),
    ('ligen.spiel_auswahl_statistik', 'Estatísticas por liga'),
    ('bahnhof.einwohner_label', 'Habitantes'),
    ('bahnhof.hoehe_label', 'Altitude'),
    ('worker.heute_spielen', 'Para a viagem de hoje')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'ro-RO', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · azi pe traseul zilei.'),
    ('bahnhof.mal_im_dreieck', '× pe traseul zilei'),
    ('bahnhof.im_dreieck', 'Pe traseul zilei'),
    ('bahnhof.noch_nicht_im_dreieck', 'Această gară nu a fost încă pe traseul zilei – când va fi, ziua va apărea aici.'),
    ('bahnhof.n_mal_dreieck', '{n}× pe traseu'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Azi pe traseul zilei'),
    ('bahnhof.liste_beschreibung', 'Toate gările WieWeit? pe landuri – cu povești, statistici din joc și zilele pe traseul zilei.'),
    ('worker.bahnhoefe_alle', 'Toate cele {n} gări WieWeit? – cu povești, statistici și zilele pe traseul zilei.'),
    ('worker.reisen_beschreibung', 'Toate zilele WieWeit?: traseul zilei, întrebările și cele mai frecvente răspunsuri ale fiecărei zile.'),
    ('server.von_nach_falsch', 'Plecarea/destinația nu fac parte din traseul zilei'),
    ('worker.jetzt_spielen', 'Spre călătoria de azi'),
    ('spiel.zur_bundesliga', 'Spre joc'),
    ('tipp.liga_zusammen', 'Toate căsuțele cucerite împreună în acea zi – ca parte din întreaga hartă.'),
    ('liga.wahl_aria', 'Alege liga'),
    ('ligen.spiel_auswahl', 'Liga acestei zile'),
    ('ligen.spiel_auswahl_statistik', 'Statistici pe ligă'),
    ('bahnhof.einwohner_label', 'Locuitori'),
    ('bahnhof.hoehe_label', 'Altitudine'),
    ('worker.heute_spielen', 'Spre călătoria de azi')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sk-SK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · dnes na trase dňa.'),
    ('bahnhof.mal_im_dreieck', '× na trase dňa'),
    ('bahnhof.im_dreieck', 'Na trase dňa'),
    ('bahnhof.noch_nicht_im_dreieck', 'Táto stanica ešte nebola na trase dňa – keď bude, deň sa objaví tu.'),
    ('bahnhof.n_mal_dreieck', '{n}× na trase'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Dnes na trase dňa'),
    ('bahnhof.liste_beschreibung', 'Všetky stanice WieWeit? podľa spolkových krajín – s príbehmi, štatistikou z hry a dňami na trase dňa.'),
    ('worker.bahnhoefe_alle', 'Všetkých {n} staníc WieWeit? – s príbehmi, štatistikou a dňami na trase dňa.'),
    ('worker.reisen_beschreibung', 'Všetky dni WieWeit?: trasa dňa, otázky a najčastejšie odpovede každého dňa.'),
    ('server.von_nach_falsch', 'Štart/cieľ nepatria k trase dňa'),
    ('worker.jetzt_spielen', 'K dnešnej jazde'),
    ('spiel.zur_bundesliga', 'K hre'),
    ('tipp.liga_zusammen', 'Všetky políčka, ktoré ste v ten deň spolu dobyli – ako podiel celej mapy.'),
    ('liga.wahl_aria', 'Vyber ligu'),
    ('ligen.spiel_auswahl', 'Liga tohto dňa'),
    ('ligen.spiel_auswahl_statistik', 'Štatistika podľa ligy'),
    ('bahnhof.einwohner_label', 'Obyvatelia'),
    ('bahnhof.hoehe_label', 'Nadmorská výška'),
    ('worker.heute_spielen', 'K dnešnej jazde')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sl-SI', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · danes na progi dneva.'),
    ('bahnhof.mal_im_dreieck', '× na progi dneva'),
    ('bahnhof.im_dreieck', 'Na progi dneva'),
    ('bahnhof.noch_nicht_im_dreieck', 'Ta postaja še ni bila na progi dneva – ko bo, se bo dan pojavil tukaj.'),
    ('bahnhof.n_mal_dreieck', '{n}× na progi'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Danes na progi dneva'),
    ('bahnhof.liste_beschreibung', 'Vse postaje WieWeit? po zveznih deželah – z zgodbami, statistiko iz igre in dnevi na progi dneva.'),
    ('worker.bahnhoefe_alle', 'Vseh {n} postaj WieWeit? – z zgodbami, statistiko in dnevi na progi dneva.'),
    ('worker.reisen_beschreibung', 'Vsi dnevi WieWeit?: proga dneva, vprašanja in najpogostejši odgovori vsakega dne.'),
    ('server.von_nach_falsch', 'Začetek/cilj ne spadata k progi dneva'),
    ('worker.jetzt_spielen', 'K današnji vožnji'),
    ('spiel.zur_bundesliga', 'K igri'),
    ('tipp.liga_zusammen', 'Vsa polja, ki ste jih tisti dan skupaj osvojili – kot delež celotnega zemljevida.'),
    ('liga.wahl_aria', 'Izberi ligo'),
    ('ligen.spiel_auswahl', 'Liga tega dne'),
    ('ligen.spiel_auswahl_statistik', 'Statistika po ligah'),
    ('bahnhof.einwohner_label', 'Prebivalci'),
    ('bahnhof.hoehe_label', 'Nadmorska višina'),
    ('worker.heute_spielen', 'K današnji vožnji')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sq-AL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · sot në rrugën e ditës.'),
    ('bahnhof.mal_im_dreieck', '× në rrugën e ditës'),
    ('bahnhof.im_dreieck', 'Në rrugën e ditës'),
    ('bahnhof.noch_nicht_im_dreieck', 'Ky stacion ende nuk ka qenë në rrugën e ditës – kur të jetë, dita do të shfaqet këtu.'),
    ('bahnhof.n_mal_dreieck', '{n}× në rrugë'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Sot në rrugën e ditës'),
    ('bahnhof.liste_beschreibung', 'Të gjitha stacionet e WieWeit? sipas landeve – me histori, statistika nga loja dhe ditët në rrugën e ditës.'),
    ('worker.bahnhoefe_alle', 'Të gjitha {n} stacionet e WieWeit? – me histori, statistika dhe ditët në rrugën e ditës.'),
    ('worker.reisen_beschreibung', 'Të gjitha ditët e WieWeit?: rruga e ditës, pyetjet dhe përgjigjet më të shpeshta të çdo dite.'),
    ('server.von_nach_falsch', 'Nisja/destinacioni nuk i përkasin rrugës së ditës'),
    ('worker.jetzt_spielen', 'Te udhëtimi i sotëm'),
    ('spiel.zur_bundesliga', 'Te loja'),
    ('tipp.liga_zusammen', 'Të gjitha kutitë që pushtuat bashkë atë ditë – si pjesë e gjithë hartës.'),
    ('liga.wahl_aria', 'Zgjidh ligën'),
    ('ligen.spiel_auswahl', 'Liga e kësaj dite'),
    ('ligen.spiel_auswahl_statistik', 'Statistika sipas ligës'),
    ('bahnhof.einwohner_label', 'Banorë'),
    ('bahnhof.hoehe_label', 'Lartësia mbi det'),
    ('worker.heute_spielen', 'Te udhëtimi i sotëm')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sr-RS', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · danas na ruti dana.'),
    ('bahnhof.mal_im_dreieck', '× na ruti dana'),
    ('bahnhof.im_dreieck', 'Na ruti dana'),
    ('bahnhof.noch_nicht_im_dreieck', 'Ova stanica još nije bila na ruti dana – kad dođe na red, dan će se pojaviti ovde.'),
    ('bahnhof.n_mal_dreieck', '{n}× na ruti'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Danas na ruti dana'),
    ('bahnhof.liste_beschreibung', 'Sve stanice igre WieWeit? po saveznim pokrajinama – sa pričama, statistikom iz igre i danima na ruti dana.'),
    ('worker.bahnhoefe_alle', 'Svih {n} stanica igre WieWeit? – sa pričama, statistikom i danima na ruti dana.'),
    ('worker.reisen_beschreibung', 'Svi dani igre WieWeit?: ruta dana, pitanja i najčešći odgovori svakog dana.'),
    ('server.von_nach_falsch', 'Polazište/odredište ne pripadaju ruti dana'),
    ('worker.jetzt_spielen', 'Na današnju vožnju'),
    ('spiel.zur_bundesliga', 'Na igru'),
    ('tipp.liga_zusammen', 'Sva polja koja ste tog dana zajedno osvojili – kao udeo cele karte.'),
    ('liga.wahl_aria', 'Izaberi ligu'),
    ('ligen.spiel_auswahl', 'Liga ovog dana'),
    ('ligen.spiel_auswahl_statistik', 'Statistika po ligi'),
    ('bahnhof.einwohner_label', 'Stanovnika'),
    ('bahnhof.hoehe_label', 'Nadmorska visina'),
    ('worker.heute_spielen', 'Na današnju vožnju')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sv-SE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · på dagens sträcka i dag.'),
    ('bahnhof.mal_im_dreieck', '× på dagens sträcka'),
    ('bahnhof.im_dreieck', 'På dagens sträcka'),
    ('bahnhof.noch_nicht_im_dreieck', 'Den här stationen har ännu inte varit på dagens sträcka – när den är det visas dagen här.'),
    ('bahnhof.n_mal_dreieck', '{n}× på sträckan'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 I dag på dagens sträcka'),
    ('bahnhof.liste_beschreibung', 'Alla WieWeit?-stationer per delstat – med berättelser, statistik från spelet och dagarna på dagens sträcka.'),
    ('worker.bahnhoefe_alle', 'Alla {n} WieWeit?-stationer – med berättelser, statistik och dagarna på dagens sträcka.'),
    ('worker.reisen_beschreibung', 'Alla dagar i WieWeit?: dagens sträcka, frågorna och de vanligaste svaren varje dag.'),
    ('server.von_nach_falsch', 'Start/mål hör inte till dagens sträcka'),
    ('worker.jetzt_spielen', 'Till dagens resa'),
    ('spiel.zur_bundesliga', 'Till spelet'),
    ('tipp.liga_zusammen', 'Alla rutor ni erövrade tillsammans den dagen – som andel av hela kartan.'),
    ('liga.wahl_aria', 'Välj liga'),
    ('ligen.spiel_auswahl', 'Dagens liga'),
    ('ligen.spiel_auswahl_statistik', 'Statistik per liga'),
    ('bahnhof.einwohner_label', 'Invånare'),
    ('bahnhof.hoehe_label', 'Höjd över havet'),
    ('worker.heute_spielen', 'Till dagens resa')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'tr-TR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · bugün günün güzergâhında.'),
    ('bahnhof.mal_im_dreieck', '× günün güzergâhında'),
    ('bahnhof.im_dreieck', 'Günün güzergâhında'),
    ('bahnhof.noch_nicht_im_dreieck', 'Bu istasyon henüz günün güzergâhında olmadı – olduğunda gün burada görünecek.'),
    ('bahnhof.n_mal_dreieck', '{n}× güzergâhta'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Bugün günün güzergâhında'),
    ('bahnhof.liste_beschreibung', 'WieWeit?''in tüm istasyonları eyaletlere göre – hikâyeler, oyundan istatistikler ve günün güzergâhındaki günlerle.'),
    ('worker.bahnhoefe_alle', 'WieWeit?''in {n} istasyonunun tümü – hikâyeler, istatistikler ve günün güzergâhındaki günlerle.'),
    ('worker.reisen_beschreibung', 'WieWeit?''in tüm günleri: günün güzergâhı, sorular ve her günün en sık verilen cevapları.'),
    ('server.von_nach_falsch', 'Başlangıç/varış günün güzergâhına ait değil'),
    ('worker.jetzt_spielen', 'Bugünkü yolculuğa'),
    ('spiel.zur_bundesliga', 'Oyuna'),
    ('tipp.liga_zusammen', 'O gün birlikte fethettiğiniz tüm kareler – tüm haritanın payı olarak.'),
    ('liga.wahl_aria', 'Lig seç'),
    ('ligen.spiel_auswahl', 'Bu günün ligi'),
    ('ligen.spiel_auswahl_statistik', 'Lige göre istatistik'),
    ('bahnhof.einwohner_label', 'Nüfus'),
    ('bahnhof.hoehe_label', 'Rakım'),
    ('worker.heute_spielen', 'Bugünkü yolculuğa')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'uk-UA', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · сьогодні на маршруті дня.'),
    ('bahnhof.mal_im_dreieck', '× на маршруті дня'),
    ('bahnhof.im_dreieck', 'На маршруті дня'),
    ('bahnhof.noch_nicht_im_dreieck', 'Ця станція ще не була на маршруті дня – щойно буде, день з''явиться тут.'),
    ('bahnhof.n_mal_dreieck', '{n}× на маршруті'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Сьогодні на маршруті дня'),
    ('bahnhof.liste_beschreibung', 'Усі станції WieWeit? за федеральними землями – з історіями, статистикою з гри та днями на маршруті дня.'),
    ('worker.bahnhoefe_alle', 'Усі {n} станцій WieWeit? – з історіями, статистикою та днями на маршруті дня.'),
    ('worker.reisen_beschreibung', 'Усі дні WieWeit?: маршрут дня, питання й найчастіші відповіді кожного дня.'),
    ('server.von_nach_falsch', 'Старт/фініш не належать до маршруту дня'),
    ('worker.jetzt_spielen', 'До сьогоднішньої поїздки'),
    ('spiel.zur_bundesliga', 'До гри'),
    ('tipp.liga_zusammen', 'Усі клітинки, які ви того дня завоювали разом – як частка всієї мапи.'),
    ('liga.wahl_aria', 'Обери лігу'),
    ('ligen.spiel_auswahl', 'Ліга цього дня'),
    ('ligen.spiel_auswahl_statistik', 'Статистика за лігою'),
    ('bahnhof.einwohner_label', 'Мешканці'),
    ('bahnhof.hoehe_label', 'Висота над рівнем моря'),
    ('worker.heute_spielen', 'До сьогоднішньої поїздки')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

-- 4) varijante s vlastitim retkom

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'bs-BA', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('bahnhof.heute_im_dreieck', '{ort} · danas na ruti dana.'),
    ('bahnhof.mal_im_dreieck', '× na ruti dana'),
    ('bahnhof.im_dreieck', 'Na ruti dana'),
    ('bahnhof.noch_nicht_im_dreieck', 'Ova stanica još nije bila na ruti dana – kad dođe na red, dan će se pojaviti ovdje.'),
    ('bahnhof.n_mal_dreieck', '{n}× na ruti'),
    ('bahnhof.heute_im_tagesdreieck', '🎫 Danas na ruti dana'),
    ('bahnhof.liste_beschreibung', 'Sve stanice igre WieWeit? po saveznim pokrajinama – s pričama, statistikom iz igre i danima na ruti dana.'),
    ('worker.bahnhoefe_alle', 'Svih {n} stanica igre WieWeit? – s pričama, statistikom i danima na ruti dana.'),
    ('worker.reisen_beschreibung', 'Svi dani igre WieWeit?: ruta dana, pitanja i najčešći odgovori svakog dana.'),
    ('server.von_nach_falsch', 'Polazište/odredište ne pripadaju ruti dana')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'es-AR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('worker.jetzt_spielen', 'Al viaje de hoy'),
    ('worker.heute_spielen', 'Al viaje de hoy')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'es-MX', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.liga_zusammen', 'Todas las casillas que conquistaron juntos ese día, como parte del mapa entero.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sr-ME', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('tipp.liga_zusammen', 'Sva polja koja ste tog dana zajedno osvojili – kao udio cijele karte.'),
    ('bahnhof.noch_nicht_im_dreieck', 'Ova stanica još nije bila na ruti dana – kad dođe na red, dan će se pojaviti ovdje.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

commit;

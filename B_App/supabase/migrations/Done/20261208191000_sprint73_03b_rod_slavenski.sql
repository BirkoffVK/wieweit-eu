-- Sprint 73-03 (dopuna, 8. 12. 2026): bez muškog roda u obraćanju igraču – srpski, bosanski, slovenski, češki, slovački,
-- poljski, ukrajinski, bugarski, makedonski (+ 4 hrvatska teksta koja su promakla). Bezlični oblici („Prijava je uspjela“, „Odbijeno“,
-- „Današnja vožnja je već odvožena“); oblici množine (one/few/many/other) spajaju se s postojećima. qa = 'ki'. Zrcalo usklađeno.
begin;

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'hr-HR', v.w::jsonb, 'ki', false, now()
  from (values
    ('db.duell_selbst', '"Ne možeš igrati protiv sebe."'),
    ('db.spieler_selbst', '"Ne možeš blokirati sebe."'),
    ('konto.nicht_offiziell', '{"one":"{n} vožnja sada se vodi kao „neslužbena“ jer je istog dana već postojala ranija vožnja.","few":"{n} vožnje sada se vode kao „neslužbene“ jer je istog dana već postojala ranija vožnja.","other":"{n} vožnji sada se vodi kao „neslužbene“ jer je istog dana već postojala ranija vožnja."}'),
    ('lernen.savladano_tipp', '"Riječ je naučena kad je {n} puta zaredom pogođena – s pauzama između."')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update
   set wert = case when jsonb_typeof(t.wert) = 'object' and jsonb_typeof(excluded.wert) = 'object' then t.wert || excluded.wert else excluded.wert end,
       qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sr-RS', v.w::jsonb, 'ki', false, now()
  from (values
    ('bilanz.durchfahren', '"Pređeno:"'),
    ('db.duell_selbst', '"Ne možeš da igraš protiv sebe."'),
    ('db.spieler_selbst', '"Ne možeš da blokiraš sebe."'),
    ('db.liga_antworten_erst_fahren', '"Prvo odvozi svoju vožnju – onda vidiš odgovore drugih."'),
    ('db.probe_genutzt', '"Probni period je već iskorišćen."'),
    ('duell.du_abgelehnt', '"Odbijeno."'),
    ('duell.eingeladen', '"Poziv poslat ✓"'),
    ('duell.teilen_niederlage', '"⚔️ „WieWeit?“ duel protiv igrača {name}: poraz {stand}. Ko će me izazvati?"'),
    ('duell.teilen_sieg', '"⚔️ „WieWeit?“ duel protiv igrača {name}: pobeda {stand}! Da li se i ti usuđuješ?"'),
    ('fahrtenbuch.weit_gekommen', '"Pređeno: {km}"'),
    ('klient.gefahren', '"Vožnja tog dana: {strecke}."'),
    ('konto.abgemeldet', '"Odjava je uspela ✓ Tvoje vožnje ostaju na tvom nalogu."'),
    ('konto.angemeldet_als', '"Prijava: {email}"'),
    ('konto.angemeldet_als_titel', '"Prijava: {email}"'),
    ('konto.angemeldet_gespeichert', '"Prijava je uspela ✓ Tvoje zvanične vožnje sada su sačuvane na svim uređajima."'),
    ('konto.angemeldet_uebernommen', '"Prijava je uspela ✓ Tvoje vožnje sa ovog uređaja su preuzete."'),
    ('konto.nicht_offiziell', '{"one":"{n} vožnja se sada vodi kao „nezvanična“ jer je istog dana već postojala ranija vožnja.","few":"{n} vožnje se sada vode kao „nezvanične“ jer je istog dana već postojala ranija vožnja.","other":"{n} vožnji se sada vodi kao „nezvanične“ jer je istog dana već postojala ranija vožnja."}'),
    ('ligen.max_erstellt', '"Broj tvojih liga prijatelja je već najveći mogući ({n})."'),
    ('ligen.zum_einladen_anmelden', '"Prijavi se za pozivanje"'),
    ('mitspieler.blockiert_marke', '" · blokirano"'),
    ('server.nicht_angemeldet', '"Nema prijave"'),
    ('speicher.anderes', '"ℹ️ Današnja vožnja je već odvožena na drugom uređaju."'),
    ('start.schon_gefahren', '"🎈 Današnja vožnja je već odvožena – sad samo iz zabave."'),
    ('tipp.duell_perfekt', '"Runde u kojima su sva tri odgovora tačna."'),
    ('tipp.heimat', '"Možeš da biraš samo stanice do kojih te je već dovela neka vožnja."'),
    ('tipp.stat_halt', '"Koliko često (u % tvojih vožnji) je pređen koji deo rute. „Cilj“ = cela ruta."')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update
   set wert = case when jsonb_typeof(t.wert) = 'object' and jsonb_typeof(excluded.wert) = 'object' then t.wert || excluded.wert else excluded.wert end,
       qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sr-ME', v.w::jsonb, 'ki', false, now()
  from (values
    ('duell.teilen_sieg', '"⚔️ „WieWeit?“ duel protiv igrača {name}: pobjeda {stand}! Da li se i ti usuđuješ?"'),
    ('tipp.stat_halt', '"Koliko često (u % tvojih vožnji) je pređen koji dio rute. „Cilj“ = cijela ruta."')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update
   set wert = case when jsonb_typeof(t.wert) = 'object' and jsonb_typeof(excluded.wert) = 'object' then t.wert || excluded.wert else excluded.wert end,
       qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'bs-BA', v.w::jsonb, 'ki', false, now()
  from (values
    ('duell.teilen_niederlage', '"⚔️ „WieWeit?“ duel protiv igrača {name}: poraz {stand}. Ko će me izazvati?"'),
    ('konto.angemeldet_gespeichert', '"Prijava je uspjela ✓ Tvoje službene vožnje sada su sačuvane na svim uređajima."'),
    ('tipp.duell_perfekt', '"Runde u kojima su sva tri odgovora tačna."'),
    ('tipp.heimat', '"Možeš birati samo stanice do kojih te je već dovela neka vožnja."')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update
   set wert = case when jsonb_typeof(t.wert) = 'object' and jsonb_typeof(excluded.wert) = 'object' then t.wert || excluded.wert else excluded.wert end,
       qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sl-SI', v.w::jsonb, 'ki', false, now()
  from (values
    ('db.probe_genutzt', '"Preizkus je že izkoriščen."'),
    ('duell.du_abgelehnt', '"Zavrnjeno."'),
    ('duell.eingeladen', '"Povabilo poslano ✓"'),
    ('duell.teilen_niederlage', '"⚔️ Dvoboj „WieWeit?“ proti nasprotniku {name}: poraz {stand}. Kdo me izzove?"'),
    ('duell.teilen_sieg', '"⚔️ Dvoboj „WieWeit?“ proti nasprotniku {name}: zmaga {stand}! Si upaš tudi ti?"'),
    ('klient.gefahren', '"Vožnja tega dne: {strecke}."'),
    ('konto.abgemeldet', '"Odjava uspešna ✓ Tvoje vožnje ostanejo v tvojem računu."'),
    ('konto.angemeldet_als', '"Prijava: {email}"'),
    ('konto.angemeldet_als_titel', '"Prijava: {email}"'),
    ('konto.angemeldet_gespeichert', '"Prijava uspešna ✓ Tvoje uradne vožnje so zdaj shranjene na vseh napravah."'),
    ('konto.angemeldet_uebernommen', '"Prijava uspešna ✓ Tvoje vožnje s te naprave so prenesene."'),
    ('konto.nicht_offiziell', '{"one":"{n} vožnja je zdaj označena kot „neuradna“, ker je bila isti dan že opravljena prejšnja vožnja.","few":"{n} vožnje so zdaj označene kot „neuradne“, ker je bila isti dan že opravljena prejšnja vožnja.","other":"{n} voženj je zdaj označenih kot „neuradne“, ker je bila isti dan že opravljena prejšnja vožnja."}'),
    ('lernen.savladano_tipp', '"Beseda šteje za naučeno, ko je {n}-krat zapored pravilno odgovorjena – s premori vmes."'),
    ('ligen.max_erstellt', '"Število tvojih lig prijateljev je že največje ({n})."'),
    ('mitspieler.blockiert_marke', '" · blokirano"'),
    ('server.nicht_angemeldet', '"Prijava ni aktivna"'),
    ('speicher.anderes', '"ℹ️ Današnja vožnja je že opravljena na drugi napravi."'),
    ('start.schon_gefahren', '"🎈 Današnja vožnja je že opravljena – zdaj samo za zabavo."'),
    ('tipp.duell_perfekt', '"Krogi, v katerih so bili vsi trije odgovori pravilni."'),
    ('tipp.heimat', '"Izbereš lahko samo postaje, do katerih te je že pripeljala kakšna vožnja."'),
    ('tipp.stat_halt', '"Kako pogosto (v % tvojih voženj) je bil prevožen kateri del proge. „Cilj“ = celotna proga."'),
    ('worker.oeffentlich_hinweis', '"Javno prikazujemo le najpogostejše odgovore. Kdor je ta dan vozil, zgoraj vidi vse veljavne odgovore na svoja vprašanja."')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update
   set wert = case when jsonb_typeof(t.wert) = 'object' and jsonb_typeof(excluded.wert) = 'object' then t.wert || excluded.wert else excluded.wert end,
       qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'cs-CZ', v.w::jsonb, 'ki', false, now()
  from (values
    ('db.duell_selbst', '"Hrát proti sobě nemůžeš."'),
    ('db.spieler_selbst', '"Zablokovat sebe nemůžeš."'),
    ('db.liga_antworten_erst_fahren', '"Nejdřív odjeď svou jízdu – pak uvidíš odpovědi ostatních."'),
    ('db.probe_genutzt', '"Zkušební období už je využité."'),
    ('duell.du_abgelehnt', '"Odmítnuto."'),
    ('duell.e_gewonnen', '"🏆 Výhra!"'),
    ('duell.teilen_niederlage', '"⚔️ Duel „WieWeit?“ proti hráči {name}: prohra {stand}. Kdo mě vyzve?"'),
    ('duell.teilen_sieg', '"⚔️ Duel „WieWeit?“ proti hráči {name}: výhra {stand}! Troufneš si taky?"'),
    ('fahrtenbuch.weit_gekommen', '"Ujeto: {km}"'),
    ('klient.gefahren', '"Jízda v tento den: {strecke}."'),
    ('konto.angemeldet_als', '"Přihlášení: {email}"'),
    ('konto.angemeldet_als_titel', '"Přihlášení: {email}"'),
    ('konto.nicht_offiziell', '{"one":"{n} jízda se teď počítá jako „neoficiální“, protože ten den už proběhla dřívější jízda.","few":"{n} jízdy se teď počítají jako „neoficiální“, protože ten den už proběhla dřívější jízda.","many":"{n} jízdy se teď počítá jako „neoficiální“, protože ten den už proběhla dřívější jízda.","other":"{n} jízd se teď počítá jako „neoficiální“, protože ten den už proběhla dřívější jízda."}'),
    ('ligen.max_erstellt', '"Počet tvých lig přátel je už maximální ({n})."'),
    ('mitspieler.blockiert_marke', '" · zablokováno"'),
    ('server.nicht_angemeldet', '"Nepřihlášeno"'),
    ('speicher.anderes', '"ℹ️ Dnešní jízda už proběhla na jiném zařízení."'),
    ('start.schon_gefahren', '"🎈 Dnešní jízda už proběhla – teď jen pro zábavu."'),
    ('tipp.duell_perfekt', '"Kola, ve kterých byly všechny tři odpovědi správně."'),
    ('tipp.heimat', '"Vybrat můžeš jen nádraží, kam tě už dovezla nějaká jízda."'),
    ('tipp.stat_halt', '"Jak často (v % tvých jízd) byla zvládnuta která část trasy. „Cíl“ = celá trasa."'),
    ('worker.oeffentlich_hinweis', '"Veřejně ukazujeme jen nejčastější odpovědi. Kdo v ten den jel, vidí nahoře všechny platné odpovědi na své otázky."')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update
   set wert = case when jsonb_typeof(t.wert) = 'object' and jsonb_typeof(excluded.wert) = 'object' then t.wert || excluded.wert else excluded.wert end,
       qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sk-SK', v.w::jsonb, 'ki', false, now()
  from (values
    ('bilanz.felder_erobert', '{"one":"{n} políčko dobyté","few":"{n} políčka dobyté","many":"{n} políčka dobytého","other":"{n} políčok dobytých"}'),
    ('db.liga_antworten_erst_fahren', '"Najprv odjazdi svoju jazdu – potom uvidíš odpovede ostatných."'),
    ('db.probe_genutzt', '"Skúšobné obdobie je už využité."'),
    ('duell.du_abgelehnt', '"Odmietnuté."'),
    ('duell.e_gewonnen', '"🏆 Výhra!"'),
    ('duell.eingeladen', '"Pozvánka odoslaná ✓"'),
    ('duell.teilen_niederlage', '"⚔️ Duel „WieWeit?“ proti hráčovi {name}: prehra {stand}. Kto ma vyzve?"'),
    ('duell.teilen_sieg', '"⚔️ Duel „WieWeit?“ proti hráčovi {name}: výhra {stand}! Trúfneš si aj ty?"'),
    ('klient.gefahren', '"Jazda v tento deň: {strecke}."'),
    ('konto.abgemeldet', '"Odhlásenie prebehlo ✓ Tvoje jazdy zostávajú v tvojom účte."'),
    ('konto.angemeldet_als', '"Prihlásenie: {email}"'),
    ('konto.angemeldet_als_titel', '"Prihlásenie: {email}"'),
    ('konto.angemeldet_gespeichert', '"Prihlásenie prebehlo ✓ Tvoje oficiálne jazdy sú teraz uložené na všetkých zariadeniach."'),
    ('konto.angemeldet_uebernommen', '"Prihlásenie prebehlo ✓ Tvoje jazdy z tohto zariadenia boli prenesené."'),
    ('konto.nicht_offiziell', '{"one":"{n} jazda sa teraz počíta ako „neoficiálna“, pretože v ten deň už bola skoršia jazda.","few":"{n} jazdy sa teraz počítajú ako „neoficiálne“, pretože v ten deň už bola skoršia jazda.","many":"{n} jazdy sa teraz počíta ako „neoficiálne“, pretože v ten deň už bola skoršia jazda.","other":"{n} jázd sa teraz počíta ako „neoficiálne“, pretože v ten deň už bola skoršia jazda."}'),
    ('ligen.max_erstellt', '"Počet tvojich vlastných líg priateľov je už maximálny ({n})."'),
    ('mitspieler.blockiert_marke', '" · zablokované"'),
    ('server.nicht_angemeldet', '"Bez prihlásenia"'),
    ('speicher.anderes', '"ℹ️ Dnešná jazda už prebehla na inom zariadení."'),
    ('start.schon_gefahren', '"🎈 Dnešná jazda už prebehla – teraz len pre zábavu."'),
    ('tipp.duell_perfekt', '"Kolá, v ktorých boli všetky tri odpovede správne."'),
    ('tipp.heimat', '"Môžeš si vybrať iba stanice, kam ťa už priviezla nejaká jazda."'),
    ('tipp.stat_halt', '"Ako často (v % tvojich jázd) bola zvládnutá ktorá časť trate. „Cieľ“ = celá trať."'),
    ('worker.oeffentlich_hinweis', '"Verejne ukazujeme len najčastejšie odpovede. Kto v tento deň jazdil, hore vidí všetky platné odpovede na svoje otázky."')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update
   set wert = case when jsonb_typeof(t.wert) = 'object' and jsonb_typeof(excluded.wert) = 'object' then t.wert || excluded.wert else excluded.wert end,
       qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pl-PL', v.w::jsonb, 'ki', false, now()
  from (values
    ('db.duell_selbst', '"Nie możesz grać przeciwko sobie."'),
    ('db.spieler_selbst', '"Nie możesz zablokować siebie."'),
    ('db.liga_antworten_erst_fahren', '"Najpierw odbądź swój przejazd – potem zobaczysz odpowiedzi innych."'),
    ('db.probe_genutzt', '"Okres próbny został już wykorzystany."'),
    ('duell.du_abgelehnt', '"Wyzwanie odrzucone."'),
    ('duell.teilen_niederlage', '"⚔️ Pojedynek „WieWeit?” · {name}: porażka {stand}. Kto mnie wyzwie?"'),
    ('duell.teilen_sieg', '"⚔️ Pojedynek „WieWeit?” · {name}: wygrana {stand}! Odważysz się?"'),
    ('klient.gefahren', '"Przejazd tego dnia: {strecke}."'),
    ('konto.nicht_offiziell', '{"one":"{n} przejazd liczy się teraz jako „nieoficjalny”, bo tego dnia był już wcześniejszy przejazd.","few":"{n} przejazdy liczą się teraz jako „nieoficjalne”, bo tego dnia był już wcześniejszy przejazd.","many":"{n} przejazdów liczy się teraz jako „nieoficjalne”, bo tego dnia był już wcześniejszy przejazd.","other":"{n} przejazdu liczy się teraz jako „nieoficjalne”, bo tego dnia był już wcześniejszy przejazd."}'),
    ('ligen.max_erstellt', '"Liczba twoich lig znajomych jest już maksymalna ({n})."'),
    ('mitspieler.blockiert_marke', '" · zablokowano"'),
    ('speicher.anderes', '"ℹ️ Dzisiejszy przejazd odbył się już na innym urządzeniu."'),
    ('start.schon_gefahren', '"🎈 Dzisiejszy przejazd już się odbył – teraz tylko dla zabawy."'),
    ('tipp.duell_perfekt', '"Rundy, w których wszystkie trzy odpowiedzi były poprawne."'),
    ('tipp.heimat', '"Możesz wybrać tylko stacje, do których dotarł już któryś twój przejazd."'),
    ('tipp.stat_halt', '"Jak często (w % twoich przejazdów) pokonana została dana część trasy. „Cel” = cała trasa."'),
    ('worker.oeffentlich_hinweis', '"Publicznie pokazujemy tylko najczęstsze odpowiedzi. Kto jechał tego dnia, widzi powyżej wszystkie poprawne odpowiedzi na swoje pytania."')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update
   set wert = case when jsonb_typeof(t.wert) = 'object' and jsonb_typeof(excluded.wert) = 'object' then t.wert || excluded.wert else excluded.wert end,
       qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'uk-UA', v.w::jsonb, 'ki', false, now()
  from (values
    ('db.liga_antworten_erst_fahren', '"Спершу проїдь свою поїздку – тоді побачиш відповіді інших."'),
    ('db.probe_genutzt', '"Пробний період уже використано."'),
    ('duell.du_abgelehnt', '"Виклик відхилено."'),
    ('duell.teilen_niederlage', '"⚔️ Дуель у «WieWeit?» · {name}: поразка {stand}. Хто кине мені виклик?"'),
    ('duell.teilen_sieg', '"⚔️ Дуель у «WieWeit?» · {name}: перемога {stand}! А ти наважишся?"'),
    ('fahrtenbuch.weit_gekommen', '"Проїхано: {km}"'),
    ('klient.gefahren', '"Поїздка цього дня: {strecke}."'),
    ('konto.abgemeldet', '"Вихід виконано ✓ Твої поїздки залишаються в обліковому записі."'),
    ('konto.angemeldet_als', '"Вхід: {email}"'),
    ('konto.angemeldet_als_titel', '"Вхід: {email}"'),
    ('konto.nicht_offiziell', '{"one":"{n} поїздка тепер вважається «неофіційною», бо того дня вже була раніша поїздка.","few":"{n} поїздки тепер вважаються «неофіційними», бо того дня вже була раніша поїздка.","many":"{n} поїздок тепер вважаються «неофіційними», бо того дня вже була раніша поїздка.","other":"{n} поїздки тепер вважаються «неофіційними», бо того дня вже була раніша поїздка."}'),
    ('lernen.savladano_tipp', '"Слово вважається вивченим, коли на нього {n} разів поспіль дано правильну відповідь – з перервами між ними."'),
    ('ligen.max_erstellt', '"Кількість твоїх ліг друзів уже максимальна ({n})."'),
    ('speicher.anderes', '"ℹ️ Сьогоднішню поїздку вже зроблено на іншому пристрої."'),
    ('start.schon_gefahren', '"🎈 Сьогоднішню поїздку вже зроблено – тепер лише для розваги."'),
    ('tipp.duell_perfekt', '"Раунди, у яких усі три відповіді правильні."'),
    ('tipp.heimat', '"Можна обрати лише станції, до яких уже довозила якась поїздка."'),
    ('tipp.stat_halt', '"Як часто (у % твоїх поїздок) долалася та чи інша частина маршруту. «Фініш» = увесь маршрут."'),
    ('worker.oeffentlich_hinweis', '"Публічно ми показуємо лише найчастіші відповіді. Хто їхав цього дня, вгорі побачить усі правильні відповіді на свої запитання."')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update
   set wert = case when jsonb_typeof(t.wert) = 'object' and jsonb_typeof(excluded.wert) = 'object' then t.wert || excluded.wert else excluded.wert end,
       qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'bg-BG', v.w::jsonb, 'ki', false, now()
  from (values
    ('db.liga_antworten_erst_fahren', '"Първо направи своето пътуване – тогава ще видиш отговорите на другите."'),
    ('db.probe_genutzt', '"Пробният период вече е използван."'),
    ('duell.eingeladen', '"Поканата е изпратена ✓"'),
    ('klient.gefahren', '"Пътуване в този ден: {strecke}."'),
    ('konto.angemeldet_als', '"Вход: {email}"'),
    ('konto.angemeldet_als_titel', '"Вход: {email}"'),
    ('konto.nicht_offiziell', '{"one":"{n} пътуване вече се брои за „неофициално“, защото този ден вече е имало по-ранно пътуване.","other":"{n} пътувания вече се броят за „неофициални“, защото този ден вече е имало по-ранно пътуване."}'),
    ('lernen.savladano_tipp', '"Една дума се смята за научена, когато е позната правилно {n} пъти подред – с почивки между тях."'),
    ('ligen.max_erstellt', '"Броят на твоите лиги с приятели вече е максимален ({n})."'),
    ('mitspieler.blockiert_marke', '" · блокирано"'),
    ('server.nicht_angemeldet', '"Няма вход"'),
    ('speicher.anderes', '"ℹ️ Днешното пътуване вече е направено на друго устройство."'),
    ('tipp.duell_perfekt', '"Рундове, в които и трите отговора са верни."'),
    ('tipp.heimat', '"Можеш да избираш само гари, до които вече те е довело пътуване."'),
    ('tipp.stat_halt', '"Колко често (в % от пътуванията ти) е изминавана всяка част от маршрута. „Цел“ = целият маршрут."'),
    ('worker.oeffentlich_hinweis', '"Публично показваме само най-честите отговори. Който е пътувал в този ден, горе вижда всички валидни отговори на своите въпроси."')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update
   set wert = case when jsonb_typeof(t.wert) = 'object' and jsonb_typeof(excluded.wert) = 'object' then t.wert || excluded.wert else excluded.wert end,
       qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'mk-MK', v.w::jsonb, 'ki', false, now()
  from (values
    ('db.duell_selbst', '"Не можеш да играш против себе."'),
    ('db.spieler_selbst', '"Не можеш да се блокираш себе си."'),
    ('db.liga_antworten_erst_fahren', '"Најпрво направи го своето возење – потоа ќе ги видиш одговорите на другите."'),
    ('duell.eingeladen', '"Поканата е испратена ✓"'),
    ('konto.abgemeldet', '"Одјавата успеа ✓ Твоите возења остануваат во твојата сметка."'),
    ('konto.angemeldet_als', '"Најава: {email}"'),
    ('konto.angemeldet_als_titel', '"Најава: {email}"'),
    ('konto.angemeldet_gespeichert', '"Најавата успеа ✓ Твоите официјални возења сега се зачувани на сите уреди."'),
    ('konto.angemeldet_uebernommen', '"Најавата успеа ✓ Твоите возења од овој уред се префрлени."'),
    ('mitspieler.blockiert_marke', '" · блокирано"'),
    ('server.nicht_angemeldet', '"Нема најава"'),
    ('tipp.heimat', '"Можеш да избереш само станици до кои веќе те донело некое возење."'),
    ('tipp.stat_halt', '"Колку често (во % од твоите возења) е поминат секој дел од трасата. „Цел“ = целата траса."')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update
   set wert = case when jsonb_typeof(t.wert) = 'object' and jsonb_typeof(excluded.wert) = 'object' then t.wert || excluded.wert else excluded.wert end,
       qa = 'ki', veraltet = false, geaendert = now();

commit;

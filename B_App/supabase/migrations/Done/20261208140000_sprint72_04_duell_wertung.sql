-- Sprint 72-04 (8. 12. 2026): ocjena u duelu (Elo, počinje s 1000) bila je prikazana kao mjesto na ljestvici
-- (hr „1000. mjesto“, „Poredak“, de „Rang 1000“). Novo: de „Wertung“, hr „Ocjena“, en „Rating“ … u svim jezicima sučelja igre;
-- mjesto na ljestvici („Platz“ / „Mjesto“) ostaje. Ključevi: duell.st_rang, duell.rang_text, duell.rang_aenderung, duell.st_verlauf_sr,
-- duell.st_rang_max, tipp.duell_rang_max, tipp.duell_rang_label, tipp.duell_platz, tipp.duell_rangliste.
-- Njemački izvor: qa ostaje; prijevodi: qa = 'ki', veraltet = false. Datoteke web/texte/ su već usklađene (zrcalo).
begin;

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'bg-BG', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Рейтинг'),
    ('duell.rang_text', 'Рейтинг {n}'),
    ('duell.rang_aenderung', '· Рейтинг {a} → {b}'),
    ('duell.st_verlauf_sr', 'Развитие на рейтинга: от {a} до {b}'),
    ('duell.st_rang_max', 'Най-висок рейтинг'),
    ('tipp.duell_rang_max', 'Най-високият ти рейтинг след дуел.'),
    ('tipp.duell_rang_label', 'Как се изчислява рейтингът?'),
    ('tipp.duell_platz', 'Мястото ти в класирането сред всички играчи с профил. Брои се само рейтингът.'),
    ('tipp.duell_rangliste', 'Брои се само рейтингът. При „Всички“ са играчите с профил и брой дуели поне {n}, а в лига с приятели – всички членове с поне един дуел.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'cs-CZ', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Hodnocení'),
    ('duell.rang_text', 'Hodnocení {n}'),
    ('duell.rang_aenderung', '· Hodnocení {a} → {b}'),
    ('duell.st_verlauf_sr', 'Vývoj hodnocení: z {a} na {b}'),
    ('duell.st_rang_max', 'Nejvyšší hodnocení'),
    ('tipp.duell_rang_max', 'Tvoje nejvyšší hodnocení po duelu.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'da-DK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Rating'),
    ('duell.rang_text', 'Rating {n}'),
    ('duell.rang_aenderung', '· Rating {a} → {b}'),
    ('duell.st_verlauf_sr', 'Ratingudvikling: fra {a} til {b}'),
    ('duell.st_rang_max', 'Bedste rating'),
    ('tipp.duell_rang_max', 'Din højeste rating efter en duel.'),
    ('tipp.duell_rang_label', 'Hvordan beregnes ratingen?')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'de-DE', to_jsonb(v.w), 'quelle', false, now()
  from (values
    ('duell.st_rang', 'Wertung'),
    ('duell.rang_text', 'Wertung {n}'),
    ('duell.rang_aenderung', '· Wertung {a} → {b}'),
    ('duell.st_verlauf_sr', 'Wertungsverlauf: von {a} auf {b}'),
    ('duell.st_rang_max', 'Beste Wertung'),
    ('tipp.duell_rang_max', 'Deine höchste Wertung nach einem Duell.'),
    ('tipp.duell_rang_label', 'Wie wird die Wertung berechnet?'),
    ('tipp.duell_platz', 'Dein Platz unter allen Spielern mit Konto auf der Rangliste. Es zählt nur die Wertung.'),
    ('tipp.duell_rangliste', 'Es zählt nur die Wertung. Bei „Alle“ stehen Spieler mit Konto ab {n} Duellen, in einer Freundesliga alle Mitglieder mit mindestens einem Duell.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = t.qa, veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'el-GR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Βαθμολογία'),
    ('duell.rang_text', 'Βαθμολογία {n}'),
    ('duell.rang_aenderung', '· Βαθμολογία {a} → {b}'),
    ('duell.st_verlauf_sr', 'Εξέλιξη βαθμολογίας: από {a} σε {b}'),
    ('duell.st_rang_max', 'Καλύτερη βαθμολογία'),
    ('tipp.duell_rang_max', 'Η υψηλότερη βαθμολογία σου μετά από μονομαχία.'),
    ('tipp.duell_rang_label', 'Πώς υπολογίζεται η βαθμολογία;')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'en-GB', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Rating'),
    ('duell.rang_text', 'Rating {n}'),
    ('duell.rang_aenderung', '· Rating {a} → {b}'),
    ('duell.st_verlauf_sr', 'Rating history: from {a} to {b}'),
    ('duell.st_rang_max', 'Best rating'),
    ('tipp.duell_rang_max', 'Your highest rating after a duel.'),
    ('tipp.duell_rang_label', 'How is the rating calculated?'),
    ('tipp.duell_platz', 'Your place on the leaderboard among all players with an account. Only the rating counts.'),
    ('tipp.duell_rangliste', 'Only the rating counts. “All” shows players with an account and at least {n} duels; a friends league shows all members with at least one duel.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'es-ES', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Puntuación'),
    ('duell.rang_text', 'Puntuación {n}'),
    ('duell.rang_aenderung', '· Puntuación {a} → {b}'),
    ('duell.st_verlauf_sr', 'Evolución de la puntuación: de {a} a {b}'),
    ('duell.st_rang_max', 'Mejor puntuación'),
    ('tipp.duell_rang_max', 'Tu puntuación más alta tras un duelo.'),
    ('tipp.duell_rang_label', '¿Cómo se calcula la puntuación?'),
    ('tipp.duell_platz', 'Tu puesto en la clasificación entre todos los jugadores con cuenta. Solo cuenta la puntuación.'),
    ('tipp.duell_rangliste', 'Solo cuenta la puntuación. En «Todos» aparecen los jugadores con cuenta y al menos {n} duelos; en una liga de amigos, todos los miembros con al menos un duelo.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'et-EE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Reiting'),
    ('duell.rang_text', 'Reiting {n}'),
    ('duell.rang_aenderung', '· Reiting {a} → {b}'),
    ('duell.st_verlauf_sr', 'Reitingu käik: {a} → {b}'),
    ('duell.st_rang_max', 'Parim reiting'),
    ('tipp.duell_rang_max', 'Sinu kõrgeim reiting pärast duelli.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'fi-FI', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Luokitus'),
    ('duell.rang_text', 'Luokitus {n}'),
    ('duell.rang_aenderung', '· Luokitus {a} → {b}'),
    ('duell.st_verlauf_sr', 'Luokituksen kehitys: {a} → {b}'),
    ('duell.st_rang_max', 'Paras luokitus'),
    ('tipp.duell_rang_max', 'Korkein luokituksesi kaksintaistelun jälkeen.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'fr-FR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Cote'),
    ('duell.rang_text', 'Cote {n}'),
    ('duell.rang_aenderung', '· Cote {a} → {b}'),
    ('duell.st_verlauf_sr', 'Évolution de la cote : de {a} à {b}'),
    ('duell.st_rang_max', 'Meilleure cote'),
    ('tipp.duell_rang_max', 'Ta cote la plus élevée après un duel.'),
    ('tipp.duell_rang_label', 'Comment la cote est-elle calculée ?'),
    ('tipp.duell_platz', 'Ta place au classement parmi tous les joueurs avec un compte. Seule la cote compte.'),
    ('tipp.duell_rangliste', 'Seule la cote compte. Dans « Tous » figurent les joueurs avec un compte dès {n} duels ; dans une ligue d''amis, tous les membres ayant au moins un duel.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'ga-IE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Rátáil'),
    ('duell.rang_text', 'Rátáil {n}'),
    ('duell.rang_aenderung', '· Rátáil {a} → {b}'),
    ('duell.st_verlauf_sr', 'Stair na rátála: ó {a} go {b}'),
    ('duell.st_rang_max', 'An rátáil is fearr'),
    ('tipp.duell_rang_max', 'Do rátáil is airde tar éis comhraic aonair.'),
    ('tipp.duell_rang_label', 'Conas a ríomhtar an rátáil?'),
    ('tipp.duell_platz', 'D''áit ar an gclár ceannais i measc na n-imreoirí uile a bhfuil cuntas acu. Is í an rátáil amháin a chomhairtear.'),
    ('tipp.duell_rangliste', 'Is í an rátáil amháin a chomhairtear. Faoi “Gach duine” tá imreoirí a bhfuil cuntas acu (comhraic aonair: {n}+); i sraith cairde, na baill uile a d''imir comhrac aonair amháin ar a laghad.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'hr-HR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Ocjena'),
    ('duell.rang_text', 'Ocjena {n}'),
    ('duell.rang_aenderung', '· Ocjena {a} → {b}'),
    ('duell.st_verlauf_sr', 'Tijek ocjene: s {a} na {b}'),
    ('duell.st_rang_max', 'Najbolja ocjena'),
    ('tipp.duell_rang_max', 'Tvoja najviša ocjena nakon duela.'),
    ('tipp.duell_rang_label', 'Kako se računa ocjena?'),
    ('tipp.duell_platz', 'Tvoje mjesto među svim igračima s računom na ljestvici. Važna je samo ocjena.'),
    ('tipp.duell_rangliste', 'Važna je samo ocjena. Pod „Svi“ su igrači s računom od {n} duela, a u ligi prijatelja svi članovi s barem jednim duelom.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'hu-HU', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Pontszám'),
    ('duell.rang_text', 'Pontszám: {n}'),
    ('duell.rang_aenderung', '· Pontszám {a} → {b}'),
    ('duell.st_verlauf_sr', 'Pontszám alakulása: {a} → {b}'),
    ('duell.st_rang_max', 'Legjobb pontszám'),
    ('tipp.duell_rang_max', 'A legmagasabb pontszámod egy párbaj után.'),
    ('tipp.duell_rang_label', 'Hogyan számoljuk a pontszámot?'),
    ('tipp.duell_platz', 'A helyezésed a ranglistán az összes fiókkal rendelkező játékos között. Csak a pontszám számít.'),
    ('tipp.duell_rangliste', 'Csak a pontszám számít. A „Mindenki” alatt a fiókkal rendelkező, legalább {n} párbajt játszott játékosok szerepelnek, baráti ligában pedig minden tag, akinek legalább egy párbaja van.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'is-IS', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Stig'),
    ('duell.rang_text', 'Stig {n}'),
    ('duell.rang_aenderung', '· Stig {a} → {b}'),
    ('duell.st_verlauf_sr', 'Þróun stiga: frá {a} í {b}'),
    ('duell.st_rang_max', 'Flest stig'),
    ('tipp.duell_rang_max', 'Hæstu stigin þín eftir einvígi.'),
    ('tipp.duell_rang_label', 'Hvernig eru stigin reiknuð?'),
    ('tipp.duell_platz', 'Sæti þitt á stöðulistanum meðal allra leikmanna með reikning. Aðeins stigin gilda.'),
    ('tipp.duell_rangliste', 'Aðeins stigin gilda. Undir „Allir“ eru leikmenn með reikning og minnst {n} einvígi, í vinadeild allir meðlimir með minnst eitt einvígi.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'it-IT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Punteggio'),
    ('duell.rang_text', 'Punteggio {n}'),
    ('duell.rang_aenderung', '· Punteggio {a} → {b}'),
    ('duell.st_verlauf_sr', 'Andamento del punteggio: da {a} a {b}'),
    ('duell.st_rang_max', 'Punteggio migliore'),
    ('tipp.duell_rang_max', 'Il tuo punteggio più alto dopo un duello.'),
    ('tipp.duell_rang_label', 'Come si calcola il punteggio?'),
    ('tipp.duell_platz', 'La tua posizione in classifica tra tutti i giocatori con account. Conta solo il punteggio.'),
    ('tipp.duell_rangliste', 'Conta solo il punteggio. In «Tutti» ci sono i giocatori con account e almeno {n} duelli; in una lega di amici tutti i membri con almeno un duello.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'la-VA', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Aestimatio'),
    ('duell.rang_text', 'Aestimatio {n}'),
    ('duell.rang_aenderung', '· Aestimatio {a} → {b}'),
    ('duell.st_verlauf_sr', 'Cursus aestimationis: ab {a} ad {b}'),
    ('duell.st_rang_max', 'Summa aestimatio'),
    ('tipp.duell_rang_max', 'Summa aestimatio tua post certamen.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'lt-LT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Reitingas'),
    ('duell.rang_text', 'Reitingas {n}'),
    ('duell.rang_aenderung', '· Reitingas {a} → {b}'),
    ('duell.st_verlauf_sr', 'Reitingo kitimas: nuo {a} iki {b}'),
    ('duell.st_rang_max', 'Geriausias reitingas'),
    ('tipp.duell_rang_max', 'Tavo aukščiausias reitingas po dvikovos.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'lv-LV', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Reitings'),
    ('duell.rang_text', 'Reitings {n}'),
    ('duell.rang_aenderung', '· Reitings {a} → {b}'),
    ('duell.st_verlauf_sr', 'Reitinga izmaiņas: no {a} līdz {b}'),
    ('duell.st_rang_max', 'Labākais reitings'),
    ('tipp.duell_rang_max', 'Tavs augstākais reitings pēc dueļa.'),
    ('tipp.duell_rang_label', 'Kā aprēķina reitingu?'),
    ('tipp.duell_platz', 'Tava vieta rangu tabulā starp visiem spēlētājiem ar kontu. Skaitās tikai reitings.'),
    ('tipp.duell_rangliste', 'Skaitās tikai reitings. Sadaļā "Visi" ir spēlētāji ar kontu, kuriem dueļu skaits ir vismaz {n}, draugu līgā – visi dalībnieki ar vismaz vienu dueli.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'mk-MK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Рејтинг'),
    ('duell.rang_text', 'Рејтинг {n}'),
    ('duell.rang_aenderung', '· Рејтинг {a} → {b}'),
    ('duell.st_verlauf_sr', 'Тек на рејтингот: од {a} до {b}'),
    ('duell.st_rang_max', 'Најдобар рејтинг'),
    ('tipp.duell_rang_max', 'Твојот највисок рејтинг по дуел.'),
    ('tipp.duell_rang_label', 'Како се пресметува рејтингот?'),
    ('tipp.duell_platz', 'Твоето место на ранг-листата меѓу сите играчи со сметка. Се брои само рејтингот.'),
    ('tipp.duell_rangliste', 'Се брои само рејтингот. Под „Сите“ се играчите со сметка и најмалку {n} дуели, во лига на пријатели сите членови со барем еден дуел.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'mt-MT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Punteġġ'),
    ('duell.rang_text', 'Punteġġ {n}'),
    ('duell.rang_aenderung', '· Punteġġ {a} → {b}'),
    ('duell.st_verlauf_sr', 'Żvilupp tal-punteġġ: minn {a} għal {b}'),
    ('duell.st_rang_max', 'L-aqwa punteġġ'),
    ('tipp.duell_rang_max', 'L-ogħla punteġġ tiegħek wara duell.'),
    ('tipp.duell_rang_label', 'Kif jiġi kkalkulat il-punteġġ?'),
    ('tipp.duell_platz', 'Il-post tiegħek fil-klassifika fost il-plejers kollha b''kont. Jgħodd il-punteġġ biss.'),
    ('tipp.duell_rangliste', 'Jgħodd il-punteġġ biss. Taħt “Kulħadd” hemm il-plejers b''kont (duelli: mill-inqas {n}); f''lega tal-ħbieb, il-membri kollha b''mill-inqas duell wieħed.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'nb-NO', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Rating'),
    ('duell.rang_text', 'Rating {n}'),
    ('duell.rang_aenderung', '· Rating {a} → {b}'),
    ('duell.st_verlauf_sr', 'Ratingutvikling: fra {a} til {b}'),
    ('duell.st_rang_max', 'Beste rating'),
    ('tipp.duell_rang_max', 'Din høyeste rating etter en duell.'),
    ('tipp.duell_rang_label', 'Hvordan beregnes ratingen?'),
    ('tipp.duell_platz', 'Plassen din på rangeringen blant alle spillere med konto. Bare ratingen teller.'),
    ('tipp.duell_rangliste', 'Bare ratingen teller. Under «Alle» står spillere med konto og {n}+ dueller, i en venneliga alle medlemmer med minst én duell.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'nl-NL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Rating'),
    ('duell.rang_text', 'Rating {n}'),
    ('duell.rang_aenderung', '· Rating {a} → {b}'),
    ('duell.st_verlauf_sr', 'Ratingverloop: van {a} naar {b}'),
    ('duell.st_rang_max', 'Beste rating'),
    ('tipp.duell_rang_max', 'Je hoogste rating na een duel.'),
    ('tipp.duell_rang_label', 'Hoe wordt de rating berekend?'),
    ('tipp.duell_platz', 'Je plaats op de ranglijst tussen alle spelers met een account. Alleen de rating telt.'),
    ('tipp.duell_rangliste', 'Alleen de rating telt. Bij “Iedereen” staan spelers met een account vanaf {n} duels, in een vriendencompetitie alle leden met minstens één duel.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pl-PL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Punktacja'),
    ('duell.rang_text', 'Punktacja {n}'),
    ('duell.rang_aenderung', '· Punktacja {a} → {b}'),
    ('duell.st_verlauf_sr', 'Zmiana punktacji: z {a} na {b}'),
    ('duell.st_rang_max', 'Najlepsza punktacja'),
    ('tipp.duell_rang_max', 'Twoja najwyższa punktacja po pojedynku.'),
    ('tipp.duell_rang_label', 'Jak liczona jest punktacja?'),
    ('tipp.duell_platz', 'Twoje miejsce w rankingu wśród wszystkich graczy z kontem. Liczy się tylko punktacja.'),
    ('tipp.duell_rangliste', 'Liczy się tylko punktacja. W „Wszyscy” są gracze z kontem od {n} pojedynków, w lidze znajomych wszyscy członkowie z co najmniej jednym pojedynkiem.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pt-BR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Pontuação'),
    ('duell.rang_text', 'Pontuação {n}'),
    ('duell.rang_aenderung', '· Pontuação {a} → {b}'),
    ('duell.st_verlauf_sr', 'Evolução da pontuação: de {a} para {b}'),
    ('duell.st_rang_max', 'Melhor pontuação'),
    ('tipp.duell_rang_max', 'Sua maior pontuação após um duelo.'),
    ('tipp.duell_rang_label', 'Como a pontuação é calculada?'),
    ('tipp.duell_platz', 'Sua posição no ranking entre todos os jogadores com conta. Só a pontuação conta.'),
    ('tipp.duell_rangliste', 'Só a pontuação conta. Em "Todos" aparecem jogadores com conta e pelo menos {n} duelos; numa liga de amigos, todos os membros com pelo menos um duelo.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'pt-PT', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Pontuação'),
    ('duell.rang_text', 'Pontuação {n}'),
    ('duell.rang_aenderung', '· Pontuação {a} → {b}'),
    ('duell.st_verlauf_sr', 'Evolução da pontuação: de {a} para {b}'),
    ('duell.st_rang_max', 'Melhor pontuação'),
    ('tipp.duell_rang_max', 'A tua pontuação mais alta depois de um duelo.'),
    ('tipp.duell_rang_label', 'Como é calculada a pontuação?')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'ro-RO', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Punctaj'),
    ('duell.rang_text', 'Punctaj {n}'),
    ('duell.rang_aenderung', '· Punctaj {a} → {b}'),
    ('duell.st_verlauf_sr', 'Evoluția punctajului: de la {a} la {b}'),
    ('duell.st_rang_max', 'Cel mai bun punctaj'),
    ('tipp.duell_rang_max', 'Cel mai mare punctaj al tău după un duel.'),
    ('tipp.duell_rang_label', 'Cum se calculează punctajul?'),
    ('tipp.duell_platz', 'Locul tău în clasament printre toți jucătorii cu cont. Contează doar punctajul.'),
    ('tipp.duell_rangliste', 'Contează doar punctajul. La „Toți” apar jucătorii cu cont care au atins pragul de dueluri ({n}), într-o ligă de prieteni toți membrii cu cel puțin un duel.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sk-SK', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Hodnotenie'),
    ('duell.rang_text', 'Hodnotenie {n}'),
    ('duell.rang_aenderung', '· Hodnotenie {a} → {b}'),
    ('duell.st_verlauf_sr', 'Vývoj hodnotenia: z {a} na {b}'),
    ('duell.st_rang_max', 'Najvyššie hodnotenie'),
    ('tipp.duell_rang_max', 'Tvoje najvyššie hodnotenie po dueli.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sl-SI', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Ocena'),
    ('duell.rang_text', 'Ocena {n}'),
    ('duell.rang_aenderung', '· Ocena {a} → {b}'),
    ('duell.st_verlauf_sr', 'Potek ocene: z {a} na {b}'),
    ('duell.st_rang_max', 'Najboljša ocena'),
    ('tipp.duell_rang_max', 'Tvoja najvišja ocena po dvoboju.'),
    ('tipp.duell_rang_label', 'Kako se izračuna ocena?'),
    ('tipp.duell_platz', 'Tvoje mesto na lestvici med vsemi igralci z računom. Šteje samo ocena.'),
    ('tipp.duell_rangliste', 'Šteje samo ocena. Pri „Vsi“ so igralci z računom in vsaj {n} dvoboji, v ligi prijateljev pa vsi člani z vsaj enim dvobojem.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sq-AL', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Vlerësimi'),
    ('duell.rang_text', 'Vlerësimi {n}'),
    ('duell.rang_aenderung', '· Vlerësimi {a} → {b}'),
    ('duell.st_verlauf_sr', 'Ecuria e vlerësimit: nga {a} në {b}'),
    ('duell.st_rang_max', 'Vlerësimi më i mirë'),
    ('tipp.duell_rang_max', 'Vlerësimi yt më i lartë pas një dueli.'),
    ('tipp.duell_rang_label', 'Si llogaritet vlerësimi?'),
    ('tipp.duell_platz', 'Vendi yt në renditje mes të gjithë lojtarëve me llogari. Llogaritet vetëm vlerësimi.'),
    ('tipp.duell_rangliste', 'Llogaritet vetëm vlerësimi. Te "Të gjithë" janë lojtarët me llogari dhe të paktën {n} duele, në një ligë miqsh të gjithë anëtarët me të paktën një duel.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sr-RS', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Ocena'),
    ('duell.rang_text', 'Ocena {n}'),
    ('duell.rang_aenderung', '· Ocena {a} → {b}'),
    ('duell.st_verlauf_sr', 'Tok ocene: sa {a} na {b}'),
    ('duell.st_rang_max', 'Najbolja ocena'),
    ('tipp.duell_rang_max', 'Tvoja najviša ocena posle duela.'),
    ('tipp.duell_rang_label', 'Kako se računa ocena?'),
    ('tipp.duell_platz', 'Tvoje mesto među svim igračima sa nalogom na rang-listi. Važna je samo ocena.'),
    ('tipp.duell_rangliste', 'Važna je samo ocena. Pod „Svi“ su igrači sa nalogom od {n} duela, a u ligi prijatelja svi članovi sa bar jednim duelom.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sv-SE', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Rating'),
    ('duell.rang_text', 'Rating {n}'),
    ('duell.rang_aenderung', '· Rating {a} → {b}'),
    ('duell.st_verlauf_sr', 'Ratingutveckling: från {a} till {b}'),
    ('duell.st_rang_max', 'Bästa rating'),
    ('tipp.duell_rang_max', 'Din högsta rating efter en duell.'),
    ('tipp.duell_rang_label', 'Hur räknas ratingen ut?'),
    ('tipp.duell_platz', 'Din placering på topplistan bland alla spelare med konto. Bara ratingen räknas.'),
    ('tipp.duell_rangliste', 'Bara ratingen räknas. Under ”Alla” står spelare med konto och minst {n} dueller, i en vänliga alla medlemmar med minst en duell.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'tr-TR', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Puan'),
    ('duell.rang_text', 'Puan: {n}'),
    ('duell.rang_aenderung', '· Puan {a} → {b}'),
    ('duell.st_verlauf_sr', 'Puan gelişimi: {a} → {b}'),
    ('duell.st_rang_max', 'En yüksek puan'),
    ('tipp.duell_rang_max', 'Bir düellodan sonraki en yüksek puanın.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'uk-UA', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Рейтинг'),
    ('duell.rang_text', 'Рейтинг {n}'),
    ('duell.rang_aenderung', '· Рейтинг {a} → {b}'),
    ('duell.st_verlauf_sr', 'Зміна рейтингу: з {a} до {b}'),
    ('duell.st_rang_max', 'Найвищий рейтинг'),
    ('tipp.duell_rang_max', 'Твій найвищий рейтинг після дуелі.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'spiel', v.k, 'sr-ME', to_jsonb(v.w), 'ki', false, now()
  from (values
    ('duell.st_rang', 'Ocjena'),
    ('duell.rang_text', 'Ocjena {n}'),
    ('duell.rang_aenderung', '· Ocjena {a} → {b}'),
    ('duell.st_verlauf_sr', 'Tok ocjene: sa {a} na {b}'),
    ('duell.st_rang_max', 'Najbolja ocjena'),
    ('tipp.duell_rang_max', 'Tvoja najviša ocjena poslije duela.'),
    ('tipp.duell_rang_label', 'Kako se računa ocjena?'),
    ('tipp.duell_platz', 'Tvoje mjesto među svim igračima sa nalogom na rang-listi. Važna je samo ocjena.'),
    ('tipp.duell_rangliste', 'Važna je samo ocjena. Pod „Svi“ su igrači sa nalogom od {n} duela, a u ligi prijatelja svi članovi sa bar jednim duelom.')
  ) as v(k, w)
  join public.ui_texte d on d.bereich = 'spiel' and d.schluessel = v.k and d.sprache = 'de-DE'
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = 'ki', veraltet = false, geaendert = now();

commit;
-- provjera: select sprache, wert from public.ui_texte where bereich = 'spiel' and schluessel = 'duell.rang_text' order by 1;

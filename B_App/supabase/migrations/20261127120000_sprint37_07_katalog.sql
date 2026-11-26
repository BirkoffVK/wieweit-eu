-- Wie weit? – Sprint 37-07 (odluke Kresimira 26. 11. 2026): katalog Erfolga v2.
--   - uniformnost: svaki Erfolg ima točno 8 razina (Holz … Diamant); 15 aktivnih Erfolga (+ Werber kad bude praćenja pozivnica)
--   - zbirka „Andenken“: 22 stavke (jednokratni koraci + 11 tajnih), zbirka je jedan Erfolg s 8 razina;
--     broji zbroj svih događaja stavki: 1 · 10 · 25 · 50 · 100 · 200 · 500 · 1000 (37-07b)
--   - izbačeno: Erobert, Duelle gespielt, Mitspieler, Freundesligen, Frühzug, Pendlerzug, Mittags-/Feierabendzug (→ „Pünktlich“);
--     Regio-Reisender, Landesmeister, Mitautor, Perfektes Duell, Volle Zehn, Gründer, Herausforderer, Großer Tag, Tagesbester → stavke zbirke
--   - Bahnhöfe: zajedno za sve lige (333 kolodvora); „Text bei 1“ (text_eins)
--   - pragovi iz simulacije prosječnog igrača: ~13 % nakon 10 dana, ~41 % nakon 3 mjeseca, ~67 % nakon godinu
--   - dosegnute razine i značke se brišu (testni podaci) – zatim admin → Erfolge → „Alle neu berechnen“
-- Dokument: A_Doku/AC_Sprint/37-07_Sprint_Erfolge_Katalog_v2.md. Pokretanje: SQL Editor → Run (nakon 37-06b). Idempotentno.

alter table public.erfolg_familien add column if not exists text_eins text;
alter table public.erfolg_familien add column if not exists sammlung text references public.erfolg_familien (id) on delete set null;
alter table public.erfolg_familien drop constraint if exists erfolg_familien_check;
alter table public.erfolg_familien add constraint erfolg_familien_check
  check (cardinality(punkte) = cardinality(stufen) and (case when sammlung is null then cardinality(stufen) between 1 and 8 else cardinality(stufen) = 1 end));

-- ───────────────────────── katalog v2 (content/erfolge.yaml) ─────────────────────────
insert into public.erfolg_familien (id, gruppe, reihenfolge, name, text, text_eins, hinweis, sammlung, metrik, scope, stufen, punkte, ikona, geheim, aktiv) values
  ('fahrten', 'fahren', 1, 'Fahrten', '{n} offizielle Fahrten.', null, null, null, 'fahrten', 'global', '{5,25,75,150,300,500,750,1000}'::numeric[], '{5,10,20,30,50,75,100,150}'::integer[], null, false, true),
  ('serie', 'fahren', 2, 'Serie', '{n} Tage am Stück gefahren.', null, null, null, 'serie_max', 'global', '{3,7,14,21,30,50,100,200}'::numeric[], '{5,10,20,30,50,75,100,150}'::integer[], null, false, true),
  ('kilometer', 'fahren', 3, 'Kilometer', 'Insgesamt {n} km gefahren.', null, null, null, 'km', 'global', '{5000,15000,30000,60000,100000,150000,250000,400000}'::numeric[], '{5,10,20,30,50,75,100,150}'::integer[], null, false, true),
  ('ziel', 'fahren', 4, 'Ziel erreicht', '{n}-mal das Ziel erreicht.', 'Zum ersten Mal das Ziel erreicht.', null, null, 'ziele', 'global', '{1,5,10,20,35,50,75,100}'::numeric[], '{5,10,20,30,50,75,100,150}'::integer[], null, false, true),
  ('bahnhoefe', 'karte', 5, 'Bahnhöfe', '{n} verschiedene Bahnhöfe in allen Ligen befahren.', null, null, null, 'bahnhoefe_alle', 'global', '{25,50,81,120,160,200,260,333}'::numeric[], '{5,10,20,30,50,75,100,150}'::integer[], null, false, true),
  ('raketen', 'wissen', 6, 'Raketen', '{n} Raketen gezündet.', 'Deine erste Rakete gezündet.', null, null, 'raketen', 'global', '{1,5,15,30,60,100,150,250}'::numeric[], '{5,10,20,30,50,75,100,150}'::integer[], null, false, true),
  ('volltreffer', 'wissen', 7, 'Volltreffer', '{n}-mal jede Frage einer Fahrt getroffen.', null, null, null, 'perfekt', 'global', '{5,20,40,75,125,200,300,500}'::numeric[], '{5,10,20,30,50,75,100,150}'::integer[], null, false, true),
  ('raritaet', 'wissen', 8, 'Rarität', '{n}-mal die seltenste Antwort des Tages.', 'Einmal die seltenste Antwort des Tages.', null, null, 'seltenste', 'global', '{1,3,7,12,20,35,60,100}'::numeric[], '{5,10,20,30,50,75,100,150}'::integer[], null, false, true),
  ('duelle_gewonnen', 'duell', 9, 'Duellsiege', '{n} Duelle gewonnen.', null, null, null, 'duell_siege', 'global', '{5,20,50,100,175,250,400,600}'::numeric[], '{5,10,20,30,50,75,100,150}'::integer[], null, false, true),
  ('siegesserie', 'duell', 10, 'Siegesserie', '{n} Duelle in Folge gewonnen.', null, null, null, 'duell_serie_max', 'global', '{3,4,5,6,7,8,10,12}'::numeric[], '{5,10,20,30,50,75,100,150}'::integer[], null, false, true),
  ('duell_rang', 'duell', 11, 'Duell-Rang', 'Elo {n} erreicht.', null, null, null, 'duell_elo_max', 'global', '{1050,1100,1150,1200,1300,1400,1500,1600}'::numeric[], '{5,10,20,30,50,75,100,150}'::integer[], null, false, true),
  ('liga_tagessieger', 'gemeinsam', 12, 'Liga-Tagessieger', '{n}-mal Tagessieger in einer Freundesliga.', 'Einmal Tagessieger in einer Freundesliga.', null, null, 'liga_tagessiege', 'global', '{1,3,7,12,20,35,60,100}'::numeric[], '{5,10,20,30,50,75,100,150}'::integer[], null, false, true),
  ('gruppensieg', 'gemeinsam', 13, 'Gruppensieg', '{n}-mal eine Gruppe gewonnen (ab 3 Spielern).', 'Eine Gruppe gewonnen (ab 3 Spielern).', null, null, 'gruppensiege', 'global', '{1,2,4,7,12,20,35,50}'::numeric[], '{5,10,20,30,50,75,100,150}'::integer[], null, false, true),
  ('werber', 'gemeinsam', 14, 'Werber', '{n} eingeladene Freunde spielen mit.', 'Ein eingeladener Freund spielt mit.', null, null, 'werber', 'global', '{1,2,3,5,10,15,20,25}'::numeric[], '{5,10,20,30,50,75,100,150}'::integer[], null, false, false),
  ('puenktlich', 'zuege', 15, 'Pünktlich', '{n}-mal einen Zug im Zeitfenster erwischt.', 'Zum ersten Mal einen Zug im Zeitfenster erwischt.', null, null, 'fenster', 'global', '{1,3,7,15,30,50,75,100}'::numeric[], '{5,10,20,30,50,75,100,150}'::integer[], 'pendlerzug', false, true),
  ('andenken', 'geheim', 16, 'Andenken', '{n} Andenken gesammelt.', 'Dein erstes Andenken.', null, null, 'andenken', 'global', '{1,10,25,50,100,200,500,1000}'::numeric[], '{5,10,20,30,50,75,100,150}'::integer[], null, false, true),
  ('gruender', 'geheim', 101, 'Gründer', 'Eine Freundesliga gegründet.', null, null, 'andenken', 'ligen_gegruendet', 'global', '{1}'::numeric[], '{0}'::integer[], 'freundesligen', false, true),
  ('drei_ligen', 'geheim', 102, 'Vereinsmeier', 'In 3 Freundesligen dabei.', null, null, 'andenken', 'ligen', 'global', '{3}'::numeric[], '{0}'::integer[], 'freundesligen', false, true),
  ('gruppe_gestartet', 'geheim', 103, 'Herausforderer', 'Deine erste Gruppen-Herausforderung.', null, null, 'andenken', 'gruppen_gestartet', 'global', '{1}'::numeric[], '{0}'::integer[], null, false, true),
  ('regio_reisender', 'geheim', 104, 'Regio-Reisender', 'In allen Regio-Ligen gefahren.', null, null, 'andenken', 'regio_ligen', 'global', '{5}'::numeric[], '{0}'::integer[], null, false, true),
  ('landesmeister', 'geheim', 105, 'Landesmeister', 'Ein ganzes Bundesland erobert.', null, null, 'andenken', 'laender_ganz_max', 'global', '{1}'::numeric[], '{0}'::integer[], null, false, true),
  ('karte_komplett', 'geheim', 106, 'Kartograf', 'Die ganze Karte einer Liga erobert.', null, null, 'andenken', 'karte_komplett', 'global', '{1}'::numeric[], '{0}'::integer[], 'erobert', false, true),
  ('mitautor', 'geheim', 107, 'Mitautor', 'Eine eingereichte Antwort wurde aufgenommen.', null, null, 'andenken', 'antworten_anerkannt', 'global', '{1}'::numeric[], '{0}'::integer[], null, false, true),
  ('perfektes_duell', 'geheim', 108, 'Perfektes Duell', 'Alle 15 Fragen eines Duells richtig.', null, null, 'andenken', 'duell_perfekt', 'global', '{1}'::numeric[], '{0}'::integer[], null, false, true),
  ('volle_zehn', 'geheim', 109, 'Volle Zehn', 'Alle Fragen einer Gruppen-Herausforderung richtig.', null, null, 'andenken', 'volle_zehn', 'global', '{1}'::numeric[], '{0}'::integer[], null, false, true),
  ('grosser_tag', 'geheim', 110, 'Großer Tag', 'An einem Tag alle Ligen gefahren.', null, null, 'andenken', 'grosser_tag', 'global', '{1}'::numeric[], '{0}'::integer[], null, false, true),
  ('tagesbester', 'geheim', 111, 'Tagesbester', 'Einmal am weitesten von allen gefahren.', null, null, 'andenken', 'tagesbester', 'global', '{1}'::numeric[], '{0}'::integer[], null, false, true),
  ('mitternacht', 'geheim', 112, 'Fahrt um Mitternacht', 'Eine Fahrt zwischen 23:55 und 0:05 Uhr gestartet.', null, 'Fahr, wenn der Tag wechselt.', 'andenken', 'mitternacht', 'global', '{1}'::numeric[], '{0}'::integer[], null, true, true),
  ('fruehaufsteher', 'geheim', 113, 'Frühaufsteher', 'Eine offizielle Fahrt zwischen 4 und 6 Uhr morgens.', null, 'Wer früh aufsteht …', 'andenken', 'fruehaufsteher', 'global', '{1}'::numeric[], '{0}'::integer[], null, true, true),
  ('geblitzt', 'geheim', 114, 'Geblitzt', 'Zu schnell unterwegs – vom Radar erwischt.', null, 'Nicht zu schnell!', 'andenken', 'geblitzt', 'global', '{1}'::numeric[], '{0}'::integer[], null, true, true),
  ('punktlandung', 'geheim', 115, 'Punktlandung', 'Das Ziel genau getroffen – kaum ein Kilometer zu viel.', null, 'Genau ans Ziel.', 'andenken', 'punktlandung', 'global', '{1}'::numeric[], '{0}'::integer[], null, true, true),
  ('knapp_daneben', 'geheim', 116, 'Knapp daneben', 'Fast am Ziel – über 95 % geschafft, aber nicht angekommen.', null, 'So nah – und doch nicht.', 'andenken', 'knapp_daneben', 'global', '{1}'::numeric[], '{0}'::integer[], null, true, true),
  ('doppelrakete', 'geheim', 117, 'Doppelrakete', 'Zwei Raketen in einer Fahrt.', null, 'Einmal reicht nicht.', 'andenken', 'doppelrakete', 'global', '{1}'::numeric[], '{0}'::integer[], null, true, true),
  ('einsamer_wolf', 'geheim', 118, 'Einsamer Wolf', 'Als Einzige(r) des Tages eine anerkannte Antwort gegeben.', null, 'Allein mit deiner Antwort.', 'andenken', 'einsamer_wolf', 'global', '{1}'::numeric[], '{0}'::integer[], null, true, true),
  ('heimspiel', 'geheim', 119, 'Heimspiel', 'Von deinem Heimatbahnhof losgefahren.', null, 'Zu Hause ist es am schönsten.', 'andenken', 'heimspiel', 'global', '{1}'::numeric[], '{0}'::integer[], null, true, true),
  ('feiertag', 'geheim', 120, 'Feiertagsfahrer', 'An Weihnachten oder Neujahr gefahren.', null, 'Auch an Feiertagen unterwegs.', 'andenken', 'feiertag', 'global', '{1}'::numeric[], '{0}'::integer[], null, true, true),
  ('gleichstand', 'geheim', 121, 'Gleichstand', 'Ein Duell unentschieden beendet.', null, 'Keiner gewinnt.', 'andenken', 'duell_remis', 'global', '{1}'::numeric[], '{0}'::integer[], null, true, true),
  ('aufholjagd', 'geheim', 122, 'Aufholjagd', 'Ein Duell gewonnen, obwohl du nach 3 Runden hinten lagst.', null, 'Gib nie auf.', 'andenken', 'aufholjagd', 'global', '{1}'::numeric[], '{0}'::integer[], null, true, true)
on conflict (id) do update set gruppe = excluded.gruppe, reihenfolge = excluded.reihenfolge, name = excluded.name, text = excluded.text,
  text_eins = excluded.text_eins, hinweis = excluded.hinweis, sammlung = excluded.sammlung, metrik = excluded.metrik, scope = excluded.scope,
  stufen = excluded.stufen, punkte = excluded.punkte, ikona = excluded.ikona, geheim = excluded.geheim, aktiv = excluded.aktiv, geaendert = now();
update public.erfolg_familien set aktiv = false, geaendert = now() where id in ('erobert', 'duelle_gespielt', 'mitspieler', 'freundesligen', 'fruehzug', 'pendlerzug', 'tageszug');

-- novi pragovi → stare razine i značke ne vrijede (testni podaci)
delete from public.erfolg_stufen_erreicht;
update public.profiles set abzeichen = '{}' where cardinality(abzeichen) > 0;

-- ───────────────────────── izračun ─────────────────────────
-- 37-07b: koliko se puta stavka zbirke dogodila. Prag 1 = broj događaja (svaka ponoćna vožnja, svaki remi …);
-- prag > 1 (npr. „In 3 Freundesligen“) = jednokratni korak, broji se jednom. Dosegnuta stavka broji barem 1.
create or replace function public.andenken_anzahl(p_prag numeric, p_wert numeric, p_erreicht boolean)
returns numeric
language sql immutable set search_path = public
as $$
  select greatest(case when coalesce(p_prag, 1) <= 1 then coalesce(p_wert, 0)
                       else case when coalesce(p_wert, 0) >= p_prag then 1 else 0 end end,
                  case when p_erreicht then 1 else 0 end);
$$;
revoke all on function public.andenken_anzahl(numeric, numeric, boolean) from public, anon, authenticated;

create or replace function public.fortschritt_berechnen(p_user uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  pk jsonb := (select punkte from public.fortschritt_konfig where id = 1);
  v_heute date := public.game_today();
  v_heimat text;
  r record;
  w jsonb;
  v_min integer;
  v_ligen integer;
  v_gmin integer;
  v_gmax integer;
begin
  if p_user is null or not exists (select 1 from public.profiles where id = p_user) then return; end if;
  if pk is null then return; end if;
  v_min := coalesce((pk->>'min_fahrten_tag')::int, 10);
  v_gmin := coalesce((pk->>'gruppe_min_fertig')::int, 3);
  v_gmax := coalesce((pk->>'gruppe_max_tag')::int, 3);
  v_ligen := greatest((select count(*) from public.spiele where aktiv)::int, 2);
  select heimat_station into v_heimat from public.profiles where id = p_user;

  -- 1) službene vožnje igrača (sve lige)
  create temp table if not exists _fs_j (
    id uuid, spiel text, offer bigint, datum date, origin text, destination text, stations text[], radar boolean,
    km numeric, proz numeric, roh numeric, station text, ids jsonb, start_ts timestamptz, ende_ts timestamptz,
    raketen integer, perfekt boolean) on commit drop;
  truncate _fs_j;
  insert into _fs_j
  select j.id, o.country, o.id, o.game_date, j.origin, j.destination, o.stations,
         coalesce((j.hin_result->>'radar')::boolean, false),
         coalesce((j.hin_result->>'km')::numeric, 0), coalesce((j.hin_result->>'proz')::numeric, 0),
         coalesce((j.hin_result->>'roh')::numeric, 0), j.hin_result->>'station',
         case when jsonb_typeof(j.hin_result->'ids') = 'array' then j.hin_result->'ids' else '[]'::jsonb end,
         coalesce(j.hin_started_at, j.hin_completed_at), j.hin_completed_at,
         (select count(*) from public.journey_answers a where a.journey_id = j.id and a.direction = 'hin' and a.vehicle = 'rakete')::int,
         (select count(*) >= 6 and count(*) = count(a.answer_index) from public.journey_answers a
           where a.journey_id = j.id and a.direction = 'hin')
    from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
   where j.owner_id = p_user and j.superseded_at is null;

  -- priznati predloženi odgovori
  create temp table if not exists _fs_aa (journey uuid, spiel text, pos integer, am timestamptz) on commit drop;
  truncate _fs_aa;
  insert into _fs_aa
  select j.id, j.spiel, a.position, j.ende_ts
    from _fs_j j join public.journey_answers a on a.journey_id = j.id
   where a.candidate_no is not null and not a.candidate_auto
     and exists (select 1 from public.answer_entries e join public.answer_reviews rv on rv.id = e.review_id
                  where e.journey_id = a.journey_id and e.direction = a.direction and e.position = a.position
                    and e.attempt_no = a.candidate_no and rv.status in ('heute', 'dauerhaft', 'alias'));

  -- 2) duel, grupni izazov, dnevne pobjede u Freundeslizi
  create temp table if not exists _fs_d (id uuid, beendet timestamptz, sieg boolean, remis boolean, ich integer, gegner integer, elo integer) on commit drop;
  truncate _fs_d;
  insert into _fs_d
  select d.id, d.beendet,
         (d.ergebnis = 'a' and d.spieler_a = p_user) or (d.ergebnis = 'b' and d.spieler_b = p_user),
         d.ergebnis = 'remis',
         case when d.spieler_a = p_user then d.punkte_a else d.punkte_b end,
         case when d.spieler_a = p_user then d.punkte_b else d.punkte_a end,
         case when d.spieler_a = p_user then d.elo_a_nachher else d.elo_b_nachher end
    from public.duelle d
   where d.status = 'beendet' and (d.spieler_a = p_user or d.spieler_b = p_user);

  create temp table if not exists _fs_g (id uuid, fertig timestamptz, gespielt boolean, sieg boolean, fertig_n integer, voll boolean, herausf boolean) on commit drop;
  truncate _fs_g;
  insert into _fs_g
  select g.id, t.fertig_um, t.status = 'fertig',
         t.status = 'fertig' and g.status in ('beendet', 'abgelaufen')
           and not exists (select 1 from public.gruppen_teilnehmer o
                            where o.gruppe_id = g.id and o.user_id <> p_user and o.status = 'fertig'
                              and (o.punkte > t.punkte or (o.punkte = t.punkte and o.zeit_ms < t.zeit_ms))),
         (select count(*) from public.gruppen_teilnehmer o where o.gruppe_id = g.id and o.status = 'fertig')::int,
         t.status = 'fertig'
           and (select count(*) from public.gruppen_antworten a where a.gruppe_id = g.id and a.user_id = p_user and a.richtig) >= cardinality(g.fragen),
         t.rolle = 'herausforderer'
    from public.gruppen_duelle g join public.gruppen_teilnehmer t on t.gruppe_id = g.id and t.user_id = p_user;

  create temp table if not exists _fs_ts (liga_id uuid, datum date) on commit drop;
  truncate _fs_ts;
  insert into _fs_ts
  with meine as (select m.liga_id from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id and l.archiviert_at is null
                  where m.user_id = p_user),
       f as (select ml.liga_id, j.daily_offer_id as offer, o.game_date as datum, j.owner_id,
                    coalesce((j.hin_result->>'radar')::boolean, false) as radar, coalesce((j.hin_result->>'proz')::numeric, 0) as proz
               from meine ml
               join public.liga_mitglieder m on m.liga_id = ml.liga_id
               join public.journeys j on j.owner_id = m.user_id and j.superseded_at is null
               join public.daily_offers o on o.id = j.daily_offer_id and o.country = 'de' and o.game_date < v_heute),
       t as (select liga_id, offer, count(*) as n, max(proz) filter (where not radar) as mx from f group by 1, 2)
  select f.liga_id, f.datum from f join t on t.liga_id = f.liga_id and t.offer = f.offer
   where f.owner_id = p_user and not f.radar and t.n >= 3 and f.proz = t.mx and f.proz > 0;

  -- 3) metrike – zajedno za sve lige ('global')
  w := (select jsonb_build_object(
          'fahrten', count(*) filter (where not radar),
          'ziele', count(*) filter (where not radar and station = destination),
          'km', round(coalesce(sum(km) filter (where not radar), 0)),
          'raketen', coalesce(sum(raketen) filter (where not radar), 0),
          'perfekt', count(*) filter (where not radar and perfekt),
          'geblitzt', count(*) filter (where radar),
          'mitternacht', count(*) filter (where (start_ts at time zone 'Europe/Berlin')::time >= time '23:55'
                                             or (start_ts at time zone 'Europe/Berlin')::time < time '00:05'),
          'fruehaufsteher', count(*) filter (where not radar and (ende_ts at time zone 'Europe/Berlin')::time >= time '04:00'
                                                and (ende_ts at time zone 'Europe/Berlin')::time < time '06:00'),
          'punktlandung', count(*) filter (where not radar and station = destination and roh > 0 and roh <= km * 1.005),
          'knapp_daneben', count(*) filter (where not radar and station is distinct from destination and proz >= 95),
          'doppelrakete', count(*) filter (where not radar and raketen >= 2),
          'heimspiel', count(*) filter (where v_heimat is not null and origin = v_heimat),
          'feiertag', count(*) filter (where to_char(datum, 'MM-DD') in ('12-24', '12-25', '12-26', '01-01')),
          'antworten_anerkannt', (select count(*) from _fs_aa),
          'serie_max', (select coalesce(max(n), 0) from (
                          select count(*) n from (
                            select datum - (row_number() over (order by datum))::int as g
                              from (select distinct datum from _fs_j x where not x.radar) d) y
                           group by g) z),
          'grosser_tag', (select count(*) from (select datum from _fs_j x where not x.radar group by datum
                                                  having count(distinct spiel) >= v_ligen) z),
          'regio_ligen', (select count(distinct x.spiel) from _fs_j x join public.spiele s on s.id = x.spiel and s.art = 'regio'
                           where not x.radar))
        from _fs_j);

  -- zatvoreni dani s dovoljno vožnji: Rarität, Einsamer Wolf, Tagesbester
  w := w || (
    with tage as (select x.offer, x.id, x.proz from _fs_j x
                   where x.datum < v_heute and not x.radar
                     and (select count(*) from public.journeys q where q.daily_offer_id = x.offer and q.superseded_at is null) >= v_min),
         cnt as (select q.daily_offer_id as offer, a.question_id, a.answer_index, count(distinct q.owner_id) as n
                   from public.journey_answers a join public.journeys q on q.id = a.journey_id
                  where q.daily_offer_id in (select offer from tage) and q.superseded_at is null
                    and a.direction = 'hin' and a.answer_index is not null
                  group by 1, 2, 3),
         mine as (select t.offer, a.question_id, a.answer_index from tage t
                    join public.journey_answers a on a.journey_id = t.id and a.direction = 'hin' and a.answer_index is not null),
         m as (select mine.offer, c.n, (select min(c2.n) from cnt c2 where c2.offer = mine.offer) as mn
                 from mine join cnt c on c.offer = mine.offer and c.question_id = mine.question_id and c.answer_index = mine.answer_index)
    select jsonb_build_object(
      'einsamer_wolf', count(distinct m.offer) filter (where m.n = 1),
      'seltenste', count(distinct m.offer) filter (where m.n = m.mn),
      'tagesbester', (select count(*) from tage t
                       where t.proz > 0
                         and t.proz >= (select max(coalesce((q.hin_result->>'proz')::numeric, 0)) from public.journeys q
                                         where q.daily_offer_id = t.offer and q.superseded_at is null
                                           and not coalesce((q.hin_result->>'radar')::boolean, false))))
      from m);

  w := w || jsonb_build_object(
    'duelle', (select count(*) from _fs_d),
    'duell_siege', (select count(*) from _fs_d where sieg),
    'duell_remis', (select count(*) from _fs_d where remis),
    'duell_perfekt', (select count(*) from _fs_d where ich >= 15),
    'duell_serie_max', (select coalesce(max(n), 0) from (
                          select count(*) n from (
                            select sieg, sum(case when sieg then 0 else 1 end) over (order by beendet, id) as g from _fs_d) x
                           where sieg group by g) y),
    'duell_elo_max', (select coalesce(max(elo), 0) from _fs_d),
    'aufholjagd', (select count(*) from _fs_d d where d.sieg
                     and (select count(*) from public.duell_antworten a where a.duell_id = d.id and a.user_id = p_user and a.runde <= 3 and a.richtig)
                       < (select count(*) from public.duell_antworten a where a.duell_id = d.id and a.user_id <> p_user and a.runde <= 3 and a.richtig)),
    'gruppen_gestartet', (select count(*) from _fs_g where herausf),
    'gruppensiege', (select count(*) from _fs_g where sieg and fertig_n >= v_gmin),
    'volle_zehn', (select count(*) from _fs_g where voll),
    'ligen', (select count(*) from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id and l.archiviert_at is null where m.user_id = p_user),
    'ligen_gegruendet', (select count(*) from public.ligen l where l.besitzer = p_user and l.archiviert_at is null),
    'mitspieler', (select count(distinct m2.user_id) from public.liga_mitglieder m1
                     join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id and m2.user_id <> p_user
                     join public.ligen l on l.id = m1.liga_id and l.archiviert_at is null
                    where m1.user_id = p_user),
    'liga_tagessiege', (select count(*) from _fs_ts),
    'werber', 0,
    'fruehzug', (select count(*) from public.fahrscheine where user_id = p_user and grund = 'fahrten' and fenster = 'fruehzug'),
    'pendlerzug', (select count(*) from public.fahrscheine where user_id = p_user and grund = 'fahrten' and fenster = 'pendlerzug'),
    'duell_fenster', (select count(*) from public.fahrscheine where user_id = p_user and grund = 'fenster'),
    'fenster', (select count(*) from public.fahrscheine where user_id = p_user and fenster is not null
                  and ((grund = 'fahrten' and fenster in ('fruehzug', 'pendlerzug')) or grund = 'fenster')));
  insert into public.fortschritt_stand (user_id, spiel, werte, aktualisiert) values (p_user, 'global', w, now())
    on conflict (user_id, spiel) do update set werte = excluded.werte, aktualisiert = now();

  -- 4) karta po ligi: osvojena polja, kolodvori, cijele savezne zemlje
  for r in select distinct spiel from _fs_j loop
    w := (
      with ids as (select distinct jsonb_array_elements_text(x.ids) as id from _fs_j x where x.spiel = r.spiel and not x.radar),
           f as (select * from public.spiel_felder sf where sf.spiel = r.spiel),
           b as (select f.bl, bool_and(f.id in (select id from ids)) as alle from f where f.bl is not null group by f.bl)
      select jsonb_build_object(
        'flaeche_proz', case when (select sum(km2) from f) > 0
                             then round(100.0 * coalesce((select sum(km2) from f where f.id in (select id from ids)), 0) / (select sum(km2) from f), 1)
                             else 0 end,
        'bahnhoefe_proz', case when (select count(*) from f) > 0
                               then round(100.0 * (select count(*) from f where f.id in (select id from ids)) / (select count(*) from f), 1)
                               else 0 end,
        'laender_ganz', case when (select count(*) from b) > 0 and (select bool_and(alle) from b) then 999
                             else (select count(*) from b where alle) end,
        'bahnhoefe_n', (select count(*) from f where f.id in (select id from ids))));
    insert into public.fortschritt_stand (user_id, spiel, werte, aktualisiert) values (p_user, r.spiel, w, now())
      on conflict (user_id, spiel) do update set werte = excluded.werte, aktualisiert = now();
  end loop;

  -- 4b) zajedno iz liga: kolodvori u svim ligama, cijela savezna zemlja, cijela karta (37-07)
  update public.fortschritt_stand g
     set werte = g.werte || (select jsonb_build_object(
                   'bahnhoefe_alle', coalesce(sum((s.werte->>'bahnhoefe_n')::int), 0),
                   'laender_ganz_max', coalesce(max(case when (s.werte->>'laender_ganz')::int > 0 then 1 else 0 end), 0),
                   'karte_komplett', count(*) filter (where (s.werte->>'flaeche_proz')::numeric >= 99.95))
                   from public.fortschritt_stand s
                  where s.user_id = p_user and s.spiel <> 'global' and s.spiel in (select distinct spiel from _fs_j))
   where g.user_id = p_user and g.spiel = 'global';

  -- 5) dosegnute razine i stavke zbirki (nikad se ne brišu); zatim zbirka = zbroj svih događaja stavki (37-07b)
  insert into public.erfolg_stufen_erreicht (user_id, familie, spiel, stufe)
  select p_user, f.id, st.spiel, k.k
    from public.erfolg_familien f
    join public.fortschritt_stand st on st.user_id = p_user
                                    and ((f.scope = 'global' and st.spiel = 'global') or (f.scope = 'liga' and st.spiel <> 'global'))
    cross join lateral generate_subscripts(f.stufen, 1) k(k)
   where f.aktiv and coalesce((st.werte->>f.metrik)::numeric, 0) >= f.stufen[k.k]
  on conflict do nothing;
  update public.fortschritt_stand g
     set werte = g.werte || coalesce((select jsonb_object_agg(z.id, (select coalesce(sum(public.andenken_anzahl(t.stufen[1], (g.werte->>t.metrik)::numeric,
                                                                                exists (select 1 from public.erfolg_stufen_erreicht x
                                                                                         where x.user_id = p_user and x.familie = t.id))), 0)
                                                                     from public.erfolg_familien t
                                                                    where t.aktiv and t.sammlung = z.id))
                                        from public.erfolg_familien z
                                       where z.aktiv and exists (select 1 from public.erfolg_familien t where t.sammlung = z.id)), '{}'::jsonb)
   where g.user_id = p_user and g.spiel = 'global';
  insert into public.erfolg_stufen_erreicht (user_id, familie, spiel, stufe)
  select p_user, f.id, 'global', k.k
    from public.erfolg_familien f
    join public.fortschritt_stand st on st.user_id = p_user and st.spiel = 'global'
    cross join lateral generate_subscripts(f.stufen, 1) k(k)
   where f.aktiv and f.sammlung is null and exists (select 1 from public.erfolg_familien t where t.sammlung = f.id)
     and coalesce((st.werte->>f.metrik)::numeric, 0) >= f.stufen[k.k]
  on conflict do nothing;

  -- 6) Bahnpunkte: željeno stanje → punkte_buchungen (ispravci i brisanja, npr. nakon preračuna)
  create temp table if not exists _fs_soll (spiel text, quelle text, ref text, punkte integer, am timestamptz) on commit drop;
  truncate _fs_soll;
  insert into _fs_soll
  select spiel, 'fahrt', id::text, round(km / greatest(coalesce((pk->>'fahrt_km_teiler')::numeric, 20), 1))::int, ende_ts
    from _fs_j where not radar and km > 0;
  insert into _fs_soll
  select spiel, 'ziel', id::text, coalesce((pk->>'ziel')::int, 0), ende_ts from _fs_j where not radar and station = destination;
  insert into _fs_soll
  select spiel, 'rakete', id::text, raketen * coalesce((pk->>'rakete')::int, 0), ende_ts from _fs_j where not radar and raketen > 0;
  insert into _fs_soll
  select spiel, 'serie', spiel || ':' || datum, coalesce((pk->>'serie_7')::int, 0), (datum + time '12:00') at time zone 'Europe/Berlin'
    from (select spiel, datum, row_number() over (partition by spiel, g order by datum) as n
            from (select spiel, datum, datum - (row_number() over (partition by spiel order by datum))::int as g
                    from (select distinct spiel, datum from _fs_j where not radar) d) x) y
   where n % 7 = 0;
  insert into _fs_soll
  select spiel, 'antwort', journey || ':' || pos, coalesce((pk->>'antwort_anerkannt')::int, 0), am from _fs_aa;
  insert into _fs_soll
  select 'global', 'duell', id::text,
         case when sieg then coalesce((pk->>'duell_sieg')::int, 0) when remis then coalesce((pk->>'duell_remis')::int, 0)
              else coalesce((pk->>'duell_niederlage')::int, 0) end,
         beendet
    from _fs_d;
  insert into _fs_soll
  select 'de', 'liga', liga_id || ':' || datum, coalesce((pk->>'liga_tagessieg')::int, 0), (datum + time '23:00') at time zone 'Europe/Berlin'
    from _fs_ts;
  -- grupni izazov: odigran + 1. mjesto (od v_gmin gotovih), najviše v_gmax izazova dnevno
  insert into _fs_soll
  select 'global', 'gruppe', id::text, coalesce((pk->>'gruppe_gespielt')::int, 0), fertig
    from (select g.*, row_number() over (partition by (g.fertig at time zone 'Europe/Berlin')::date order by g.fertig, g.id) as n
            from _fs_g g where g.gespielt and g.fertig is not null) x
   where n <= v_gmax;
  insert into _fs_soll
  select 'global', 'gruppe', id || ':sieg', coalesce((pk->>'gruppe_sieg')::int, 0), fertig
    from (select g.*, row_number() over (partition by (g.fertig at time zone 'Europe/Berlin')::date order by g.fertig, g.id) as n
            from _fs_g g where g.gespielt and g.fertig is not null) x
   where n <= v_gmax and sieg and fertig_n >= v_gmin;
  -- razine Erfolga
  insert into _fs_soll
  select es.spiel, 'erfolg', es.familie || ':' || es.stufe, coalesce(f.punkte[es.stufe], 0), es.am
    from public.erfolg_stufen_erreicht es join public.erfolg_familien f on f.id = es.familie
   where es.user_id = p_user and coalesce(f.punkte[es.stufe], 0) > 0;
  delete from _fs_soll where punkte <= 0;

  delete from public.punkte_buchungen b
   where b.user_id = p_user
     and not exists (select 1 from _fs_soll s where s.spiel = b.spiel and s.quelle = b.quelle and s.ref = b.ref);
  insert into public.punkte_buchungen (user_id, spiel, quelle, ref, punkte, am)
  select p_user, spiel, quelle, ref, max(punkte), min(am) from _fs_soll group by spiel, quelle, ref
  on conflict (user_id, spiel, quelle, ref) do update set punkte = excluded.punkte, am = excluded.am
   where public.punkte_buchungen.punkte is distinct from excluded.punkte or public.punkte_buchungen.am is distinct from excluded.am;
end;
$$;
revoke all on function public.fortschritt_berechnen(uuid) from public, anon, authenticated;
grant execute on function public.fortschritt_berechnen(uuid) to service_role;


-- ───────────────────────── za igru (RPC) ─────────────────────────
create or replace function public.mein_fortschritt()
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_summe integer;
  v_monat date := date_trunc('month', public.game_today())::date;
  pk jsonb := (select punkte from public.fortschritt_konfig where id = 1);
  v_spieler integer;
begin
  if v_uid is null then return null; end if;
  v_summe := public.fs_summe(v_uid);
  v_spieler := greatest((select count(*) from public.fortschritt_stand
                          where spiel = 'global' and coalesce((werte->>'fahrten')::int, 0) + coalesce((werte->>'duelle')::int, 0) > 0)::int, 1);
  return jsonb_build_object(
    'summe', v_summe,
    'guthaben', public.fs_guthaben(v_uid),
    'getauscht', public.fs_getauscht(v_uid),
    'stufe', public.fs_stufe(v_summe),
    'monat', (select coalesce(sum(punkte), 0) from public.punkte_buchungen
               where user_id = v_uid and (am at time zone 'Europe/Berlin')::date >= v_monat),
    'pro_spiel', coalesce((select jsonb_object_agg(spiel, s) from (
                   select spiel, sum(punkte)::int s from public.punkte_buchungen where user_id = v_uid group by spiel) x), '{}'::jsonb),
    'letzte', coalesce((select jsonb_agg(jsonb_build_object('spiel', spiel, 'quelle', quelle, 'punkte', punkte, 'am', am,
                                                            'erfolg', case when quelle = 'erfolg' then split_part(ref, ':', 1) end,
                                                            'stufe', case when quelle = 'erfolg' then nullif(split_part(ref, ':', 2), '')::int end)
                                         order by am desc)
                          from (select * from public.punkte_buchungen where user_id = v_uid order by am desc limit 15) b), '[]'::jsonb),
    'verlauf', coalesce((select jsonb_agg(jsonb_build_object('tag', tag, 'quelle', quelle, 'punkte', p) order by tag desc, p desc)
                           from (select (am at time zone 'Europe/Berlin')::date as tag, quelle, sum(punkte)::int as p
                                   from public.punkte_buchungen where user_id = v_uid and am > now() - interval '30 days'
                                  group by 1, 2) x), '[]'::jsonb),
    'tausch_liste', coalesce((select jsonb_agg(jsonb_build_object('art', art, 'anzahl', anzahl, 'punkte', punkte, 'am', am) order by am desc)
                                from (select * from public.bahnpunkte_tausch where user_id = v_uid order by am desc limit 10) t), '[]'::jsonb),
    'familien', coalesce((
      select jsonb_agg(jsonb_build_object(
               'id', f.id, 'gruppe', f.gruppe, 'ikona', coalesce(nullif(f.ikona, ''), f.id), 'scope', f.scope, 'spiel', sp.spiel,
               'geheim', f.geheim,
               'verdeckt', f.geheim and er.max is null,
               'name', case when f.geheim and er.max is null then null else f.name end,
               'text', case when f.geheim and er.max is null then null else f.text end,
               'text_eins', case when f.geheim and er.max is null then null else f.text_eins end,
               'teile', case when exists (select 1 from public.erfolg_familien t where t.sammlung = f.id) then (
                          select jsonb_agg(jsonb_build_object(
                                   'id', t.id, 'ikona', coalesce(nullif(t.ikona, ''), t.id), 'geheim', t.geheim,
                                   'verdeckt', t.geheim and x.am is null,
                                   'name', case when t.geheim and x.am is null then null else t.name end,
                                   'text', case when t.geheim and x.am is null then null else t.text end,
                                   'hinweis', case when t.geheim and x.am is null then t.hinweis end,
                                   'anzahl', case when t.geheim and x.am is null then null
                                                  else public.andenken_anzahl(t.stufen[1], (st.werte->>t.metrik)::numeric, x.am is not null) end,
                                   'erreicht', x.am) order by x.am is null, t.reihenfolge)
                            from public.erfolg_familien t
                            left join lateral (select min(e.am) as am from public.erfolg_stufen_erreicht e
                                                where e.user_id = v_uid and e.familie = t.id) x on true
                           where t.sammlung = f.id and t.aktiv) end,
               'hinweis', case when f.geheim and er.max is null then f.hinweis end,
               'stufen', case when f.geheim and er.max is null then null else to_jsonb(f.stufen) end,
               'punkte', case when f.geheim and er.max is null then null else to_jsonb(f.punkte) end,
               'wert', case when f.geheim and er.max is null then null else coalesce((st.werte->>f.metrik)::numeric, 0) end,
               'stufe', coalesce(er.max, 0),
               'erreicht', coalesce(er.liste, '[]'::jsonb),
               'selten', (select jsonb_object_agg(s.stufe, round(100.0 * s.n / v_spieler, 1))
                            from (select x.stufe, count(*) as n from public.erfolg_stufen_erreicht x
                                   where x.familie = f.id and x.spiel = sp.spiel group by x.stufe) s))
             order by f.reihenfolge, sp.spiel <> 'de', sp.spiel)
        from public.erfolg_familien f
        cross join lateral (select 'global'::text as spiel where f.scope = 'global'
                            union all
                            select s.spiel from (select distinct x.spiel from public.fortschritt_stand x where x.user_id = v_uid and x.spiel <> 'global'
                                                 union select 'de') s
                             where f.scope = 'liga') sp
        left join public.fortschritt_stand st on st.user_id = v_uid and st.spiel = sp.spiel
        left join lateral (select max(x.stufe)::int as max, jsonb_agg(jsonb_build_object('stufe', x.stufe, 'am', x.am) order by x.stufe) as liste
                             from public.erfolg_stufen_erreicht x
                            where x.user_id = v_uid and x.familie = f.id and x.spiel = sp.spiel) er on true
       where f.aktiv and f.sammlung is null), '[]'::jsonb),
    'spieler', v_spieler,
    'abzeichen', (select abzeichen from public.profiles where id = v_uid),
    'tausch', jsonb_build_object(
      'fahrschein', coalesce((pk->>'tausch_fahrschein')::int, 200),
      'gruppe', coalesce((pk->>'tausch_gruppe')::int, 500),
      'platz', greatest(public.fs_wert('frei_max') - public.fs_frei_bestand(v_uid, false), 0),
      'platz_gruppe', greatest(public.fs_wert('gruppe_max') - public.fs_frei_bestand(v_uid, true), 0),
      'tage', public.fs_wert('frei_tage'),
      'konto', public.ist_angemeldet(v_uid)));
end;
$$;
revoke all on function public.mein_fortschritt() from public, anon;
grant execute on function public.mein_fortschritt() to authenticated;

-- do 3 značke uz ime: 'familie@spiel', samo dosegnute (barem 1. razina)
create or replace function public.abzeichen_setzen(p_liste text[])
returns text[]
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v text[];
begin
  if v_uid is null then raise exception 'Nicht angemeldet' using errcode = 'P0001'; end if;
  select coalesce(array_agg(x order by o), '{}') into v from (
    select distinct on (x) x, o from unnest(coalesce(p_liste, '{}')) with ordinality t(x, o) order by x, o) u
   where exists (select 1 from public.erfolg_stufen_erreicht ee
                  where ee.user_id = v_uid and ee.familie = split_part(x, '@', 1) and ee.spiel = split_part(x, '@', 2)
                    and exists (select 1 from public.erfolg_familien f where f.id = ee.familie and f.sammlung is null and f.aktiv));
  if cardinality(v) > 3 then raise exception 'Höchstens 3 Abzeichen.' using errcode = 'P0001'; end if;
  update public.profiles set abzeichen = v where id = v_uid;
  return v;
end;
$$;
revoke all on function public.abzeichen_setzen(text[]) from public, anon;
grant execute on function public.abzeichen_setzen(text[]) to authenticated;

-- Tagesbilanz: Bahnpunkte za moju vožnju dana i nove razine Erfolga
create or replace function public.fahrt_punkte(p_spiel text, p_datum date)
returns jsonb
language sql stable security definer set search_path = public
as $$
  with ich as (select (select auth.uid()) as id),
       j as (select j.id, j.hin_completed_at from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id, ich
              where j.owner_id = ich.id and j.superseded_at is null and o.country = p_spiel and o.game_date = p_datum)
  select jsonb_build_object(
    'punkte', coalesce((select sum(b.punkte) from public.punkte_buchungen b, ich, j
                         where b.user_id = ich.id and b.spiel = p_spiel
                           and (b.ref = j.id::text or b.ref like j.id::text || ':%' or b.ref = p_spiel || ':' || p_datum)), 0),
    'posten', coalesce((select jsonb_agg(jsonb_build_object('quelle', b.quelle, 'punkte', b.punkte))
                          from public.punkte_buchungen b, ich, j
                         where b.user_id = ich.id and b.spiel = p_spiel
                           and (b.ref = j.id::text or b.ref like j.id::text || ':%' or b.ref = p_spiel || ':' || p_datum)), '[]'::jsonb),
    'neue_erfolge', coalesce((select jsonb_agg(jsonb_build_object('id', f.id, 'ikona', coalesce(nullif(f.ikona, ''), f.id), 'gruppe', f.gruppe,
                                                                  'name', f.name, 'teil', f.sammlung is not null,
                                                                  'stufe', case when f.sammlung is null then x.stufe end, 'punkte', coalesce(f.punkte[x.stufe], 0))
                                               order by f.reihenfolge, x.stufe)
                                from public.erfolg_stufen_erreicht x join public.erfolg_familien f on f.id = x.familie, ich, j
                               where x.user_id = ich.id and x.spiel in (p_spiel, 'global')
                                 and x.am >= j.hin_completed_at - interval '2 minutes'
                                 and x.am <= j.hin_completed_at + interval '10 minutes'), '[]'::jsonb),
    'summe', public.fs_summe((select id from ich)),
    'stufe', public.fs_stufe(public.fs_summe((select id from ich))));
$$;
revoke all on function public.fahrt_punkte(text, date) from public, anon;
grant execute on function public.fahrt_punkte(text, date) to authenticated;


create or replace function public.admin_erfolge()
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'familien', coalesce((select jsonb_agg(jsonb_build_object(
                  'id', f.id, 'gruppe', f.gruppe, 'reihenfolge', f.reihenfolge, 'name', f.name, 'text', f.text, 'text_eins', f.text_eins,
                  'hinweis', f.hinweis, 'sammlung', f.sammlung,
                  'metrik', f.metrik, 'scope', f.scope, 'stufen', to_jsonb(f.stufen), 'punkte', to_jsonb(f.punkte),
                  'ikona', coalesce(nullif(f.ikona, ''), f.id), 'geheim', f.geheim, 'aktiv', f.aktiv, 'geaendert', f.geaendert,
                  'erreicht', (select jsonb_object_agg(s.stufe, s.n) from (select stufe, count(distinct user_id) as n
                                 from public.erfolg_stufen_erreicht x where x.familie = f.id group by stufe) s))
                  order by f.sammlung is not null, f.reihenfolge) from public.erfolg_familien f), '[]'::jsonb),
    'konfig', (select punkte from public.fortschritt_konfig where id = 1),
    'stufen_beispiel', (select jsonb_agg(jsonb_build_object('nr', n, 'ab', public.fs_stufe_ab(n)) order by n)
                          from unnest(array[2, 5, 10, 20, 30, 50, 75, 99]) n),
    'spieler', (select count(*) from public.fortschritt_stand where spiel = 'global'));
end;
$$;
revoke all on function public.admin_erfolge() from public, anon;
grant execute on function public.admin_erfolge() to authenticated;

-- jedna obitelj: name, text, hinweis, stufen [..], punkte [..], geheim, aktiv, reihenfolge
create or replace function public.admin_erfolg_setzen(p jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_id text := p->>'id';
  v_stufen numeric[];
  v_punkte integer[];
  v_soll integer;
  i integer;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.erfolg_familien where id = v_id) then raise exception 'erfolg_unbekannt' using errcode = 'P0001'; end if;
  if p ? 'name' and length(btrim(coalesce(p->>'name', ''))) not between 1 and 60 then raise exception 'erfolg_name' using errcode = 'P0001'; end if;
  if p ? 'text' and length(btrim(coalesce(p->>'text', ''))) not between 1 and 200 then raise exception 'erfolg_text' using errcode = 'P0001'; end if;
  if p ? 'stufen' then
    begin
      select array_agg(x::numeric order by o) into v_stufen from jsonb_array_elements_text(p->'stufen') with ordinality t(x, o);
    exception when others then raise exception 'erfolg_stufen' using errcode = 'P0001';
    end;
    -- 37-07: uniformnost – Erfolg ima točno 8 razina, stavka zbirke točno 1 prag
    v_soll := coalesce((select 1 from public.erfolg_familien where id = v_id and sammlung is not null), 8);
    if v_stufen is null or cardinality(v_stufen) <> v_soll then
      raise exception 'erfolg_stufen' using errcode = 'P0001';
    end if;
    for i in 1 .. cardinality(v_stufen) loop
      if v_stufen[i] <= 0 or (i > 1 and v_stufen[i] <= v_stufen[i - 1]) then raise exception 'erfolg_stufen' using errcode = 'P0001'; end if;
    end loop;
  else
    select stufen into v_stufen from public.erfolg_familien where id = v_id;
  end if;
  if p ? 'punkte' then
    begin
      select array_agg(x::int order by o) into v_punkte from jsonb_array_elements_text(p->'punkte') with ordinality t(x, o);
    exception when others then raise exception 'erfolg_punkte' using errcode = 'P0001';
    end;
  else
    select punkte into v_punkte from public.erfolg_familien where id = v_id;
  end if;
  if v_punkte is null or cardinality(v_punkte) <> cardinality(v_stufen) or exists (select 1 from unnest(v_punkte) x where x < 0 or x > 10000) then
    raise exception 'erfolg_punkte' using errcode = 'P0001';
  end if;
  update public.erfolg_familien set
    name = coalesce(nullif(btrim(p->>'name'), ''), name),
    text = coalesce(nullif(btrim(p->>'text'), ''), text),
    hinweis = case when p ? 'hinweis' then nullif(btrim(p->>'hinweis'), '') else hinweis end,
    text_eins = case when p ? 'text_eins' then nullif(btrim(p->>'text_eins'), '') else text_eins end,
    stufen = v_stufen, punkte = v_punkte,
    geheim = coalesce((p->>'geheim')::boolean, geheim),
    aktiv = coalesce((p->>'aktiv')::boolean, aktiv),
    reihenfolge = coalesce((p->>'reihenfolge')::int, reihenfolge),
    geaendert = now()
   where id = v_id;
  return public.admin_erfolge();
end;
$$;
revoke all on function public.admin_erfolg_setzen(jsonb) from public, anon;
grant execute on function public.admin_erfolg_setzen(jsonb) to authenticated;

-- ───────────────────────── punjenje (npm run supabase:erfolge) ─────────────────────────
-- p: {punkte:{…}, familien:[{id, gruppe, metrik, name, text, hinweis, scope, stufen[], punkte[], ikona, geheim, aktiv}],
--     felder:[{spiel, id, km2, bl}], ueberschreiben: bool}
-- bez „ueberschreiben“: dodaje samo nove obitelji i nove ključeve – ono što je podešeno u adminu ostaje
create or replace function public.erfolge_laden(p jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_ueber boolean := coalesce((p->>'ueberschreiben')::boolean, false);
  n_neu integer := 0;
  n_f integer := 0;
  x jsonb;
  i integer := 0;
  v_neu boolean;
begin
  if p ? 'punkte' then
    update public.fortschritt_konfig
       set punkte = case when v_ueber then punkte || (p->'punkte') else (p->'punkte') || punkte end, geladen = now()
     where id = 1;
  end if;
  for x in select * from jsonb_array_elements(coalesce(p->'familien', '[]'::jsonb)) loop
    i := i + 1;
    v_neu := not exists (select 1 from public.erfolg_familien where id = x->>'id');
    insert into public.erfolg_familien (id, gruppe, reihenfolge, name, text, text_eins, hinweis, sammlung, metrik, scope, stufen, punkte, ikona, geheim, aktiv)
    values (x->>'id', x->>'gruppe', i, x->>'name', x->>'text', x->>'text_eins', x->>'hinweis', x->>'sammlung', x->>'metrik', coalesce(x->>'scope', 'global'),
            (select array_agg(v::numeric order by o) from jsonb_array_elements_text(x->'stufen') with ordinality t(v, o)),
            (select array_agg(v::int order by o) from jsonb_array_elements_text(x->'punkte') with ordinality t(v, o)),
            nullif(x->>'ikona', ''), coalesce((x->>'geheim')::boolean, false), coalesce((x->>'aktiv')::boolean, true))
    on conflict (id) do update set gruppe = excluded.gruppe, reihenfolge = excluded.reihenfolge, name = excluded.name, text = excluded.text,
      text_eins = excluded.text_eins, hinweis = excluded.hinweis, sammlung = excluded.sammlung, metrik = excluded.metrik, scope = excluded.scope, stufen = excluded.stufen, punkte = excluded.punkte,
      ikona = excluded.ikona, geheim = excluded.geheim, aktiv = excluded.aktiv, geaendert = now()
     where v_ueber;
    if v_neu then n_neu := n_neu + 1; end if;
  end loop;
  -- izbačeni (37-07): ostaju u bazi, neaktivni
  if v_ueber and p ? 'ausgemustert' then
    update public.erfolg_familien set aktiv = false, geaendert = now()
     where id in (select jsonb_array_elements_text(p->'ausgemustert'));
  end if;
  if p ? 'felder' then
    delete from public.spiel_felder where spiel in (select distinct f->>'spiel' from jsonb_array_elements(p->'felder') f);
    insert into public.spiel_felder (spiel, id, km2, bl)
    select f->>'spiel', f->>'id', (f->>'km2')::numeric, f->>'bl' from jsonb_array_elements(p->'felder') f
     where exists (select 1 from public.spiele s where s.id = f->>'spiel');
    get diagnostics n_f = row_count;
  end if;
  return jsonb_build_object('familien', i, 'neu', n_neu, 'ueberschrieben', v_ueber, 'felder', n_f);
end;
$$;
revoke all on function public.erfolge_laden(jsonb) from public, anon, authenticated;
grant execute on function public.erfolge_laden(jsonb) to service_role;

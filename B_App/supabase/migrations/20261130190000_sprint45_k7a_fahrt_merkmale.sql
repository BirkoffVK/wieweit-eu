-- Sprint 45-K7a (odluka Kresimira 29. 11. 2026: detalji odgovora 15 dana) – priprema: puni izračun Erfolga otporan na brisanje detalja.
-- Puni izračun fortschritt_berechnen (zovu ga još samo spajanje gosta s računom i „Tag zurücksetzen“ testera) čita odgovore SVIH igračevih
-- vožnji: Raketen i „perfekt“ po vožnji, priznate prijave, Einsamer Wolf / Rarität. Kad se detalji stariji od 15 dana obrišu, taj bi izračun
-- smanjio brojke i obrisao stavke Bahnpunkte („rakete“, „antwort“) starijih vožnji. Zato:
--   1. fahrt_merkmale – trajna obilježja vožnje (broj Raketa, „perfekt“), jedan mali redak po vožnji; upis pri kraju vožnje (osmi blok
--      okidača), punjenje iz povijesti ovdje. Puni izračun ih čita umjesto odgovora (odgovori samo ako retka nema).
--   2. Brojke koje se ne mogu ponoviti bez detalja (antworten_anerkannt, einsamer_wolf, seltenste, tagesbester): vrijedi veća od stare i nove.
--   3. Stavke Bahnpunkte „antwort“ puni izračun više ne briše.
-- Svjesno: pri spajanju gosta s računom gostove brojke iz točke 2 za vožnje starije od 15 dana ne prelaze na račun (osvojeno na računu ostaje);
-- naknadni preračun vožnje ne mijenja fahrt_merkmale.
-- Ovaj korak NIŠTA ne briše. Brisanje je K7d, nakon K7b (Statistik) i K7c (Fahrtenbuch).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create table if not exists public.fahrt_merkmale (
  journey_id uuid primary key references public.journeys (id) on delete cascade,
  raketen smallint not null default 0,   -- odgovori vožnje s vozilom „rakete“
  perfekt boolean not null default false -- svih (najmanje 6) pitanja s priznatim odgovorom s popisa
);
alter table public.fahrt_merkmale enable row level security;
revoke all on table public.fahrt_merkmale from public, anon, authenticated;
comment on table public.fahrt_merkmale is '45-K7a: trajna obilježja vožnje iz odgovora (Raketen, perfekt) – ostaju i kad se detalji odgovora obrišu';

-- mjerila doslovno iz fortschritt_berechnen (44-03a)
create or replace function public.fahrt_merkmale_setzen(p_journey uuid)
returns void
language sql security definer set search_path = ''
as $$
  insert into public.fahrt_merkmale as m (journey_id, raketen, perfekt)
  select a.journey_id, (count(*) filter (where a.vehicle = 'rakete'))::smallint, count(*) >= 6 and count(*) = count(a.answer_index)
    from public.journey_answers a
   where a.journey_id = p_journey and a.direction = 'hin'
   group by a.journey_id
  on conflict (journey_id) do update set raketen = excluded.raketen, perfekt = excluded.perfekt;
$$;
revoke all on function public.fahrt_merkmale_setzen(uuid) from public, anon, authenticated;

-- Izvor: 20261130160000_sprint45_k6b_bahnhof_zaehler.sql (fs_trg_answers) – doslovna kopija + blok 45-K7a.
create or replace function public.fs_trg_answers()
returns trigger
language plpgsql security definer set search_path = public
as $$
declare
  v_j uuid;
begin
  for v_j in select distinct n.journey_id from neu n where n.direction = 'hin' loop
    begin
      perform public.fortschritt_fahrt(v_j);
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'fahrt ' || v_j, sqlerrm);
    end;
    begin
      perform public.statistik_fahrt(v_j); -- 45-K1a
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'statistik fahrt ' || v_j, sqlerrm);
    end;
    begin
      perform public.fahrt_hist_fahrt(v_j); -- 45-K2
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'histogramm fahrt ' || v_j, sqlerrm);
    end;
    begin
      perform public.antwort_zaehler_fahrt(v_j); -- 45-K5a
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'antwort zaehler ' || v_j, sqlerrm);
    end;
    begin
      perform public.summary_fahrt(v_j); -- 45-K5b
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'summary fahrt ' || v_j, sqlerrm);
    end;
    begin
      perform public.wissen_fahrt(v_j); -- 45-K4b
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'wissen fahrt ' || v_j, sqlerrm);
    end;
    begin
      perform public.bahnhof_fahrt(v_j); -- 45-K6b
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'bahnhof fahrt ' || v_j, sqlerrm);
    end;
    begin
      perform public.fahrt_merkmale_setzen(v_j); -- 45-K7a
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'merkmale fahrt ' || v_j, sqlerrm);
    end;
  end loop;
  return null;
end;
$$;

-- Izvor: 20261128110000_sprint44_03a_spiel_zone.sql (fortschritt_berechnen) – doslovna kopija + tri izmjene 45-K7a
-- (Raketen / perfekt iz fahrt_merkmale; veća od stare i nove vrijednosti za četiri brojke; stavke „antwort“ se ne brišu).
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
         -- 45-K7a: trajna obilježja vožnje (fahrt_merkmale); odgovori samo ako retka nema (detalji se nakon 15 dana brišu)
         coalesce((select m.raketen::int from public.fahrt_merkmale m where m.journey_id = j.id),
                  (select count(*) from public.journey_answers a where a.journey_id = j.id and a.direction = 'hin' and a.vehicle = 'rakete')::int),
         coalesce((select m.perfekt from public.fahrt_merkmale m where m.journey_id = j.id),
                  (select count(*) >= 6 and count(*) = count(a.answer_index) from public.journey_answers a
                    where a.journey_id = j.id and a.direction = 'hin'))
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
               join public.daily_offers o on o.id = j.daily_offer_id and o.country = public.liga_spiel(ml.liga_id) and o.game_date < v_heute),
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
          'mitternacht', count(*) filter (where (start_ts at time zone public.spiel_zone(spiel))::time >= time '23:55'
                                             or (start_ts at time zone public.spiel_zone(spiel))::time < time '00:05'),
          'fruehaufsteher', count(*) filter (where not radar and (ende_ts at time zone public.spiel_zone(spiel))::time >= time '04:00'
                                                and (ende_ts at time zone public.spiel_zone(spiel))::time < time '06:00'),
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
  -- 45-K7a: brojke koje se računaju iz detalja odgovora (vlastitih i tuđih) nakon brisanja detalja više se ne mogu ponoviti –
  -- osvojeno ostaje: vrijedi veća od stare i nove vrijednosti
  w := w || coalesce((select jsonb_object_agg(k.k, greatest((w->>k.k)::numeric, (st.werte->>k.k)::numeric))
                        from public.fortschritt_stand st
                       cross join unnest(array['antworten_anerkannt', 'einsamer_wolf', 'seltenste', 'tagesbester']) k(k)
                       where st.user_id = p_user and st.spiel = 'global' and st.werte ? k.k), '{}'::jsonb);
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
  select spiel, 'serie', spiel || ':' || datum, coalesce((pk->>'serie_7')::int, 0), (datum + time '12:00') at time zone public.spiel_zone(spiel)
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
  select public.liga_spiel(liga_id), 'liga', liga_id || ':' || datum, coalesce((pk->>'liga_tagessieg')::int, 0), (datum + time '23:00') at time zone public.spiel_zone(public.liga_spiel(liga_id))
    from _fs_ts;
  -- grupni izazov: odigran + 1. mjesto (od v_gmin gotovih), najviše v_gmax izazova dnevno
  insert into _fs_soll
  select 'global', 'gruppe', id::text, coalesce((pk->>'gruppe_gespielt')::int, 0), fertig
    from (select g.*, row_number() over (partition by (g.fertig at time zone public.fs_zone(p_user))::date order by g.fertig, g.id) as n
            from _fs_g g where g.gespielt and g.fertig is not null) x
   where n <= v_gmax;
  insert into _fs_soll
  select 'global', 'gruppe', id || ':sieg', coalesce((pk->>'gruppe_sieg')::int, 0), fertig
    from (select g.*, row_number() over (partition by (g.fertig at time zone public.fs_zone(p_user))::date order by g.fertig, g.id) as n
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
     and b.quelle <> 'antwort' -- 45-K7a: priznati odgovori starijih vožnji se više ne mogu ponovno izračunati – stavka ostaje
     and not exists (select 1 from _fs_soll s where s.spiel = b.spiel and s.quelle = b.quelle and s.ref = b.ref);
  insert into public.punkte_buchungen (user_id, spiel, quelle, ref, punkte, am)
  select p_user, spiel, quelle, ref, max(punkte), min(am) from _fs_soll group by spiel, quelle, ref
  on conflict (user_id, spiel, quelle, ref) do update set punkte = excluded.punkte, am = excluded.am
   where public.punkte_buchungen.punkte is distinct from excluded.punkte or public.punkte_buchungen.am is distinct from excluded.am;
end;
$$;

-- ---------- prijelaz (jednom): obilježja svih dosadašnjih vožnji ----------
insert into public.fahrt_merkmale as m (journey_id, raketen, perfekt)
select a.journey_id, (count(*) filter (where a.vehicle = 'rakete'))::smallint, count(*) >= 6 and count(*) = count(a.answer_index)
  from public.journey_answers a
 where a.direction = 'hin'
 group by a.journey_id
on conflict (journey_id) do update set raketen = excluded.raketen, perfekt = excluded.perfekt;

-- provjera:
-- 1. (mora dati 0 redaka) svaka vožnja s odgovorima ima obilježja
--   select j.id from public.journeys j
--    where exists (select 1 from public.journey_answers a where a.journey_id = j.id and a.direction = 'hin')
--      and not exists (select 1 from public.fahrt_merkmale m where m.journey_id = j.id);
-- 2. pogled:  select count(*) as fahrten, sum(raketen) as raketen, count(*) filter (where perfekt) as perfekt from public.fahrt_merkmale;

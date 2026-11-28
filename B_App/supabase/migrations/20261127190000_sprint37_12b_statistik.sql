-- Wie weit? – Sprint 37-12b (odluka Kresimira 27. 11. 2026, 12:23: „napravi svih 8“): dopune statistike.
--   meine_statistik(p_spiel) – kao 37-12, dodano: datum i Tag N uz najdalju vožnju i najbolji dan; pogodak (% točnih) po području i
--   grupi; zadnjih 14 dana (ti / prosjek svih); vožnje po satu (24); Raketen (broj i zadnja); odgovori: krivo upisano / bez upisa /
--   priznate prijave; popisi Raketa i odgovora „nur du“ (12:58). Ispravak 12:34 (Kresimir): stupci u % – dani u tjednu Ø %, medijan / najslabija vožnja u %.
--   meine_fahrt_gleich(p_datum, p_spiel) – za Fahrtenbuch: po pitanju vlastite vožnje koliki je udio igrača dao isti odgovor.
-- Dokument: A_Doku/AC_Sprint/37-12_Sprint_Statistik_v2_Abo_kartica.md (odj. 11). Pokretanje: SQL Editor → Run (nakon 37-12). Idempotentno.

create or replace function public.meine_statistik(p_spiel text default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_spiel text := nullif(p_spiel, '');
  v_karte text := coalesce(nullif(p_spiel, ''), 'de');
  v_voll boolean;
  v_zone text;
  v_heute date := public.game_today();
  v_j jsonb;          -- službene vožnje (odabrane lige) kao niz – osnova za sve odjeljke
  v_a jsonb;          -- odgovori tih vožnji (samo za punu statistiku)
  v_tage jsonb;       -- nizovi (od–do, dana)
  v_bereiche jsonb;
  v_karte_j jsonb;
  v_out jsonb;
  v_q jsonb;          -- po vožnji: % drugih nižih (q) i prosjek svih tog dana
  -- najbolji mogući udio km po odgovoru = km_anteil_max iz content/regeln.yaml (0,125); Raketa se reže na 100 %
  c_max constant numeric := 0.125;
begin
  if v_uid is null or not public.ist_angemeldet(v_uid) then
    return jsonb_build_object('stufe', 'gast');
  end if;
  v_voll := public.recht(v_uid, 'premium');
  select coalesce(nullif(zeitzone, ''), 'Europe/Berlin') into v_zone from public.profiles where id = v_uid;
  v_zone := coalesce(v_zone, 'Europe/Berlin');

  select coalesce(jsonb_agg(jsonb_build_object(
           'id', j.id, 'spiel', o.country, 'd', o.game_date, 'von', j.origin, 'nach', j.destination,
           'proz', coalesce((j.hin_result->>'proz')::numeric, 0),
           'km', coalesce((j.hin_result->>'km')::numeric, 0),
           'radar', coalesce((j.hin_result->>'radar')::boolean, false),
           'ids', coalesce(j.hin_result->'ids', '[]'::jsonb),
           'start', j.hin_started_at, 'ende', j.hin_completed_at, 'offer', o.id, 'nr', o.day_no,
           'l', nullif(o.public_day->'trassen'->(j.origin || '>' || j.destination)->>'km', '')::numeric)), '[]'::jsonb)
    into v_j
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
   where j.owner_id = v_uid and j.superseded_at is null
     and (v_spiel is null or o.country = v_spiel);

  -- nizovi uzastopnih dana (sve odabrane lige: dan s barem jednom službenom vožnjom)
  with t as (select distinct (x->>'d')::date as d from jsonb_array_elements(v_j) x),
       g as (select d, d - (row_number() over (order by d))::int as grp from t),
       s as (select min(d) as von, max(d) as bis, count(*) as tage from g group by grp)
  select coalesce(jsonb_agg(jsonb_build_object('von', von, 'bis', bis, 'tage', tage) order by bis desc), '[]'::jsonb)
    into v_tage from s;

  -- karta: osvojena polja odabrane lige (sve lige → Bundesliga); vožnje s radarom ne osvajaju
  with ids as (select distinct jsonb_array_elements_text(x->'ids') as id
                 from jsonb_array_elements(v_j) x
                where x->>'spiel' = v_karte and not (x->>'radar')::boolean),
       f as (select * from public.spiel_felder sf where sf.spiel = v_karte)
  select jsonb_build_object(
           'spiel', v_karte,
           'proz', case when (select sum(km2) from f) > 0
                        then round(100.0 * coalesce((select sum(km2) from f where f.id in (select id from ids)), 0) / (select sum(km2) from f), 1)
                        else 0 end,
           'bahnhoefe', (select count(*) from f where f.id in (select id from ids)),
           'bahnhoefe_alle', (select count(*) from f),
           'laender', coalesce((select jsonb_agg(jsonb_build_object('bl', b.bl, 'proz', b.proz) order by b.proz desc, b.bl)
                                  from (select f.bl, round(100.0 * coalesce(sum(f.km2) filter (where f.id in (select id from ids)), 0) / nullif(sum(f.km2), 0), 1) as proz
                                          from f where f.bl is not null group by f.bl) b), '[]'::jsonb))
    into v_karte_j;

  v_out := jsonb_build_object(
    'stufe', case when v_voll then 'voll' else 'konto' end,
    'probe_moeglich', not v_voll and not exists (select 1 from public.entitlements e where e.user_id = v_uid and e.entitlement_key = 'probe'),
    'spiel', v_spiel,
    -- lige u kojima je igrač ikad vozio (čipovi), Bundesliga prva
    'spiele', coalesce((select jsonb_agg(s.country order by (s.country = 'de') desc, s.country)
                          from (select distinct o.country from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
                                 where j.owner_id = v_uid and j.superseded_at is null) s), '[]'::jsonb),
    'uebersicht', (select jsonb_build_object(
        'fahrten', count(*),
        'gesamt_km', coalesce(round(sum((x->>'km')::numeric)), 0),
        'weiteste', coalesce(max((x->>'km')::numeric) filter (where not (x->>'radar')::boolean), 0),
        'erobert', (v_karte_j->>'proz')::numeric,
        'karte', v_karte,
        'serie', coalesce((select (s->>'tage')::int from jsonb_array_elements(v_tage) s
                            where (s->>'bis')::date >= v_heute - 1 order by (s->>'bis')::date desc limit 1), 0),
        'laengste', coalesce((select max((s->>'tage')::int) from jsonb_array_elements(v_tage) s), 0),
        'geblitzt', count(*) filter (where (x->>'radar')::boolean),
        -- 37-12b: datum i Tag N uz rekorde
        'weiteste_d', (select jsonb_build_object('d', y->>'d', 'nr', (y->>'nr')::int, 'spiel', y->>'spiel') from jsonb_array_elements(v_j) y
                        where not (y->>'radar')::boolean order by (y->>'km')::numeric desc, (y->>'d')::date desc limit 1),
        'bester_d', (select jsonb_build_object('d', y->>'d', 'nr', (y->>'nr')::int, 'spiel', y->>'spiel') from jsonb_array_elements(v_j) y
                      order by (y->>'proz')::numeric desc, (y->>'d')::date desc limit 1),
        'schnitt', coalesce(round(avg((x->>'proz')::numeric), 1), 0),
        'bester', coalesce(max((x->>'proz')::numeric), 0))
      from jsonb_array_elements(v_j) x));

  -- odgovori (područje, udio od najboljeg mogućeg, rijetkost, vrijeme) – za Wissen
  select coalesce(jsonb_agg(jsonb_build_object(
           'j', a.journey_id, 'pos', a.position, 'd', o.game_date, 'q', a.question_id,
           'antwort', a.canonical, 'km', a.km, 'fz', a.vehicle, 'erk', a.recognition, 'am', a.answered_at,
           'roh', nullif(btrim(a.raw_answer), ''), 'vers', jsonb_array_length(coalesce(a.attempts, '[]'::jsonb)),
           'zuletzt', nullif(btrim(a.attempts->-1->>'text'), ''),
           'start', jj.hin_started_at,
           -- područje pitanja (lokalna pitanja s rute: 'route' → 'regional'); grupa Kataloga iz šifre kat_[regio_]eNN_GG_PP_QQ (37-10b)
           'bereich', (select case when b = 'route' then 'regional' else b end from (select coalesce(
                         (select e->>'bereich' from jsonb_array_elements(o.public_day->'hin') e where e->>'id' = a.question_id limit 1),
                         o.public_day->'routenfragen'->a.question_id->>'bereich', 'regional') as b) bb),
           'gruppe', substring(a.question_id from '^kat_(?:[a-z]+_)?e[0-9]{2}_([0-9]{2})_[0-9]{2}_[0-9]{2}$'),
           'frage', coalesce((select e->>'frage' from jsonb_array_elements(o.public_day->'hin') e where e->>'id' = a.question_id limit 1),
                             o.public_day->'routenfragen'->a.question_id->>'frage', a.question_id),
           'anteil', case when a.canonical is null then 0
                          else least(1, a.km / nullif(c_max * nullif(o.public_day->'trassen'->(jj.origin || '>' || jj.destination)->>'km', '')::numeric, 0)) end,
           'share', (select s.share from public.answer_daily_stats s
                      where s.daily_offer_id = o.id and s.direction = 'hin' and s.question_id = a.question_id and s.canonical = a.canonical),
           'gleich', (select s.n from public.answer_daily_stats s
                      where s.daily_offer_id = o.id and s.direction = 'hin' and s.question_id = a.question_id and s.canonical = a.canonical))), '[]'::jsonb)
    into v_a
    from public.journey_answers a
    join public.journeys jj on jj.id = a.journey_id
    join public.daily_offers o on o.id = jj.daily_offer_id
   where a.direction = 'hin'
     and a.journey_id in (select (x->>'id')::uuid from jsonb_array_elements(v_j) x);

  -- 37-10b (odluka Kresimira 27. 11. 2026): dva stupnja – područje i u njemu grupe Kataloga
  select coalesce(jsonb_agg(jsonb_build_object('bereich', b.bereich, 'n', b.n, 'anteil', b.anteil, 'leer', b.leer,
                    'richtig', b.richtig,
                    'gruppen', coalesce((select jsonb_agg(jsonb_build_object('gruppe', g.gruppe, 'n', g.n, 'anteil', g.anteil, 'richtig', g.richtig)
                                                          order by g.anteil desc, g.gruppe)
                                           from (select y->>'gruppe' as gruppe, count(*) as n,
                                                        round(100 * avg(coalesce((y->>'anteil')::numeric, 0)), 1) as anteil,
                                                        round(100.0 * count(*) filter (where y->>'antwort' is not null) / count(*), 1) as richtig
                                                   from jsonb_array_elements(v_a) y
                                                  where y->>'bereich' = b.bereich and y->>'gruppe' is not null group by 1) g), '[]'::jsonb))
                            order by b.anteil desc nulls last, b.bereich), '[]'::jsonb)
    into v_bereiche
    from (select x->>'bereich' as bereich, count(*) as n,
                 round(100 * avg(coalesce((x->>'anteil')::numeric, 0)), 1) as anteil,
                 count(*) filter (where x->>'antwort' is null) as leer,
                 round(100.0 * count(*) filter (where x->>'antwort' is not null) / count(*), 1) as richtig
            from jsonb_array_elements(v_a) x group by 1) b;

  -- Wissen ukratko (i za Konto): najjače i najslabije područje (barem 3 odgovora)
  v_out := v_out || jsonb_build_object('wissen_kurz', (
    select jsonb_build_object(
      'stark', (select b->>'bereich' from jsonb_array_elements(v_bereiche) b where (b->>'n')::int >= 3
                 order by (b->>'anteil')::numeric desc limit 1),
      'schwach', (select b->>'bereich' from jsonb_array_elements(v_bereiche) b where (b->>'n')::int >= 3
                   order by (b->>'anteil')::numeric asc limit 1))));

  if not v_voll then
    return v_out;
  end if;

  -- 37-12: po vožnji udio drugih službenih vožnji istog dana s nižim % (q) i prosjek svih (daily_summary)
  select coalesce(jsonb_agg(jsonb_build_object('d', x->>'d', 'proz', (x->>'proz')::numeric, 'alle', ds.hin_proz_avg,
           'q', (select count(*) filter (where (o2.hin_result->>'proz')::numeric < (x->>'proz')::numeric)::numeric / nullif(count(*), 0)
                   from public.journeys o2
                  where o2.daily_offer_id = (x->>'offer')::bigint and o2.superseded_at is null and o2.owner_id <> v_uid))), '[]'::jsonb)
    into v_q
    from jsonb_array_elements(v_j) x
    left join public.daily_summary ds on ds.daily_offer_id = (x->>'offer')::bigint;

  v_out := v_out || jsonb_build_object(
    -- B Fahrten: kalendar (zadnjih 365 dana), po ligi, doba dana, trajanje
    'kalender', coalesce((select jsonb_agg(jsonb_build_object('d', d, 'proz', proz, 'n', n) order by d)
                            from (select (x->>'d')::date as d, round(avg((x->>'proz')::numeric), 1) as proz, count(*) as n
                                    from jsonb_array_elements(v_j) x where (x->>'d')::date > v_heute - 365 group by 1) k), '[]'::jsonb),
    'ligen', coalesce((select jsonb_agg(jsonb_build_object('spiel', spiel, 'n', n, 'schnitt', schnitt) order by n desc, spiel)
                         from (select x->>'spiel' as spiel, count(*) as n, round(avg((x->>'proz')::numeric), 1) as schnitt
                                 from jsonb_array_elements(v_j) x group by 1) l), '[]'::jsonb),
    'tageszeit', (select jsonb_build_object(
                    'morgen', count(*) filter (where h between 5 and 10),
                    'mittag', count(*) filter (where h between 11 and 16),
                    'abend', count(*) filter (where h between 17 and 22),
                    'nacht', count(*) filter (where h >= 23 or h <= 4))
                    from (select extract(hour from (coalesce(x->>'start', x->>'ende'))::timestamptz at time zone v_zone)::int as h
                            from jsonb_array_elements(v_j) x where coalesce(x->>'start', x->>'ende') is not null) z),
    'dauer_s', (select round(avg(s)) from (select extract(epoch from (x->>'ende')::timestamptz - (x->>'start')::timestamptz) as s
                                             from jsonb_array_elements(v_j) x where x->>'start' is not null and x->>'ende' is not null) z
                 where s between 10 and 3600),
    -- C najboljih 5
    'beste', coalesce((select jsonb_agg(b) from (
                 select jsonb_build_object('d', x->>'d', 'spiel', x->>'spiel', 'von', x->>'von', 'nach', x->>'nach',
                                           'km', (x->>'km')::numeric, 'proz', (x->>'proz')::numeric) as b
                   from jsonb_array_elements(v_j) x where not (x->>'radar')::boolean
                  order by (x->>'proz')::numeric desc, (x->>'d')::date desc limit 5) t), '[]'::jsonb),
    -- D karta
    'karte_info', v_karte_j || jsonb_build_object(
        'von', coalesce((select jsonb_agg(jsonb_build_object('id', id, 'n', n)) from (
                 select x->>'von' as id, count(*) as n from jsonb_array_elements(v_j) x group by 1 order by 2 desc, 1 limit 3) t), '[]'::jsonb),
        'nach', coalesce((select jsonb_agg(jsonb_build_object('id', id, 'n', n)) from (
                 select x->>'nach' as id, count(*) as n from jsonb_array_elements(v_j) x group by 1 order by 2 desc, 1 limit 3) t), '[]'::jsonb)),
    -- E nizovi od 3 dana (najdulji prvi, najviše 10)
    'serien', coalesce((select jsonb_agg(s order by (s->>'tage')::int desc, (s->>'bis')::date desc)
                          from (select s from jsonb_array_elements(v_tage) s where (s->>'tage')::int >= 3
                                 order by (s->>'tage')::int desc, (s->>'bis')::date desc limit 10) t), '[]'::jsonb),
    -- F radar
    'blitz', coalesce((select jsonb_agg(jsonb_build_object('d', x->>'d', 'spiel', x->>'spiel', 'von', x->>'von', 'nach', x->>'nach')
                                        order by (x->>'d')::date desc)
                         from jsonb_array_elements(v_j) x where (x->>'radar')::boolean), '[]'::jsonb),
    -- G tjedni prosjek: ti i svi igrači na iste dane (daily_summary)
    'verlauf', coalesce((select jsonb_agg(jsonb_build_object('woche', w, 'ich', ich, 'alle', alle) order by w) from (
                 select date_trunc('week', (x->>'d')::date)::date as w,
                        round(avg((x->>'proz')::numeric), 1) as ich,
                        round(avg(ds.hin_proz_avg), 1) as alle
                   from jsonb_array_elements(v_j) x
                   left join public.daily_summary ds on ds.daily_offer_id = (x->>'offer')::bigint
                  where (x->>'d')::date > v_heute - 364
                  group by 1) t), '[]'::jsonb),
    -- „besser als x % der Spieler“: po vožnji udio drugih službenih vožnji istog dana s nižim %, prosjek
    'besser_als', (select round(100 * avg((y->>'q')::numeric), 0) from jsonb_array_elements(v_q) y where y->>'q' is not null),
    -- 37-12: dani iznad prosjeka svih i dani u najboljih 10 %
    'vergleich', (select jsonb_build_object(
                    'ueber', count(*) filter (where (y->>'alle') is not null and (y->>'proz')::numeric > (y->>'alle')::numeric),
                    'von', count(*) filter (where (y->>'alle') is not null),
                    'top10', count(*) filter (where (y->>'q')::numeric >= 0.9),
                    'top_von', count(*) filter (where (y->>'q') is not null))
                    from jsonb_array_elements(v_q) y),
    -- H Wissen
    'wissen', jsonb_build_object(
        'bereiche', v_bereiche,
        'seltenste', coalesce((select jsonb_agg(z) from (
                        select jsonb_build_object('d', x->>'d', 'frage', x->>'frage', 'antwort', x->>'antwort', 'share', (x->>'share')::numeric) as z
                          from jsonb_array_elements(v_a) x
                         where x->>'antwort' is not null and x->>'share' is not null
                         order by (x->>'share')::numeric asc, (x->>'d')::date desc limit 10) t), '[]'::jsonb),
        'fahrzeuge', coalesce((select jsonb_object_agg(fz, n) from (
                        select x->>'fz' as fz, count(*) as n from jsonb_array_elements(v_a) x where x->>'fz' is not null group by 1) t), '{}'::jsonb),
        'zeit_s', (select round(avg(s), 1) from (
                     select extract(epoch from (x->>'am')::timestamptz
                              - coalesce(lag((x->>'am')::timestamptz) over (partition by x->>'j' order by (x->>'pos')::int), (x->>'start')::timestamptz)) as s
                       from jsonb_array_elements(v_a) x where x->>'am' is not null) t where s between 1 and 120),
        'gesamt', jsonb_array_length(v_a),
        'leer', (select count(*) from jsonb_array_elements(v_a) x where x->>'antwort' is null),
        'verziehen', (select count(*) from jsonb_array_elements(v_a) x where x->>'antwort' is not null and coalesce(x->>'erk', '') <> 'exakt')));

  -- 37-12: vožnje – medijan, najkraća, do cilja; gdje staneš (% duljine rute); km po danu u tjednu
  v_out := v_out || jsonb_build_object(
    'fahrten_mehr', (select jsonb_build_object(
        'median', coalesce(round((percentile_cont(0.5) within group (order by (x->>'km')::numeric))::numeric), 0),
        'kuerzeste', coalesce(round(min((x->>'km')::numeric)), 0),
        -- Kresimir 12:34: prikaz u % (ne u km)
        'median_proz', coalesce(round((percentile_cont(0.5) within group (order by (x->>'proz')::numeric))::numeric, 1), 0),
        'schwaechste', coalesce(min((x->>'proz')::numeric), 0),
        'ziel', count(*) filter (where (x->>'l')::numeric > 0 and (x->>'km')::numeric >= (x->>'l')::numeric))
      from jsonb_array_elements(v_j) x),
    'halt', (select coalesce(jsonb_agg(coalesce(c.n, 0) order by g.b), '[]'::jsonb)
               from generate_series(0, 10) g(b)
               left join (select case when (x->>'km')::numeric >= (x->>'l')::numeric then 10
                                      else least(9, floor(10 * (x->>'km')::numeric / (x->>'l')::numeric))::int end as b, count(*) as n
                            from jsonb_array_elements(v_j) x where (x->>'l')::numeric > 0 group by 1) c on c.b = g.b),
    'wochentage', (select coalesce(jsonb_agg(jsonb_build_object('tag', g.t, 'km', coalesce(w.km, 0), 'proz', coalesce(w.proz, 0), 'n', coalesce(w.n, 0)) order by g.t), '[]'::jsonb)
                     from generate_series(1, 7) g(t)
                     left join (select extract(isodow from (x->>'d')::date)::int as t, round(avg((x->>'km')::numeric)) as km,
                                       round(avg((x->>'proz')::numeric), 1) as proz, count(*) as n
                                  from jsonb_array_elements(v_j) x group by 1) w on w.t = g.t),
    -- 37-12: odgovori
    'antworten', (select jsonb_build_object(
        'gesamt', count(*),
        'richtig', count(*) filter (where x->>'antwort' is not null),
        'erste', count(*) filter (where x->>'antwort' is not null and (x->>'vers')::int = 0),
        'versuche', round(avg((x->>'vers')::int + case when x->>'antwort' is not null then 1 else 0 end), 1),
        'einzig', count(*) filter (where (x->>'gleich')::int = 1),
        -- 37-12b: krivo upisano / bez upisa; priznate prijave (kandidati)
        'falsch', count(*) filter (where x->>'antwort' is null and coalesce(x->>'roh', x->>'zuletzt') is not null),
        'ohne', count(*) filter (where x->>'antwort' is null and coalesce(x->>'roh', x->>'zuletzt') is null),
        'anerkannt', (select count(distinct r.id) from public.answer_entries ae join public.answer_reviews r on r.id = ae.review_id
                       where r.status in ('heute', 'dauerhaft', 'alias')
                         and ae.journey_id in (select (y->>'id')::uuid from jsonb_array_elements(v_j) y)),
        'gleich_schnitt', round(100 * avg((x->>'share')::numeric), 1),
        'meiste_km', (select jsonb_build_object('antwort', y->>'antwort', 'frage', y->>'frage', 'km', round((y->>'km')::numeric), 'd', y->>'d')
                        from jsonb_array_elements(v_a) y where y->>'antwort' is not null
                       order by (y->>'km')::numeric desc, (y->>'d')::date desc limit 1),
        'laengste', (select jsonb_build_object('antwort', y->>'antwort', 'frage', y->>'frage', 'd', y->>'d')
                       from jsonb_array_elements(v_a) y where y->>'antwort' is not null
                      order by char_length(y->>'antwort') desc, (y->>'d')::date desc limit 1),
        'schnellste', (select jsonb_build_object('antwort', t.antwort, 'frage', t.frage, 's', round(t.s::numeric, 1), 'd', t.d)
                         from (select y->>'antwort' as antwort, y->>'frage' as frage, y->>'d' as d,
                                      extract(epoch from (y->>'am')::timestamptz
                                        - coalesce(lag((y->>'am')::timestamptz) over (partition by y->>'j' order by (y->>'pos')::int), (y->>'start')::timestamptz)) as s
                                 from jsonb_array_elements(v_a) y where y->>'am' is not null) t
                        where t.antwort is not null and t.s between 0.5 and 120 order by t.s asc limit 1),
        'fehler', coalesce((select jsonb_agg(f) from (
                     select jsonb_build_object('d', y->>'d', 'frage', y->>'frage', 'text', coalesce(y->>'roh', y->>'zuletzt')) as f
                       from jsonb_array_elements(v_a) y
                      where y->>'antwort' is null and coalesce(y->>'roh', y->>'zuletzt') is not null
                      order by (y->>'d')::date desc, (y->>'pos')::int desc limit 5) t), '[]'::jsonb),
        'buchstaben', coalesce((select jsonb_agg(jsonb_build_object('b', b, 'n', n) order by n desc, b) from (
                         select upper(left(y->>'antwort', 1)) as b, count(*) as n
                           from jsonb_array_elements(v_a) y where coalesce(y->>'antwort', '') <> ''
                          group by 1 order by 2 desc, 1 limit 5) t), '[]'::jsonb))
      from jsonb_array_elements(v_a) x),
    -- 37-12: po redu pitanja (Ø km po mjestu pitanja)
    -- (Kresimir 12:16: u % ostvarenih najviše mogućih km – kao „vom Max.“ u Wissen)
    'positionen', coalesce((select jsonb_agg(jsonb_build_object('pos', p, 'km', km, 'proz', proz, 'n', n) order by p) from (
                     select (x->>'pos')::int as p, round(avg((x->>'km')::numeric)) as km,
                            round(100 * avg(coalesce((x->>'anteil')::numeric, 0)), 1) as proz, count(*) as n
                       from jsonb_array_elements(v_a) x group by 1) t), '[]'::jsonb));

  -- 37-12b: zadnjih 14 dana – ti i prosjek svih (po danu); vožnje po satu (24); Raketen (jackpot vozilo iz regeln.yaml: id 'rakete')
  v_out := v_out || jsonb_build_object(
    'tage14', coalesce((select jsonb_agg(z order by z->>'d') from (
                 select jsonb_build_object('d', y->>'d', 'ich', round(avg((y->>'proz')::numeric), 1), 'alle', round(avg((y->>'alle')::numeric), 1)) as z
                   from jsonb_array_elements(v_q) y group by y->>'d' order by y->>'d' desc limit 14) t), '[]'::jsonb),
    'stunden', (select coalesce(jsonb_agg(coalesce(c.n, 0) order by g.h), '[]'::jsonb)
                  from generate_series(0, 23) g(h)
                  left join (select extract(hour from (coalesce(x->>'start', x->>'ende'))::timestamptz at time zone v_zone)::int as h, count(*) as n
                               from jsonb_array_elements(v_j) x where coalesce(x->>'start', x->>'ende') is not null group by 1) c on c.h = g.h),
    'raketen', jsonb_build_object(
        'n', (select count(*) from jsonb_array_elements(v_a) x where x->>'fz' = 'rakete'),
        'letzte', (select jsonb_build_object('d', x->>'d', 'antwort', x->>'antwort', 'frage', x->>'frage')
                     from jsonb_array_elements(v_a) x where x->>'fz' = 'rakete' order by (x->>'d')::date desc, (x->>'pos')::int desc limit 1),
        -- Kresimir 12:58: pločica otvara popis (najviše 30, najnovije prve)
        'liste', coalesce((select jsonb_agg(z) from (
                   select jsonb_build_object('d', x->>'d', 'antwort', x->>'antwort', 'frage', x->>'frage') as z
                     from jsonb_array_elements(v_a) x where x->>'fz' = 'rakete'
                    order by (x->>'d')::date desc, (x->>'pos')::int desc limit 30) t), '[]'::jsonb)),
    -- Kresimir 12:58: odgovori koje je dao samo igrač (pločica „nur du“ otvara popis; najviše 30)
    'einzig_liste', coalesce((select jsonb_agg(z) from (
                   select jsonb_build_object('d', x->>'d', 'antwort', x->>'antwort', 'frage', x->>'frage') as z
                     from jsonb_array_elements(v_a) x where (x->>'gleich')::int = 1
                    order by (x->>'d')::date desc, (x->>'pos')::int desc limit 30) t), '[]'::jsonb));
  return v_out;
end;
$$;
revoke all on function public.meine_statistik(text) from public, anon;
grant execute on function public.meine_statistik(text) to authenticated;

-- 37-12b: rijetkost po odgovoru za Fahrtenbuch (samo vlastita službena vožnja tog dana i lige)
create or replace function public.meine_fahrt_gleich(p_datum date, p_spiel text)
returns jsonb
language sql stable security definer set search_path = public
as $$
  select coalesce(jsonb_agg(jsonb_build_object('pos', a.position, 'share', s.share, 'final', s.final) order by a.position), '[]'::jsonb)
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
    join public.journey_answers a on a.journey_id = j.id and a.direction = 'hin'
    left join public.answer_daily_stats s
      on s.daily_offer_id = o.id and s.direction = 'hin' and s.question_id = a.question_id and s.canonical = a.canonical
   where j.owner_id = (select auth.uid()) and (select auth.uid()) is not null
     and j.superseded_at is null and o.game_date = p_datum and o.country = coalesce(nullif(p_spiel, ''), 'de');
$$;
revoke all on function public.meine_fahrt_gleich(date, text) from public, anon;
grant execute on function public.meine_fahrt_gleich(date, text) to authenticated;

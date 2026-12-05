-- Sprint 65-02b (Kresimir 5. 12. 2026: cijela igra na jeziku igrača): prikazi iz baze na jeziku sučelja igrača, po šifri.
--   anzeige_sprache()  – jezik prikaza ovog igrača (profil: jezik sučelja; inače jezik igre) – dva slova
--   meine_statistik    – popisi znanja (Raketen, krivi upisi, samo ti …) na jeziku igrača (dosad jezik igre)
--   liga_antworten     – odgovori u ligi, najbolji u ligi, najčešći – naziv po šifri na jeziku igrača (dosad spremljeni izvorni naziv)
--   meine_meldungen    – pitanje i odgovor uz prijedlog igrača na jeziku igrača
-- Bez prijevoda ostaje izvorni naziv. Doslovne kopije zadnjih verzija (izvor naveden); promijenjeni samo označeni izrazi.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create or replace function public.anzeige_sprache()
returns text
language sql stable security definer set search_path = ''
as $$
  select left(public.ui_sprache_von((select auth.uid())), 2);
$$;
revoke all on function public.anzeige_sprache() from public;
grant execute on function public.anzeige_sprache() to anon, authenticated, service_role;

-- ===== meine_statistik (izvor: 20261205170000_sprint63_03d_anzeige_kod.sql) – promijenjen samo jezik prikaza naziva
create or replace function public.meine_statistik(p_spiel text default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_spiel text := nullif(p_spiel, '');
  v_karte text := coalesce(nullif(p_spiel, ''), public.standard_spiel());
  v_voll boolean;
  v_zone text;
  v_heute date := public.game_today();
  v_j jsonb;          -- službene vožnje (odabrane lige) kao niz – osnova za sve odjeljke
  v_w jsonb;          -- 45-K4c: zbrojevi odgovora iz spieler_wissen (odabrana liga ili zbroj svih liga)
  v_l jsonb;          -- 45-K4c: kratke liste iz spieler_wissen
  v_r record;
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
  select coalesce(nullif(zeitzone, ''), public.standard_zone()) into v_zone from public.profiles where id = v_uid;
  v_zone := coalesce(v_zone, public.standard_zone());

  select coalesce(jsonb_agg(jsonb_build_object(
           'id', j.id, 'spiel', o.country, 'd', o.game_date, 'von', j.origin, 'nach', j.destination,
           'proz', coalesce((j.hin_result->>'proz')::numeric, 0),
           'km', coalesce((j.hin_result->>'km')::numeric, 0),
           'radar', coalesce((j.hin_result->>'radar')::boolean, false),
           'ids', coalesce(j.hin_result->'ids', '[]'::jsonb),
           'start', j.hin_started_at, 'ende', j.hin_completed_at, 'offer', o.id, 'nr', o.day_no,
           'l', nullif(coalesce(o.public_day->'trasse'->>'km', o.public_day->'trassen'->(j.origin || '>' || j.destination)->>'km'), '')::numeric)), '[]'::jsonb)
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
    'spiele', coalesce((select jsonb_agg(s.country order by (public.spiel_haupt(s.country) = s.country) desc, s.country)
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

  -- 45-K4c: odgovori iz brojača igrača (spieler_wissen, K4b) – odgovori vožnji se više ne čitaju.
  -- Sve lige = zbroj redaka po ligi; liste se spajaju (najnovije / najbolje prve).
  v_w := '{}'::jsonb;
  for v_r in select w.werte from public.spieler_wissen w where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel) loop
    v_w := public.jsonb_plus(v_w, v_r.werte);
  end loop;
  v_l := jsonb_build_object(
    'raketen', coalesce((select jsonb_agg(t.e) from (
                 select u.e from public.spieler_wissen w
                  cross join lateral jsonb_array_elements(coalesce(w.listen->'raketen', '[]'::jsonb)) with ordinality u(e, i)
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel)
                  order by u.e->>'d' desc, u.i limit 30) t), '[]'::jsonb),
    'fehler', coalesce((select jsonb_agg(t.e) from (
                 select u.e from public.spieler_wissen w
                  cross join lateral jsonb_array_elements(coalesce(w.listen->'fehler', '[]'::jsonb)) with ordinality u(e, i)
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel)
                  order by u.e->>'d' desc, u.i limit 5) t), '[]'::jsonb),
    'einzig', coalesce((select jsonb_agg(t.e) from (
                 select u.e from public.spieler_wissen w
                  cross join lateral jsonb_array_elements(coalesce(w.listen->'einzig', '[]'::jsonb)) with ordinality u(e, i)
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel)
                  order by u.e->>'d' desc, u.i limit 30) t), '[]'::jsonb),
    'seltenste', coalesce((select jsonb_agg(t.e) from (
                 select u.e from public.spieler_wissen w
                  cross join lateral jsonb_array_elements(coalesce(w.listen->'seltenste', '[]'::jsonb)) with ordinality u(e, i)
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel)
                  order by (u.e->>'share')::numeric asc, u.e->>'d' desc, u.i limit 10) t), '[]'::jsonb),
    'meiste_km', (select w.listen->'meiste_km' from public.spieler_wissen w
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel) and jsonb_typeof(w.listen->'meiste_km') = 'object'
                  order by (w.listen->'meiste_km'->>'km')::numeric desc, w.listen->'meiste_km'->>'d' desc limit 1),
    'laengste', (select w.listen->'laengste' from public.spieler_wissen w
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel) and jsonb_typeof(w.listen->'laengste') = 'object'
                  order by char_length(w.listen->'laengste'->>'antwort') desc, w.listen->'laengste'->>'d' desc limit 1),
    'schnellste', (select w.listen->'schnellste' from public.spieler_wissen w
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel) and jsonb_typeof(w.listen->'schnellste') = 'object'
                  order by (w.listen->'schnellste'->>'s')::numeric asc limit 1));
  -- 63-03d: tekst odgovora i pitanja po šifri na jeziku izabrane igre (i „Alle“ preko igara na različitim jezicima pokazuje jedan jezik)
  v_l := public.wissen_sprache(v_l, public.anzeige_sprache());

  -- 37-10b (odluka Kresimira 27. 11. 2026): dva stupnja – područje i u njemu grupe Kataloga („anteil“ u brojaču je zbroj → prosjek = zbroj / n)
  select coalesce(jsonb_agg(jsonb_build_object('bereich', b.key, 'n', (b.value->>'n')::numeric,
                    'anteil', round(100 * (b.value->>'anteil')::numeric / nullif((b.value->>'n')::numeric, 0), 1),
                    'leer', coalesce((b.value->>'leer')::numeric, 0),
                    'richtig', round(100.0 * coalesce((b.value->>'richtig')::numeric, 0) / nullif((b.value->>'n')::numeric, 0), 1),
                    'gruppen', coalesce((select jsonb_agg(jsonb_build_object('gruppe', g.key, 'n', (g.value->>'n')::numeric,
                                                  'anteil', round(100 * (g.value->>'anteil')::numeric / nullif((g.value->>'n')::numeric, 0), 1),
                                                  'richtig', round(100.0 * coalesce((g.value->>'richtig')::numeric, 0) / nullif((g.value->>'n')::numeric, 0), 1))
                                                order by round(100 * (g.value->>'anteil')::numeric / nullif((g.value->>'n')::numeric, 0), 1) desc, g.key)
                                           from jsonb_each(coalesce(b.value->'gruppen', '{}'::jsonb)) g), '[]'::jsonb))
                            order by round(100 * (b.value->>'anteil')::numeric / nullif((b.value->>'n')::numeric, 0), 1) desc nulls last, b.key), '[]'::jsonb)
    into v_bereiche
    from jsonb_each(coalesce(v_w->'bereiche', '{}'::jsonb)) b;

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
           -- 45-K4a: iz histograma dana (fahrt_histogramm, K2) – jedan redak po danu umjesto svih vožnji tog dana.
           -- Iza mene = geblitzt + niži cijeli postotak; od ostalih (n − 1); moja geblitzt vožnja = 0.
           'q', (select case when h.n > 1 then least(1,
                          (case when (x->>'radar')::boolean then 0
                                else h.radar + coalesce((select sum(b.v) from unnest(h.bins) with ordinality b(v, k)
                                                          where b.k < least(120, greatest(0, floor((x->>'proz')::numeric)))::int + 1), 0)
                           end)::numeric / (h.n - 1)) end
                   from public.fahrt_histogramm h
                  where h.daily_offer_id = (x->>'offer')::bigint and h.dir = 'hin'))), '[]'::jsonb)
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
        'seltenste', v_l->'seltenste',
        'fahrzeuge', coalesce(v_w->'fahrzeuge', '{}'::jsonb),
        'zeit_s', round((v_w->>'zeit_s')::numeric / nullif((v_w->>'zeit_n')::numeric, 0), 1),
        'gesamt', coalesce((v_w->>'gesamt')::numeric, 0),
        'leer', coalesce((v_w->>'leer')::numeric, 0),
        'verziehen', coalesce((v_w->>'verziehen')::numeric, 0)));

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
    -- 37-12: odgovori (45-K4c: iz brojača)
    'antworten', jsonb_build_object(
        'gesamt', coalesce((v_w->>'gesamt')::numeric, 0),
        'richtig', coalesce((v_w->>'richtig')::numeric, 0),
        'erste', coalesce((v_w->>'erste')::numeric, 0),
        'versuche', round((v_w->>'versuche')::numeric / nullif((v_w->>'gesamt')::numeric, 0), 1),
        -- „nur du“, prosječni udio istog odgovora: noćni prolaz zatvorenog dana (K4b2) – današnja vožnja ulazi sutra
        'einzig', coalesce((v_w->>'einzig')::numeric, 0),
        -- 37-12b: krivo upisano / bez upisa; priznate prijave (kandidati)
        'falsch', coalesce((v_w->>'falsch')::numeric, 0),
        'ohne', coalesce((v_w->>'ohne')::numeric, 0),
        -- 45-K7b: priznati predloženi odgovori = stavke Bahnpunkte „antwort“ (trajne); answer_entries se briše s detaljima vožnje
        'anerkannt', (select count(*) from public.punkte_buchungen pb
                       where pb.user_id = v_uid and pb.quelle = 'antwort' and (v_spiel is null or pb.spiel = v_spiel)),
        'gleich_schnitt', round(100 * (v_w->>'share_s')::numeric / nullif((v_w->>'share_n')::numeric, 0), 1),
        'meiste_km', case when jsonb_typeof(v_l->'meiste_km') = 'object'
                          then (v_l->'meiste_km') || jsonb_build_object('km', round((v_l->'meiste_km'->>'km')::numeric)) end,
        'laengste', v_l->'laengste',
        'schnellste', case when jsonb_typeof(v_l->'schnellste') = 'object'
                           then (v_l->'schnellste') || jsonb_build_object('s', round((v_l->'schnellste'->>'s')::numeric, 1)) end,
        'fehler', v_l->'fehler',
        'buchstaben', coalesce((select jsonb_agg(jsonb_build_object('b', t.b, 'n', t.n) order by t.n desc, t.b) from (
                         select e.key as b, (e.value #>> '{}')::numeric as n
                           from jsonb_each(coalesce(v_w->'buchstaben', '{}'::jsonb)) e
                          order by 2 desc, 1 limit 5) t), '[]'::jsonb)),
    -- 37-12: po redu pitanja (Ø km po mjestu pitanja)
    -- (Kresimir 12:16: u % ostvarenih najviše mogućih km – kao „vom Max.“ u Wissen)
    'positionen', coalesce((select jsonb_agg(jsonb_build_object('pos', t.p, 'km', t.km, 'proz', t.proz, 'n', t.n) order by t.p) from (
                     select e.key::int as p,
                            round((e.value->>'km')::numeric / nullif((e.value->>'n')::numeric, 0)) as km,
                            round(100 * (e.value->>'anteil')::numeric / nullif((e.value->>'n')::numeric, 0), 1) as proz,
                            (e.value->>'n')::numeric as n
                       from jsonb_each(coalesce(v_w->'positionen', '{}'::jsonb)) e) t), '[]'::jsonb));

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
        'n', coalesce((v_w->>'raketen')::numeric, 0),
        'letzte', v_l->'raketen'->0,
        -- Kresimir 12:58: pločica otvara popis (najviše 30, najnovije prve)
        'liste', v_l->'raketen'),
    -- Kresimir 12:58: odgovori koje je dao samo igrač (pločica „nur du“ otvara popis; najviše 30) – 45-K4c: iz noćnog prolaza
    'einzig_liste', v_l->'einzig');
  return v_out;
end;
$$;

-- ===== liga_antworten (izvor: 20261128110000_sprint44_03a_spiel_zone.sql) – promijenjen samo jezik prikaza naziva
create or replace function public.liga_antworten(p_liga uuid, p_user uuid, p_datum date default null, p_spiel text default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_heute date := public.game_today();
  v_datum date := coalesce(p_datum, public.game_today());
  l public.ligen;
  v_spiel text;
  v_offer bigint;
  v_journey uuid;
  v_meine uuid;
  j public.journeys;
begin
  select * into l from public.ligen where id = p_liga and archiviert_at is null;
  if l.id is null
     or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid)
     or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = p_user) then
    raise exception 'liga_kein_mitglied' using errcode = 'P0001';
  end if;
  if not public.ist_angemeldet(v_uid) then
    raise exception 'liga_antworten_konto' using errcode = 'P0001';
  end if;
  if v_datum <> v_heute and not public.recht(v_uid, 'premium') then
    raise exception 'liga_antworten_nur_heute' using errcode = 'P0001';
  end if;
  v_spiel := coalesce(nullif(p_spiel, ''), l.basis_spiel);
  if v_spiel <> l.basis_spiel and public.spiel_haupt(v_spiel) <> l.basis_spiel then
    raise exception 'liga_spiel_unbekannt' using errcode = 'P0001';
  end if;
  select o.id into v_offer from public.daily_offers o where o.country = v_spiel and o.game_date = v_datum;
  if v_offer is null then raise exception 'liga_antworten_keine_fahrt' using errcode = 'P0001'; end if;
  select jo.id into v_meine from public.journeys jo where jo.daily_offer_id = v_offer and jo.owner_id = v_uid and jo.superseded_at is null;
  if v_datum = v_heute and v_meine is null and p_user <> v_uid then
    raise exception 'liga_antworten_erst_fahren' using errcode = 'P0001';
  end if;
  select * into j from public.journeys jo where jo.daily_offer_id = v_offer and jo.owner_id = p_user and jo.superseded_at is null;
  if j.id is null then raise exception 'liga_antworten_keine_fahrt' using errcode = 'P0001'; end if;

  return jsonb_build_object(
    'von', j.origin,
    'nach', j.destination,
    'antworten', coalesce((
      select jsonb_agg(jsonb_build_object(
               'pos', a.position,
               'frage', a.question_id,
               'eingabe', a.raw_answer,
               'antwort', coalesce(public.katalog_antwort_text(a.antwort_kod, public.anzeige_sprache()), a.canonical),
               'fahrzeug', a.vehicle,
               'km', a.km,
               -- udio službenih vožnji toga dana s istim priznatim odgovorom na isto pitanje
               'anteil', case when a.canonical is null then null else (
                 select round((count(*) filter (where x.canonical = a.canonical))::numeric / nullif(count(*), 0), 4)
                   from public.journey_answers x
                   join public.journeys jx on jx.id = x.journey_id and jx.superseded_at is null and jx.daily_offer_id = v_offer
                  where x.direction = 'hin' and x.question_id = a.question_id) end,
               -- Sprint 37-02 dopuna 6: usporedba s drugima na istom pitanju (isti dan, ista igra)
               -- mjesto u ligi po km (jednaki km = isto mjesto) i broj članova lige s tim pitanjem
               'liga_platz', 1 + (select count(*) from public.journey_answers y
                   join public.journeys jy on jy.id = y.journey_id and jy.superseded_at is null and jy.daily_offer_id = v_offer
                   join public.liga_mitglieder m on m.liga_id = p_liga and m.user_id = jy.owner_id
                  where y.direction = 'hin' and y.question_id = a.question_id and y.km > a.km),
               'liga_n', (select count(*) from public.journey_answers y
                   join public.journeys jy on jy.id = y.journey_id and jy.superseded_at is null and jy.daily_offer_id = v_offer
                   join public.liga_mitglieder m on m.liga_id = p_liga and m.user_id = jy.owner_id
                  where y.direction = 'hin' and y.question_id = a.question_id),
               -- najbolji priznati odgovor u ligi (najviše km)
               'liga_beste', (select jsonb_build_object('antwort', coalesce(public.katalog_antwort_text(y.antwort_kod, public.anzeige_sprache()), y.canonical), 'km', y.km) from public.journey_answers y
                   join public.journeys jy on jy.id = y.journey_id and jy.superseded_at is null and jy.daily_offer_id = v_offer
                   join public.liga_mitglieder m on m.liga_id = p_liga and m.user_id = jy.owner_id
                  where y.direction = 'hin' and y.question_id = a.question_id and y.canonical is not null
                  order by y.km desc, y.canonical limit 1),
               -- najčešći priznati odgovor svih igrača i udio bez odgovora
               'haeufigste', (select jsonb_build_object('antwort', coalesce(public.katalog_antwort_text(h.kod, public.anzeige_sprache()), h.canonical), 'anteil', round(h.anteil, 4)) from (
                   select x.canonical, min(x.antwort_kod) as kod, count(*)::numeric / sum(count(*)) over () as anteil
                     from public.journey_answers x
                     join public.journeys jx on jx.id = x.journey_id and jx.superseded_at is null and jx.daily_offer_id = v_offer
                    where x.direction = 'hin' and x.question_id = a.question_id
                    group by x.canonical) h
                  where h.canonical is not null order by h.anteil desc, h.canonical limit 1),
               'ohne', (select round((count(*) filter (where x.canonical is null))::numeric / nullif(count(*), 0), 4)
                   from public.journey_answers x
                   join public.journeys jx on jx.id = x.journey_id and jx.superseded_at is null and jx.daily_offer_id = v_offer
                  where x.direction = 'hin' and x.question_id = a.question_id),
               -- „isto kao ti“: igrač je na isto pitanje dao isti priznati odgovor
               'gleich', p_user <> v_uid and a.canonical is not null and exists (
                 select 1 from public.journey_answers y
                  where y.journey_id = v_meine and y.direction = 'hin' and y.question_id = a.question_id and y.canonical = a.canonical))
             order by a.position)
        from public.journey_answers a
       where a.journey_id = j.id and a.direction = 'hin'), '[]'::jsonb)
  );
end;
$$;

-- ===== meine_meldungen (izvor: 20261204210000_sprint61_05_funktionen_neuer_tag.sql) – promijenjen samo jezik prikaza naziva
create or replace function public.meine_meldungen()
returns jsonb
language sql stable security definer set search_path = public
as $$
  select coalesce(jsonb_agg(z.m order by z.zeit desc), '[]'::jsonb)
    from (
      select jsonb_build_object(
               'd', o.game_date, 'spiel', o.country,
               'frage', coalesce(public.katalog_frage_text(r.question_id, public.anzeige_sprache()), (select e->>'frage' from jsonb_array_elements(coalesce(o.public_day->'fragen', o.public_day->'hin')) e where e->>'id' = r.question_id limit 1),
                                 r.question_id),
               'text', ae.raw_text, 'status', r.status::text, 'antwort', coalesce(public.katalog_antwort_text(r.antwort_kod, public.anzeige_sprache()), r.canonical), 'grund', r.reason) as m,
             coalesce(ae.entered_at, ae.created_at) as zeit
        from public.answer_entries ae
        join public.answer_reviews r on r.id = ae.review_id
        join public.journeys j on j.id = ae.journey_id
        join public.daily_offers o on o.id = j.daily_offer_id
       where j.owner_id = (select auth.uid())
         and (select auth.uid()) is not null
         and o.game_date > public.game_today() - 14
       order by coalesce(ae.entered_at, ae.created_at) desc
       limit 10
    ) z;
$$;

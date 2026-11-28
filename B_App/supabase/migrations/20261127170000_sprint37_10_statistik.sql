-- Wie weit? – Sprint 37-10 (odluke Kresimira 27. 11. 2026): statistika igrača – jedna stranica s odjeljcima.
--   meine_statistik(p_spiel) – sve brojke za stranicu Statistik jednim upitom; samo vlastiti podaci (auth.uid()).
--   Razine: gost → {stufe:'gast'} (ništa); Konto → pregled (pločice) + Wissen ukratko; Abo i proba (recht 'premium') → sve.
--   Zaključani odjeljci za Konto se uopće ne šalju.
--   p_spiel: null = sve lige zajedno (karta / „erobert“ tada = Bundesliga 'de'); inače jedna liga.
--   37-10b: Wissen u dva stupnja – po području i grupe Kataloga (šifra pitanja); lokalna pitanja ('route') = 'regional'.
-- Dokument: A_Doku/AC_Sprint/37-10_Sprint_Statistik_Spieler.md. Pokretanje: SQL Editor → Run (nakon 37-08b). Idempotentno.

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
           'start', j.hin_started_at, 'ende', j.hin_completed_at, 'offer', o.id,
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
        'weiteste', coalesce(max((x->>'km')::numeric) filter (where not (x->>'radar')::boolean), 0),
        'erobert', (v_karte_j->>'proz')::numeric,
        'karte', v_karte,
        'serie', coalesce((select (s->>'tage')::int from jsonb_array_elements(v_tage) s
                            where (s->>'bis')::date >= v_heute - 1 order by (s->>'bis')::date desc limit 1), 0),
        'laengste', coalesce((select max((s->>'tage')::int) from jsonb_array_elements(v_tage) s), 0),
        'geblitzt', count(*) filter (where (x->>'radar')::boolean),
        'schnitt', coalesce(round(avg((x->>'proz')::numeric), 1), 0),
        'bester', coalesce(max((x->>'proz')::numeric), 0))
      from jsonb_array_elements(v_j) x));

  -- odgovori (područje, udio od najboljeg mogućeg, rijetkost, vrijeme) – za Wissen
  select coalesce(jsonb_agg(jsonb_build_object(
           'j', a.journey_id, 'pos', a.position, 'd', o.game_date, 'q', a.question_id,
           'antwort', a.canonical, 'km', a.km, 'fz', a.vehicle, 'erk', a.recognition, 'am', a.answered_at,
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
                      where s.daily_offer_id = o.id and s.direction = 'hin' and s.question_id = a.question_id and s.canonical = a.canonical))), '[]'::jsonb)
    into v_a
    from public.journey_answers a
    join public.journeys jj on jj.id = a.journey_id
    join public.daily_offers o on o.id = jj.daily_offer_id
   where a.direction = 'hin'
     and a.journey_id in (select (x->>'id')::uuid from jsonb_array_elements(v_j) x);

  -- 37-10b (odluka Kresimira 27. 11. 2026): dva stupnja – područje i u njemu grupe Kataloga
  select coalesce(jsonb_agg(jsonb_build_object('bereich', b.bereich, 'n', b.n, 'anteil', b.anteil, 'leer', b.leer,
                    'gruppen', coalesce((select jsonb_agg(jsonb_build_object('gruppe', g.gruppe, 'n', g.n, 'anteil', g.anteil)
                                                          order by g.anteil desc, g.gruppe)
                                           from (select y->>'gruppe' as gruppe, count(*) as n,
                                                        round(100 * avg(coalesce((y->>'anteil')::numeric, 0)), 1) as anteil
                                                   from jsonb_array_elements(v_a) y
                                                  where y->>'bereich' = b.bereich and y->>'gruppe' is not null group by 1) g), '[]'::jsonb))
                            order by b.anteil desc nulls last, b.bereich), '[]'::jsonb)
    into v_bereiche
    from (select x->>'bereich' as bereich, count(*) as n,
                 round(100 * avg(coalesce((x->>'anteil')::numeric, 0)), 1) as anteil,
                 count(*) filter (where x->>'antwort' is null) as leer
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
    'besser_als', (select round(100 * avg(q), 0) from (
                    select (select count(*) filter (where (o2.hin_result->>'proz')::numeric < (x->>'proz')::numeric)::numeric / nullif(count(*), 0)
                              from public.journeys o2
                             where o2.daily_offer_id = (x->>'offer')::bigint and o2.superseded_at is null and o2.owner_id <> v_uid) as q
                      from jsonb_array_elements(v_j) x) t where q is not null),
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
  return v_out;
end;
$$;
revoke all on function public.meine_statistik(text) from public, anon;
grant execute on function public.meine_statistik(text) to authenticated;

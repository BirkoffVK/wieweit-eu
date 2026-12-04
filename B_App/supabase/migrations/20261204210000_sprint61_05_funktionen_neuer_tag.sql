-- Sprint 61-05 (4. 12. 2026): SQL funkcije na novi oblik dana (Sprint 60/61, format 3: von, ziel, trasse, fragen).
-- Nalaz: funkcije su pitanja dana čitale iz ključa 'hin' (stari oblik) – novi dani ih imaju pod 'fragen' – pa su prazni bili:
--   tekst pitanja u moderaciji (frage_aus_tag, admin_frage), pitanja na Reisen stranici dana (reisen_fragen),
--   naziv pitanja / područje u statistici i znanju igrača (meine_meldungen, wissen_fahrt, wissen_nacht_fahrt);
--   duljina trase (meine_statistik, wissen_fahrt) i trasa na Reisen (reisen_tag) radile su samo preko premosnice 'trassen'.
-- Sada: pitanja iz 'fragen' (stari 'hin' kao rezerva), duljina iz 'trasse' (stara mapa 'trassen' kao rezerva); Rückfahrt i pitanja s rute izbačeni.
-- Svaka funkcija je doslovna kopija najnovije verzije (izvor naveden) – promijenjeni su samo ti redci.
-- Regio ostaci u drugim funkcijama (regio_offen, liga_tabelle, liga_statistik …) bez Regio igara ne rade ništa – ostaju (zapis u dokumentu 61).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

-- ===== frage_aus_tag (izvor: 20261118230000_sprint03g_llm.sql)
create or replace function public.frage_aus_tag(p_offer bigint, p_question text)
returns jsonb
language sql
stable
security definer
set search_path = ''
as $$
  select s.q
    from public.daily_offer_content c
    cross join lateral (
      select value as q from jsonb_array_elements(coalesce(c.full_day -> 'fragen', c.full_day -> 'hin', '[]'::jsonb))
    ) s
   where c.daily_offer_id = p_offer
     and s.q ->> 'id' = p_question
   limit 1
$$;

-- ===== admin_frage (izvor: 20261129110000_sprint44_06_admin_sprache_spiel.sql)
create or replace function public.admin_frage(p_review bigint)
returns jsonb
language plpgsql
stable
security definer
set search_path = ''
as $$
declare
  v_r public.answer_reviews;
  v_day jsonb;
  v_q jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_review_erlaubt(p_review) then raise exception 'nur für Admin'; end if; -- 44-06: igra koju admin smije
  select * into v_r from public.answer_reviews where id = p_review;
  if not found then raise exception 'Eintrag % nicht gefunden', p_review; end if;
  select c.full_day into v_day from public.daily_offer_content c where c.daily_offer_id = v_r.daily_offer_id;

  select s.q into v_q
    from (
      select value as q from jsonb_array_elements(coalesce(v_day -> 'fragen', v_day -> 'hin', '[]'::jsonb))
    ) s
   where s.q ->> 'id' = v_r.question_id
   limit 1;

  return jsonb_build_object(
    'id', v_r.question_id,
    'frage', v_q ->> 'frage',
    'grenzen', v_q ->> 'grenzen',
    'typ', v_q ->> 'typ',
    'antworten', (select coalesce(jsonb_agg(a ->> 'n' order by a ->> 'n'), '[]'::jsonb)
                    from jsonb_array_elements(coalesce(v_q -> 'antworten', '[]'::jsonb)) a),
    'regeln', (select coalesce(jsonb_agg(jsonb_build_object('upis', ru.display, 'art', ru.kind, 'antwort', ru.canonical)
                                         order by ru.created_at), '[]'::jsonb)
                 from public.answer_rules ru where ru.question_id = v_r.question_id)
  );
end;
$$;

-- ===== reisen_fragen (izvor: 20261130150000_sprint45_k6a_reisen_zaehler.sql)
create or replace function public.reisen_fragen(p_offer bigint, p_mit_stat boolean)
returns jsonb
language sql
stable
security definer
set search_path = ''
as $$
  with k as (select public.reisen_konst() as c),
  tag as (select c.full_day as d from public.daily_offer_content c where c.daily_offer_id = p_offer),
  basis as (
    select 'hin'::text as dir, t.ord::int as pos, t.q, false as lokal
      from tag, jsonb_array_elements(coalesce(tag.d -> 'fragen', tag.d -> 'hin', '[]'::jsonb)) with ordinality as t(q, ord)
  ),
  -- 45-K6a: lokalna pitanja koja su se pojavila = pitanja u brojaču dana koja nisu u osnovnom setu (bez čitanja odgovora)
  lokal as (
    select z.direction::text as dir, z.pos::int as pos,
           public.frage_aus_tag(p_offer, z.question_id) as q, true as lokal
      from public.frage_zaehler z
     where z.daily_offer_id = p_offer and z.n_total > 0
       and not exists (select 1 from basis b where b.dir = z.direction::text and b.q ->> 'id' = z.question_id)
  ),
  alle as (select * from basis union all select * from lokal where q is not null),
  -- 45-K6a: vožnje i pogoci po pitanju iz brojača (frage_zaehler, K5a)
  quote as (
    select z.direction::text as dir, z.question_id, z.n_total, z.treffer
      from public.frage_zaehler z
     where z.daily_offer_id = p_offer
  )
  select coalesce(jsonb_agg(
    jsonb_build_object(
      'richtung', al.dir,
      'position', al.pos,
      'lokal', al.lokal,
      'id', al.q ->> 'id',
      'frage', al.q ->> 'frage',
      'grenzen', al.q ->> 'grenzen',
      'bereich', al.q ->> 'bereich',
      'schwierigkeit', al.q ->> 'schwierigkeit',
      'ort', al.q ->> 'ort',
      'anzahl_antworten', jsonb_array_length(coalesce(al.q -> 'antworten', '[]'::jsonb)),
      'fahrten', coalesce(qu.n_total, 0),
      'treffer', case when p_mit_stat then qu.treffer end,
      'treffer_prozent', case when p_mit_stat and qu.n_total >= (k.c ->> 'min_prozent')::int
                              then round(100.0 * qu.treffer / qu.n_total, 1) end,
      'top', case when p_mit_stat then (
        select coalesce(jsonb_agg(jsonb_build_object(
                 'antwort', s.canonical,
                 'prozent', case when s.n_total >= (k.c ->> 'min_prozent')::int then round(100 * s.share, 1) end)
               order by s.n desc, s.canonical), '[]'::jsonb)
          from (
            select st.*
              from public.answer_daily_stats st
             where st.daily_offer_id = p_offer
               and st.direction::text = al.dir
               and st.question_id = al.q ->> 'id'
               and (
                 exists (select 1 from jsonb_array_elements(coalesce(al.q -> 'antworten', '[]'::jsonb)) x
                          where x ->> 'n' = st.canonical)
                 or exists (select 1 from public.answer_rules ru
                             where ru.question_id = st.question_id and ru.kind = 'dauerhaft' and ru.canonical = st.canonical)
                 or st.n >= (k.c ->> 'min_spieler')::int)
             order by st.n desc, st.canonical
             limit (k.c ->> 'top')::int
          ) s) end)
    order by (al.dir = 'rueck'), al.pos, al.lokal), '[]'::jsonb)
    from alle al
    cross join k
    left join quote qu on qu.dir = al.dir and qu.question_id = al.q ->> 'id'
$$;

-- ===== reisen_tag (izvor: 20261130150000_sprint45_k6a_reisen_zaehler.sql)
create or replace function public.reisen_tag(p_datum date, p_spiel text default 'de')
returns jsonb
language plpgsql
stable
security definer
set search_path = ''
as $$
declare
  v_o public.daily_offers;
  v_n integer;
  v_ok boolean;
  v_fragen jsonb;
  v_stat jsonb;
  v_stand timestamptz;
begin
  if not public.reisen_offen(p_datum) then return null; end if;
  select * into v_o from public.daily_offers
   where country = p_spiel and game_date = p_datum and status = 'published';
  if not found then return null; end if;

  v_n := public.reisen_fahrten(v_o.id);
  v_ok := v_n >= (public.reisen_konst() ->> 'min_tag')::int;
  v_fragen := public.reisen_fragen(v_o.id, v_ok);
  select computed_at into v_stand from public.daily_summary where daily_offer_id = v_o.id;

  if v_ok then
    -- 45-K6a: iz brojača dana (fahrt_histogramm K2, daily_summary K5b) – vožnje dana se ne čitaju
    select jsonb_build_object(
             'rueck', coalesce(hr.n, 0),
             'meister', public.reisen_zelle(coalesce(ds.meister, 0)::bigint),
             'radar_hin', public.reisen_zelle(coalesce(hh.radar, 0)::bigint),
             'radar_rueck', public.reisen_zelle(coalesce(hr.radar, 0)::bigint),
             'richtungen', (select coalesce(jsonb_object_agg(x.key, public.reisen_zelle((x.value #>> '{}')::bigint)), '{}'::jsonb)
                              from jsonb_each(coalesce(ds.richtungen, '{}'::jsonb)) x),
             'hin', public.reisen_histogramm(v_o.id, 'hin'),
             'rueck_hist', case when coalesce(hr.n, 0) >= (public.reisen_konst() ->> 'min_tag')::int
                                then public.reisen_histogramm(v_o.id, 'rueck') end)
      into v_stat
      from (select 1) e
      left join public.fahrt_histogramm hh on hh.daily_offer_id = v_o.id and hh.dir = 'hin'
      left join public.fahrt_histogramm hr on hr.daily_offer_id = v_o.id and hr.dir = 'rueck'
      left join public.daily_summary ds on ds.daily_offer_id = v_o.id;
  end if;

  return jsonb_build_object(
    'datum', p_datum,
    'tag', v_o.day_no,
    'stationen', to_jsonb(v_o.stations),
    -- 61-05: trasa dana (format 3: von, ziel, trasse); Worker i dalje dobiva mapu "von>ziel"
    'trassen', coalesce(v_o.public_day -> 'trassen',
                        jsonb_build_object((v_o.public_day ->> 'von') || '>' || (v_o.public_day ->> 'ziel'), v_o.public_day -> 'trasse')),
    'endgueltig', p_datum < public.game_today() - 1,  -- od dana +2 se više ništa ne preračunava
    'stand', coalesce(v_stand, now()),
    'fahrten', v_n,
    'statistik_ok', v_ok,
    'statistik', v_stat,
    'fragen', v_fragen,
    'schwerste', case when v_ok then public.reisen_schwerste(v_fragen) end,
    'vortag', (select max(o2.game_date) from public.daily_offers o2
                where o2.country = p_spiel and o2.status = 'published' and o2.game_date < p_datum),
    'folgetag', (select min(o2.game_date) from public.daily_offers o2
                  where o2.country = p_spiel and o2.status = 'published' and o2.game_date > p_datum
                    and public.reisen_offen(o2.game_date)),
    'konst', public.reisen_konst()
  );
end;
$$;

-- ===== meine_statistik (izvor: 20261130200000_sprint45_k7b_statistik_anerkannt.sql)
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

-- ===== meine_meldungen (izvor: 20261127180000_sprint37_12_statistik_v2.sql)
create or replace function public.meine_meldungen()
returns jsonb
language sql stable security definer set search_path = public
as $$
  select coalesce(jsonb_agg(z.m order by z.zeit desc), '[]'::jsonb)
    from (
      select jsonb_build_object(
               'd', o.game_date, 'spiel', o.country,
               'frage', coalesce((select e->>'frage' from jsonb_array_elements(coalesce(o.public_day->'fragen', o.public_day->'hin')) e where e->>'id' = r.question_id limit 1),
                                 r.question_id),
               'text', ae.raw_text, 'status', r.status::text, 'antwort', r.canonical, 'grund', r.reason) as m,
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

-- ===== wissen_fahrt (izvor: 20261130120000_sprint45_k4b1_spieler_wissen.sql)
create or replace function public.wissen_fahrt(p_journey uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  v_user uuid;
  v_liga text;
  v_a jsonb;          -- odgovori vožnje (isti oblik kao v_a u meine_statistik, bez udjela drugih)
  v_delta jsonb;
  v_li jsonb;
  v_rak jsonb;
  v_feh jsonb;
  v_km jsonb;
  v_lang jsonb;
  v_schnell jsonb;
  -- najbolji mogući udio km po odgovoru = km_anteil_max iz content/regeln.yaml (0,125) – kao u meine_statistik
  c_max constant numeric := 0.125;
begin
  select q.owner_id, q.country, jsonb_agg(q.z order by q.pos)
    into v_user, v_liga, v_a
    from (
      select jj.owner_id, o.country, a.position as pos,
             jsonb_build_object(
               'pos', a.position, 'd', o.game_date,
               'antwort', a.canonical, 'km', a.km, 'fz', a.vehicle, 'erk', a.recognition,
               'roh', nullif(btrim(a.raw_answer), ''), 'vers', jsonb_array_length(coalesce(a.attempts, '[]'::jsonb)),
               'zuletzt', nullif(btrim(a.attempts->-1->>'text'), ''),
               -- vrijeme odgovora: od prethodnog odgovora (ili od početka vožnje)
               's', extract(epoch from a.answered_at
                      - coalesce(max(a.answered_at) over (order by a.position rows between unbounded preceding and 1 preceding), jj.hin_started_at)),
               'bereich', (select e->>'bereich' from jsonb_array_elements(coalesce(o.public_day->'fragen', o.public_day->'hin')) e where e->>'id' = a.question_id limit 1),
               'gruppe', substring(a.question_id from '^kat_(?:[a-z]+_)?e[0-9]{2}_([0-9]{2})_[0-9]{2}_[0-9]{2}$'),
               'frage', coalesce((select e->>'frage' from jsonb_array_elements(coalesce(o.public_day->'fragen', o.public_day->'hin')) e where e->>'id' = a.question_id limit 1),
                                 a.question_id),
               'anteil', case when a.canonical is null then 0
                              else least(1, a.km / nullif(c_max * nullif(coalesce(o.public_day->'trasse'->>'km', o.public_day->'trassen'->(jj.origin || '>' || jj.destination)->>'km'), '')::numeric, 0)) end
             ) as z
        from public.journey_answers a
        join public.journeys jj on jj.id = a.journey_id
        join public.daily_offers o on o.id = jj.daily_offer_id
       where a.journey_id = p_journey and a.direction = 'hin' and jj.superseded_at is null
    ) q
   group by q.owner_id, q.country;
  if v_a is null or v_user is null then return; end if;

  select jsonb_build_object(
           'gesamt', count(*),
           'richtig', count(*) filter (where x->>'antwort' is not null),
           'leer', count(*) filter (where x->>'antwort' is null),
           'verziehen', count(*) filter (where x->>'antwort' is not null and coalesce(x->>'erk', '') <> 'exakt'),
           'erste', count(*) filter (where x->>'antwort' is not null and (x->>'vers')::int = 0),
           'versuche', coalesce(sum((x->>'vers')::int + case when x->>'antwort' is not null then 1 else 0 end), 0),
           'falsch', count(*) filter (where x->>'antwort' is null and coalesce(x->>'roh', x->>'zuletzt') is not null),
           'ohne', count(*) filter (where x->>'antwort' is null and coalesce(x->>'roh', x->>'zuletzt') is null),
           'zeit_n', count(*) filter (where (x->>'s')::numeric between 1 and 120),
           'zeit_s', coalesce(sum((x->>'s')::numeric) filter (where (x->>'s')::numeric between 1 and 120), 0),
           'raketen', count(*) filter (where x->>'fz' = 'rakete'))
    into v_delta
    from jsonb_array_elements(v_a) x;

  v_delta := v_delta || jsonb_build_object(
    'bereiche', coalesce((
      select jsonb_object_agg(b.bereich, jsonb_build_object('n', b.n, 'anteil', b.anteil, 'leer', b.leer, 'richtig', b.richtig,
               'gruppen', coalesce((select jsonb_object_agg(g.gruppe, jsonb_build_object('n', g.n, 'anteil', g.anteil, 'richtig', g.richtig))
                                      from (select y->>'gruppe' as gruppe, count(*) as n,
                                                   sum(coalesce((y->>'anteil')::numeric, 0)) as anteil,
                                                   count(*) filter (where y->>'antwort' is not null) as richtig
                                              from jsonb_array_elements(v_a) y
                                             where y->>'bereich' = b.bereich and y->>'gruppe' is not null group by 1) g), '{}'::jsonb)))
        from (select x->>'bereich' as bereich, count(*) as n,
                     sum(coalesce((x->>'anteil')::numeric, 0)) as anteil,
                     count(*) filter (where x->>'antwort' is null) as leer,
                     count(*) filter (where x->>'antwort' is not null) as richtig
                from jsonb_array_elements(v_a) x where x->>'bereich' is not null group by 1) b), '{}'::jsonb),
    'fahrzeuge', coalesce((select jsonb_object_agg(t.fz, t.n) from (
                    select x->>'fz' as fz, count(*) as n from jsonb_array_elements(v_a) x where x->>'fz' is not null group by 1) t), '{}'::jsonb),
    'positionen', coalesce((select jsonb_object_agg(t.p, jsonb_build_object('n', t.n, 'km', t.km, 'anteil', t.anteil)) from (
                    select x->>'pos' as p, count(*) as n, sum(coalesce((x->>'km')::numeric, 0)) as km,
                           sum(coalesce((x->>'anteil')::numeric, 0)) as anteil
                      from jsonb_array_elements(v_a) x group by 1) t), '{}'::jsonb),
    'buchstaben', coalesce((select jsonb_object_agg(t.b, t.n) from (
                    select upper(left(x->>'antwort', 1)) as b, count(*) as n
                      from jsonb_array_elements(v_a) x where coalesce(x->>'antwort', '') <> '' group by 1) t), '{}'::jsonb));

  -- liste: novo iz ove vožnje
  select jsonb_agg(jsonb_build_object('d', x->>'d', 'antwort', x->>'antwort', 'frage', x->>'frage') order by (x->>'pos')::int desc)
    into v_rak from jsonb_array_elements(v_a) x where x->>'fz' = 'rakete';
  select jsonb_agg(jsonb_build_object('d', x->>'d', 'frage', x->>'frage', 'text', coalesce(x->>'roh', x->>'zuletzt')) order by (x->>'pos')::int desc)
    into v_feh from jsonb_array_elements(v_a) x where x->>'antwort' is null and coalesce(x->>'roh', x->>'zuletzt') is not null;
  select jsonb_build_object('antwort', x->>'antwort', 'frage', x->>'frage', 'km', (x->>'km')::numeric, 'd', x->>'d')
    into v_km from jsonb_array_elements(v_a) x where x->>'antwort' is not null
   order by (x->>'km')::numeric desc limit 1;
  select jsonb_build_object('antwort', x->>'antwort', 'frage', x->>'frage', 'd', x->>'d')
    into v_lang from jsonb_array_elements(v_a) x where x->>'antwort' is not null
   order by char_length(x->>'antwort') desc limit 1;
  select jsonb_build_object('antwort', x->>'antwort', 'frage', x->>'frage', 's', (x->>'s')::numeric, 'd', x->>'d')
    into v_schnell from jsonb_array_elements(v_a) x where x->>'antwort' is not null and (x->>'s')::numeric between 0.5 and 120
   order by (x->>'s')::numeric asc limit 1;

  select w.listen into v_li from public.spieler_wissen w where w.user_id = v_user and w.spiel = v_liga for update;
  v_li := coalesce(v_li, '{}'::jsonb);
  v_li := jsonb_strip_nulls(v_li || jsonb_build_object(
    'raketen', (select jsonb_agg(t.e order by t.i) from (
                  select u.e, u.i from jsonb_array_elements(coalesce(v_rak, '[]'::jsonb) || coalesce(v_li->'raketen', '[]'::jsonb)) with ordinality u(e, i)
                   order by u.i limit 30) t),
    'fehler', (select jsonb_agg(t.e order by t.i) from (
                 select u.e, u.i from jsonb_array_elements(coalesce(v_feh, '[]'::jsonb) || coalesce(v_li->'fehler', '[]'::jsonb)) with ordinality u(e, i)
                  order by u.i limit 5) t),
    'meiste_km', case when v_km is not null and (v_li->'meiste_km' is null or (v_km->>'km')::numeric >= (v_li->'meiste_km'->>'km')::numeric)
                      then v_km else v_li->'meiste_km' end,
    'laengste', case when v_lang is not null and (v_li->'laengste' is null
                          or char_length(v_lang->>'antwort') >= char_length(v_li->'laengste'->>'antwort'))
                     then v_lang else v_li->'laengste' end,
    'schnellste', case when v_schnell is not null and (v_li->'schnellste' is null or (v_schnell->>'s')::numeric < (v_li->'schnellste'->>'s')::numeric)
                       then v_schnell else v_li->'schnellste' end));

  insert into public.spieler_wissen as w (user_id, spiel, werte, listen)
  values (v_user, v_liga, v_delta, v_li)
  on conflict (user_id, spiel) do update set
    werte = public.jsonb_plus(w.werte, excluded.werte),
    listen = excluded.listen,
    aktualisiert = now();
end;
$$;

-- ===== wissen_nacht_fahrt (izvor: 20261130130000_sprint45_k4b2_wissen_nacht.sql)
create or replace function public.wissen_nacht_fahrt(p_journey uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  v_user uuid;
  v_liga text;
  v_a jsonb;          -- priznati odgovori vožnje s udjelom dana, zadnje pitanje prvo
  v_delta jsonb;
  v_li jsonb;
  v_einzig jsonb;
  v_selten jsonb;
begin
  select q.owner_id, q.country, jsonb_agg(q.z order by q.pos desc)
    into v_user, v_liga, v_a
    from (
      select jj.owner_id, o.country, a.position as pos,
             jsonb_build_object(
               'd', o.game_date, 'antwort', a.canonical,
               'frage', coalesce((select e->>'frage' from jsonb_array_elements(coalesce(o.public_day->'fragen', o.public_day->'hin')) e where e->>'id' = a.question_id limit 1),
                                 a.question_id),
               'share', st.share, 'gleich', st.n) as z
        from public.journey_answers a
        join public.journeys jj on jj.id = a.journey_id
        join public.daily_offers o on o.id = jj.daily_offer_id
        left join public.answer_daily_stats st
          on st.daily_offer_id = o.id and st.direction = 'hin' and st.question_id = a.question_id and st.canonical = a.canonical
       where a.journey_id = p_journey and a.direction = 'hin' and a.canonical is not null and jj.superseded_at is null
    ) q
   group by q.owner_id, q.country;
  if v_a is null or v_user is null then return; end if;

  select jsonb_build_object(
           'einzig', count(*) filter (where (x->>'gleich')::int = 1),
           'share_n', count(*) filter (where x->>'share' is not null),
           'share_s', coalesce(sum((x->>'share')::numeric), 0))
    into v_delta
    from jsonb_array_elements(v_a) x;

  select jsonb_agg(jsonb_build_object('d', u.e->>'d', 'antwort', u.e->>'antwort', 'frage', u.e->>'frage') order by u.i)
    into v_einzig
    from jsonb_array_elements(v_a) with ordinality u(e, i) where (u.e->>'gleich')::int = 1;
  select jsonb_agg(jsonb_build_object('d', u.e->>'d', 'frage', u.e->>'frage', 'antwort', u.e->>'antwort', 'share', (u.e->>'share')::numeric) order by u.i)
    into v_selten
    from jsonb_array_elements(v_a) with ordinality u(e, i) where u.e->>'share' is not null;

  select w.listen into v_li from public.spieler_wissen w where w.user_id = v_user and w.spiel = v_liga for update;
  v_li := coalesce(v_li, '{}'::jsonb);
  v_li := jsonb_strip_nulls(v_li || jsonb_build_object(
    'einzig', (select jsonb_agg(t.e order by t.i) from (
                 select u.e, u.i from jsonb_array_elements(coalesce(v_einzig, '[]'::jsonb) || coalesce(v_li->'einzig', '[]'::jsonb)) with ordinality u(e, i)
                  order by u.i limit 30) t),
    'seltenste', (select jsonb_agg(t.e order by t.sh asc, t.tag desc, t.i) from (
                    select u.e, u.i, (u.e->>'share')::numeric as sh, u.e->>'d' as tag
                      from jsonb_array_elements(coalesce(v_selten, '[]'::jsonb) || coalesce(v_li->'seltenste', '[]'::jsonb)) with ordinality u(e, i)
                     order by 3 asc, 4 desc, 2 limit 10) t)));

  insert into public.spieler_wissen as w (user_id, spiel, werte, listen)
  values (v_user, v_liga, v_delta, v_li)
  on conflict (user_id, spiel) do update set
    werte = public.jsonb_plus(w.werte, excluded.werte),
    listen = excluded.listen,
    aktualisiert = now();
end;
$$;

-- Sprint 45-K4b1 (odluka Kresimira 29. 11. 2026: brojači): Statistik igrača – brojači odgovora po igraču i ligi.
-- Do sada: meine_statistik pri svakom otvaranju čita SVE odgovore svih igračevih vožnji (Wissen, Antworten, Raketen …). Nakon K7 (detalji
-- odgovora 15 dana) tih redaka više nema – zato brojači.
-- Ovaj korak (samo dodaje, čitanje se NE mijenja – to je K4c):
--   tablica spieler_wissen – JEDAN redak po igraču i ligi:
--     werte  = zbrojevi (svi se samo zbrajaju): gesamt, richtig, leer, verziehen, erste, versuche, falsch, ohne, zeit_n, zeit_s, raketen,
--              bereiche {područje: {n, anteil, leer, richtig, gruppen {grupa: {n, anteil, richtig}}}}, fahrzeuge {vozilo: n},
--              positionen {mjesto: {n, km, anteil}}, buchstaben {slovo: n}   („anteil“ = ZBROJ udjela; prosjek = anteil / n pri čitanju)
--     listen = kratke liste: raketen (zadnjih 30), fehler (zadnjih 5), meiste_km, laengste, schnellste (po jedan rekord)
--   wissen_fahrt(vožnja) – pri kraju vožnje, čita samo odgovore TE vožnje i zapis njezina dana; šesti blok okidača, vlastiti exception.
-- Izrazi (područje, grupa, pitanje, udio od najboljeg mogućeg) doslovno iz meine_statistik (44-03a / K4a).
-- Brojke koje ovise o drugim igračima (udio istog odgovora: seltenste, „nur du“, prosječni udio) NISU ovdje – K4b2, noćni prolaz zatvorenog dana.
-- Svjesno: brojači su „samo dodaj“ – naknadni preračun vožnje (priznat vlastiti odgovor) i nestale vožnje ih ne ispravljaju.
-- Punjenje iz povijesti u ovoj migraciji (sve dosadašnje vožnje redom; traje to dulje što je više vožnji – oko 12.000 danas).
-- PAŽNJA: ponovno pokretanje briše tablicu i puni je iznova – nakon K4b2 treba tada ponoviti i njegovo punjenje.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run.

create table if not exists public.spieler_wissen (
  user_id uuid not null references public.profiles (id) on delete cascade,
  spiel text not null,
  werte jsonb not null default '{}',
  listen jsonb not null default '{}',
  aktualisiert timestamptz not null default now(),
  primary key (user_id, spiel)
);
alter table public.spieler_wissen enable row level security;
revoke all on table public.spieler_wissen from public, anon, authenticated;
comment on table public.spieler_wissen is '45-K4b: brojači odgovora po igraču i ligi (Statistik: Wissen, Antworten) – samo dodaj';

-- zbroj dvaju stabala brojača: objekti se spajaju po ključu, brojevi zbrajaju; što postoji samo s jedne strane, ostaje
create or replace function public.jsonb_plus(p_a jsonb, p_b jsonb)
returns jsonb
language plpgsql immutable set search_path = ''
as $$
begin
  if p_a is null or jsonb_typeof(p_a) = 'null' then return p_b; end if;
  if p_b is null or jsonb_typeof(p_b) = 'null' then return p_a; end if;
  if jsonb_typeof(p_a) = 'object' and jsonb_typeof(p_b) = 'object' then
    return (select coalesce(jsonb_object_agg(s.k, public.jsonb_plus(p_a -> s.k, p_b -> s.k)), '{}'::jsonb)
              from (select jsonb_object_keys(p_a) as k union select jsonb_object_keys(p_b)) s);
  end if;
  if jsonb_typeof(p_a) = 'number' and jsonb_typeof(p_b) = 'number' then
    return to_jsonb((p_a #>> '{}')::numeric + (p_b #>> '{}')::numeric);
  end if;
  return p_b;
end;
$$;

-- kraj vožnje: brojači i liste igrača iz odgovora te vožnje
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
               'bereich', (select case when bb.b = 'route' then 'regional' else bb.b end from (select coalesce(
                             (select e->>'bereich' from jsonb_array_elements(o.public_day->'hin') e where e->>'id' = a.question_id limit 1),
                             o.public_day->'routenfragen'->a.question_id->>'bereich', 'regional') as b) bb),
               'gruppe', substring(a.question_id from '^kat_(?:[a-z]+_)?e[0-9]{2}_([0-9]{2})_[0-9]{2}_[0-9]{2}$'),
               'frage', coalesce((select e->>'frage' from jsonb_array_elements(o.public_day->'hin') e where e->>'id' = a.question_id limit 1),
                                 o.public_day->'routenfragen'->a.question_id->>'frage', a.question_id),
               'anteil', case when a.canonical is null then 0
                              else least(1, a.km / nullif(c_max * nullif(o.public_day->'trassen'->(jj.origin || '>' || jj.destination)->>'km', '')::numeric, 0)) end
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

revoke all on function public.wissen_fahrt(uuid) from public, anon, authenticated;

-- Izvor: 20261129235500_sprint45_k5b_stats_abgleich.sql (fs_trg_answers) – doslovna kopija + blok 45-K4b.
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
  end loop;
  return null;
end;
$$;

-- ---------- prijelaz (jednom): brojači iz svih dosadašnjih vožnji, redom po danu ----------
set statement_timeout = '15min';
delete from public.spieler_wissen;
do $$
declare
  r record;
begin
  for r in select j.id
             from public.journeys j
             join public.daily_offers o on o.id = j.daily_offer_id
            where j.superseded_at is null
            order by o.game_date, j.hin_completed_at nulls last, j.id
  loop
    begin
      perform public.wissen_fahrt(r.id);
    exception when others then
      -- jedna neobična vožnja ne smije zaustaviti punjenje; ostaje zapisana
      perform public.fs_fehler(null, 'wissen nachholen ' || r.id, sqlerrm);
    end;
  end loop;
end;
$$;
reset statement_timeout;

-- provjera (mora dati 0 redaka): broj odgovora i pogodaka po igraču i ligi = izračun iz odgovora
--   select coalesce(w.user_id, x.owner_id) as igrac, coalesce(w.spiel, x.country) as spiel,
--          (w.werte->>'gesamt')::int as gesamt, x.gesamt as soll, (w.werte->>'richtig')::int as richtig, x.richtig as soll_richtig
--     from public.spieler_wissen w
--     full join (select j.owner_id, o.country, count(*)::int as gesamt, count(a.canonical)::int as richtig
--                  from public.journey_answers a
--                  join public.journeys j on j.id = a.journey_id
--                  join public.daily_offers o on o.id = j.daily_offer_id
--                 where a.direction = 'hin' and j.superseded_at is null
--                 group by 1, 2) x on x.owner_id = w.user_id and x.country = w.spiel
--    where (w.werte->>'gesamt')::int is distinct from x.gesamt or (w.werte->>'richtig')::int is distinct from x.richtig;
-- pogled na jedan redak (svoj račun):
--   select spiel, jsonb_pretty(werte), jsonb_pretty(listen) from public.spieler_wissen order by aktualisiert desc limit 1;
-- greške brojanja:  select * from public.fortschritt_fehler order by id desc limit 5;

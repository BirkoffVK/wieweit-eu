-- Sprint 45-K5b (odluka Kresimira 29. 11. 2026: brojači): satni „Stand“ odgovora bez čitanja vožnji.
-- Do sada: stats_berechnen (Edge fahrt → cron, svaki sat za DANAS, jednom u ponoć za jučer) briše statistiku dana i slaže je iznova iz svih
-- odgovora dana, a daily_summary puni s još pet prolaza kroz vožnje i odgovore.
-- Sada: brojači iz K5a (frage_zaehler, answer_daily_stats.n) i K2 (fahrt_histogramm) su izvor. stats_berechnen – ISTO ime, potpis i odgovor,
-- Edge fahrt se ne dira – samo uskladi retke dana: n_total iz brojača po pitanju, share i seltenheit istom formulom, oznaka final;
-- daily_summary složi iz brojača. Vožnje i odgovore više ne čita (osim answer_reviews tog dana za offen / anerkannt / falsch).
-- Novo pri kraju vožnje: brojač smjerova daily_summary.richtungen ({"von>nach": broj}) – summary_fahrt, peti blok okidača.
-- Promjene značenja (svjesno):
--   - hin_proz_avg / rueck_proz_avg = prosjek vožnji BEZ geblitzt (kao „Im Vergleich“, iz fahrt_histogramm); do sada sve vožnje s postotkom;
--   - meister (Streckenmeister, Rückfahrt je izbačen) se više ne računa – postojeća vrijednost ostaje;
--   - vožnje koje nestanu naknadno (spajanje računa, „Tag zurücksetzen“) ostaju u brojkama – satni posao ih više ne ispravlja;
--   - retci odgovora s n = 0 (odgovor oduzet preračunom) se brišu pri usklađivanju.
-- Preduvjet: K2 (…230000) i K5a (…235000) izvedeni.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

-- kraj vožnje: smjer +1 (redak dana nastaje s prvom vožnjom; ostale stupce puni stats_berechnen)
create or replace function public.summary_fahrt(p_journey uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  v_o bigint;
  v_key text;
begin
  select j.daily_offer_id, j.origin || '>' || j.destination into v_o, v_key
    from public.journeys j
   where j.id = p_journey and j.superseded_at is null;
  if v_o is null or v_key is null then return; end if;
  insert into public.daily_summary as d (daily_offer_id, richtungen)
  values (v_o, jsonb_build_object(v_key, 1))
  on conflict (daily_offer_id) do update set
    richtungen = d.richtungen || jsonb_build_object(v_key, coalesce((d.richtungen ->> v_key)::integer, 0) + 1);
end;
$$;

revoke all on function public.summary_fahrt(uuid) from public, anon, authenticated;

-- Izvor: 20261129235000_sprint45_k5a_antwort_zaehler.sql (fs_trg_answers) – doslovna kopija + blok 45-K5b.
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
  end loop;
  return null;
end;
$$;

-- ---------- usklađivanje dana iz brojača ----------
-- Izvor: 20261118210000_sprint03e_seltenheit.sql (stats_berechnen) – isti potpis, ista formula i isti odgovor {changed, odgovora, rijetkosti};
-- tijelo zamijenjeno: umjesto delete + insert iz journey_answers → update iz frage_zaehler; daily_summary iz fahrt_histogramm + frage_zaehler.
create or replace function public.stats_berechnen(p_offer bigint, p_min integer, p_k numeric, p_final boolean)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_alt jsonb;
  v_neu jsonb;
  v_n integer;
begin
  -- retke dana zaključati istim redoslijedom kojim ih zaključava kraj vožnje (antwort_zaehler_fahrt) – bez međusobnog zaključavanja
  perform 1 from public.answer_daily_stats s
    where s.daily_offer_id = p_offer
    order by s.direction, s.question_id, s.canonical
    for update;

  select coalesce(jsonb_object_agg(s.direction || '|' || s.question_id || '|' || s.canonical, s.seltenheit), '{}'::jsonb)
    into v_alt
    from public.answer_daily_stats s
   where s.daily_offer_id = p_offer and s.seltenheit is not null;

  delete from public.answer_daily_stats s where s.daily_offer_id = p_offer and s.n <= 0;

  update public.answer_daily_stats s set
    n_total = z.n_total,
    share = least(1, round(s.n::numeric / greatest(z.n_total, 1), 5)),
    seltenheit = case when z.n_total >= p_min
                      then round(greatest(0, least(1, 1 - ln(1 + p_k * least(1, s.n::numeric / greatest(z.n_total, 1))) / ln(1 + p_k))), 3)
                 end,
    final = p_final,
    computed_at = now()
  from public.frage_zaehler z
  where s.daily_offer_id = p_offer
    and z.daily_offer_id = p_offer and z.direction = s.direction and z.question_id = s.question_id;

  select coalesce(jsonb_object_agg(s.direction || '|' || s.question_id || '|' || s.canonical, s.seltenheit), '{}'::jsonb)
    into v_neu
    from public.answer_daily_stats s
   where s.daily_offer_id = p_offer and s.seltenheit is not null;

  -- richtungen (brojač pri kraju vožnje, summary_fahrt) i meister se ovdje ne diraju
  insert into public.daily_summary as d
    (daily_offer_id, journeys, rueck, radar_hin, radar_rueck, hin_proz_avg, rueck_proz_avg, antworten, final, computed_at)
  select p_offer,
         coalesce(hh.n, 0),
         coalesce(hr.n, 0),
         coalesce(hh.radar, 0),
         coalesce(hr.radar, 0),
         round(hh.summe / nullif(hh.wertung, 0), 2),
         round(hr.summe / nullif(hr.wertung, 0), 2),
         jsonb_build_object(
           'erkannt', (select coalesce(sum(z.treffer), 0) from public.frage_zaehler z where z.daily_offer_id = p_offer),
           'leer', (select coalesce(sum(z.n_total - z.treffer), 0) from public.frage_zaehler z where z.daily_offer_id = p_offer),
           'offen', (select count(*) from public.answer_reviews r where r.daily_offer_id = p_offer and r.status = 'pending'),
           'anerkannt', (select count(*) from public.answer_reviews r where r.daily_offer_id = p_offer and r.status in ('heute', 'dauerhaft', 'alias')),
           'falsch', (select count(*) from public.answer_reviews r where r.daily_offer_id = p_offer and r.status = 'falsch')),
         p_final,
         now()
    from (select 1) e
    left join public.fahrt_histogramm hh on hh.daily_offer_id = p_offer and hh.dir = 'hin'
    left join public.fahrt_histogramm hr on hr.daily_offer_id = p_offer and hr.dir = 'rueck'
  on conflict (daily_offer_id) do update set
    journeys = excluded.journeys,
    rueck = excluded.rueck,
    radar_hin = excluded.radar_hin,
    radar_rueck = excluded.radar_rueck,
    hin_proz_avg = excluded.hin_proz_avg,
    rueck_proz_avg = excluded.rueck_proz_avg,
    antworten = excluded.antworten,
    final = excluded.final,
    computed_at = excluded.computed_at;

  select count(*) into v_n from public.answer_daily_stats s where s.daily_offer_id = p_offer;
  return jsonb_build_object('changed', v_alt is distinct from v_neu, 'odgovora', v_n, 'rijetkosti', (select count(*) from jsonb_object_keys(v_neu)));
end;
$$;

revoke execute on function public.stats_berechnen(bigint, integer, numeric, boolean) from public, anon, authenticated;
grant execute on function public.stats_berechnen(bigint, integer, numeric, boolean) to service_role;

-- ---------- prijelaz (jednom): smjerovi dana koji još nisu konačni (konačni dani ih već imaju) ----------
insert into public.daily_summary as d (daily_offer_id, richtungen)
select x.daily_offer_id, jsonb_object_agg(x.r, x.n)
  from (select j.daily_offer_id, j.origin || '>' || j.destination as r, count(*) as n
          from public.journeys j
         where j.superseded_at is null and j.hin_result is not null and j.origin is not null and j.destination is not null
           and not exists (select 1 from public.daily_summary ds where ds.daily_offer_id = j.daily_offer_id and ds.final)
         group by 1, 2) x
 group by x.daily_offer_id
on conflict (daily_offer_id) do update set richtungen = excluded.richtungen;

-- provjera (nakon migracije; svaki upit mora dati 0 redaka):
-- 1. ručno usklađivanje današnjeg dana (isto što satni posao radi sam), pa usporedba s izračunom iz odgovora:
--   select o.country, public.stats_berechnen(o.id, 50, 100, false) from public.daily_offers o where o.game_date = public.game_today();
--
--   select coalesce(s.question_id, r.question_id) as frage, coalesce(s.canonical, r.canonical) as antwort,
--          s.n, r.n as soll, s.n_total, r.n_total as soll_total, s.share, r.share as soll_share
--     from (select st.* from public.answer_daily_stats st join public.daily_offers o on o.id = st.daily_offer_id
--            where o.game_date = public.game_today()) s
--     full join (select q.daily_offer_id, q.direction, q.question_id, q.canonical, q.n, t.n_total, round(q.n::numeric / t.n_total, 5) as share
--                  from (select j.daily_offer_id, a.direction, a.question_id, a.canonical, count(*)::int as n
--                          from public.journey_answers a join public.journeys j on j.id = a.journey_id
--                          join public.daily_offers o on o.id = j.daily_offer_id
--                         where j.superseded_at is null and a.canonical is not null and o.game_date = public.game_today()
--                         group by 1, 2, 3, 4) q
--                  join (select j.daily_offer_id, a.direction, a.question_id, count(*)::int as n_total
--                          from public.journey_answers a join public.journeys j on j.id = a.journey_id
--                         where j.superseded_at is null group by 1, 2, 3) t
--                    on t.daily_offer_id = q.daily_offer_id and t.direction = q.direction and t.question_id = q.question_id) r
--       on r.daily_offer_id = s.daily_offer_id and r.direction = s.direction and r.question_id = s.question_id and r.canonical = s.canonical
--    where s.n is distinct from r.n or s.n_total is distinct from r.n_total or s.share is distinct from r.share;
--
-- 2. dnevni sažetak današnjeg dana = izračun iz vožnji (broj vožnji, geblitzt, smjerovi):
--   select o.country, d.journeys, x.fahrten, d.radar_hin, x.radar, d.richtungen, x.richtungen as soll_richtungen
--     from public.daily_offers o
--     join public.daily_summary d on d.daily_offer_id = o.id
--     cross join lateral (
--       select count(*)::int as fahrten, (count(*) filter (where (j.hin_result ->> 'radar')::boolean))::int as radar,
--              coalesce((select jsonb_object_agg(y.r, y.n) from (select j2.origin || '>' || j2.destination as r, count(*) as n
--                          from public.journeys j2 where j2.daily_offer_id = o.id and j2.superseded_at is null and j2.hin_result is not null group by 1) y), '{}'::jsonb) as richtungen
--         from public.journeys j where j.daily_offer_id = o.id and j.superseded_at is null and j.hin_result is not null) x
--    where o.game_date = public.game_today()
--      and (d.journeys <> x.fahrten or d.radar_hin <> x.radar or d.richtungen <> x.richtungen);

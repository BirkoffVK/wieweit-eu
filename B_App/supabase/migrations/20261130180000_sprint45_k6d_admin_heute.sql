-- Sprint 45-K6d (odluka Kresimira 29. 11. 2026: brojači): admin „Heute“ – brojke dana iz brojača.
-- Do sada: admin_heute pri svakom otvaranju broji današnje vožnje, odgovore (sve retke dana), duele i različite aktivne igrače
-- (statistik_aktiv čita vožnje i duel-pitanja dana).
-- Sada: aktive i duelle iz živog retka dana (statistik_tag, K1a), fahrten = zbroj živih redaka liga, antworten = zbroj brojača pitanja (K5a).
-- Aktivni za izabranu igru: različiti igrači iz tablice aktivnosti dana (aktiv_tag, indeks po danu) – jedan dan, ne povijest.
-- Oblik odgovora isti → admin-app bez izmjena. v_beginn ostaje deklariran (više se ne koristi).
-- Svjesno: „Fahrten“ = završene vožnje koje su ušle u brojač (bez naknadno nestalih ispravaka); „Duelle“ = započeti dueli dana po zadanoj zoni.
-- Preduvjet: K1a, K5a izvedeni.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

-- Izvor: 20261129130000_sprint45_01a_admin_heute.sql (admin_heute) – doslovna kopija; zamijenjen samo blok 'zahlen'.
create or replace function public.admin_heute(p_spiel text default null)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  v_heute date := public.game_today();
  v_spiel text := coalesce(nullif(p_spiel, ''), public.standard_spiel()); -- plan dana i broj dana: izabrana ili glavna igra
  v_beginn timestamptz := (v_heute::timestamp at time zone public.standard_zone());
  v_cron jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;

  -- noćni poslovi (pg_cron): zadnje izvođenje svakog posla igre; bez pristupa shemi cron → null (ekran radi i bez semafora)
  begin
    execute $q$
      select coalesce(jsonb_agg(jsonb_build_object('job', j.jobname, 'status', d.status, 'start', d.start_time, 'ende', d.end_time)
                                order by j.jobname), '[]'::jsonb)
        from cron.job j
        left join lateral (select r.status, r.start_time, r.end_time from cron.job_run_details r
                            where r.jobid = j.jobid order by r.start_time desc limit 1) d on true
       where j.jobname like 'wieweit-%'
    $q$ into v_cron;
  exception when others then
    v_cron := null;
  end;

  return jsonb_build_object(
    'heute', v_heute,
    'spiel', v_spiel,
    'tag', (select o.day_no from public.daily_offers o where o.country = v_spiel and o.game_date = v_heute),
    -- odgovori za pregled (samo igre koje admin smije)
    'antworten', (select jsonb_build_object(
                     'offen', count(*),
                     'sicher', count(*) filter (where r.vorschlag_sicher),
                     'aelteste', min(r.first_entered_at))
                    from public.answer_reviews r join public.daily_offers o on o.id = r.daily_offer_id
                   where r.status = 'pending' and public.admin_spiel_erlaubt(o.country)
                     and (p_spiel is null or public.spiel_haupt(o.country) = p_spiel)),
    -- plan dana: zadnji objavljeni dan izabrane / glavne igre
    'plan_bis', (select max(o.game_date) from public.daily_offers o where o.country = v_spiel and o.status <> 'draft'),
    -- zakupi partnera koji završavaju u sljedećih 7 dana
    'partner_enden', coalesce((select jsonb_agg(jsonb_build_object('id', b.id, 'name', b.name, 'spiel', b.spiel, 'fahrzeug', b.fahrzeug, 'bis', b.bis)
                                                order by b.bis, b.name)
                                 from public.sponsor_buchungen b
                                where not b.storniert and not coalesce(b.test, false)
                                  and b.bis between v_heute and v_heute + 7
                                  and public.admin_spiel_erlaubt(b.spiel)
                                  and (p_spiel is null or public.spiel_haupt(b.spiel) = p_spiel)), '[]'::jsonb),
    'cron', v_cron,
    -- brojke dana (uživo)
    'zahlen', jsonb_build_object(
       -- 45-K6d: iz brojača dana – vožnje, odgovori i duel-pitanja dana se ne čitaju.
       -- aktivni: sve igre = živi brojač dana (statistik_tag 'alle'); izabrana igra = različiti igrači iz male tablice aktivnosti dana
       'aktive', case when p_spiel is null
                      then coalesce((select (st.werte ->> 'aktive')::numeric from public.statistik_tag st
                                      where st.datum = v_heute and st.spiel = 'alle'), 0)
                      else (select count(distinct a.user_id) from public.aktiv_tag a
                             where a.datum = v_heute and a.spiel <> 'alle'
                               and (a.spiel = 'duell' or public.spiel_haupt(a.spiel) = p_spiel)) end,
       'fahrten', coalesce((select sum((st.werte ->> 'fahrten')::numeric) from public.statistik_tag st
                             where st.datum = v_heute and st.spiel <> 'alle'
                               and public.admin_spiel_erlaubt(st.spiel)
                               and (p_spiel is null or public.spiel_haupt(st.spiel) = p_spiel)), 0),
       'duelle', coalesce((select (st.werte ->> 'duelle_neu')::numeric from public.statistik_tag st
                            where st.datum = v_heute and st.spiel = 'alle'), 0),
       'antworten', coalesce((select sum(z.n_total) from public.frage_zaehler z join public.daily_offers o on o.id = z.daily_offer_id
                               where o.game_date = v_heute
                                 and public.admin_spiel_erlaubt(o.country)
                                 and (p_spiel is null or public.spiel_haupt(o.country) = p_spiel)), 0))
  );
end;
$$;

-- provjera: admin (localhost:3001) → Heute: brojke dana iste kao prije izvođenja (aktivni, vožnje, dueli, odgovori), i s izabranom igrom.

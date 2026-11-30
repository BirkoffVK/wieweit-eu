-- Sprint 45-01a (odluke Kresimira 28./29. 11. 2026, makete odobrene 29. 11.): nova admin aplikacija – ekran „Heute“.
-- Jedan poziv daje sve što „Heute“ pokazuje: zadaci koji čekaju (odgovori, partner ističe, plan dana), semafor sustava
-- (noćni poslovi iz pg_cron) i brojke dana. Samo igre koje admin smije (44-06: admin_spiel_erlaubt); p_spiel = izabrana igra (null = sve).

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
       'aktive', (select count(distinct a.user_id) from public.statistik_aktiv(v_heute, v_heute) a
                   where a.spiel = 'duell' or p_spiel is null or public.spiel_haupt(a.spiel) = p_spiel),
       'fahrten', (select count(*) from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
                    where o.game_date = v_heute and j.superseded_at is null and j.hin_completed_at is not null
                      and public.admin_spiel_erlaubt(o.country)
                      and (p_spiel is null or public.spiel_haupt(o.country) = p_spiel)),
       'duelle', (select count(*) from public.duelle d where d.erstellt >= v_beginn),
       'antworten', (select count(*) from public.journey_answers ja join public.journeys j on j.id = ja.journey_id
                       join public.daily_offers o on o.id = j.daily_offer_id
                      where o.game_date = v_heute and j.superseded_at is null
                        and public.admin_spiel_erlaubt(o.country)
                        and (p_spiel is null or public.spiel_haupt(o.country) = p_spiel)))
  );
end;
$$;

revoke all on function public.admin_heute(text) from public, anon;
grant execute on function public.admin_heute(text) to authenticated, service_role;

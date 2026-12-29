-- Sprint 107-03 / 107-05 (27. 12. 2026)
-- admin_poslovi: zadnje izvođenje zakazanih poslova uživo – „Danas“ ih više ne čita iz snimke (lažna uzbuna)
create or replace function public.admin_poslovi()
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare v_cron jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  begin
    execute $q$
      select coalesce(jsonb_agg(jsonb_build_object('job', j.jobname, 'status', d.status, 'start', d.start_time, 'ende', d.end_time) order by j.jobname), '[]'::jsonb)
        from cron.job j
        left join lateral (select r.status, r.start_time, r.end_time from cron.job_run_details r
                            where r.jobid = j.jobid order by r.start_time desc limit 1) d on true
       where j.jobname like 'wieweit-%'
    $q$ into v_cron;
  exception when others then
    v_cron := null;
  end;
  return v_cron;
end;
$$;
revoke all on function public.admin_poslovi() from public, anon;
grant execute on function public.admin_poslovi() to authenticated;

-- admin_vorrat: duel preko indeksa (sprache, thema) umjesto čitanja redaka; + broj ruta karte (sažetak rasporeda uz „Sve igre“)
create or replace function public.admin_vorrat()
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (
    with g as (select i.*, coalesce((select d.izvor from public.duel_jezik d where d.jezik = i.jezik), i.jezik) as dj
                 from public.igre i where public.admin_spiel_erlaubt(i.kod)),
         dn as (select x.dj, (select count(*) from public.duell_fragen f where f.aktiv and f.sprache = x.dj) as n
                  from (select distinct dj from g) x)
    select jsonb_build_object(
      'heute', public.game_today(),
      'spiele', coalesce(jsonb_agg(jsonb_build_object(
          'id', g.kod, 'name', g.naziv, 'aktiv', g.aktiv, 'razina', g.razina, 'karta', g.karta, 'duel_jezik', g.dj,
          'plan_bis', (select max(o.game_date) from public.daily_offers o where o.igra = g.kod and o.ruta is not null and o.paket is not null),
          'rute', (select count(*) from public.rute r where r.karta = public.plan_mapa(coalesce(g.zemlja, g.karta))),
          'katalog', jsonb_build_object('pakete_frei', (
              select count(*) from public.pakete p
               where p.jezik = g.jezik
                 and exists (select 1 from jsonb_to_recordset(coalesce(g.quellen, '[]'::jsonb)) q(quelle text, izdanje text) where q.quelle = p.quelle and q.izdanje = p.izdanje)
                 and p.kod > coalesce((select o.paket from public.daily_offers o where o.igra = g.kod and o.paket is not null order by o.game_date desc limit 1), ''))),
          'duell', jsonb_build_array(jsonb_build_object('aktiv', coalesce(dn.n, 0))))
          order by g.reihenfolge, g.nr), '[]'::jsonb))
      from g left join dn on dn.dj = g.dj);
end;
$$;

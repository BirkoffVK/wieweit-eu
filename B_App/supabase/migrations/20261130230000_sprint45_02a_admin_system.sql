-- Sprint 45-02a (plan 45-02, dogovor Kresimira 29. 11. 2026: „System s mjerenjem“): admin – Betrieb › System.
-- Jedan poziv, samo čitanje: veličina baze i najvećih tablica, zakazani poslovi (pg_cron) sa zadnjim izvođenjem, noćni prolazi
-- (Erfolge, Statistik igrača, brojke dana, brisanje detalja), red za preračun vožnji, greške brojanja (fortschritt_fehler), poslužiteljski ključevi
-- (samo naziv i od kada – vrijednost se nikad ne vraća).
-- Ništa teško: veličine iz kataloga baze (broj redaka je procjena iz pg_class), male tablice oznaka, zadnjih 10 grešaka.
-- Mjerila iz PLAN_Skaliranje.md („Prije lansiranja“): veličina baze, duljina reda (recalc_jobs queued), trajanje noćnih poslova, broj grešaka brojanja.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create or replace function public.admin_system()
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  v_heute date := public.game_today();
  v_cron jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;

  -- zakazani poslovi igre i zadnje izvođenje svakog; bez pristupa shemi cron → null (ekran radi i bez toga)
  begin
    execute $q$
      select coalesce(jsonb_agg(jsonb_build_object(
               'job', j.jobname, 'plan', j.schedule, 'aktiv', j.active,
               'status', d.status, 'start', d.start_time, 'ende', d.end_time, 'meldung', left(d.return_message, 200))
             order by j.jobname), '[]'::jsonb)
        from cron.job j
        left join lateral (select r.status, r.start_time, r.end_time, r.return_message from cron.job_run_details r
                            where r.jobid = j.jobid order by r.start_time desc limit 1) d on true
       where j.jobname like 'wieweit-%'
    $q$ into v_cron;
  exception when others then
    v_cron := null;
  end;

  return jsonb_build_object(
    'heute', v_heute,
    'stand', now(),
    'db_bytes', pg_database_size(current_database()),
    'tabellen', (select coalesce(jsonb_agg(jsonb_build_object('name', x.name, 'bytes', x.bytes, 'zeilen', x.zeilen) order by x.bytes desc), '[]'::jsonb)
                   from (select c.relname as name, pg_total_relation_size(c.oid) as bytes, greatest(c.reltuples, 0)::bigint as zeilen
                           from pg_catalog.pg_class c
                           join pg_catalog.pg_namespace n on n.oid = c.relnamespace
                          where n.nspname = 'public' and c.relkind = 'r'
                          order by 2 desc
                          limit 15) x),
    'cron', v_cron,
    'naechte', jsonb_build_object(
       'fortschritt', (select max(f.am) from public.fortschritt_tag_fertig f),
       'wissen', (select max(w.am) from public.wissen_tag_fertig w),
       'statistik', (select max(st.datum) from public.statistik_tag st where st.spiel = 'alle' and coalesce((st.werte ->> 'geschlossen')::boolean, false)),
       'details', (select max(g.am) from public.details_geloescht g),
       'details_offen', (select count(*) from public.daily_offers d
                          where d.game_date < v_heute - 15
                            and not exists (select 1 from public.details_geloescht g where g.daily_offer_id = d.id))),
    'warteschlange', jsonb_build_object(
       'wartend', (select count(*) from public.recalc_jobs r where r.status = 'queued'),
       'aelteste', (select min(r.created_at) from public.recalc_jobs r where r.status = 'queued'),
       'fehlgeschlagen', (select count(*) from public.recalc_jobs r where r.status = 'failed' and r.created_at > now() - interval '7 days')),
    'fehler', jsonb_build_object(
       'gesamt', (select count(*) from public.fortschritt_fehler),
       'tag', (select count(*) from public.fortschritt_fehler e where e.am > now() - interval '24 hours'),
       'letzte', (select coalesce(jsonb_agg(jsonb_build_object('id', z.id, 'am', z.am, 'text', left(z.fehler, 300)) order by z.id desc), '[]'::jsonb)
                    from (select e.id, e.am, e.fehler from public.fortschritt_fehler e order by e.id desc limit 10) z)),
    'schluessel', (select coalesce(jsonb_agg(jsonb_build_object('name', s.schluessel, 'seit', s.erstellt) order by s.schluessel), '[]'::jsonb)
                     from public.server_geheimnisse s));
end;
$$;

revoke all on function public.admin_system() from public, anon;
grant execute on function public.admin_system() to authenticated, service_role;

-- provjera (u SQL Editoru funkcija javlja „nur für Admin“ – editor nije prijavljen kao admin; gledati u adminu: Betrieb › System)

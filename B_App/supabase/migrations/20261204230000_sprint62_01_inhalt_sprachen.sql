-- Sprint 62-01 (odluke Kresimira 4. 12. 2026): jezik sadržaja – pitanja su vezana uz jezik (njemački = master, ostali jezici = prijevodi).
--   duell_fragen.sprache   – jezik pitanja (de | hr | en …); postojeća pitanja (Duell-master) = de
--   duell_fragen.master_id – prijevod pokazuje na njemački master (master sam: null)
--   admin_inhalt_sprachen()        – jezici sadržaja s brojem pitanja (Duell, Katalog, Lernen) – izbornik u adminu
--   admin_fragen_uebersicht(jezik) – pregled po grupama: duel-pitanja i Katalog po grupi 01–24, Lernen po liniji
-- Katalog i Lernen već imaju tekst po jeziku (katalog_fragen_text, lern_woerter / lern_saetze / lern_fragen_text) – ovdje se samo broje.
-- Izbor duel-pitanja u igri po jeziku igre: kad stignu prvi prijevodi (sada su sva pitanja de).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

alter table public.duell_fragen add column if not exists sprache text not null default 'de';
alter table public.duell_fragen add column if not exists master_id text references public.duell_fragen (id) on delete set null;
comment on column public.duell_fragen.sprache is 'Sprint 62-01: jezik pitanja (de = master)';
comment on column public.duell_fragen.master_id is 'Sprint 62-01: prijevod → njemački master (master: null)';
create index if not exists duell_fragen_sprache_thema_idx on public.duell_fragen (sprache, thema) where aktiv;

-- jezici sadržaja: svaki jezik u kojem postoji barem jedan tekst; de je master
create or replace function public.admin_inhalt_sprachen()
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object('sprache', s.sprache, 'duell', s.duell, 'katalog', s.katalog, 'lernen', s.lernen)
                     order by (s.sprache = 'de') desc, s.sprache)
      from (select x.sprache,
                   (select count(*) from public.duell_fragen d where d.sprache = x.sprache and d.aktiv and not d.test) as duell,
                   (select count(*) from public.katalog_fragen_text k where k.sprache = x.sprache) as katalog,
                   (select count(*) from public.lern_woerter w where w.sprache = x.sprache and w.aktiv) as lernen
              from (select sprache from public.duell_fragen
                    union select sprache from public.katalog_fragen_text
                    union select sprache from public.lern_woerter) x) s), '[]'::jsonb);
end;
$$;

-- pregled po grupama za jedan jezik
create or replace function public.admin_fragen_uebersicht(p_sprache text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'sprache', p_sprache,
    -- duel-pitanja po temi (grupa Kataloga); za prijevode: koliko njemačkih mastera ima prijevod
    'duell', coalesce((
      select jsonb_agg(jsonb_build_object(
               'gruppe', g.kod, 'name', g.name, 'bereich', g.bereich,
               'aktiv', coalesce(d.aktiv, 0), 'nie', coalesce(d.nie, 0), 'leicht', coalesce(d.leicht, 0), 'mittel', coalesce(d.mittel, 0),
               'schwer', coalesce(d.schwer, 0), 'master', coalesce(m.n, 0)) order by g.kod)
        from public.katalog_gruppen g
        left join (select f.thema,
                          count(*) filter (where f.aktiv) as aktiv,
                          count(*) filter (where f.aktiv and f.gespielt = 0) as nie,
                          count(*) filter (where f.aktiv and f.schwierigkeit = 'leicht') as leicht,
                          count(*) filter (where f.aktiv and f.schwierigkeit = 'mittel') as mittel,
                          count(*) filter (where f.aktiv and f.schwierigkeit = 'schwer') as schwer
                     from public.duell_fragen f
                    where f.sprache = p_sprache and not f.test
                    group by f.thema) d on d.thema = g.kod
        left join (select f.thema, count(*) as n from public.duell_fragen f
                    where f.sprache = 'de' and f.aktiv and not f.test group by f.thema) m on m.thema = g.kod
       where g.edition = '01' and g.ober is null), '[]'::jsonb),
    -- Katalog po grupi: pitanja, spremna (bereit), s tekstom na ovom jeziku
    'katalog', coalesce((
      select jsonb_agg(jsonb_build_object(
               'gruppe', g.kod, 'name', g.name, 'bereich', g.bereich,
               'fragen', coalesce(k.fragen, 0), 'bereit', coalesce(k.bereit, 0), 'text', coalesce(k.text, 0)) order by g.kod)
        from public.katalog_gruppen g
        left join (select f.gruppe,
                          count(*) as fragen,
                          count(*) filter (where f.status = 'bereit' and f.freigabe and f.aktiv) as bereit,
                          count(*) filter (where exists (select 1 from public.katalog_fragen_text t
                                                          where t.edition = f.edition and t.code = f.code and t.sprache = p_sprache)) as text
                     from public.katalog_fragen f
                    group by f.gruppe) k on k.gruppe = g.kod
       where g.edition = '01' and g.ober is null), '[]'::jsonb),
    -- Lernen po liniji: pojmovi (master), riječi, rečenice i opisi na ovom jeziku
    'lernen', coalesce((
      select jsonb_agg(jsonb_build_object(
               'linie', b.podrucje, 'begriffe', b.n,
               'woerter', (select count(*) from public.lern_woerter w join public.lern_begriffe x on x.kod = w.kod
                            where x.podrucje = b.podrucje and x.aktiv and w.aktiv and w.sprache = p_sprache),
               'saetze', (select count(*) from public.lern_saetze s join public.lern_begriffe x on x.kod = s.kod
                           where x.podrucje = b.podrucje and x.aktiv and s.aktiv and s.sprache = p_sprache),
               'beschreibungen', (select count(*) from public.lern_fragen_text ft join public.lern_fragen f on f.frage_id = ft.frage_id
                                   join public.lern_begriffe x on x.kod = f.kod
                                   where x.podrucje = b.podrucje and x.aktiv and ft.aktiv and ft.sprache = p_sprache)) order by b.podrucje)
        from (select podrucje, count(*) as n from public.lern_begriffe where aktiv group by podrucje) b), '[]'::jsonb));
end;
$$;

revoke all on function public.admin_inhalt_sprachen() from public, anon;
revoke all on function public.admin_fragen_uebersicht(text) from public, anon;
grant execute on function public.admin_inhalt_sprachen() to authenticated;
grant execute on function public.admin_fragen_uebersicht(text) to authenticated;

notify pgrst, 'reload schema';

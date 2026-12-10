-- Sprint 72-08 (8. 12. 2026): admin Inhalte › Pitanja – „canceling statement due to statement timeout“.
-- Uzrok (mjereno EXPLAIN ANALYZE, jezik de / hr):
--   1. Katalog: spojevi bez `zielgruppe` (od Sprinta 70 dio ključa) – odgovori se množe po ciljnim skupinama (159.768 redaka umjesto
--      136.294) i provjera teksta ide preko indeksa bez skupine. Brojke su zato bile i prevelike. 2,16 s → 0,86 s.
--   2. Duel: spoj s 400 tisuća tekstova jezika preko indeksa `sprache` + drugi prolaz po `duell_fragen` za master. Sada jedan prolaz,
--      provjera teksta po pitanju preko primarnog ključa (offset 0: exists se računa jednom po retku). 1,7 s → 0,58 s.
-- Lernen ostaje isti (0,2 s). Oblik odgovora isti – admin-app se ne mijenja.
create or replace function public.admin_fragen_uebersicht(p_sprache text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'sprache', p_sprache,
    'duell', coalesce((
      select jsonb_agg(jsonb_build_object(
               'gruppe', g.kod, 'name', g.name, 'bereich', g.bereich,
               'aktiv', coalesce(d.aktiv, 0), 'nie', coalesce(d.nie, 0), 'leicht', coalesce(d.leicht, 0), 'mittel', coalesce(d.mittel, 0),
               'schwer', coalesce(d.schwer, 0), 'master', coalesce(d.master, 0)) order by g.kod)
        from public.katalog_gruppen g
        left join (select f.thema,
                          count(*) filter (where f.aktiv and f.hat) as aktiv,
                          count(*) filter (where f.aktiv and f.hat and f.gespielt = 0) as nie,
                          count(*) filter (where f.aktiv and f.hat and f.schwierigkeit = 'leicht') as leicht,
                          count(*) filter (where f.aktiv and f.hat and f.schwierigkeit = 'mittel') as mittel,
                          count(*) filter (where f.aktiv and f.hat and f.schwierigkeit = 'schwer') as schwer,
                          count(*) filter (where f.aktiv) as master
                     from (select f.thema, f.aktiv, f.gespielt, f.schwierigkeit,
                                  exists (select 1 from public.duell_texte t where t.code = f.id and t.sprache = p_sprache) as hat
                             from public.duell_fragen f
                            where not f.test
                           offset 0) f
                    group by f.thema) d on d.thema = g.kod
       where g.edition = '01' and g.ober is null), '[]'::jsonb),
    'katalog', coalesce((
      select jsonb_agg(jsonb_build_object(
               'gruppe', g.kod, 'name', g.name, 'bereich', g.bereich,
               'fragen', coalesce(k.fragen, 0), 'bereit', coalesce(k.bereit, 0), 'text', coalesce(k.text, 0),
               'antworten', coalesce(a.antworten, 0), 'antworten_text', coalesce(a.text, 0)) order by g.kod)
        from public.katalog_gruppen g
        left join (select f.gruppe,
                          count(*) as fragen,
                          count(*) filter (where f.status = 'bereit' and f.freigabe and f.aktiv) as bereit,
                          count(t.code) as text
                     from public.katalog_fragen f
                     left join public.katalog_fragen_text t
                       on t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code and t.sprache = p_sprache
                    group by f.gruppe) k on k.gruppe = g.kod
        -- 63-07a: aktivni odgovori i koliko ih ima tekst na ovom jeziku (72-08: spoj po ciljnoj skupini)
        left join (select f.gruppe,
                          count(*) as antworten,
                          count(t.code) as text
                     from public.katalog_antworten a
                     join public.katalog_fragen f on f.edition = a.edition and f.zielgruppe = a.zielgruppe and f.code = a.frage_code
                     left join public.katalog_antworten_text t
                       on t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = p_sprache
                    where a.aktiv and a.status <> 'Neaktivno' and f.aktiv
                    group by f.gruppe) a on a.gruppe = g.kod
       where g.edition = '01' and g.ober is null), '[]'::jsonb),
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

-- 72-08b: admin Inhalte › Plan igre sporo. Pogled `katalog_fragen_spiel` (težina iz percentila pv za SVA pitanja) traje ~2,1 s po pozivu,
-- a pregled ciljnih skupina ga je zvao 6–8 puta samo radi BROJA pitanja. Broj = isti uvjet kao pogled (status 'bereit', freigabe, aktiv;
-- spojevi pogleda ne mijenjaju broj redaka) – izravno iz `katalog_fragen` (provjereno 8. 12.: 1.665 = 1.497 ed 01 + 168 ed 02, de-DE).
create or replace function public.admin_zielgruppen_uebersicht(p_spiel text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  v_spiel_zg text;
  v_genutzt int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  select zielgruppe into v_spiel_zg from public.spiele where id = p_spiel;
  select coalesce(max(t.tag), 0) into v_genutzt
    from public.tag_trassen t join public.daily_offers o on o.country = t.spiel and o.game_date = t.datum
   where t.spiel = p_spiel;
  return jsonb_build_object(
    'spiel_zielgruppe', v_spiel_zg,
    'gruppen', coalesce((
      select jsonb_agg(jsonb_build_object(
               'id', z.id, 'name', z.name, 'sprache', z.sprache, 'aktiv', z.aktiv, 'izdanja', to_jsonb(z.izdanja),
               'fragen', (select count(*) from public.katalog_fragen f
                           where f.zielgruppe = z.id and f.status = 'bereit' and f.freigabe and f.aktiv),
               'pakete', (select count(*) from public.tag_pakete p where p.spiel = p_spiel and p.zielgruppe = z.id),
               'runden', (select count(distinct p.runde) from public.tag_pakete p where p.spiel = p_spiel and p.zielgruppe = z.id),
               'genutzt', case when z.id = v_spiel_zg then v_genutzt else 0 end,
               'verfuegbar', coalesce((
                 select jsonb_agg(jsonb_build_object('edition', e.edition, 'name', e.name,
                                                     'fragen', (select count(*) from public.katalog_fragen f
                                                                 where f.edition = e.edition and f.zielgruppe = z.id
                                                                   and f.status = 'bereit' and f.freigabe and f.aktiv))
                                  order by e.edition)
                   from public.katalog_editionen e), '[]'::jsonb))
             order by z.sortierung, z.id)
        from public.zielgruppen z), '[]'::jsonb));
end;
$$;

create or replace function public.admin_generator_stand(p_spiel text default null)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object(
             'id', s.id,
             'trassen_bis', (select max(t.datum) from public.tag_trassen t where t.spiel = s.id),
             'trassen_tage', (select count(*) from public.tag_trassen t where t.spiel = s.id),
             'pakete', (select count(*) from public.tag_pakete p where p.spiel = s.id),
             'runden', (select count(distinct p.runde) from public.tag_pakete p where p.spiel = s.id),
             'letzter_tag', (select max(o.day_no) from public.daily_offers o where o.country = s.id),
             'plan_bis', (select max(o.game_date) from public.daily_offers o where o.country = s.id and o.status <> 'draft'),
             -- 72-08b: broj kao katalog_fragen_spiel, bez skupog pogleda
             'fragen_bereit', (select count(*) from public.katalog_fragen f where f.status = 'bereit' and f.freigabe and f.aktiv),
             'netz_orte', (select count(*) from public.netz_orte n where n.spiel = s.id and n.aktiv),
             'netz_kanten', (select count(*) from public.netz_kanten k where k.spiel = s.id),
             'trasse', s.trasse)
           order by s.reihenfolge, s.id)
      from public.spiele s
     where s.art = 'haupt' and public.admin_spiel_erlaubt(s.id) and (p_spiel is null or p_spiel = '' or s.id = p_spiel)), '[]'::jsonb);
end;
$$;

notify pgrst, 'reload schema';

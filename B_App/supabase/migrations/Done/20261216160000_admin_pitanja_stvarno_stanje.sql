-- 16. 12. 2026 (Kresimir): admin Sadržaj › Pitanja – pokazati stvarno stanje.
-- 1) admin_fragen_uebersicht je tražio katalog_gruppen izdanja '01'; nakon ed_03 (20261216100000…) postoje samo grupe '03' → sve tablice prazne
--    i nule za SVAKI jezik. Sada: zadnje izdanje grupa. Duel se broji od tekstova tog jezika (indeks duell_texte_sprache_idx), ne prolazom
--    kroz sva duel-pitanja s exists po retku.
-- 2) admin_inhalt_sprachen vraća i naziv iz tablice jezici – admin je naziv slagao preko Intl po kodu, pa su naši kodovi varijanti
--    ispadali kao drugi jezici (chi → kineski, cls → sanskrt, cos → korzički, pes → perzijski) ili kao goli kod (at, us, mxs …).
begin;

create or replace function public.admin_fragen_uebersicht(p_sprache text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare v_ed text := (select max(edition) from public.katalog_gruppen where ober is null);
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'sprache', p_sprache,
    'duell', coalesce((
      select jsonb_agg(jsonb_build_object(
               'gruppe', g.kod, 'name', g.name, 'bereich', g.bereich,
               'aktiv', coalesce(d.aktiv, 0), 'nie', coalesce(d.nie, 0), 'leicht', coalesce(d.leicht, 0), 'mittel', coalesce(d.mittel, 0),
               'schwer', coalesce(d.schwer, 0), 'master', coalesce(d.aktiv, 0)) order by g.kod)
        from public.katalog_gruppen g
        left join (select f.thema,
                          count(*) as aktiv,
                          count(*) filter (where f.gespielt = 0) as nie,
                          count(*) filter (where f.schwierigkeit = 'leicht') as leicht,
                          count(*) filter (where f.schwierigkeit = 'mittel') as mittel,
                          count(*) filter (where f.schwierigkeit = 'schwer') as schwer
                     from public.duell_texte t
                     join public.duell_fragen f on f.id = t.code
                    where t.sprache = p_sprache and f.aktiv and not f.test
                    group by f.thema) d on d.thema = g.kod
       where g.edition = v_ed and g.ober is null), '[]'::jsonb),
    'katalog', coalesce((
      select jsonb_agg(jsonb_build_object(
               'gruppe', g.kod, 'name', g.name, 'bereich', g.bereich,
               'fragen', coalesce(k.fragen, 0), 'bereit', coalesce(k.bereit, 0), 'text', coalesce(k.text, 0),
               'antworten', coalesce(a.antworten, 0), 'antworten_text', coalesce(a.text, 0)) order by g.kod)
        from public.katalog_gruppen g
        -- pitanja koja imaju tekst na ovom jeziku (u bilo kojoj skupini) i koliko ih je spremno za plan
        left join (select f.gruppe,
                          count(*) as fragen,
                          count(*) filter (where f.status = 'bereit' and f.freigabe and f.aktiv) as bereit,
                          count(*) filter (where coalesce(btrim(t.frage), '') <> '') as text
                     from public.katalog_fragen_text t
                     join public.katalog_fragen f on f.edition = t.edition and f.zielgruppe = t.zielgruppe and f.code = t.code
                    where t.sprache = p_sprache
                    group by f.gruppe) k on k.gruppe = g.kod
        left join (select f.gruppe,
                          count(*) as antworten,
                          count(*) filter (where coalesce(btrim(t.name), '') <> '') as text
                     from public.katalog_antworten_text t
                     join public.katalog_antworten a on a.edition = t.edition and a.zielgruppe = t.zielgruppe and a.code = t.code
                     join public.katalog_fragen f on f.edition = a.edition and f.zielgruppe = a.zielgruppe and f.code = a.frage_code
                    where t.sprache = p_sprache and a.aktiv and a.status <> 'Neaktivno' and f.aktiv
                    group by f.gruppe) a on a.gruppe = g.kod
       where g.edition = v_ed and g.ober is null), '[]'::jsonb),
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

create or replace function public.admin_inhalt_sprachen()
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object('sprache', s.sprache, 'naziv', j.naziv, 'duell', s.duell, 'katalog', s.katalog, 'lernen', s.lernen)
                     order by (s.sprache = 'de') desc, s.sprache)
      from (select x.sprache,
                   (select count(*) from public.duell_texte t join public.duell_fragen d on d.id = t.code
                     where t.sprache = x.sprache and d.aktiv and not d.test) as duell,
                   (select count(*) from public.katalog_fragen_text k where k.sprache = x.sprache) as katalog,
                   (select count(*) from public.lern_woerter w where w.sprache = x.sprache and w.aktiv) as lernen
              from (select sprache from public.duell_texte
                    union select sprache from public.katalog_fragen_text
                    union select sprache from public.lern_woerter) x) s
      left join public.jezici j on j.kod = s.sprache), '[]'::jsonb);
end;
$$;

commit;

-- Sprint 63-07a (plan Kresimira 5. 12. 2026): status prijevoda u Inhalte › Fragen.
--   admin_fragen_uebersicht – Katalog po grupi dobiva i ODGOVORE (aktivni / s tekstom na jeziku)
--   admin_code_info(šifra)  – jedna šifra na svim jezicima (pitanje + odgovori, duel + 4 opcije, Lernen: riječ + rečenice + opis),
--                             s oznakom qa (ki = strojni prijevod); vrsta iz registra inhalt_codes
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

-- izvor: 20261205100000_sprint63_01_duell_modell.sql (+ odgovori u 'katalog')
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
               'schwer', coalesce(d.schwer, 0), 'master', coalesce(m.n, 0)) order by g.kod)
        from public.katalog_gruppen g
        left join (select f.thema,
                          count(*) filter (where f.aktiv) as aktiv,
                          count(*) filter (where f.aktiv and f.gespielt = 0) as nie,
                          count(*) filter (where f.aktiv and f.schwierigkeit = 'leicht') as leicht,
                          count(*) filter (where f.aktiv and f.schwierigkeit = 'mittel') as mittel,
                          count(*) filter (where f.aktiv and f.schwierigkeit = 'schwer') as schwer
                     from public.duell_fragen f
                     join public.duell_texte t on t.code = f.id and t.sprache = p_sprache
                    where not f.test
                    group by f.thema) d on d.thema = g.kod
        left join (select f.thema, count(*) as n from public.duell_fragen f
                    where f.aktiv and not f.test group by f.thema) m on m.thema = g.kod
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
                          count(*) filter (where exists (select 1 from public.katalog_fragen_text t
                                                          where t.edition = f.edition and t.code = f.code and t.sprache = p_sprache)) as text
                     from public.katalog_fragen f
                    group by f.gruppe) k on k.gruppe = g.kod
        -- 63-07a: aktivni odgovori i koliko ih ima tekst na ovom jeziku
        left join (select f.gruppe,
                          count(*) as antworten,
                          count(*) filter (where exists (select 1 from public.katalog_antworten_text t
                                                          where t.edition = a.edition and t.code = a.code and t.sprache = p_sprache)) as text
                     from public.katalog_antworten a
                     join public.katalog_fragen f on f.edition = a.edition and f.code = a.frage_code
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

-- jedna šifra na svim jezicima: { code, art, zeilen: [{ code, teil, sprache, text, zusatz, qa }] }
-- teil: frage | antwort | option | richtig | wort | satz | beschreibung
create or replace function public.admin_code_info(p_code text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  v_code text := btrim(coalesce(p_code, ''));
  v_art  text;
  v_kod  text;
  v      jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select c.art into v_art from public.inhalt_codes c where c.code = v_code;
  if v_art is null then
    -- šifre koje registar ne vodi zasebno (npr. stari zapis) – po obliku
    v_art := case when v_code ~ '^\d{2}\.\d{2}\.\d{2}$' then 'katalog_frage'
                  when v_code ~ '^\d{2}\.\d{2}\.\d{2}_\d+$' then 'katalog_antwort'
                  when v_code ~ '^D-' then 'duell_frage'
                  when v_code ~ '^W-\d{2}-\d{4}$' then 'lern_begriff' end;
  end if;
  if v_art is null then raise exception 'admin:code_unbekannt'; end if;

  if v_art in ('katalog_frage', 'katalog_antwort') then
    v_kod := case when v_art = 'katalog_antwort' then split_part(v_code, '_', 1) else v_code end;
    select jsonb_agg(z order by z ->> 'ord', z ->> 'code', z ->> 'sprache') into v from (
      select jsonb_build_object('ord', '0', 'code', t.code, 'teil', 'frage', 'sprache', t.sprache, 'text', t.frage, 'zusatz', t.grenzen,
                                'qa', t.qa, 'edition', t.edition) z
        from public.katalog_fragen_text t where t.code = v_kod
      union all
      select jsonb_build_object('ord', '1', 'code', t.code, 'teil', 'antwort', 'sprache', t.sprache, 'text', t.name, 'zusatz', null,
                                'qa', t.qa, 'edition', t.edition)
        from public.katalog_antworten_text t
        join public.katalog_antworten a on a.edition = t.edition and a.code = t.code
       where (v_art = 'katalog_antwort' and t.code = v_code) or (v_art = 'katalog_frage' and a.frage_code = v_kod)
    ) x(z);
  elsif v_art in ('duell_frage', 'duell_option') then
    v_kod := case when v_art = 'duell_option' then (select o.frage_id from public.duell_optionen o where o.code = v_code) else v_code end;
    select jsonb_agg(z order by z ->> 'code', z ->> 'sprache') into v from (
      select jsonb_build_object('code', t.code, 'teil', 'frage', 'sprache', t.sprache, 'text', t.text, 'zusatz', null, 'qa', t.qa) z
        from public.duell_texte t where t.code = v_kod
      union all
      select jsonb_build_object('code', t.code, 'teil', case when o.richtig then 'richtig' else 'option' end, 'sprache', t.sprache,
                                'text', t.text, 'zusatz', t.erklaerung, 'qa', t.qa)
        from public.duell_optionen o join public.duell_texte t on t.code = o.code where o.frage_id = v_kod
    ) x(z);
  else
    v_kod := case v_art when 'lern_satz' then (select s.kod from public.lern_saetze s where s.satz_id = v_code limit 1)
                        when 'lern_frage' then (select f.kod from public.lern_fragen f where f.frage_id = v_code)
                        else v_code end;
    select jsonb_agg(z order by z ->> 'ord', z ->> 'code', z ->> 'sprache') into v from (
      select jsonb_build_object('ord', '0', 'code', w.kod, 'teil', 'wort', 'sprache', w.sprache, 'text', coalesce(w.anzeige, w.lema),
                                'zusatz', array_to_string(w.falsch, ' · '), 'qa', w.qa) z
        from public.lern_woerter w where w.kod = v_kod
      union all
      select jsonb_build_object('ord', '1', 'code', s.satz_id, 'teil', 'satz', 'sprache', s.sprache, 'text', s.satz,
                                'zusatz', (select string_agg(a ->> 'form', ' · ') from jsonb_array_elements(s.ablenker) a), 'qa', s.qa)
        from public.lern_saetze s where s.kod = v_kod
      union all
      select jsonb_build_object('ord', '2', 'code', t.frage_id, 'teil', 'beschreibung', 'sprache', t.sprache, 'text', t.text,
                                'zusatz', null, 'qa', t.qa)
        from public.lern_fragen f join public.lern_fragen_text t on t.frage_id = f.frage_id where f.kod = v_kod
    ) x(z);
  end if;

  if v is null then raise exception 'admin:code_unbekannt'; end if;
  return jsonb_build_object('code', v_code, 'art', v_art, 'zeilen', v);
end;
$$;

revoke all on function public.admin_code_info(text) from public, anon;
grant execute on function public.admin_code_info(text) to authenticated;

notify pgrst, 'reload schema';

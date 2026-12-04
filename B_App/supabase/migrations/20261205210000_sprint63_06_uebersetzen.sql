-- Sprint 63-06 (odluke Kresimira 4./5. 12. 2026): KORAK 2 – prijevod iz admina (Inhalte › Übersetzen).
-- Admin bira vrstu sadržaja i ciljni jezik → baza daje stavke bez teksta na ciljnom jeziku, s izvornim tekstovima na de / hr / en
-- (samo jezici koji za šifru postoje) → admin složi prompt (međuspremnik) → prijevod u KI → lijepljenje → provjera → upis pod ISTIM šiframa.
--   admin_uebersetzen_stand(jezik)                 – po vrsti: ukupno / prevedeno na ciljni jezik
--   admin_uebersetzen_offen(vrsta, jezik, limit)   – sljedeći paket neprevedenog (Katalog-odgovori po pitanju, Katalog-pitanja, Duel po pitanju)
--   admin_uebersetzung_speichern(vrsta, jezik, retci) – upis prijevoda (+ dnevnik admina)
-- Vrste: katalog_antwort, katalog_frage, duell. Lernen ima vlastiti paket (W/S/F, content/lernen/PROMPT_prijevod_jezika.md) – 63-06b.
-- Izvor: master de + hr + en (Kresimir 5. 12.); prijevod bez aliasa i bez Wikipedije; qa = 'ki' (pregled kasnije).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create or replace function public.admin_uebersetzen_stand(p_sprache text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'katalog_antwort', (select jsonb_build_object('gesamt', count(*),
                          'fertig', count(*) filter (where exists (select 1 from public.katalog_antworten_text t
                                                                    where t.edition = a.edition and t.code = a.code and t.sprache = p_sprache)))
                          from public.katalog_antworten a
                          join public.katalog_fragen f on f.edition = a.edition and f.code = a.frage_code
                         where a.aktiv and a.status <> 'Neaktivno' and f.aktiv),
    'katalog_frage', (select jsonb_build_object('gesamt', count(*),
                        'fertig', count(*) filter (where exists (select 1 from public.katalog_fragen_text t
                                                                  where t.edition = f.edition and t.code = f.code and t.sprache = p_sprache)))
                        from public.katalog_fragen f where f.aktiv),
    'duell', (select jsonb_build_object('gesamt', count(*),
                'fertig', count(*) filter (where exists (select 1 from public.duell_texte t where t.code = d.id and t.sprache = p_sprache)))
                from public.duell_fragen d where d.aktiv and not d.test));
end;
$$;

-- sljedeći paket: stavke bez teksta na ciljnom jeziku; izvorni tekstovi de / hr / en (koji postoje)
create or replace function public.admin_uebersetzen_offen(p_art text, p_sprache text, p_limit int default 200)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  v_lim int := greatest(1, least(coalesce(p_limit, 200), 1000));
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_sprache is null or p_sprache !~ '^[a-z]{2}$' then raise exception 'admin:sprache'; end if;

  if p_art = 'katalog_antwort' then
    -- po pitanju (pitanje jednom kao naslov); cijela pitanja dok se ne skupi ~limit odgovora
    return coalesce((
      select jsonb_agg(jsonb_build_object(
               'code', q.code, 'frage', q.texte,
               'antworten', q.antworten) order by q.code)
        from (
          select f.code,
                 (select jsonb_object_agg(t.sprache, t.frage) from public.katalog_fragen_text t
                   where t.edition = f.edition and t.code = f.code and t.sprache in ('de', 'hr', 'en')) as texte,
                 o.antworten, o.n,
                 sum(o.n) over (order by f.code) as kum
            from public.katalog_fragen f
            cross join lateral (
              select count(*) as n,
                     jsonb_agg(jsonb_build_object('code', a.code,
                       'texte', (select jsonb_object_agg(t.sprache, t.name) from public.katalog_antworten_text t
                                  where t.edition = a.edition and t.code = a.code and t.sprache in ('de', 'hr', 'en')))
                       order by a.code) as antworten
                from public.katalog_antworten a
               where a.edition = f.edition and a.frage_code = f.code and a.aktiv and a.status <> 'Neaktivno'
                 and not exists (select 1 from public.katalog_antworten_text t
                                  where t.edition = a.edition and t.code = a.code and t.sprache = p_sprache)) o
           where f.aktiv and o.n > 0) q
       where q.kum - q.n < v_lim), '[]'::jsonb);

  elsif p_art = 'katalog_frage' then
    return coalesce((
      select jsonb_agg(jsonb_build_object('code', x.code, 'texte', x.texte) order by x.code)
        from (select f.code,
                     (select jsonb_object_agg(t.sprache, jsonb_build_object('frage', t.frage, 'grenzen', t.grenzen))
                        from public.katalog_fragen_text t
                       where t.edition = f.edition and t.code = f.code and t.sprache in ('de', 'hr', 'en')) as texte
                from public.katalog_fragen f
               where f.aktiv
                 and not exists (select 1 from public.katalog_fragen_text t where t.edition = f.edition and t.code = f.code and t.sprache = p_sprache)
               order by f.code limit v_lim) x), '[]'::jsonb);

  elsif p_art = 'duell' then
    -- limit = broj pitanja (svako s 4 odgovora i objašnjenjima)
    return coalesce((
      select jsonb_agg(jsonb_build_object(
               'code', x.id, 'typ', x.typ,
               'texte', (select jsonb_object_agg(t.sprache, t.text) from public.duell_texte t
                          where t.code = x.id and t.sprache in ('de', 'hr', 'en')),
               'optionen', (select jsonb_agg(jsonb_build_object('code', o.code, 'richtig', o.richtig,
                              'texte', (select jsonb_object_agg(t.sprache, jsonb_build_object('text', t.text, 'erklaerung', t.erklaerung))
                                          from public.duell_texte t where t.code = o.code and t.sprache in ('de', 'hr', 'en')))
                              order by o.nr)
                              from public.duell_optionen o where o.frage_id = x.id)) order by x.id)
        from (select d.id, d.typ from public.duell_fragen d
               where d.aktiv and not d.test
                 and not exists (select 1 from public.duell_texte t where t.code = d.id and t.sprache = p_sprache)
               order by d.id limit least(v_lim, 200)) x), '[]'::jsonb);
  end if;
  raise exception 'admin:art';
end;
$$;

-- upis prijevoda: p_zeilen = [{ code, text, erklaerung? }] (samo šifre koje postoje; postojeći prijevod se zamjenjuje)
create or replace function public.admin_uebersetzung_speichern(p_art text, p_sprache text, p_zeilen jsonb)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  n int := 0;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_sprache is null or p_sprache !~ '^[a-z]{2}$' then raise exception 'admin:sprache'; end if;

  if p_art = 'katalog_antwort' then
    insert into public.katalog_antworten_text as t (edition, code, sprache, name, qa)
    select a.edition, a.code, p_sprache, btrim(z ->> 'text'), 'ki'
      from jsonb_array_elements(p_zeilen) z
      join public.katalog_antworten a on a.code = z ->> 'code'
     where coalesce(btrim(z ->> 'text'), '') <> ''
    on conflict (edition, code, sprache) do update set name = excluded.name, qa = 'ki', version = t.version + 1, geaendert = now();
    get diagnostics n = row_count;
  elsif p_art = 'katalog_frage' then
    insert into public.katalog_fragen_text as t (edition, code, sprache, frage, grenzen, qa)
    select f.edition, f.code, p_sprache, btrim(z ->> 'text'), nullif(btrim(coalesce(z ->> 'erklaerung', '')), ''), 'ki'
      from jsonb_array_elements(p_zeilen) z
      join public.katalog_fragen f on f.code = z ->> 'code'
     where coalesce(btrim(z ->> 'text'), '') <> ''
    on conflict (edition, code, sprache) do update set frage = excluded.frage, grenzen = excluded.grenzen, qa = 'ki', version = t.version + 1, geaendert = now();
    get diagnostics n = row_count;
  elsif p_art = 'duell' then
    insert into public.duell_texte as t (code, sprache, text, erklaerung, qa)
    select z ->> 'code', p_sprache, btrim(z ->> 'text'), nullif(btrim(coalesce(z ->> 'erklaerung', '')), ''), 'ki'
      from jsonb_array_elements(p_zeilen) z
     where coalesce(btrim(z ->> 'text'), '') <> ''
       and (exists (select 1 from public.duell_fragen d where d.id = z ->> 'code')
            or exists (select 1 from public.duell_optionen o where o.code = z ->> 'code'))
    on conflict (code, sprache) do update set text = excluded.text, erklaerung = excluded.erklaerung, qa = 'ki', version = t.version + 1, geaendert = now();
    get diagnostics n = row_count;
  else
    raise exception 'admin:art';
  end if;
  perform public.admin_protokoll_schreiben('uebersetzt', null, p_art, jsonb_build_object('sprache', p_sprache, 'n', n));
  return jsonb_build_object('gespeichert', n);
end;
$$;

revoke all on function public.admin_uebersetzen_stand(text), public.admin_uebersetzen_offen(text, text, int),
  public.admin_uebersetzung_speichern(text, text, jsonb) from public, anon;
grant execute on function public.admin_uebersetzen_stand(text), public.admin_uebersetzen_offen(text, text, int),
  public.admin_uebersetzung_speichern(text, text, jsonb) to authenticated;

notify pgrst, 'reload schema';

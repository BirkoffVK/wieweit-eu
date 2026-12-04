-- Sprint 63-06d (odluke Kresimira 5. 12. 2026): Lernen u prijevodu iz admina (Übersetzung › Batch) – isti tijek kao Katalog i Duel.
-- Paket = pojmovi bez riječi na ciljnom jeziku; po pojmu: riječ (W), rečenice s prazninom i 3 ometača (S), opis (F) na de / hr / en
-- (master 0) + leksikon ometača (riječi svih šifri ometača na de / hr / en). Pravila kao pilot es-ES (content/lernen/PROMPT_prijevod_jezika.md).
--   admin_lernen_offen(jezik, limit, nakon)  – sljedeći paket (nastavak iza zadnje šifre pojma)
--   admin_lernen_speichern(jezik, w, s, f)   – upis riječi, rečenica i opisa (qa = 'ki') + dnevnik
--   admin_uebersetzen_stand – + Lernen (pojmovi s riječi na ciljnom jeziku)
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create or replace function public.admin_lernen_offen(p_sprache text, p_limit int default 30, p_nach text default null)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  v_kods text[];
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_sprache is null or p_sprache !~ '^[a-z]{2}$' then raise exception 'admin:sprache'; end if;
  select array_agg(b.kod order by b.kod) into v_kods
    from (select b.kod from public.lern_begriffe b
           where b.aktiv and (p_nach is null or b.kod > p_nach)
             and exists (select 1 from public.lern_woerter w where w.kod = b.kod and w.sprache = 'de' and w.aktiv)
             -- otvoren dok nedostaje riječ, bilo koja rečenica ili opis na ciljnom jeziku (neispravni retci se vraćaju)
             and (not exists (select 1 from public.lern_woerter w where w.kod = b.kod and w.sprache = p_sprache)
                  or exists (select 1 from public.lern_saetze s where s.kod = b.kod and s.sprache = 'de' and s.aktiv
                               and not exists (select 1 from public.lern_saetze x where x.satz_id = s.satz_id and x.sprache = p_sprache))
                  or exists (select 1 from public.lern_fragen f join public.lern_fragen_text t on t.frage_id = f.frage_id and t.sprache = 'de'
                              where f.kod = b.kod and f.aktiv
                                and not exists (select 1 from public.lern_fragen_text x where x.frage_id = f.frage_id and x.sprache = p_sprache)))
           order by b.kod limit greatest(1, least(coalesce(p_limit, 30), 200))) b;
  if v_kods is null then return jsonb_build_object('begriffe', '[]'::jsonb, 'lex', '[]'::jsonb); end if;

  return jsonb_build_object(
    'begriffe', (select jsonb_agg(jsonb_build_object(
        'kod', b.kod, 'vrsta', b.vrsta, 'meaning', b.meaning,
        'woerter', (select jsonb_object_agg(w.sprache, coalesce(w.anzeige, w.lema)) from public.lern_woerter w
                     where w.kod = b.kod and w.sprache in ('de', 'hr', 'en') and w.aktiv),
        'saetze', coalesce((select jsonb_agg(jsonb_build_object('id', x.satz_id, 'texte', x.texte) order by x.satz_id)
                     from (select s.satz_id,
                                  jsonb_object_agg(s.sprache, jsonb_build_object('satz', s.satz,
                                    'ablenker', (select string_agg((a ->> 'kod') || ':' || (a ->> 'form'), '|' order by ai)
                                                   from jsonb_array_elements(s.ablenker) with ordinality y(a, ai)))) as texte
                             from public.lern_saetze s
                            where s.kod = b.kod and s.sprache in ('de', 'hr', 'en') and s.aktiv
                            group by s.satz_id) x), '[]'::jsonb),
        'frage', (select jsonb_build_object('id', f.frage_id, 'ablenker', to_jsonb(f.ablenker),
                           'texte', (select jsonb_object_agg(t.sprache, t.text) from public.lern_fragen_text t
                                      where t.frage_id = f.frage_id and t.sprache in ('de', 'hr', 'en') and t.aktiv))
                    from public.lern_fragen f where f.kod = b.kod and f.aktiv order by f.frage_id limit 1))
        order by b.kod)
      from public.lern_begriffe b where b.kod = any (v_kods)),
    -- leksikon: pojmovi paketa + sve šifre ometača iz rečenica i opisa
    'lex', (select jsonb_agg(jsonb_build_object('kod', c.kod, 'vrsta', b.vrsta,
               'woerter', (select jsonb_object_agg(w.sprache, coalesce(w.anzeige, w.lema)) from public.lern_woerter w
                            where w.kod = c.kod and w.sprache in ('de', 'hr', 'en') and w.aktiv)) order by c.kod)
              from (select distinct k as kod from (
                      select unnest(v_kods) as k
                      union select a ->> 'kod' from public.lern_saetze s, jsonb_array_elements(s.ablenker) a
                                where s.kod = any (v_kods) and s.sprache = 'de'
                      union select unnest(f.ablenker) from public.lern_fragen f where f.kod = any (v_kods)) u where k is not null) c
              join public.lern_begriffe b on b.kod = c.kod));
end;
$$;

-- upis: p_w = [{ kod, anzeige, lema, falsch: [..] }], p_s = [{ satz_id, kod, satz, loesung, ablenker: [{kod, form}] }], p_f = [{ frage_id, text }]
create or replace function public.admin_lernen_speichern(p_sprache text, p_w jsonb, p_s jsonb, p_f jsonb)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  n_w int; n_s int; n_f int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_sprache is null or p_sprache !~ '^[a-z]{2}$' then raise exception 'admin:sprache'; end if;

  insert into public.lern_woerter as w (kod, sprache, lema, anzeige, falsch, qa)
  select z ->> 'kod', p_sprache, btrim(z ->> 'lema'), btrim(z ->> 'anzeige'),
         coalesce((select array_agg(btrim(x)) from jsonb_array_elements_text(z -> 'falsch') x), '{}'), 'ki'
    from jsonb_array_elements(coalesce(p_w, '[]')) z
   where coalesce(btrim(z ->> 'anzeige'), '') <> '' and exists (select 1 from public.lern_begriffe b where b.kod = z ->> 'kod')
  on conflict (kod, sprache) do update set lema = excluded.lema, anzeige = excluded.anzeige, falsch = excluded.falsch, qa = 'ki',
    version = w.version + 1, geaendert = now();
  get diagnostics n_w = row_count;

  insert into public.lern_saetze as s (satz_id, sprache, kod, satz, loesung, ablenker, qa)
  select z ->> 'satz_id', p_sprache, z ->> 'kod', btrim(z ->> 'satz'), btrim(z ->> 'loesung'), coalesce(z -> 'ablenker', '[]'), 'ki'
    from jsonb_array_elements(coalesce(p_s, '[]')) z
   where coalesce(btrim(z ->> 'satz'), '') <> '' and exists (select 1 from public.lern_begriffe b where b.kod = z ->> 'kod')
  on conflict (satz_id, sprache) do update set satz = excluded.satz, loesung = excluded.loesung, ablenker = excluded.ablenker, qa = 'ki',
    version = s.version + 1, geaendert = now();
  get diagnostics n_s = row_count;

  insert into public.lern_fragen_text as t (frage_id, sprache, text, ablenker, qa)
  select z ->> 'frage_id', p_sprache, btrim(z ->> 'text'),
         (select array_agg(x) from jsonb_array_elements_text(z -> 'ablenker') x), 'ki'
    from jsonb_array_elements(coalesce(p_f, '[]')) z
   where coalesce(btrim(z ->> 'text'), '') <> '' and exists (select 1 from public.lern_fragen f where f.frage_id = z ->> 'frage_id')
  on conflict (frage_id, sprache) do update set text = excluded.text, ablenker = excluded.ablenker, qa = 'ki',
    version = t.version + 1, geaendert = now();
  get diagnostics n_f = row_count;

  perform public.admin_protokoll_schreiben('uebersetzt', null, 'lernen', jsonb_build_object('sprache', p_sprache, 'w', n_w, 's', n_s, 'f', n_f));
  return jsonb_build_object('gespeichert', n_w + n_s + n_f, 'w', n_w, 's', n_s, 'f', n_f);
end;
$$;

-- stanje: + Lernen (izvor: 20261205210000_sprint63_06_uebersetzen.sql)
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
                from public.duell_fragen d where d.aktiv and not d.test),
    'lernen', (select jsonb_build_object('gesamt', count(*),
                 'fertig', count(*) filter (where exists (select 1 from public.lern_woerter w where w.kod = b.kod and w.sprache = p_sprache)))
                 from public.lern_begriffe b where b.aktiv));
end;
$$;

revoke all on function public.admin_lernen_offen(text, int, text), public.admin_lernen_speichern(text, jsonb, jsonb, jsonb) from public, anon;
grant execute on function public.admin_lernen_offen(text, int, text), public.admin_lernen_speichern(text, jsonb, jsonb, jsonb) to authenticated;

notify pgrst, 'reload schema';

-- Sprint 64-03c (Kresimir 5. 12. 2026: „sav sadržaj mora moći biti na jeziku igrača“): rečenice kolodvora kroz Übersetzung › Batch.
--   admin_netz_offen(p_sprache, p_limit, p_nach)  – rečenice bez prijevoda na ciljni jezik (šifra N:<igra>:<kolodvor>), uz izvor (jezik igre + hr/en
--                                                   ako postoje) i popis naziva kolodvora na ciljnom jeziku (egzonimi iz 64-03b) – KI ih mora koristiti
--   admin_netz_uebersetzung_speichern(p_sprache, p_zeilen) – upis prijevoda (qa = 'ki'); naziv na tom jeziku ostaje; ljudski tekst se ne prepisuje
--   admin_uebersetzen_stand                        – dopunjeno: 'netz'
-- Pozdrav se ne prevodi (ostaje izvoran – odluka Kresimira 5. 12. 2026).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create or replace function public.admin_netz_offen(p_sprache text, p_limit int default 40, p_nach text default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_sprache is null or p_sprache !~ '^[a-z]{2}$' then raise exception 'admin:sprache'; end if;
  return jsonb_build_object(
    'zeilen', coalesce((select jsonb_agg(z order by z ->> 'code') from (
        select jsonb_build_object(
                 'code', 'N:' || x.spiel || ':' || x.ort,
                 'name', o.name,
                 'texte', (select jsonb_object_agg(q.sprache, q.text) from public.netz_texte q
                            where q.spiel = x.spiel and q.ort = x.ort and q.text <> '' and q.sprache in (left(s.sprache, 2), 'de', 'hr', 'en') and q.sprache <> p_sprache)) z
          from public.netz_texte x
          join public.spiele s on s.id = x.spiel
          join public.netz_orte o on o.spiel = x.spiel and o.id = x.ort and o.aktiv
         where x.sprache = left(s.sprache, 2) and x.text <> '' and x.sprache <> p_sprache
           and not exists (select 1 from public.netz_texte t where t.spiel = x.spiel and t.ort = x.ort and t.sprache = p_sprache and t.text <> '')
           and (p_nach is null or 'N:' || x.spiel || ':' || x.ort > p_nach)
         order by 'N:' || x.spiel || ':' || x.ort
         limit greatest(1, least(coalesce(p_limit, 40), 200))) t), '[]'::jsonb),
    -- izvorni naziv → naziv na ciljnom jeziku (samo gdje postoji egzonim)
    'namen', coalesce((select jsonb_object_agg(o.name, t.name) from public.netz_texte t
                        join public.netz_orte o on o.spiel = t.spiel and o.id = t.ort
                       where t.sprache = p_sprache and t.name is not null), '{}'::jsonb)
  );
end;
$$;
revoke all on function public.admin_netz_offen(text, int, text) from public, anon;
grant execute on function public.admin_netz_offen(text, int, text) to authenticated;

-- p_zeilen = [{ "code": "N:de:koeln", "text": "…" }]
create or replace function public.admin_netz_uebersetzung_speichern(p_sprache text, p_zeilen jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  z jsonb;
  v_spiel text;
  v_ort text;
  v_text text;
  n int := 0;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_sprache is null or p_sprache !~ '^[a-z]{2}$' then raise exception 'admin:sprache'; end if;
  for z in select * from jsonb_array_elements(coalesce(p_zeilen, '[]'::jsonb)) loop
    v_spiel := split_part(z ->> 'code', ':', 2);
    v_ort := split_part(z ->> 'code', ':', 3);
    v_text := btrim(coalesce(z ->> 'text', ''));
    if split_part(z ->> 'code', ':', 1) <> 'N' or v_text = '' or length(v_text) > 400 then continue; end if;
    if not exists (select 1 from public.netz_orte where spiel = v_spiel and id = v_ort) then continue; end if;
    insert into public.netz_texte as x (spiel, ort, sprache, text, qa, geaendert)
    values (v_spiel, v_ort, p_sprache, v_text, 'ki', now())
    on conflict (spiel, ort, sprache) do update set text = excluded.text, qa = 'ki', geaendert = now()
    where x.text = '' or x.qa = 'ki';                 -- ljudski tekst se ne prepisuje
    n := n + 1;
  end loop;
  perform public.admin_protokoll_schreiben('uebersetzt', null, 'netz', jsonb_build_object('sprache', p_sprache, 'n', n));
  return jsonb_build_object('gespeichert', n);
end;
$$;
revoke all on function public.admin_netz_uebersetzung_speichern(text, jsonb) from public, anon;
grant execute on function public.admin_netz_uebersetzung_speichern(text, jsonb) to authenticated;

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
                 from public.lern_begriffe b where b.aktiv),
    -- 64-03c: rečenice kolodvora (izvor = tekst na jeziku igre)
    'netz', (select jsonb_build_object('gesamt', count(*),
               'fertig', count(*) filter (where exists (select 1 from public.netz_texte z
                                                         where z.spiel = x.spiel and z.ort = x.ort and z.sprache = p_sprache and z.text <> '')))
               from public.netz_texte x
               join public.spiele s on s.id = x.spiel
               join public.netz_orte o on o.spiel = x.spiel and o.id = x.ort and o.aktiv
              where x.sprache = left(s.sprache, 2) and x.text <> ''));
end;
$$;

notify pgrst, 'reload schema';

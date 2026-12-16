-- Sprint 92-07 (odluke Kresimira 15. 12. 2026): generator razlikovnih riječi (`kurz`) – računa Edge `fahrt` radnja `razlikovne`
-- istim kodom kao igra (lib/erkennen.ts razlikovneRijeci), baza samo daje popise i upisuje. Samo service_role (Edge provjerava admina).
-- Upis u dijelovima (po N pitanja po pozivu) i samo retci kojima se `kurz` stvarno mijenja; `kurz_rucno` se ne dira.
-- Na tablici nema okidača za UPDATE – upis ne mijenja inhalt_verzija.

-- sljedećih p_limit pitanja skupine iza kursora p_od („edition:code“), s aktivnim odgovorima na jeziku p_sprache
create or replace function public.admin_kurz_quelle(p_zielgruppe text, p_sprache text, p_od text default '', p_limit int default 40)
returns jsonb
language sql stable security definer set search_path = ''
as $$
  with f as (
    select edition, code, edition || ':' || code as q
      from public.katalog_fragen
     where zielgruppe = p_zielgruppe and edition || ':' || code > coalesce(p_od, '')
     order by edition || ':' || code
     limit least(greatest(coalesce(p_limit, 40), 1), 200))
  select jsonb_build_object(
    'fragen', coalesce((
      select jsonb_agg(jsonb_build_object('q', f.q, 'a', coalesce((
               select jsonb_agg(jsonb_build_object('e', a.edition, 'c', a.code, 'n', t.name, 'a', coalesce(to_jsonb(t.aliase), '[]'::jsonb),
                                                   'h', t.kurz_rucno) order by a.code)
                 from public.katalog_antworten a
                 join public.katalog_antworten_text t on t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = p_sprache
                where a.edition = f.edition and a.zielgruppe = p_zielgruppe and a.frage_code = f.code and a.aktiv and a.status <> 'Neaktivno'
                  and coalesce(btrim(t.name), '') <> ''), '[]'::jsonb)) order by f.q)
        from f), '[]'::jsonb),
    'weiter', (select max(q) from f),
    'kraj', (select count(*) from f) < least(greatest(coalesce(p_limit, 40), 1), 200));
$$;

-- p_daten: [{ e: edition, c: code, r: [riječi] }] → broj stvarno promijenjenih redaka
create or replace function public.admin_kurz_setzen(p_zielgruppe text, p_sprache text, p_daten jsonb)
returns int
language sql security definer set search_path = ''
as $$
  with d as (
    select x ->> 'e' as e, x ->> 'c' as c, array(select jsonb_array_elements_text(coalesce(x -> 'r', '[]'::jsonb))) as r
      from jsonb_array_elements(p_daten) x),
  u as (
    update public.katalog_antworten_text t set kurz = d.r
      from d
     where t.edition = d.e and t.zielgruppe = p_zielgruppe and t.code = d.c and t.sprache = p_sprache
       and not t.kurz_rucno and t.kurz is distinct from d.r
    returning 1)
  select count(*)::int from u;
$$;

-- stanje za admin: koliko aktivnih odgovora skupine i jezika ima generiran / ručni kurz
create or replace function public.admin_kurz_stand(p_zielgruppe text, p_sprache text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (select jsonb_build_object('odgovora', count(*), 'generirano', count(t.kurz), 'rucno', count(*) filter (where t.kurz_rucno),
                                    's_rijecima', count(*) filter (where cardinality(t.kurz) > 0))
            from public.katalog_antworten a
            join public.katalog_antworten_text t on t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = p_sprache
           where a.zielgruppe = p_zielgruppe and a.aktiv and a.status <> 'Neaktivno');
end;
$$;

revoke all on function public.admin_kurz_quelle(text, text, text, int) from public, anon, authenticated;
revoke all on function public.admin_kurz_setzen(text, text, jsonb) from public, anon, authenticated;
grant execute on function public.admin_kurz_quelle(text, text, text, int) to service_role;
grant execute on function public.admin_kurz_setzen(text, text, jsonb) to service_role;
-- stanje čita admin izravno (provjera is_admin u funkciji)
revoke all on function public.admin_kurz_stand(text, text) from public, anon;
grant execute on function public.admin_kurz_stand(text, text) to authenticated, service_role;

-- Sprint 63-06c (odluke Kresimira 5. 12. 2026): prijevod kao zasebna opcija admina – izvoz SVIH paketa za Batch API (Claude / ChatGPT, isti prompt).
-- admin_uebersetzen_offen dobiva p_nach (nastavak iza zadnje šifre) – admin prolazi kroz sav nepreveden sadržaj paket po paket.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

drop function if exists public.admin_uebersetzen_offen(text, text, int);

-- sljedeći paket: stavke bez teksta na ciljnom jeziku; izvorni tekstovi de / hr / en (koji postoje)
-- 63-06c: p_nach = nastavak iza zadnje šifre prethodnog paketa (izvoz svih paketa za batch)
create or replace function public.admin_uebersetzen_offen(p_art text, p_sprache text, p_limit int default 200, p_nach text default null)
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
           where f.aktiv and o.n > 0 and (p_nach is null or f.code > p_nach)) q
       where q.kum - q.n < v_lim), '[]'::jsonb);

  elsif p_art = 'katalog_frage' then
    return coalesce((
      select jsonb_agg(jsonb_build_object('code', x.code, 'texte', x.texte) order by x.code)
        from (select f.code,
                     (select jsonb_object_agg(t.sprache, jsonb_build_object('frage', t.frage, 'grenzen', t.grenzen))
                        from public.katalog_fragen_text t
                       where t.edition = f.edition and t.code = f.code and t.sprache in ('de', 'hr', 'en')) as texte
                from public.katalog_fragen f
               where f.aktiv and (p_nach is null or f.code > p_nach)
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
               where d.aktiv and not d.test and (p_nach is null or d.id > p_nach)
                 and not exists (select 1 from public.duell_texte t where t.code = d.id and t.sprache = p_sprache)
               order by d.id limit least(v_lim, 200)) x), '[]'::jsonb);
  end if;
  raise exception 'admin:art';
end;
$$;

revoke all on function public.admin_uebersetzen_offen(text, text, int, text) from public, anon;
grant execute on function public.admin_uebersetzen_offen(text, text, int, text) to authenticated;

notify pgrst, 'reload schema';

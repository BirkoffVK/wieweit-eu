-- Sprint 74-08 (9. 12. 2026, Kresimir: „na pregledu izdanja odvojiti pitanja i odgovore za vožnje i duel pitanja“;
-- „duell pitanja će isto imati izdanja … po kombinaciji zemlja jezik“): admin_izdanja_pregled vraća i duel.
-- Duel danas: izdanje (duell_fragen.edition) × jezik teksta (duell_texte) – pitanja, aktivna, s tekstom na tom jeziku; master = duell_fragen.sprache.
-- Kad duel dobije ciljne skupine, ovdje se dodaje skupina (isti oblik kao vožnja).
begin;

create or replace function public.admin_izdanja_pregled()
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (
    with zahlen as (select * from public.katalog_izdanja_zahlen()),
    d_ed as (
      select f.edition, count(*)::int as fragen, (count(*) filter (where f.aktiv))::int as aktiv, min(f.sprache) as master
        from public.duell_fragen f group by f.edition
    ),
    d_txt as (
      select f.edition, t.sprache, count(*)::int as mit_text
        from public.duell_fragen f join public.duell_texte t on t.code = f.id and coalesce(btrim(t.text), '') <> ''
       group by f.edition, t.sprache
    )
    select jsonb_build_object(
      'heute', (now() at time zone 'Europe/Berlin')::date,
      'editionen', coalesce((select jsonb_agg(jsonb_build_object('edition', e.edition, 'name', e.name) order by e.edition)
                               from public.katalog_editionen e), '[]'::jsonb),
      'zielgruppen', coalesce((
        select jsonb_agg(jsonb_build_object(
                 'id', z.id, 'name', z.name, 'sprache', z.sprache, 'aktiv', z.aktiv,
                 'spiele', coalesce((select jsonb_agg(s.id order by s.id) from public.spiele s where s.zielgruppe = z.id), '[]'::jsonb),
                 'izdanja', coalesce((
                   select jsonb_agg(jsonb_build_object(
                            'edition', x.edition, 'status', coalesce(st.status, 'in_arbeit'), 'geaendert', st.geaendert,
                            'fragen', x.fragen, 'inaktiv', x.inaktiv, 'freigegeben', x.freigegeben,
                            'unvollstaendig', x.unvollstaendig, 'antworten_ohne_name', x.antworten_ohne_name,
                            'von', x.von, 'bis', x.bis) order by x.edition)
                     from zahlen x
                     left join public.katalog_izdanje_status st on st.zielgruppe = x.zielgruppe and st.edition = x.edition
                    where x.zielgruppe = z.id), '[]'::jsonb))
               order by z.sortierung, z.id)
          from public.zielgruppen z), '[]'::jsonb),
      'duell', coalesce((
        select jsonb_agg(jsonb_build_object(
                 'edition', d.edition, 'fragen', d.fragen, 'aktiv', d.aktiv, 'master', d.master,
                 'sprachen', coalesce((select jsonb_agg(jsonb_build_object('sprache', x.sprache, 'mit_text', x.mit_text)
                                                        order by (x.sprache = d.master) desc, x.sprache)
                                         from d_txt x where x.edition = d.edition), '[]'::jsonb))
               order by d.edition)
          from d_ed d), '[]'::jsonb))
  );
end;
$$;

commit;

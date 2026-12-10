-- Admin › Izdanja: pregled pao na statement timeout (18 s > 8 s, 9. 12. 2026).
-- Uzrok: public.haupt_zielgruppe() računala se za svaki redak duell_fragen (~120.000).
-- Popravak: glavna skupina jednom u varijablu (isto kao admin_duell_izdanje_status_setzen). Brojanje tekstova duela kao spoj (duell_texte PK code+sprache) umjesto exists po retku. Ostalo nepromijenjeno.

create or replace function public.admin_izdanja_pregled()
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare
  v_haupt text := public.haupt_zielgruppe();
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (
    with zahlen as (select * from public.katalog_izdanja_zahlen()),
    -- 75-06b: duel po ciljnoj skupini (ed_01 bez skupine = glavna skupina igre); tekst na jeziku skupine
    d_q as (
      select coalesce(f.zielgruppe, v_haupt) as zg, f.edition, f.id, f.aktiv
        from public.duell_fragen f
    ),
    d_n as (
      select q.zg, q.edition, count(*)::int as fragen, (count(*) filter (where q.aktiv))::int as aktiv, count(t.code)::int as mit_text
        from d_q q
        left join public.zielgruppen z on z.id = q.zg
        left join public.duell_texte t on t.code = q.id and t.sprache = z.sprache and coalesce(btrim(t.text), '') <> ''
       group by q.zg, q.edition
    )
    select jsonb_build_object(
      'heute', (now() at time zone 'Europe/Berlin')::date,
      'editionen', coalesce((select jsonb_agg(jsonb_build_object('edition', e.edition, 'name', e.name) order by e.edition)
                               from public.katalog_editionen e), '[]'::jsonb),
      'zielgruppen', coalesce((
        select jsonb_agg(jsonb_build_object(
                 'id', z.id, 'name', z.name, 'sprache', z.sprache, 'aktiv', z.aktiv,
                 -- 75-06c: igra skupine – glavna skupina igre ili aktivna skupina (pitanja dana u aktivnim glavnim igrama)
                 'spiele', coalesce((select jsonb_agg(s.id order by s.id) from public.spiele s
                                      where s.zielgruppe = z.id or (z.aktiv and s.aktiv and s.art = 'haupt')), '[]'::jsonb),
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
        select jsonb_agg(jsonb_build_object('zielgruppe', n.zg, 'edition', n.edition, 'status', coalesce(st.status, 'in_arbeit'),
                                            'fragen', n.fragen, 'aktiv', n.aktiv, 'mit_text', n.mit_text)
               order by (select z.sortierung from public.zielgruppen z where z.id = n.zg), n.edition)
          from d_n n left join public.duell_izdanje_status st on st.zielgruppe = n.zg and st.edition = n.edition), '[]'::jsonb))
  );
end;
$$;

notify pgrst, 'reload schema';

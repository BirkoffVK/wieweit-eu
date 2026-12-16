-- 15. 12. 2026: admin_izdanja_pregled – tekstovi duela brojeni preko indeksa.
begin;

CREATE OR REPLACE FUNCTION public.admin_izdanja_pregled()
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  -- 77-06c: zadani izvor = izvor prve aktivne igre (umjesto glavne ciljne skupine)
  v_haupt text := (select i.quellen->0->>'quelle' from public.igre i where i.aktiv order by i.reihenfolge, i.nr limit 1);
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (
    with zahlen as materialized (select * from public.katalog_izdanja_zahlen(null, null, false)), -- jednom, ne po izvoru (71 × 0,1 s) -- 15. 12. 2026: bez provjere naziva odgovora (gumb „Provjeri“)
    -- 75-06b: duel po ciljnoj skupini (ed_01 bez skupine = glavna skupina igre); tekst na jeziku skupine
    d_q as (
      select coalesce(f.zielgruppe, v_haupt) as zg, f.edition, f.id, f.aktiv
        from public.duell_fragen f
    ),
    d_n as (
      -- 15. 12. 2026: tekst preko indeksa (code, sprache) – spajanje s 4 mil. tekstova trajalo je 7 s
      select q.zg, q.edition, count(*)::int as fragen, (count(*) filter (where q.aktiv))::int as aktiv,
             (count(*) filter (where exists (select 1 from public.duell_texte t where t.code = q.id and t.sprache = z.sprache)))::int as mit_text
        from d_q q
        left join public.zielgruppen z on z.id = q.zg
       group by q.zg, q.edition
    )
    select jsonb_build_object(
      'heute', (now() at time zone 'Europe/Berlin')::date,
      'editionen', coalesce((select jsonb_agg(jsonb_build_object('edition', e.edition, 'name', e.name) order by e.edition)
                               from public.katalog_editionen e), '[]'::jsonb),
      'zielgruppen', coalesce((
        select jsonb_agg(jsonb_build_object(
                 'id', z.id, 'name', z.name, 'sprache', z.sprache, 'aktiv', exists (select 1 from public.igre i, jsonb_array_elements(coalesce(i.quellen, '[]'::jsonb)) q where q ->> 'quelle' = z.id),
                 -- 77-06c: igre kojima je ovaj izvor u quellen
                 'spiele', coalesce((select jsonb_agg(i.kod order by i.kod) from public.igre i
                                      where exists (select 1 from jsonb_array_elements(i.quellen) q where q->>'quelle' = z.id)), '[]'::jsonb),
                 -- 87-13: broj aktivnih pitanja po razini
                 'razine', coalesce((select jsonb_object_agg(x.razina, x.n) from (select f.razina, count(*)::int as n from public.katalog_fragen f
                                      where f.zielgruppe = z.id and f.aktiv and f.razina is not null group by f.razina) x), '{}'::jsonb),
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
$function$;

commit;

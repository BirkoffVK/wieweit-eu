-- Sprint 107-11 (27. 12. 2026): admin_duel_stanje čitala je pitanja jezika tri puta i weiche_fragen dva puta (2,0 s); sada jednom.
create or replace function public.admin_duel_stanje(p_jezik text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare v_tema int := 3 * coalesce(nullif(public.fs_wert('duel_fragen_tema'), 0), 5);   -- kao duell_themen
        v_wk jsonb := public.weiche_konst();
        v_ed text := (select max(edition) from public.katalog_gruppen where ober is null);
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (
    with f as materialized (
      select d.id, d.zielgruppe, d.edition, d.aktiv, d.sprache, d.bereich, coalesce(d.thema, d.bereich) as tema
        from public.duell_fragen d where public.duell_quelle_jezik(d.zielgruppe) = p_jezik),
    x as (select f.zielgruppe, f.edition, count(*) as ukupno, count(*) filter (where f.aktiv) as aktiv,
                 count(t.code) filter (where coalesce(btrim(t.text), '') <> '') as tekst
            from f left join public.duell_texte t on t.code = f.id and t.sprache = f.sprache
           group by f.zielgruppe, f.edition),
    te as (select f.tema, count(*) as n from f where f.aktiv group by f.tema),
    w as materialized (
      select bereich, count(*) as sve, count(*) filter (where grund is null) as ok, count(*) filter (where grund = 'verweis') as v,
             count(*) filter (where grund = 'nicht_dazu') as nd
        from public.weiche_fragen where jezik = p_jezik group by bereich)
    select jsonb_build_object(
      'jezik', p_jezik,
      'izdanja', coalesce((
        select jsonb_agg(jsonb_build_object('skupina', x.zielgruppe, 'edition', x.edition, 'ukupno', x.ukupno, 'aktiv', x.aktiv, 'tekst', x.tekst,
                                            'status', coalesce(s.status, 'in_arbeit')) order by x.zielgruppe, x.edition)
          from x left join public.duell_izdanje_status s on s.zielgruppe = x.zielgruppe and s.edition = x.edition), '[]'::jsonb),
      'tema_min', v_tema,
      'teme', coalesce((
        select jsonb_agg(jsonb_build_object('tema', te.tema, 'naziv', g.name, 'aktiv', te.n) order by te.tema)
          from te left join public.katalog_gruppen g on g.kod = te.tema and g.edition = v_ed and g.ober is null), '[]'::jsonb),
      'weiche_min', (v_wk->>'min_pro_bereich')::int,
      'weiche_wahl', (v_wk->>'bereiche_wahl')::int,
      'weiche', coalesce((
        select jsonb_agg(jsonb_build_object('bereich', b.b, 'fragen', coalesce(w.ok, 0), 'verweis', coalesce(w.v, 0), 'nicht_dazu', coalesce(w.nd, 0)) order by b.n)
          from jsonb_array_elements_text(v_wk->'bereiche') with ordinality b (b, n) left join w on w.bereich = b.b), '[]'::jsonb),
      -- Skretnica osvježena? broj pitanja u weiche_fragen = aktivna duel-pitanja s područjem
      'weiche_ukupno', coalesce((select sum(w.sve) from w), 0),
      'duel_s_podrucjem', (select count(*) from f where f.aktiv and f.bereich is not null)));
end;
$$;

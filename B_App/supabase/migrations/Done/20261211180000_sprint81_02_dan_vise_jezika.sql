-- Sprint 81-02 (Kresimir 11. 12. 2026): dan igre na više jezika. Osnovni jezik ostaje gdje jest (frage, grenzen, n, a, s);
-- dodatni jezici igre (igra_jezici bez prvog) u „l“: pitanje l = {chf: {frage, grenzen}, …}, odgovor l = {chf: {n, a}, …}.
-- Jezik bez prijevoda se izostavlja (igra uzima osnovni). Rijetkost s iz osnovnog jezika. Dan nosi „jezici“ (osnovni prvi).
-- Igre s jednim jezikom: bez „l“ – kao do sada.
begin;

drop function if exists public.tag_fragen_bauen(text[], text);

create or replace function public.tag_fragen_bauen(p_paket text[], p_sprache text, p_dodatni text[] default '{}')
returns jsonb
language sql stable security definer set search_path = ''
as $$
  select jsonb_agg(
           jsonb_strip_nulls(jsonb_build_object(
             'id', f.kat_id,
             'frage', ft.frage,
             'grenzen', coalesce(ft.grenzen, ''),
             'typ', coalesce(f.typ, 'geschlossen'),
             'bereich', coalesce(f.bereich, g.bereich),
             'schwierigkeit', coalesce(st.stufe, 'mittel'),
             -- 81-02: tekst pitanja na dodatnim jezicima
             'l', (select jsonb_object_agg(t2.sprache, jsonb_build_object('frage', t2.frage, 'grenzen', coalesce(t2.grenzen, '')))
                     from public.katalog_fragen_text t2
                    where t2.edition = f.edition and t2.zielgruppe = f.zielgruppe and t2.code = f.code
                      and t2.sprache = any (p_dodatni) and coalesce(btrim(t2.frage), '') <> ''),
             'antworten', coalesce((
               select jsonb_agg(jsonb_strip_nulls(jsonb_build_object('k', x.code, 'n', x.name, 'a', to_jsonb(x.aliase), 's', x.s,
                                                                     'j', case when x.jackpot then 1 end, 'l', x.l))
                                order by x.s, x.name)
                 from (select a.code, t.name, t.aliase, a.jackpot,
                              case when t.pv_monat is null or coalesce(sum(t.pv_monat) over (), 0) <= 0 then 0.95
                                   else round(least(0.95, greatest(0.05, 1 - ln(1 + 100.0 * t.pv_monat / sum(t.pv_monat) over ()) / ln(101)))::numeric, 3)
                              end as s,
                              -- 81-02: naziv i aliasi na dodatnim jezicima
                              (select jsonb_object_agg(t2.sprache, jsonb_strip_nulls(jsonb_build_object('n', t2.name, 'a', to_jsonb(t2.aliase))))
                                 from public.katalog_antworten_text t2
                                where t2.edition = a.edition and t2.zielgruppe = a.zielgruppe and t2.code = a.code
                                  and t2.sprache = any (p_dodatni) and coalesce(btrim(t2.name), '') <> '') as l
                         from public.katalog_antworten a
                         join public.katalog_antworten_text t on t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = p_sprache
                        where a.edition = f.edition and a.zielgruppe = f.zielgruppe and a.frage_code = f.code and a.status <> 'Neaktivno' and a.aktiv) x), '[]'::jsonb)))
           order by k.i)
    from unnest(p_paket) with ordinality k(kat_id, i)
    join public.katalog_fragen f on f.kat_id = k.kat_id
    join public.katalog_fragen_text ft on ft.edition = f.edition and ft.zielgruppe = f.zielgruppe and ft.code = f.code and ft.sprache = p_sprache
    left join public.katalog_gruppen g on g.edition = f.edition and g.kod = f.gruppe
    left join public.katalog_stufen st on st.kat_id = f.kat_id;
$$;

-- raspored_tag: dodatni jezici igre u tag_fragen_bauen, popis jezika u danu
do $$
declare d text := pg_get_functiondef('public.raspored_tag'::regproc);
begin
  if position('public.tag_fragen_bauen(v_p.fragen, v_i.jezik)' in d) = 0 or position('''fragen'', v_fragen);' in d) = 0 then
    raise exception '81-02: raspored_tag nije u očekivanom obliku';
  end if;
  d := replace(d, 'public.tag_fragen_bauen(v_p.fragen, v_i.jezik)',
               'public.tag_fragen_bauen(v_p.fragen, v_i.jezik, (public.igra_jezici(p_igra))[2:]) /* 81-02 */');
  d := replace(d, '''fragen'', v_fragen);', '''fragen'', v_fragen, ''jezici'', to_jsonb(public.igra_jezici(p_igra)));');
  execute d;
end $$;

commit;

-- Sprint 92-06 (odluke Kresimira 15. 12. 2026, O5): lista razlikovnih riječi po odgovoru i jeziku (izvor istine; puni generator 92-07, uređuje admin 92-08).
--   kurz        razlikovne riječi („Garda“ za „Lago di Garda“) – igra na njih pita „Meinst du …?“; null = nije generirano (igra računa sama)
--   kurz_rucno  ručna izmjena u adminu – generator je više ne dira
-- tag_fragen_bauen šalje `r` uz odgovor i u `l` po jeziku (Edge `naJeziku` spaja kao aliase). Stupac s konstantnim zadanim → bez prepisivanja tablice.

alter table public.katalog_antworten_text
  add column if not exists kurz text[],
  add column if not exists kurz_rucno boolean not null default false;

comment on column public.katalog_antworten_text.kurz is '92-06: razlikovne riječi odgovora (null = nije generirano; igra računa iz popisa dana)';
comment on column public.katalog_antworten_text.kurz_rucno is '92-06: kurz uređen ručno u adminu – generator (92-07) ga ne mijenja';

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
                                                                     'j', case when x.jackpot then 1 end, 'l', x.l, 'r', to_jsonb(x.kurz)))
                                order by x.s, x.name)
                 from (select a.code, t.name, t.aliase, a.jackpot, t.kurz,
                              case when t.pv_monat is null or coalesce(sum(t.pv_monat) over (), 0) <= 0 then 0.95
                                   else round(least(0.95, greatest(0.05, 1 - ln(1 + 100.0 * t.pv_monat / sum(t.pv_monat) over ()) / ln(101)))::numeric, 3)
                              end as s,
                              -- 81-02: naziv i aliasi na dodatnim jezicima; 92-06: i razlikovne riječi
                              (select jsonb_object_agg(t2.sprache, jsonb_strip_nulls(jsonb_build_object('n', t2.name, 'a', to_jsonb(t2.aliase), 'r', to_jsonb(t2.kurz))))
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

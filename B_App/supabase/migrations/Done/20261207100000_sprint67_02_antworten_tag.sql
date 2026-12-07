-- Sprint 67-02 (Kresimir 6. 12. 2026): admin Inhalte › Odgovori dana – za jedan dan igre i svako od 8 pitanja:
--   antworten – svi odgovori s popisa (njemački izvor) s brojem službenih vožnji i udjelom (answer_daily_stats), najčešći prvi
--   extra     – priznati odgovori kojih nema u popisu dana (npr. naknadno priznati prijedlozi), s brojem
--   falsch    – nepriznati konačni upisi igrača (journey_answers.canonical is null), grupirani po normalized, s brojem (do 100)
--   leer      – prazna polja; n_total – vožnje s tim pitanjem; fahrten – službene završene vožnje dana
-- Samo čitanje; ništa se ne preračunava (45-P2 „ništa teško često“ – poziva ga samo admin, za jedan dan).

create or replace function public.admin_antworten_tag(p_datum date, p_spiel text default 'de')
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_offer bigint;
  v_fragen jsonb;
  r jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select o.id, c.full_day->'fragen' into v_offer, v_fragen
    from public.daily_offers o
    join public.daily_offer_content c on c.daily_offer_id = o.id
   where o.country = p_spiel and o.game_date = p_datum;
  if v_offer is null then
    return jsonb_build_object('datum', p_datum, 'fahrten', 0, 'fragen', '[]'::jsonb);
  end if;

  with
  j as (select id from public.journeys
         where daily_offer_id = v_offer and superseded_at is null and hin_completed_at is not null),
  ja as (select x.question_id, x.raw_answer, x.normalized, x.canonical
           from public.journey_answers x join j on j.id = x.journey_id
          where x.direction = 'hin'),
  st as (select question_id, canonical, n, n_total, share
           from public.answer_daily_stats
          where daily_offer_id = v_offer and direction = 'hin'),
  fr as (select e.ord::int pos, e.f from jsonb_array_elements(v_fragen) with ordinality e(f, ord))
  select jsonb_build_object(
    'datum', p_datum,
    'fahrten', (select count(*) from j),
    'fragen', coalesce(jsonb_agg(jsonb_build_object(
      'pos', fr.pos,
      'id', fr.f->>'id',
      'frage', fr.f->>'frage',
      'bereich', fr.f->>'bereich',
      'n_total', coalesce((select max(st.n_total) from st where st.question_id = fr.f->>'id'), 0),
      'antworten', (
        select coalesce(jsonb_agg(jsonb_build_object(
                 'n', a->>'n', 'k', a->>'k', 's', (a->>'s')::numeric, 'j', a ? 'j',
                 'anzahl', coalesce(st.n, 0), 'anteil', st.share)
               order by coalesce(st.n, 0) desc, (a->>'s')::numeric), '[]'::jsonb)
          from jsonb_array_elements(fr.f->'antworten') a
          left join st on st.question_id = fr.f->>'id' and st.canonical = a->>'n'),
      'extra', (
        select coalesce(jsonb_agg(jsonb_build_object('n', st.canonical, 'anzahl', st.n, 'anteil', st.share)
               order by st.n desc), '[]'::jsonb)
          from st
         where st.question_id = fr.f->>'id' and st.n > 0
           and not exists (select 1 from jsonb_array_elements(fr.f->'antworten') a where a->>'n' = st.canonical)),
      'falsch', (
        select coalesce(jsonb_agg(jsonb_build_object('text', w.text, 'anzahl', w.anzahl)
               order by w.anzahl desc, w.text), '[]'::jsonb)
          from (select min(ja.raw_answer) text, count(*) anzahl
                  from ja
                 where ja.question_id = fr.f->>'id' and ja.canonical is null and btrim(ja.raw_answer) <> ''
                 group by ja.normalized
                 order by count(*) desc, min(ja.raw_answer)
                 limit 100) w),
      'leer', (select count(*) from ja where ja.question_id = fr.f->>'id' and btrim(ja.raw_answer) = '')
    ) order by fr.pos), '[]'::jsonb))
  into r
  from fr;
  return r;
end;
$$;

revoke all on function public.admin_antworten_tag(date, text) from public, anon;
grant execute on function public.admin_antworten_tag(date, text) to authenticated;

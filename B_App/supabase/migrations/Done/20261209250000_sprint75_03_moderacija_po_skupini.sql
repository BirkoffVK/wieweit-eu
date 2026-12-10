-- Sprint 75-03 (9. 12. 2026, A_Doku/AC_Sprint/Sprint-75): moderacija i Odgovori dana po ciljnoj skupini.
-- admin_frage: pitanje skupine (kat_hrhr_* …) traži se i u daily_offer_gruppe_content; bez prijevoda (već na jeziku skupine).
-- admin_antworten_tag: + p_zielgruppe (zadano glavna skupina igre) – pitanja i vožnje samo te skupine; vraća i popis skupina dana.
begin;

CREATE OR REPLACE FUNCTION public.admin_frage(p_review bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_r public.answer_reviews;
  v_day jsonb;
  v_q jsonb;
  v_z text;      -- 65-04b2: jezik upisa ako nije jezik igre (inače null = izvorni dan)
  v_txt jsonb;   -- 65-04b2: pitanje i granice na jeziku upisa
  v_liste jsonb; -- 65-04b2: [{k, n}] – šifra i naziv na jeziku upisa
  v_gz text;     -- 75-03: skupina čije je pitanje (daily_offer_gruppe_content) – već na njenom jeziku
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_review_erlaubt(p_review) then raise exception 'nur für Admin'; end if; -- 44-06: igra koju admin smije
  select * into v_r from public.answer_reviews where id = p_review;
  if not found then raise exception 'Eintrag % nicht gefunden', p_review; end if;
  select c.full_day into v_day from public.daily_offer_content c where c.daily_offer_id = v_r.daily_offer_id;

  select s.q into v_q
    from (
      select value as q from jsonb_array_elements(coalesce(v_day -> 'fragen', v_day -> 'hin', '[]'::jsonb))
    ) s
   where s.q ->> 'id' = v_r.question_id
   limit 1;
  -- 75-03: pitanje ciljne skupine (kat_hrhr_* …) nije u full_day – traži se u pitanjima skupina toga dana
  if v_q is null then
    select e.q, c.zielgruppe into v_q, v_gz
      from public.daily_offer_gruppe_content c, jsonb_array_elements(c.fragen) e(q)
     where c.daily_offer_id = v_r.daily_offer_id and e.q ->> 'id' = v_r.question_id
     limit 1;
  end if;

  select case when v_r.sprache <> coalesce(left(public.spiel_sprache(o.country), 2), 'de') then v_r.sprache end into v_z
    from public.daily_offers o where o.id = v_r.daily_offer_id;
  if v_gz is not null then v_z := null; end if; -- 75-03: bez prijevoda
  if v_z is not null then
    v_txt := public.fragen_texte(array[v_r.question_id], v_z) -> v_r.question_id;
  end if;
  select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('k', x.k, 'n', x.n)) order by x.n), '[]'::jsonb) into v_liste
    from (
      select a ->> 'k' as k,
             coalesce(case when v_z is not null then public.katalog_antwort_text(a ->> 'k', v_z) end, a ->> 'n') as n
        from jsonb_array_elements(coalesce(v_q -> 'antworten', '[]'::jsonb)) a
    ) x;

  return jsonb_build_object(
    'id', v_r.question_id,
    'sprache', v_r.sprache,
    'zielgruppe', v_gz,
    'frage', coalesce(v_txt ->> 'frage', v_q ->> 'frage'),
    'grenzen', case when v_txt ? 'frage' then v_txt ->> 'grenzen' else v_q ->> 'grenzen' end,
    'typ', v_q ->> 'typ',
    'antworten', (select coalesce(jsonb_agg(e ->> 'n'), '[]'::jsonb) from jsonb_array_elements(v_liste) e),
    'liste', v_liste,
    'regeln', (select coalesce(jsonb_agg(jsonb_build_object('upis', ru.display, 'art', ru.kind, 'antwort', ru.canonical, 'kod', ru.antwort_kod)
                                         order by ru.created_at), '[]'::jsonb)
                 from public.answer_rules ru where ru.question_id = v_r.question_id and ru.sprache = v_r.sprache)
  );
end;
$function$;

drop function if exists public.admin_antworten_tag(date, text, text);
CREATE OR REPLACE FUNCTION public.admin_antworten_tag(p_datum date, p_spiel text DEFAULT 'de'::text, p_sprache text DEFAULT NULL::text, p_zielgruppe text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_offer bigint;
  v_fragen jsonb;
  v_l text := nullif(left(lower(p_sprache), 2), '');
  r jsonb;
  v_haupt text := (select s.zielgruppe from public.spiele s where s.id = p_spiel);
  v_zg text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  v_zg := coalesce(nullif(p_zielgruppe, ''), v_haupt);
  select o.id, c.full_day->'fragen' into v_offer, v_fragen
    from public.daily_offers o
    join public.daily_offer_content c on c.daily_offer_id = o.id
   where o.country = p_spiel and o.game_date = p_datum;
  -- 75-03: pitanja izabrane ciljne skupine (glavna skupina = full_day)
  if v_offer is not null and v_zg is distinct from v_haupt then
    select c.fragen into v_fragen from public.daily_offer_gruppe_content c where c.daily_offer_id = v_offer and c.zielgruppe = v_zg;
    v_fragen := coalesce(v_fragen, '[]'::jsonb);
  end if;
  if v_offer is null then
    return jsonb_build_object('datum', p_datum, 'fahrten', 0, 'zielgruppe', v_zg, 'gruppen', '[]'::jsonb, 'sprachen', '[]'::jsonb, 'fragen', '[]'::jsonb);
  end if;

  with
  j0 as (select id, public.fahrt_sprache(sprache, p_spiel) l from public.journeys
          where daily_offer_id = v_offer and superseded_at is null and hin_completed_at is not null
            and coalesce(zielgruppe, v_haupt) is not distinct from v_zg), -- 75-03: samo vožnje te skupine (null = glavna)
  j as (select id from j0 where v_l is null or l = v_l),
  ja as (select x.journey_id, x.position, x.question_id, x.raw_answer, x.normalized, x.canonical, x.attempts
           from public.journey_answers x join j on j.id = x.journey_id
          where x.direction = 'hin'),
  nt as (select question_id, sum(n_total)::int n_total from public.frage_zaehler_sprache
          where daily_offer_id = v_offer and direction = 'hin' and (v_l is null or sprache = v_l)
          group by question_id),
  st as (select s.question_id, s.canonical, sum(s.n)::int n,
                round(sum(s.n)::numeric / greatest(max(nt.n_total), 1), 5) share
           from public.answer_daily_stats s
           left join nt on nt.question_id = s.question_id
          where s.daily_offer_id = v_offer and s.direction = 'hin' and (v_l is null or s.sprache = v_l)
          group by s.question_id, s.canonical),
  -- nepriznato: konačni upis bez priznanja i krivi pokušaji (bez dvostrukog brojanja u istom polju)
  fu as (select distinct on (ja.journey_id, ja.position, u.norm) ja.question_id, u.norm, u.text
           from ja
           cross join lateral (
             select coalesce(nullif(v->>'norm', ''), lower(btrim(v->>'text'))) norm, v->>'text' text
               from jsonb_array_elements(coalesce(ja.attempts, '[]'::jsonb)) v
              where btrim(coalesce(v->>'text', '')) <> ''
             union all
             select ja.normalized, ja.raw_answer where ja.canonical is null and btrim(ja.raw_answer) <> ''
           ) u),
  fr as (select e.ord::int pos, e.f from jsonb_array_elements(v_fragen) with ordinality e(f, ord))
  select jsonb_build_object(
    'datum', p_datum,
    'sprache', v_l,
    'zielgruppe', v_zg,
    'gruppen', (select coalesce(jsonb_agg(jsonb_build_object('zielgruppe', x.zg, 'fahrten', x.n) order by x.zg is distinct from v_haupt, x.zg), '[]'::jsonb)
                  from (select g.zg, (select count(*) from public.journeys jj where jj.daily_offer_id = v_offer and jj.superseded_at is null
                                        and jj.hin_completed_at is not null and coalesce(jj.zielgruppe, v_haupt) is not distinct from g.zg) n
                          from (select v_haupt zg union select c.zielgruppe from public.daily_offer_gruppe_content c where c.daily_offer_id = v_offer) g) x),
    'fahrten', (select count(*) from j),
    'sprachen', (select coalesce(jsonb_agg(jsonb_build_object('sprache', x.l, 'fahrten', x.n) order by x.n desc), '[]'::jsonb)
                   from (select l, count(*) n from j0 group by l) x),
    'fragen', coalesce(jsonb_agg(jsonb_build_object(
      'pos', fr.pos,
      'id', fr.f->>'id',
      'frage', fr.f->>'frage',
      'bereich', fr.f->>'bereich',
      'n_total', coalesce((select nt.n_total from nt where nt.question_id = fr.f->>'id'), 0),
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
          from (select min(fu.text) text, count(*) anzahl
                  from fu
                 where fu.question_id = fr.f->>'id'
                 group by fu.norm
                 order by count(*) desc, min(fu.text)
                 limit 100) w),
      'leer', (select count(*) from ja where ja.question_id = fr.f->>'id' and btrim(ja.raw_answer) = '')
    ) order by fr.pos), '[]'::jsonb))
  into r
  from fr;
  return r;
end;
$function$;

revoke all on function public.admin_antworten_tag(date, text, text, text) from public, anon;
grant execute on function public.admin_antworten_tag(date, text, text, text) to authenticated;

commit;

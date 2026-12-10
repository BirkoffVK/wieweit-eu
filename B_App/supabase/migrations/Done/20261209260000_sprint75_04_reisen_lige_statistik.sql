-- Sprint 75-04 (9. 12. 2026, A_Doku/AC_Sprint/Sprint-75): Reisen, lige i Statistika po ciljnoj skupini.
-- reisen_fragen: jezik stranice → ciljna skupina, pitanja te skupine bez prijevoda (bez zamjene); liga_antworten i wissen_eintrag_sprache:
-- naziv odgovora uz pitanje (katalog_antwort_text s p_question) – hr-HR i hr-DACH se više ne miješaju.
begin;

CREATE OR REPLACE FUNCTION public.reisen_fragen(p_offer bigint, p_mit_stat boolean, p_sprache text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  with k as (select public.reisen_konst() as c),
  -- 75-04 (Kresimir 9. 12. 2026: sadržaj po ciljnoj skupini, bez zamjene): jezik stranice (Worker) → ciljna skupina (zielgruppe_waehlen);
  -- bez jezika → glavna skupina igre. Pitanja te skupine kakva jesu (glavna = full_day, ostale = daily_offer_gruppe_content), bez prijevoda;
  -- skupina bez pitanja toga dana → prazno. Najčešći odgovori među igračima jezika skupine.
  zg as (
    select x.haupt, coalesce(x.w, x.haupt) as zg,
           (select z.sprache from public.zielgruppen z where z.id = coalesce(x.w, x.haupt)) as sprache
      from (select (select s.zielgruppe from public.spiele s join public.daily_offers o on o.country = s.id where o.id = p_offer) as haupt,
                   case when left(p_sprache, 2) ~ '^[a-z]{2}$' then public.zielgruppe_waehlen(null, array[p_sprache]) end as w) x
  ),
  tag as (
    select case when zg.zg is not distinct from zg.haupt then coalesce(c.full_day -> 'fragen', c.full_day -> 'hin', '[]'::jsonb)
                else coalesce((select g.fragen from public.daily_offer_gruppe_content g where g.daily_offer_id = p_offer and g.zielgruppe = zg.zg), '[]'::jsonb)
           end as fr
      from public.daily_offer_content c, zg
     where c.daily_offer_id = p_offer
  ),
  basis as (
    select 'hin'::text as dir, t.ord::int as pos, t.q, false as lokal
      from tag, jsonb_array_elements(tag.fr) with ordinality as t(q, ord)
  ),
  -- 45-K6a: lokalna pitanja koja su se pojavila = pitanja u brojaču dana koja nisu u osnovnom setu (samo glavna skupina)
  lokal as (
    select z.direction::text as dir, z.pos::int as pos,
           public.frage_aus_tag(p_offer, z.question_id) as q, true as lokal
      from public.frage_zaehler z, zg
     where z.daily_offer_id = p_offer and z.n_total > 0 and zg.zg is not distinct from zg.haupt
       and not exists (select 1 from basis b where b.dir = z.direction::text and b.q ->> 'id' = z.question_id)
  ),
  alle as (select * from basis union all select * from lokal where q is not null),
  quote as (
    select z.direction::text as dir, z.question_id, z.n_total, z.treffer
      from public.frage_zaehler z
     where z.daily_offer_id = p_offer
  )
  select coalesce(jsonb_agg(
    jsonb_build_object(
      'richtung', al.dir,
      'position', al.pos,
      'lokal', al.lokal,
      'id', al.q ->> 'id',
      'frage', al.q ->> 'frage',
      'grenzen', al.q ->> 'grenzen',
      'bereich', al.q ->> 'bereich',
      'schwierigkeit', al.q ->> 'schwierigkeit',
      'ort', al.q ->> 'ort',
      'anzahl_antworten', jsonb_array_length(coalesce(al.q -> 'antworten', '[]'::jsonb)),
      'fahrten', coalesce(qu.n_total, 0),
      'treffer', case when p_mit_stat then qu.treffer end,
      'treffer_prozent', case when p_mit_stat and qu.n_total >= (k.c ->> 'min_prozent')::int
                              then round(100.0 * qu.treffer / qu.n_total, 1) end,
      'top', case when p_mit_stat then (
        select coalesce(jsonb_agg(jsonb_build_object(
                 'antwort', coalesce(public.katalog_antwort_text(s.antwort_kod, zg.sprache, al.q ->> 'id'), s.canonical),
                 'prozent', case when s.n_total >= (k.c ->> 'min_prozent')::int then round(100 * s.share, 1) end)
               order by s.n desc, s.canonical), '[]'::jsonb)
          from (
            select st.*
              from public.answer_daily_stats st
             where st.daily_offer_id = p_offer
               and st.direction::text = al.dir
               and st.question_id = al.q ->> 'id'
               and st.sprache = zg.sprache
               and (
                 exists (select 1 from jsonb_array_elements(coalesce(al.q -> 'antworten', '[]'::jsonb)) x
                          where x ->> 'n' = st.canonical)
                 or exists (select 1 from public.answer_rules ru
                             where ru.question_id = st.question_id and ru.kind = 'dauerhaft' and ru.canonical = st.canonical)
                 or st.n >= (k.c ->> 'min_spieler')::int)
             order by st.n desc, st.canonical
             limit (k.c ->> 'top')::int
          ) s) end)
    order by (al.dir = 'rueck'), al.pos, al.lokal), '[]'::jsonb)
    from alle al
    cross join k
    cross join zg
    left join quote qu on qu.dir = al.dir and qu.question_id = al.q ->> 'id'
$function$;

CREATE OR REPLACE FUNCTION public.wissen_eintrag_sprache(p_e jsonb, p_sprache text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  -- 75-04: naziv odgovora uz pitanje (skupina pitanja) – ne bilo koja skupina istog jezika
  select p_e || jsonb_strip_nulls(jsonb_build_object(
           'antwort', case when p_e ? 'kod' then public.katalog_antwort_text(p_e ->> 'kod', p_sprache, p_e ->> 'q') end,
           'frage', case when p_e ? 'q' then public.katalog_frage_text(p_e ->> 'q', p_sprache) end));
$function$;

CREATE OR REPLACE FUNCTION public.liga_antworten(p_liga uuid, p_user uuid, p_datum date DEFAULT NULL::date, p_spiel text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
  v_heute date := public.game_today();
  v_datum date := coalesce(p_datum, public.game_today());
  l public.ligen;
  v_spiel text;
  v_offer bigint;
  v_journey uuid;
  v_meine uuid;
  j public.journeys;
begin
  select * into l from public.ligen where id = p_liga and archiviert_at is null;
  if l.id is null
     or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid)
     or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = p_user) then
    raise exception 'liga_kein_mitglied' using errcode = 'P0001';
  end if;
  if not public.ist_angemeldet(v_uid) then
    raise exception 'liga_antworten_konto' using errcode = 'P0001';
  end if;
  if v_datum <> v_heute and not public.recht(v_uid, 'premium') then
    raise exception 'liga_antworten_nur_heute' using errcode = 'P0001';
  end if;
  v_spiel := coalesce(nullif(p_spiel, ''), l.basis_spiel);
  if v_spiel <> l.basis_spiel and public.spiel_haupt(v_spiel) <> l.basis_spiel then
    raise exception 'liga_spiel_unbekannt' using errcode = 'P0001';
  end if;
  select o.id into v_offer from public.daily_offers o where o.country = v_spiel and o.game_date = v_datum;
  if v_offer is null then raise exception 'liga_antworten_keine_fahrt' using errcode = 'P0001'; end if;
  select jo.id into v_meine from public.journeys jo where jo.daily_offer_id = v_offer and jo.owner_id = v_uid and jo.superseded_at is null;
  if v_datum = v_heute and v_meine is null and p_user <> v_uid then
    raise exception 'liga_antworten_erst_fahren' using errcode = 'P0001';
  end if;
  select * into j from public.journeys jo where jo.daily_offer_id = v_offer and jo.owner_id = p_user and jo.superseded_at is null;
  if j.id is null then raise exception 'liga_antworten_keine_fahrt' using errcode = 'P0001'; end if;

  return jsonb_build_object(
    'von', j.origin,
    'nach', j.destination,
    'antworten', coalesce((
      select jsonb_agg(jsonb_build_object(
               'pos', a.position,
               'frage', a.question_id,
               'eingabe', a.raw_answer,
               'antwort', coalesce(public.katalog_antwort_text(a.antwort_kod, public.anzeige_sprache(), a.question_id), a.canonical),
               'fahrzeug', a.vehicle,
               'km', a.km,
               -- udio službenih vožnji toga dana s istim priznatim odgovorom na isto pitanje
               'anteil', case when a.canonical is null then null else (
                 select round((count(*) filter (where x.canonical = a.canonical))::numeric / nullif(count(*), 0), 4)
                   from public.journey_answers x
                   join public.journeys jx on jx.id = x.journey_id and jx.superseded_at is null and jx.daily_offer_id = v_offer
                  where x.direction = 'hin' and x.question_id = a.question_id) end,
               -- Sprint 37-02 dopuna 6: usporedba s drugima na istom pitanju (isti dan, ista igra)
               -- mjesto u ligi po km (jednaki km = isto mjesto) i broj članova lige s tim pitanjem
               'liga_platz', 1 + (select count(*) from public.journey_answers y
                   join public.journeys jy on jy.id = y.journey_id and jy.superseded_at is null and jy.daily_offer_id = v_offer
                   join public.liga_mitglieder m on m.liga_id = p_liga and m.user_id = jy.owner_id
                  where y.direction = 'hin' and y.question_id = a.question_id and y.km > a.km),
               'liga_n', (select count(*) from public.journey_answers y
                   join public.journeys jy on jy.id = y.journey_id and jy.superseded_at is null and jy.daily_offer_id = v_offer
                   join public.liga_mitglieder m on m.liga_id = p_liga and m.user_id = jy.owner_id
                  where y.direction = 'hin' and y.question_id = a.question_id),
               -- najbolji priznati odgovor u ligi (najviše km)
               'liga_beste', (select jsonb_build_object('antwort', coalesce(public.katalog_antwort_text(y.antwort_kod, public.anzeige_sprache(), y.question_id), y.canonical), 'km', y.km) from public.journey_answers y
                   join public.journeys jy on jy.id = y.journey_id and jy.superseded_at is null and jy.daily_offer_id = v_offer
                   join public.liga_mitglieder m on m.liga_id = p_liga and m.user_id = jy.owner_id
                  where y.direction = 'hin' and y.question_id = a.question_id and y.canonical is not null
                  order by y.km desc, y.canonical limit 1),
               -- najčešći priznati odgovor svih igrača i udio bez odgovora
               'haeufigste', (select jsonb_build_object('antwort', coalesce(public.katalog_antwort_text(h.kod, public.anzeige_sprache(), a.question_id), h.canonical), 'anteil', round(h.anteil, 4)) from (
                   select x.canonical, min(x.antwort_kod) as kod, count(*)::numeric / sum(count(*)) over () as anteil
                     from public.journey_answers x
                     join public.journeys jx on jx.id = x.journey_id and jx.superseded_at is null and jx.daily_offer_id = v_offer
                    where x.direction = 'hin' and x.question_id = a.question_id
                    group by x.canonical) h
                  where h.canonical is not null order by h.anteil desc, h.canonical limit 1),
               'ohne', (select round((count(*) filter (where x.canonical is null))::numeric / nullif(count(*), 0), 4)
                   from public.journey_answers x
                   join public.journeys jx on jx.id = x.journey_id and jx.superseded_at is null and jx.daily_offer_id = v_offer
                  where x.direction = 'hin' and x.question_id = a.question_id),
               -- „isto kao ti“: igrač je na isto pitanje dao isti priznati odgovor
               'gleich', p_user <> v_uid and a.canonical is not null and exists (
                 select 1 from public.journey_answers y
                  where y.journey_id = v_meine and y.direction = 'hin' and y.question_id = a.question_id and y.canonical = a.canonical))
             order by a.position)
        from public.journey_answers a
       where a.journey_id = j.id and a.direction = 'hin'), '[]'::jsonb)
  );
end;
$function$;

commit;

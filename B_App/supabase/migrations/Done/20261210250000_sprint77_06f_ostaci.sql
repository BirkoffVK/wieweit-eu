-- Sprint 77-06f (10. 12. 2026): ostaci starog modela u 5 funkcija (Regio, sponzor po skupini, pitanja skupina dana).
begin;

-- fs_alle_fahrten: bez Regija (77-06e)
CREATE OR REPLACE FUNCTION public.fs_alle_fahrten(p_user uuid, p_datum date)
 RETURNS boolean
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  with noetig as (
    select o.id from public.daily_offers o
     where o.game_date = p_datum and o.status <> 'draft'
       and (o.igra = any (public.meine_spiele(p_user))))
  select exists (select 1 from noetig)
     and not exists (select 1 from noetig n
                      where not exists (select 1 from public.journeys j
                                         where j.daily_offer_id = n.id and j.owner_id = p_user and j.superseded_at is null));
$function$;

-- fs_fahrten_fenster: bez Regija (77-06e)
CREATE OR REPLACE FUNCTION public.fs_fahrten_fenster(p_user uuid, p_datum date, p_tz text)
 RETURNS text
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  with noetig as (
    select o.id from public.daily_offers o
     where o.game_date = p_datum and o.status <> 'draft'
       and (o.igra = any (public.meine_spiele(p_user)))),
  j as (
    select coalesce(j.hin_started_at, j.hin_completed_at) as s, j.hin_completed_at as e
      from public.journeys j join noetig n on n.id = j.daily_offer_id
     where j.owner_id = p_user and j.superseded_at is null)
  select f from unnest(array['fruehzug', 'pendlerzug']) f
   where public.fs_wert(f || '_faktor') > 0
     and exists (select 1 from j)
     and (select count(*) from j) = (select count(*) from noetig)
     and not exists (select 1 from j where not (public.fs_im_fenster(j.s, p_tz, f) and public.fs_im_fenster(j.e, p_tz, f)))
     and (select count(distinct d) from (select (s at time zone p_tz)::date d from j union select (e at time zone p_tz)::date from j) x) = 1
   limit 1;
$function$;

-- liga_tabelle: bez Regija
CREATE OR REPLACE FUNCTION public.liga_tabelle(p_liga uuid, p_datum date DEFAULT NULL::date, p_spiel text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
  v_heute date := public.game_today(p_spiel);
  v_datum date := coalesce(p_datum, public.game_today(p_spiel));
  l public.ligen;
  v_spiel text;
  v_spiele text[];
begin
  select * into l from public.ligen where id = p_liga and archiviert_at is null;
  if l.id is null or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'liga:kein_zugang' using errcode = 'P0001';
  end if;
  if v_datum > v_heute then raise exception 'liga:tag_zukunft' using errcode = 'P0001'; end if;
  if v_datum < v_heute - 1 and not public.recht(v_uid, 'premium') then
    raise exception 'liga:aeltere_abo' using errcode = 'P0001';
  end if;
  -- Sprint 37-02 (dopuna, odluka Kresimira 25. 11. 2026): uz Bundesligu i Regio lige otvorene taj dan (iste za sve igrače)
  v_spiele := array[l.basis_spiel]; -- 77-06e: bez Regija
  v_spiel := coalesce(nullif(p_spiel, ''), l.basis_spiel);
  if not (v_spiel = any (v_spiele)) then
    raise exception 'liga_spiel_nicht_offen' using errcode = 'P0001';
  end if;
  return jsonb_build_object(
    'liga', jsonb_build_object('id', l.id, 'name', l.name, 'basis', l.basis_spiel),
    'spiel', v_spiel,
    'spiele', to_jsonb(v_spiele),
    'datum', v_datum,
    'heute', v_heute,
    'premium', public.recht(v_uid, 'premium'),
    'ich_besitzer', l.besitzer = v_uid,
    'zeilen', coalesce((
      select jsonb_agg(z order by (z->>'gefahren')::boolean desc, (z->>'radar')::boolean, (z->>'proz')::numeric desc nulls last,
                       (z->>'km2')::numeric desc nulls last, z->>'name')
      from (
        select jsonb_build_object(
          'user', m.user_id,
          'name', public.anzeige_name(m.user_id),
          'ich', m.user_id = v_uid,
          'besitzer', m.rolle = 'besitzer',
          'gast', not public.ist_angemeldet(m.user_id),
          'gefahren', j.id is not null,
          'radar', coalesce((j.hin_result->>'radar')::boolean, false),
          'proz', case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else (j.hin_result->>'proz')::numeric end,
          'km2', (j.hin_result->>'km2')::numeric,
          'km', (j.hin_result->>'km')::numeric,
          'station', j.hin_result->>'station',
          'von', j.origin,
          'nach', j.destination
        ) as z
        from public.liga_mitglieder m
        left join public.daily_offers o on o.igra = v_spiel and o.game_date = v_datum
        left join public.journeys j on j.daily_offer_id = o.id and j.owner_id = m.user_id and j.superseded_at is null
                                    -- 45-02c2b2: vožnju blokiranog člana vidi samo on sam (ostalima „nicht gefahren“)
                                    and (m.user_id = v_uid or public.sperre_stufe(m.user_id) is null)
        where m.liga_id = p_liga
      ) t
    ), '[]'::jsonb)
  );
end;
$function$;

-- sponsoren: sponzor po igri (p_zielgruppe se ne koristi)
CREATE OR REPLACE FUNCTION public.sponsoren(p_spiel text, p_zielgruppe text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select jsonb_build_object(
    'frei_hinweis', coalesce((select k.frei_hinweis from public.sponsor_konfig k where k.id = 1), false),
    'kontakt_url', (select k.kontakt_url from public.sponsor_konfig k where k.id = 1),
    'buchungen', coalesce((
      select jsonb_agg(jsonb_build_object('id', b.id, 'fahrzeug', b.fahrzeug, 'name', b.name, 'url', b.url, 'logo', b.logo,
                                          'logo_url', b.logo_url, 'von', b.von, 'bis', b.bis) order by b.von)
        from public.sponsor_buchungen b
       where b.spiel = p_spiel and not b.storniert and b.von <= public.game_today()
         and not (b.archiv_ausblenden and b.bis < public.game_today())), '[]'::jsonb))
$function$;

-- admin_frage: pitanja dana samo iz full_day (77-06)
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
  v_gz text;     -- 77-06: uvijek null (nema skupina dana; pitanja dana su na jeziku igre)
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

  select case when v_r.sprache <> coalesce(left(public.spiel_sprache(o.igra), 2), 'de') then v_r.sprache end into v_z
    from public.daily_offers o where o.id = v_r.daily_offer_id;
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

commit;

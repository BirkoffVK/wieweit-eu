-- Sprint 45-02c2b2 (pravila: A_Doku/AC_Sprint/45-02c2_Blokada_Brisanje_Pravila.md, odluke Kresimira 29. 11. 2026): tiha blokada – drugi dio učinka.
-- Blokiran igrač (tiho ili tvrdo) drugima nije vidljiv u natjecanju; sam vidi svoje rezultate kao i prije:
--   1. liga_tabelle, meine_ligen_heute, liga_monat – vožnja i bodovi blokiranog člana broje se samo u NJEGOVU prikazu; ostalima je „nicht gefahren“ / 0.
--   2. duell_blockiert(a, b) – vrijedi i kad je jedan od dvojice blokiran od admina → nasumični par i otvoreni dueli ga preskaču (traži, ali ne nalazi).
--   3. kandidat_eintragen – prijedlog odgovora blokiranog igrača ne stvara prijavu za moderaciju.
-- Pozivnice se ne diraju: poveznicu igrač dijeli sam, izvan igre; u ligi ga ostali ionako ne vide u tablici.
-- Oblik odgovora svih funkcija isti – igra bez izmjena, bez deploya. Cijena: jedna provjera po članu lige (primarni ključ male tablice spieler_sperre).
-- Preduvjet: c2a (…235000), c2b1 (…235500), K3b.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

-- Izvor: 20261123100000_sprint19b_duell.sql (duell_blockiert) – isti potpis; dodana blokada admina.
create or replace function public.duell_blockiert(p_a uuid, p_b uuid)
returns boolean
language sql stable security definer set search_path = public
as $$
  select exists (select 1 from public.blockiert b
                  where (b.user_id = p_a and b.blockiert = p_b) or (b.user_id = p_b and b.blockiert = p_a))
      or public.sperre_stufe(p_a) is not null
      or public.sperre_stufe(p_b) is not null;
$$;
revoke all on function public.duell_blockiert(uuid, uuid) from public, anon, authenticated;

-- Izvor: 20261128110000_sprint44_03a_spiel_zone.sql (liga_tabelle) – doslovna kopija + uvjet blokade.
create or replace function public.liga_tabelle(p_liga uuid, p_datum date default null, p_spiel text default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_heute date := public.game_today();
  v_datum date := coalesce(p_datum, public.game_today());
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
  v_spiele := array[l.basis_spiel] || array(select x from unnest(public.regio_offen(v_datum)) x where public.spiel_haupt(x) = l.basis_spiel);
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
        left join public.daily_offers o on o.country = v_spiel and o.game_date = v_datum
        left join public.journeys j on j.daily_offer_id = o.id and j.owner_id = m.user_id and j.superseded_at is null
                                    -- 45-02c2b2: vožnju blokiranog člana vidi samo on sam (ostalima „nicht gefahren“)
                                    and (m.user_id = v_uid or public.sperre_stufe(m.user_id) is null)
        where m.liga_id = p_liga
      ) t
    ), '[]'::jsonb)
  );
end;
$$;

-- Izvor: 20261130100000_sprint45_k3b_punkte_lesen.sql (meine_ligen_heute) – doslovna kopija + uvjet blokade (vožnje i bodovi mjeseca).
create or replace function public.meine_ligen_heute()
returns jsonb
language sql stable security definer set search_path = public
as $$
  with ich as (select (select auth.uid()) as uid, public.game_today() as heute),
  meine as (
    select l.id, l.basis_spiel from public.ligen l
      join public.liga_mitglieder m on m.liga_id = l.id
     where m.user_id = (select uid from ich) and l.archiviert_at is null),
  tage as (select (select heute from ich) as tag union all select (select heute from ich) - 1),
  f as (
    select me.id as liga_id, m.user_id, t.tag, j.id is not null as gefahren,
           case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else coalesce((j.hin_result->>'proz')::numeric, 0) end as proz
      from meine me
      join public.liga_mitglieder m on m.liga_id = me.id
      cross join tage t
      left join public.daily_offers o on o.country = me.basis_spiel and o.game_date = t.tag
      left join public.journeys j on j.daily_offer_id = o.id and j.owner_id = m.user_id and j.superseded_at is null
                                  -- 45-02c2b2: vožnju blokiranog člana vidi samo on sam
                                  and (m.user_id = (select uid from ich) or public.sperre_stufe(m.user_id) is null)),
  r as (select f.*, rank() over (partition by f.liga_id, f.tag order by f.proz desc)::int as platz from f where f.gefahren),
  a as (
    select f.liga_id, (count(*) filter (where f.gefahren))::int as gefahren, count(*)::int as mitglieder,
           coalesce(bool_or(f.gefahren and f.user_id = (select uid from ich)), false) as ich_gefahren
      from f where f.tag = (select heute from ich) group by f.liga_id),
  mon as (
    select me.id as liga_id, m.user_id,
           coalesce((select pm.punkte from public.punkte_monat pm
                      where pm.user_id = m.user_id
                        and (m.user_id = (select uid from ich) or public.sperre_stufe(m.user_id) is null) -- 45-02c2b2
                        and pm.monat = date_trunc('month', (select heute from ich))::date), 0) as p -- 45-K3b: brojač mjeseca
      from meine me join public.liga_mitglieder m on m.liga_id = me.id),
  monr as (select mon.*, rank() over (partition by mon.liga_id order by mon.p desc)::int as platz from mon where mon.p > 0),
  regio as (
    -- 45-K3b: od današnjih ponuda prema vožnji člana (indeks igrač + dan), ne kroz sve vožnje članova
    select me.id as liga_id, jsonb_agg(distinct o.country) as spiele
      from meine me
      join public.daily_offers o on o.game_date = (select heute from ich) and o.country <> me.basis_spiel
     where public.spiel_haupt(o.country) = me.basis_spiel
       and exists (select 1 from public.liga_mitglieder m
                     join public.journeys j on j.owner_id = m.user_id and j.daily_offer_id = o.id and j.superseded_at is null
                    where m.liga_id = me.id)
     group by me.id)
  select coalesce(jsonb_object_agg(a.liga_id, jsonb_build_object(
           'gefahren', a.gefahren, 'mitglieder', a.mitglieder, 'ich_gefahren', a.ich_gefahren,
           'ich_platz', (select r.platz from r where r.liga_id = a.liga_id and r.tag = (select heute from ich) and r.user_id = (select uid from ich)),
           'ich_proz', (select r.proz from r where r.liga_id = a.liga_id and r.tag = (select heute from ich) and r.user_id = (select uid from ich)),
           'platz_gestern', (select r.platz from r where r.liga_id = a.liga_id and r.tag = (select heute from ich) - 1 and r.user_id = (select uid from ich)),
           'monat_platz', (select monr.platz from monr where monr.liga_id = a.liga_id and monr.user_id = (select uid from ich)),
           'vorne', (select jsonb_build_object('name', public.anzeige_name(r.user_id), 'proz', r.proz, 'ich', r.user_id = (select uid from ich))
                       from r where r.liga_id = a.liga_id and r.tag = (select heute from ich) and r.platz = 1
                      order by (r.user_id = (select uid from ich)) desc limit 1),
           'regio', coalesce((select regio.spiele from regio where regio.liga_id = a.liga_id), '[]'::jsonb))), '{}'::jsonb)
    from a;
$$;

-- Izvor: 20261130100000_sprint45_k3b_punkte_lesen.sql (liga_monat) – doslovna kopija + uvjet blokade.
create or replace function public.liga_monat(p_liga uuid, p_monat date default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_von date := date_trunc('month', coalesce(p_monat, public.game_today()))::date;
  v_bis date := (date_trunc('month', coalesce(p_monat, public.game_today())) + interval '1 month')::date;
begin
  if not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'liga:kein_zugang' using errcode = 'P0001';
  end if;
  return jsonb_build_object(
    'monat', v_von,
    'zeilen', coalesce((
      select jsonb_agg(jsonb_build_object('user', z.user_id, 'name', public.anzeige_name(z.user_id), 'ich', z.user_id = v_uid,
                                          'punkte', z.p, 'stufe', public.fs_stufe(public.fs_summe(z.user_id)) - 'naechste')
                       order by z.p desc, lower(public.anzeige_name(z.user_id)))
        from (select m.user_id, coalesce((select pm.punkte from public.punkte_monat pm
                                            where pm.user_id = m.user_id and pm.monat = v_von
                                              -- 45-02c2b2: bodove blokiranog člana vidi samo on sam
                                              and (m.user_id = v_uid or public.sperre_stufe(m.user_id) is null)), 0)::int as p -- 45-K3b: brojač mjeseca
                from public.liga_mitglieder m where m.liga_id = p_liga) z), '[]'::jsonb));
end;
$$;

-- Izvor: 20261119100000_sprint04a_kandidat.sql (kandidat_eintragen) – doslovna kopija + provjera blokade.
create or replace function public.kandidat_eintragen(p_journey uuid, p_direction public.direction, p_position smallint)
returns bigint
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_a public.journey_answers;
  v_e jsonb;
  v_offer bigint;
  v_date date;
  v_done timestamptz;
  v_zeit timestamptz;
  v_review bigint;
  v_status public.review_status;
  v_rule public.answer_rules;
begin
  select * into v_a from public.journey_answers
   where journey_id = p_journey and direction = p_direction and position = p_position;
  if not found or v_a.candidate_no is null then return null; end if;
  -- 45-02c2b2: prijedlog blokiranog igrača ne ide u moderaciju (ostaje zapisan uz njegov odgovor, bez prijave)
  if public.sperre_stufe((select j.owner_id from public.journeys j where j.id = p_journey)) is not null then return null; end if;

  select e into v_e
    from jsonb_array_elements(coalesce(v_a.kandidat_upisi, '[]'::jsonb)) e
   where (e ->> 'nr')::smallint = v_a.candidate_no
   limit 1;
  if v_e is null then return null; end if;

  select j.daily_offer_id, o.game_date,
         coalesce(case when p_direction = 'hin' then j.hin_completed_at else j.rueck_completed_at end, now())
    into v_offer, v_date, v_done
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
   where j.id = p_journey;

  v_zeit := case when v_e ->> 'zeit' ~ '^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}' then (v_e ->> 'zeit')::timestamptz end;

  insert into public.answer_reviews as r (daily_offer_id, question_id, normalized, sample, first_entered_at)
  values (v_offer, v_a.question_id, v_e ->> 'norm', v_e ->> 'text', coalesce(v_zeit, v_done))
  on conflict (daily_offer_id, question_id, normalized) do update
    set first_entered_at = least(r.first_entered_at, excluded.first_entered_at)
  returning r.id, r.status into v_review, v_status;

  insert into public.answer_entries (review_id, journey_id, direction, position, attempt_no, raw_text, entered_at, field_hit)
  values (v_review, p_journey, p_direction, p_position, v_a.candidate_no, v_e ->> 'text', v_zeit, false)
  on conflict (journey_id, direction, position, attempt_no) do nothing;

  if v_status = 'pending' then
    -- već postoji trajna odluka za ovaj upis → riješi automatski (i preračunaj ako treba)
    select * into v_rule from public.answer_rules
     where question_id = v_a.question_id and normalized = v_e ->> 'norm';
    if found then
      update public.answer_reviews set
        status = v_rule.kind,
        canonical = v_rule.canonical,
        auto = true,
        decided_at = now()
      where id = v_review;
      if v_rule.kind <> 'falsch' then
        insert into public.recalc_jobs (journey_id, reason)
        values (p_journey, 'rule:' || v_rule.id)
        on conflict (journey_id, reason) do nothing;
      end if;
    end if;
  elsif v_status in ('heute', 'dauerhaft', 'alias') and v_date >= public.game_today() - 1 then
    insert into public.recalc_jobs (journey_id, reason)
    values (p_journey, 'kandidat:' || v_review)
    on conflict (journey_id, reason) do nothing;
  end if;

  return v_review;
end;
$$;

-- provjera (testni račun u Freundesligi blokiran „Still“):
--   drugi član: u tablici dana i mjeseca taj igrač je „Gast-…“ bez vožnje i bez bodova; on sam vidi svoj rezultat i mjesto;
--   nasumični duel: blokiran igrač ostaje na „warten“; prijedlog odgovora blokiranog ne pojavljuje se u Inhalte › Antworten;
--   nakon „Sperre aufheben“ sve se vraća (prijedlozi dani za vrijeme blokade ne ulaze naknadno).

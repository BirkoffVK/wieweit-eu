-- Sprint 74-04 (8. 12. 2026, A_Doku/AC_Sprint/Sprint-74): igrač dobiva pitanja dana svoje ciljne skupine.
-- Pravilo (za početak, Sprint 74 „Otvoreno“ 2): jezik sadržaja igrača → prva skupina tog jezika (zielgruppen.sortierung) koja za taj dan
-- ima vlastita pitanja (daily_offer_gruppe) i nije glavna skupina igre. Nema li je → glavna skupina (de-DE) s prijevodom, kao dosad.
-- Isto pravilo koriste igra (tage_gruppe) i Edge fahrt (tag_gruppe_waehlen), pa id pitanja u igri i na serveru uvijek odgovaraju.
begin;

create or replace function public.tag_gruppe_waehlen(p_offer bigint, p_sprache text)
returns text
language sql stable security definer set search_path = '' as $$
  select g.zielgruppe
    from public.daily_offer_gruppe g
    join public.zielgruppen z on z.id = g.zielgruppe
    join public.daily_offers o on o.id = g.daily_offer_id
    join public.spiele s on s.id = o.country
   where g.daily_offer_id = p_offer and z.sprache = left(lower(coalesce(p_sprache, '')), 2)
     and g.zielgruppe is distinct from s.zielgruppe
   order by z.sortierung, z.id
   limit 1;
$$;

-- igra: dani igre (do danas, objavljeni) za koje jezik igrača ima vlastitu skupinu – javni oblik pitanja (bez popisa odgovora)
create or replace function public.tage_gruppe(p_spiel text, p_sprache text)
returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_agg(jsonb_build_object('tag', o.day_no, 'zielgruppe', g.zielgruppe, 'fragen', g.fragen) order by o.day_no), '[]'::jsonb)
    from public.daily_offers o
    join public.daily_offer_gruppe g on g.daily_offer_id = o.id and g.zielgruppe = public.tag_gruppe_waehlen(o.id, p_sprache)
   where o.country = p_spiel and o.status <> 'draft' and o.game_date <= public.game_today();
$$;

-- complete_hin: kao dosad + skupina vožnje (samo ako taj dan ima pitanja te skupine; inače null = glavna skupina)
create or replace function public.complete_hin(p_owner uuid, p jsonb)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v_offer public.daily_offers;
  v_request uuid := (p ->> 'request_id')::uuid;
  v_journey public.journeys;
  v_zg text;
begin
  select * into v_journey from public.journeys where hin_request_id = v_request;
  if found then
    if v_journey.owner_id <> p_owner then raise exception 'fahrt:request_fremd'; end if;
    return jsonb_build_object('status', 'repeat', 'journey', to_jsonb(v_journey));
  end if;

  select * into v_offer from public.daily_offers
   where country = coalesce(p ->> 'country', public.standard_spiel()) and game_date = (p ->> 'game_date')::date;
  if not found or v_offer.status <> 'published' then raise exception 'fahrt:tag_unveroeffentlicht'; end if;
  if not public.game_date_open(v_offer.game_date) then raise exception 'fahrt:tag_vorbei'; end if;
  if not (p ->> 'origin' = any (v_offer.stations) and p ->> 'destination' = any (v_offer.stations))
     or p ->> 'origin' = p ->> 'destination' then
    raise exception 'fahrt:strecke_falsch';
  end if;

  -- 74-04: skupina vožnje
  select g.zielgruppe into v_zg
    from public.daily_offer_gruppe g join public.spiele s on s.id = v_offer.country
   where g.daily_offer_id = v_offer.id and g.zielgruppe = p ->> 'zielgruppe' and g.zielgruppe is distinct from s.zielgruppe;

  insert into public.journeys
    (owner_id, daily_offer_id, origin, destination, hin_started_at, calc_version, hin_result, hin_request_id, sprache, zielgruppe)
  values (
    p_owner, v_offer.id, p ->> 'origin', p ->> 'destination',
    (p ->> 'started_at')::timestamptz, (p ->> 'calc_version')::integer, p -> 'result', v_request,
    case when p ->> 'sprache' ~ '^[a-z]{2}$' then p ->> 'sprache' end, -- 65-04b1: jezik igrača (prijedlozi i pravila po jeziku)
    v_zg
  )
  on conflict (owner_id, daily_offer_id) where superseded_at is null do nothing
  returning * into v_journey;

  if v_journey.id is null then
    select * into v_journey from public.journeys
     where owner_id = p_owner and daily_offer_id = v_offer.id and superseded_at is null;
    return jsonb_build_object('status', 'other_device', 'journey', to_jsonb(v_journey));
  end if;

  insert into public.journey_answers
    (journey_id, direction, position, question_id, raw_answer, normalized, canonical, antwort_kod, answer_index,
     recognition, vehicle, km, attempts, answered_at, rules_version, confirmed)
  select v_journey.id, 'hin', a.position, a.question_id, coalesce(a.raw_answer, ''), coalesce(a.normalized, ''),
         a.canonical, a.antwort_kod, a.answer_index, a.recognition, a.vehicle, coalesce(a.km, 0), coalesce(a.attempts, '[]'),
         a.answered_at, p ->> 'rules_version', coalesce(a.confirmed, false)
    from jsonb_to_recordset(p -> 'answers') as a(
      position smallint, question_id text, raw_answer text, normalized text, canonical text, antwort_kod text, answer_index integer,
      recognition text, vehicle text, km numeric, attempts jsonb, answered_at timestamptz, confirmed boolean);

  insert into public.journey_events (journey_id, owner_id, event, data)
  values (v_journey.id, p_owner, 'hin_completed',
          jsonb_build_object('request_id', v_request, 'origin', v_journey.origin, 'destination', v_journey.destination));

  return jsonb_build_object('status', 'official', 'journey', to_jsonb(v_journey));
end;
$$;

revoke all on function public.tag_gruppe_waehlen(bigint, text) from public, anon, authenticated;
revoke all on function public.tage_gruppe(text, text) from public;
grant execute on function public.tage_gruppe(text, text) to anon, authenticated;

commit;

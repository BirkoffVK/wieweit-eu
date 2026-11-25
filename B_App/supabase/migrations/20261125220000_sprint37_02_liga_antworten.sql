-- Sprint 37-02 – dopuna 5 (odluke Kresimira 25. 11. 2026): u tablici dana lige vidi se kako je član odgovorio (odgovori, vozila,
-- km, rijetkost, „isto kao ti“). Pravila (server ih provodi):
--   * samo prijavljeni (Konto) – gost ne vidi tuđe odgovore
--   * Konto: samo današnji dan; Abo: svi dani
--   * današnji dan tek kad je igrač sam odvezao svoju službenu vožnju u toj igri (poštenje – inače bi se prepisivali rijetki odgovori)
--   * oba igrača moraju biti članovi lige
-- Rijetkost = udio službenih vožnji toga dana u toj igri s istim priznatim odgovorom na isto pitanje (tijekom dana međustanje).

create or replace function public.liga_antworten(p_liga uuid, p_user uuid, p_datum date default null, p_spiel text default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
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
  if v_spiel <> l.basis_spiel and not (l.basis_spiel = 'de' and v_spiel like 'de-regio-%') then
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
               'antwort', a.canonical,
               'fahrzeug', a.vehicle,
               'km', a.km,
               -- udio službenih vožnji toga dana s istim priznatim odgovorom na isto pitanje
               'anteil', case when a.canonical is null then null else (
                 select round((count(*) filter (where x.canonical = a.canonical))::numeric / nullif(count(*), 0), 4)
                   from public.journey_answers x
                   join public.journeys jx on jx.id = x.journey_id and jx.superseded_at is null and jx.daily_offer_id = v_offer
                  where x.direction = 'hin' and x.question_id = a.question_id) end,
               -- „isto kao ti“: igrač je na isto pitanje dao isti priznati odgovor
               'gleich', p_user <> v_uid and a.canonical is not null and exists (
                 select 1 from public.journey_answers y
                  where y.journey_id = v_meine and y.direction = 'hin' and y.question_id = a.question_id and y.canonical = a.canonical))
             order by a.position)
        from public.journey_answers a
       where a.journey_id = j.id and a.direction = 'hin'), '[]'::jsonb)
  );
end;
$$;
revoke all on function public.liga_antworten(uuid, uuid, date, text) from public, anon;
grant execute on function public.liga_antworten(uuid, uuid, date, text) to authenticated;

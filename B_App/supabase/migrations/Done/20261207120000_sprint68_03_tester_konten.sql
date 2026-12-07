-- Sprint 68-03 (Kresimir 6. 12. 2026): testni podaci „i ja“ – vožnje dobivaju SVI testni računi (Admin → Einstellungen → testmodus_emails),
-- ne samo račun koji je u adminu pokrenuo generiranje (admin kontakt@… ≠ račun u igri nova.rjesenja@…).
create or replace function public.tester_konten()
returns setof uuid
language sql stable security definer set search_path = ''
as $$
  select u.id
    from auth.users u
   where lower(u.email) = any (string_to_array(lower(regexp_replace(coalesce(
           (select e.wert from public.fahrschein_einstellungen e where e.schluessel = 'testmodus_emails'), ''), '\s', '', 'g')), ','));
$$;
revoke all on function public.tester_konten() from public, anon, authenticated;
grant execute on function public.tester_konten() to service_role;

-- Brisanje testnih vožnji nije umanjivalo brojače dana (frage_zaehler, frage_zaehler_sprache, answer_daily_stats) – udio igrača bio je
-- napuhan obrisanim vožnjama (npr. 28. 11.: brojač 2.984 polja, stvarno 1.464). Brojači jednog dana iznova iz preostalih vožnji;
-- dan čije vožnje više nemaju detalje odgovora (45-K7: 15 dana) se preskače – ondje se ništa ne dira.
create or replace function public.zaehler_neu_aus_fahrten(p_offer bigint)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  v_final boolean := coalesce((select ds.final from public.daily_summary ds where ds.daily_offer_id = p_offer), false);
begin
  if exists (select 1 from public.journeys j
              where j.daily_offer_id = p_offer and j.superseded_at is null and j.hin_completed_at is not null
                and not exists (select 1 from public.journey_answers a where a.journey_id = j.id)) then
    return jsonb_build_object('offer', p_offer, 'preskoceno', true);
  end if;

  delete from public.frage_zaehler where daily_offer_id = p_offer;
  insert into public.frage_zaehler (daily_offer_id, direction, question_id, n_total, treffer, pos)
  select j.daily_offer_id, a.direction, a.question_id, count(*)::integer, count(a.canonical)::integer, min(a.position)::smallint
    from public.journey_answers a join public.journeys j on j.id = a.journey_id
   where j.daily_offer_id = p_offer and j.superseded_at is null and j.hin_completed_at is not null and a.direction = 'hin'
   group by 1, 2, 3;

  delete from public.frage_zaehler_sprache where daily_offer_id = p_offer;
  insert into public.frage_zaehler_sprache (daily_offer_id, direction, question_id, sprache, n_total)
  select j.daily_offer_id, a.direction, a.question_id, public.fahrt_sprache(j.sprache, o.country), count(*)::integer
    from public.journey_answers a join public.journeys j on j.id = a.journey_id join public.daily_offers o on o.id = j.daily_offer_id
   where j.daily_offer_id = p_offer and j.superseded_at is null and j.hin_completed_at is not null and a.direction = 'hin'
   group by 1, 2, 3, 4;

  delete from public.answer_daily_stats where daily_offer_id = p_offer;
  insert into public.answer_daily_stats (daily_offer_id, direction, question_id, canonical, sprache, antwort_kod, n, n_total, share, seltenheit, final)
  select x.daily_offer_id, x.direction, x.question_id, x.canonical, x.l, x.kod, x.n, z.n_total,
         least(1, round(x.n::numeric / greatest(z.n_total, 1), 5)), null, v_final
    from (select j.daily_offer_id, a.direction, a.question_id, a.canonical, public.fahrt_sprache(j.sprache, o.country) l,
                 max(a.antwort_kod) kod, count(*)::integer n
            from public.journey_answers a join public.journeys j on j.id = a.journey_id join public.daily_offers o on o.id = j.daily_offer_id
           where j.daily_offer_id = p_offer and j.superseded_at is null and j.hin_completed_at is not null
             and a.direction = 'hin' and a.canonical is not null
           group by 1, 2, 3, 4, 5) x
    join public.frage_zaehler_sprache z
      on z.daily_offer_id = x.daily_offer_id and z.direction = x.direction and z.question_id = x.question_id and z.sprache = x.l;

  return jsonb_build_object('offer', p_offer, 'preskoceno', false);
end;
$$;
revoke all on function public.zaehler_neu_aus_fahrten(bigint) from public, anon, authenticated;
grant execute on function public.zaehler_neu_aus_fahrten(bigint) to service_role;

-- jednom: popravak postojećih napuhanih brojača (svi dani s detaljima), zatim rijetkost i sažetak dana kao noću
select public.zaehler_neu_aus_fahrten(o.id) from public.daily_offers o where o.game_date <= current_date;
select public.stats_berechnen(o.id,
         coalesce((r.regeln->>'seltenheit_min_fahrten')::int, 50), coalesce((r.regeln->>'seltenheit_k')::numeric, 100),
         o.game_date < current_date)
  from public.daily_offers o
  left join public.spiel_regeln r on r.spiel = o.country
 where o.game_date <= current_date;

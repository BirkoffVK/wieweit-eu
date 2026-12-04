-- Sprint 61-03c (odluka Kresimira 4. 12. 2026): „admin radi bez chata i bez prčkanja po kodu“ – plan igre se provjerava i popravlja u adminu.
--   admin_plan_pruefen(spiel)                       – problemi plana: datumi bez trase, datumi bez dana, dani sa starim brojanjem, doseg
--   admin_tage_erzeugen(spiel, ab, bis, ersetzen)   – dani u rasponu (zamjenjuje verziju s p_tage iz 61-03); ersetzen = i postojeći dani bez vožnji
--   admin_tage_loeschen_info / admin_tage_loeschen  – brisanje dana (i vožnji na njima) uz potvrdu upisom početnog datuma; nepovratno
--   admin_pakete_erzeugen                           – kao 61-03, + dnevnik
-- Sve radnje se upisuju u dnevnik admina (admin_protokoll; Betrieb › System). Trase: Edge Function fahrt, radnja „trassen“ (rupe + novi dani).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

-- ───────────────────────── provjera plana ─────────────────────────
create or replace function public.admin_plan_pruefen(p_spiel text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  v_start date;
  v_heute date := public.game_today();
  v_trassen_bis date;
  v_plan_bis date;
  v_bis date;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  select s.start into v_start from public.spiele s where s.id = p_spiel;
  select max(datum) into v_trassen_bis from public.tag_trassen where spiel = p_spiel;
  select max(game_date) into v_plan_bis from public.daily_offers where country = p_spiel and status <> 'draft';
  v_bis := greatest(coalesce(v_plan_bis, v_heute), v_heute);

  return jsonb_build_object(
    'start', v_start,
    'heute', v_heute,
    'trassen_bis', v_trassen_bis,
    'plan_bis', v_plan_bis,
    -- datumi od Taga 1 do zadnje trase bez trase
    'trassen_luecken', (
      select jsonb_build_object('anzahl', count(*), 'daten', coalesce((array_agg(d::date order by d))[1:12], '{}'))
        from generate_series(v_start, coalesce(v_trassen_bis, v_start - 1), interval '1 day') g(d)
       where not exists (select 1 from public.tag_trassen t where t.spiel = p_spiel and t.datum = g.d::date)),
    -- datumi od Taga 1 do danas / kraja plana bez dana igre
    'tage_luecken', (
      select jsonb_build_object('anzahl', count(*), 'daten', coalesce((array_agg(d::date order by d))[1:12], '{}'),
                                'ohne_trasse', count(*) filter (where not exists (select 1 from public.tag_trassen t where t.spiel = p_spiel and t.datum = g.d::date)))
        from generate_series(v_start, v_bis, interval '1 day') g(d)
       where not exists (select 1 from public.daily_offers o where o.country = p_spiel and o.game_date = g.d::date)),
    -- dani čiji broj ne odgovara datumu (stari raspored)
    'falsch_nummeriert', (
      select jsonb_build_object('anzahl', count(*), 'ab', min(o.game_date), 'bis', max(o.game_date),
                                'fahrten', coalesce(sum((select count(*) from public.journeys j where j.daily_offer_id = o.id)), 0))
        from public.daily_offers o
       where o.country = p_spiel and v_start is not null and o.day_no <> (o.game_date - v_start + 1)),
    'pakete_frei', greatest(0, (select count(*) from public.tag_pakete p where p.spiel = p_spiel)
                               - coalesce((select max(o.day_no) from public.daily_offers o where o.country = p_spiel), 0)));
end;
$$;

-- ───────────────────────── dani u rasponu ─────────────────────────
drop function if exists public.admin_tage_erzeugen(text, int);
create or replace function public.admin_tage_erzeugen(p_spiel text, p_ab date, p_bis date, p_ersetzen boolean default false)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  v_erg jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  if p_ab is null or p_bis is null or p_bis < p_ab or p_bis - p_ab > 400 then raise exception 'admin:zeitraum'; end if;
  v_erg := public.tage_erzeugen(p_spiel, p_ab, p_bis, coalesce(p_ersetzen, false));
  perform public.admin_protokoll_schreiben('tage_erzeugt', null, p_spiel,
    jsonb_build_object('ab', p_ab, 'bis', p_bis, 'ersetzen', coalesce(p_ersetzen, false)) || v_erg);
  return v_erg;
end;
$$;

create or replace function public.admin_pakete_erzeugen(p_spiel text)
returns int
language plpgsql security definer set search_path = ''
as $$
declare
  v_n int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  v_n := public.pakete_erzeugen(p_spiel);
  perform public.admin_protokoll_schreiben('pakete_erzeugt', null, p_spiel, jsonb_build_object('n', v_n));
  return v_n;
end;
$$;

-- ───────────────────────── brisanje dana ─────────────────────────
-- pregled prije brisanja: koliko dana, vožnji i igrača; potvrda = početni datum (JJJJ-MM-TT)
create or replace function public.admin_tage_loeschen_info(p_spiel text, p_ab date, p_bis date)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  if p_ab is null or p_bis is null or p_bis < p_ab or p_bis - p_ab > 400 then raise exception 'admin:zeitraum'; end if;
  return (
    select jsonb_build_object(
             'tage', count(distinct o.id),
             'fahrten', count(j.id),
             'spieler', count(distinct j.owner_id),
             'bestaetigung', p_ab::text)
      from public.daily_offers o
      left join public.journeys j on j.daily_offer_id = o.id
     where o.country = p_spiel and o.game_date between p_ab and p_bis);
end;
$$;

create or replace function public.admin_tage_loeschen(p_spiel text, p_ab date, p_bis date, p_bestaetigung text)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  v_fahrten int;
  v_tage int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  if p_ab is null or p_bis is null or p_bis < p_ab or p_bis - p_ab > 400 then raise exception 'admin:zeitraum'; end if;
  if btrim(coalesce(p_bestaetigung, '')) <> p_ab::text then raise exception 'admin:bestaetigung_datum'; end if;

  -- vožnje (odgovori, događaji, prijave i oznake idu s njima – on delete cascade), zatim dani (statistike dana idu s njima)
  with weg as (
    delete from public.journeys j using public.daily_offers o
     where j.daily_offer_id = o.id and o.country = p_spiel and o.game_date between p_ab and p_bis
    returning j.id)
  select count(*) into v_fahrten from weg;
  with weg as (
    delete from public.daily_offers o where o.country = p_spiel and o.game_date between p_ab and p_bis returning o.id)
  select count(*) into v_tage from weg;

  perform public.admin_protokoll_schreiben('tage_geloescht', null, p_spiel,
    jsonb_build_object('ab', p_ab, 'bis', p_bis, 'tage', v_tage, 'fahrten', v_fahrten));
  return jsonb_build_object('tage', v_tage, 'fahrten', v_fahrten);
end;
$$;

revoke all on function public.admin_plan_pruefen(text) from public, anon;
revoke all on function public.admin_tage_erzeugen(text, date, date, boolean) from public, anon;
revoke all on function public.admin_pakete_erzeugen(text) from public, anon;
revoke all on function public.admin_tage_loeschen_info(text, date, date) from public, anon;
revoke all on function public.admin_tage_loeschen(text, date, date, text) from public, anon;
grant execute on function public.admin_plan_pruefen(text) to authenticated;
grant execute on function public.admin_tage_erzeugen(text, date, date, boolean) to authenticated;
grant execute on function public.admin_pakete_erzeugen(text) to authenticated;
grant execute on function public.admin_tage_loeschen_info(text, date, date) to authenticated;
grant execute on function public.admin_tage_loeschen(text, date, date, text) to authenticated;

notify pgrst, 'reload schema';

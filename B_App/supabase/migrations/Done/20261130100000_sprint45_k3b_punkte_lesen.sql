-- Sprint 45-K3b (odluka Kresimira 29. 11. 2026: brojači): Bahnpunkte se čitaju iz brojača (K3a), ne zbrajaju iz povijesti.
-- 1. fs_summe(igrač): jedan redak punkte_stand umjesto zbroja svih stavki – isti potpis, pa bez izmjena brže rade i svi koji je zovu
--    (spieler_info, liga_monat, mein_fortschritt, fahrt_punkte, javni profil, Guthaben).
-- 2. liga_monat: bodovi mjeseca po članu iz punkte_monat (jedan redak po članu).
-- 3. meine_ligen_heute: mjesečni poredak iz punkte_monat; „regio“ (koje su Regio lige članovi danas vozili) od današnjih ponuda prema vožnji
--    člana preko indeksa (igrač, dan) – isti rezultat, bez prolaska kroz sve vožnje članova.
-- Oblik odgovora svih funkcija isti – igra bez izmjena, bez deploya.
-- Promjena značenja (svjesno): mjesec stavke u zoni njezine igre (K3a), do sada u zoni lige – danas ista zona.
-- Preduvjet: K3a (…20261130090000) izveden i provjeren (brojači = zbroj stavki).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

-- Izvor: 20261123160000_sprint20_bahnpunkte_erfolge.sql (fs_summe) – isti potpis, čita brojač.
create or replace function public.fs_summe(p_user uuid)
returns integer
language sql stable security definer set search_path = public
as $$ select coalesce((select ps.summe from public.punkte_stand ps where ps.user_id = p_user), 0)::int; $$;
revoke all on function public.fs_summe(uuid) from public, anon, authenticated;

-- Izvor: 20261128110000_sprint44_03a_spiel_zone.sql (liga_monat) – doslovna kopija, zbroj mjeseca iz punkte_monat.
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
                                            where pm.user_id = m.user_id and pm.monat = v_von), 0)::int as p -- 45-K3b: brojač mjeseca
                from public.liga_mitglieder m where m.liga_id = p_liga) z), '[]'::jsonb));
end;
$$;

-- Izvor: 20261128110000_sprint44_03a_spiel_zone.sql (meine_ligen_heute) – doslovna kopija, mjesec iz punkte_monat + „regio“ od ponuda.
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
      left join public.journeys j on j.daily_offer_id = o.id and j.owner_id = m.user_id and j.superseded_at is null),
  r as (select f.*, rank() over (partition by f.liga_id, f.tag order by f.proz desc)::int as platz from f where f.gefahren),
  a as (
    select f.liga_id, (count(*) filter (where f.gefahren))::int as gefahren, count(*)::int as mitglieder,
           coalesce(bool_or(f.gefahren and f.user_id = (select uid from ich)), false) as ich_gefahren
      from f where f.tag = (select heute from ich) group by f.liga_id),
  mon as (
    select me.id as liga_id, m.user_id,
           coalesce((select pm.punkte from public.punkte_monat pm
                      where pm.user_id = m.user_id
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

-- provjera (svaki upit mora dati 0 redaka):
-- 1. fs_summe = zbroj stavki
--   select x.user_id, public.fs_summe(x.user_id) as zaehler, x.soll
--     from (select b.user_id, sum(b.punkte)::int as soll from public.punkte_buchungen b group by 1) x
--    where public.fs_summe(x.user_id) <> x.soll;
-- 2. u igri: Freunde (red lige: „Monat Platz“), Freundesliga → Monat (tablica mjeseca), kartica igrača (Stufe) – iste brojke kao prije.

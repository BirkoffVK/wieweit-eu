create or replace function public.mein_fortschritt()
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_summe integer;
  v_monat date := date_trunc('month', public.game_today())::date;
  pk jsonb := (select punkte from public.fortschritt_konfig where id = 1);
  v_spieler integer;
begin
  if v_uid is null then return null; end if;
  v_summe := public.fs_summe(v_uid);
  v_spieler := greatest((select count(*) from public.fortschritt_stand
                          where spiel = 'global' and coalesce((werte->>'fahrten')::int, 0) + coalesce((werte->>'duelle')::int, 0) > 0)::int, 1);
  return jsonb_build_object(
    'summe', v_summe,
    'guthaben', public.fs_guthaben(v_uid),
    'getauscht', public.fs_getauscht(v_uid),
    'stufe', public.fs_stufe(v_summe),
    'monat', (select coalesce(sum(punkte), 0) from public.punkte_buchungen
               where user_id = v_uid and (am at time zone 'Europe/Berlin')::date >= v_monat),
    'pro_spiel', coalesce((select jsonb_object_agg(spiel, s) from (
                   select spiel, sum(punkte)::int s from public.punkte_buchungen where user_id = v_uid group by spiel) x), '{}'::jsonb),
    'letzte', coalesce((select jsonb_agg(jsonb_build_object('spiel', spiel, 'quelle', quelle, 'punkte', punkte, 'am', am,
                                                            'erfolg', case when quelle = 'erfolg' then split_part(ref, ':', 1) end,
                                                            'stufe', case when quelle = 'erfolg' then nullif(split_part(ref, ':', 2), '')::int end)
                                         order by am desc)
                          from (select * from public.punkte_buchungen where user_id = v_uid order by am desc limit 15) b), '[]'::jsonb),
    'verlauf', coalesce((select jsonb_agg(jsonb_build_object('tag', tag, 'quelle', quelle, 'punkte', p) order by tag desc, p desc)
                           from (select (am at time zone 'Europe/Berlin')::date as tag, quelle, sum(punkte)::int as p
                                   from public.punkte_buchungen where user_id = v_uid and am > now() - interval '30 days'
                                  group by 1, 2) x), '[]'::jsonb),
    'tausch_liste', coalesce((select jsonb_agg(jsonb_build_object('art', art, 'anzahl', anzahl, 'punkte', punkte, 'am', am) order by am desc)
                                from (select * from public.bahnpunkte_tausch where user_id = v_uid order by am desc limit 10) t), '[]'::jsonb),
    'familien', coalesce((
      select jsonb_agg(jsonb_build_object(
               'id', f.id, 'gruppe', f.gruppe, 'ikona', coalesce(nullif(f.ikona, ''), f.id), 'scope', f.scope, 'spiel', sp.spiel,
               'geheim', f.geheim,
               'verdeckt', f.geheim and er.max is null,
               'name', case when f.geheim and er.max is null then null else f.name end,
               'text', case when f.geheim and er.max is null then null else f.text end,
               'text_eins', case when f.geheim and er.max is null then null else f.text_eins end,
               'teile', case when exists (select 1 from public.erfolg_familien t where t.sammlung = f.id) then (
                          select jsonb_agg(jsonb_build_object(
                                   'id', t.id, 'ikona', coalesce(nullif(t.ikona, ''), t.id), 'geheim', t.geheim,
                                   'verdeckt', t.geheim and x.am is null,
                                   'name', case when t.geheim and x.am is null then null else t.name end,
                                   'text', case when t.geheim and x.am is null then null else t.text end,
                                   'hinweis', case when t.geheim and x.am is null then t.hinweis end,
                                   'anzahl', case when t.geheim and x.am is null then null
                                                  else public.andenken_anzahl(t.stufen[1], (st.werte->>t.metrik)::numeric, x.am is not null) end,
                                   'erreicht', x.am) order by x.am is null, t.reihenfolge)
                            from public.erfolg_familien t
                            left join lateral (select min(e.am) as am from public.erfolg_stufen_erreicht e
                                                where e.user_id = v_uid and e.familie = t.id) x on true
                           where t.sammlung = f.id and t.aktiv) end,
               'hinweis', case when f.geheim and er.max is null then f.hinweis end,
               'stufen', case when f.geheim and er.max is null then null else to_jsonb(f.stufen) end,
               'punkte', case when f.geheim and er.max is null then null else to_jsonb(f.punkte) end,
               'wert', case when f.geheim and er.max is null then null else coalesce((st.werte->>f.metrik)::numeric, 0) end,
               'stufe', coalesce(er.max, 0),
               'erreicht', coalesce(er.liste, '[]'::jsonb),
               'selten', (select jsonb_object_agg(s.stufe, round(100.0 * s.n / v_spieler, 1))
                            from (select x.stufe, count(*) as n from public.erfolg_stufen_erreicht x
                                   where x.familie = f.id and x.spiel = sp.spiel group by x.stufe) s))
             order by f.reihenfolge, sp.spiel <> 'de', sp.spiel)
        from public.erfolg_familien f
        cross join lateral (select 'global'::text as spiel where f.scope = 'global'
                            union all
                            select s.spiel from (select distinct x.spiel from public.fortschritt_stand x where x.user_id = v_uid and x.spiel <> 'global'
                                                 union select 'de') s
                             where f.scope = 'liga') sp
        left join public.fortschritt_stand st on st.user_id = v_uid and st.spiel = sp.spiel
        left join lateral (select max(x.stufe)::int as max, jsonb_agg(jsonb_build_object('stufe', x.stufe, 'am', x.am) order by x.stufe) as liste
                             from public.erfolg_stufen_erreicht x
                            where x.user_id = v_uid and x.familie = f.id and x.spiel = sp.spiel) er on true
       where f.aktiv and f.sammlung is null), '[]'::jsonb),
    'spieler', v_spieler,
    'abzeichen', (select abzeichen from public.profiles where id = v_uid),
    'tausch', jsonb_build_object(
      'fahrschein', coalesce((pk->>'tausch_fahrschein')::int, 200),
      'gruppe', coalesce((pk->>'tausch_gruppe')::int, 500),
      'platz', greatest(public.fs_wert('frei_max') - public.fs_frei_bestand(v_uid, false), 0),
      'platz_gruppe', greatest(public.fs_wert('gruppe_max') - public.fs_frei_bestand(v_uid, true), 0),
      'tage', public.fs_wert('frei_tage'),
      'konto', public.ist_angemeldet(v_uid)));
end;
$$;
revoke all on function public.mein_fortschritt() from public, anon;
grant execute on function public.mein_fortschritt() to authenticated;

-- do 3 značke uz ime: 'familie@spiel', samo dosegnute (barem 1. razina)
create or replace function public.abzeichen_setzen(p_liste text[])
returns text[]
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v text[];
begin
  if v_uid is null then raise exception 'Nicht angemeldet' using errcode = 'P0001'; end if;
  select coalesce(array_agg(x order by o), '{}') into v from (
    select distinct on (x) x, o from unnest(coalesce(p_liste, '{}')) with ordinality t(x, o) order by x, o) u
   where exists (select 1 from public.erfolg_stufen_erreicht ee
                  where ee.user_id = v_uid and ee.familie = split_part(x, '@', 1) and ee.spiel = split_part(x, '@', 2)
                    and exists (select 1 from public.erfolg_familien f where f.id = ee.familie and f.sammlung is null and f.aktiv));
  if cardinality(v) > 3 then raise exception 'Höchstens 3 Abzeichen.' using errcode = 'P0001'; end if;
  update public.profiles set abzeichen = v where id = v_uid;
  return v;
end;
$$;
revoke all on function public.abzeichen_setzen(text[]) from public, anon;
grant execute on function public.abzeichen_setzen(text[]) to authenticated;

-- Tagesbilanz: Bahnpunkte za moju vožnju dana i nove razine Erfolga
create or replace function public.fahrt_punkte(p_spiel text, p_datum date)
returns jsonb
language sql stable security definer set search_path = public
as $$
  with ich as (select (select auth.uid()) as id),
       j as (select j.id, j.hin_completed_at from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id, ich
              where j.owner_id = ich.id and j.superseded_at is null and o.country = p_spiel and o.game_date = p_datum)
  select jsonb_build_object(
    'punkte', coalesce((select sum(b.punkte) from public.punkte_buchungen b, ich, j
                         where b.user_id = ich.id and b.spiel = p_spiel
                           and (b.ref = j.id::text or b.ref like j.id::text || ':%' or b.ref = p_spiel || ':' || p_datum)), 0),
    'posten', coalesce((select jsonb_agg(jsonb_build_object('quelle', b.quelle, 'punkte', b.punkte))
                          from public.punkte_buchungen b, ich, j
                         where b.user_id = ich.id and b.spiel = p_spiel
                           and (b.ref = j.id::text or b.ref like j.id::text || ':%' or b.ref = p_spiel || ':' || p_datum)), '[]'::jsonb),
    'neue_erfolge', coalesce((select jsonb_agg(jsonb_build_object('id', f.id, 'ikona', coalesce(nullif(f.ikona, ''), f.id), 'gruppe', f.gruppe,
                                                                  'name', f.name, 'teil', f.sammlung is not null,
                                                                  'stufe', case when f.sammlung is null then x.stufe end, 'punkte', coalesce(f.punkte[x.stufe], 0))
                                               order by f.reihenfolge, x.stufe)
                                from public.erfolg_stufen_erreicht x join public.erfolg_familien f on f.id = x.familie, ich, j
                               where x.user_id = ich.id and x.spiel in (p_spiel, 'global')
                                 and x.am >= j.hin_completed_at - interval '2 minutes'
                                 and x.am <= j.hin_completed_at + interval '10 minutes'), '[]'::jsonb),
    'summe', public.fs_summe((select id from ich)),
    'stufe', public.fs_stufe(public.fs_summe((select id from ich))));
$$;
revoke all on function public.fahrt_punkte(text, date) from public, anon;
grant execute on function public.fahrt_punkte(text, date) to authenticated;


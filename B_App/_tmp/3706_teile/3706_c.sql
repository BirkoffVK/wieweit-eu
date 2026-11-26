
-- ───────────────────────── za igru (RPC) ─────────────────────────
-- moj napredak: gesamt, Guthaben, Stufe, ovaj mjesec, po ligi, zadnje stavke, povijest 30 dana, obitelji Erfolga, značke, zamjena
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
       where f.aktiv), '[]'::jsonb),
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

-- značke igrača (do 3): [{ikona, gruppe, stufe, name}]
create or replace function public.abzeichen_info(p_user uuid)
returns jsonb
language sql stable security definer set search_path = public
as $$
  select coalesce(jsonb_agg(jsonb_build_object(
           'ikona', coalesce(nullif(f.ikona, ''), f.id), 'gruppe', f.gruppe, 'name', f.name,
           'stufe', (select max(x.stufe) from public.erfolg_stufen_erreicht x
                      where x.user_id = p_user and x.familie = f.id and x.spiel = split_part(t.x, '@', 2))) order by t.o), '[]'::jsonb)
    from public.profiles p
    cross join lateral unnest(p.abzeichen) with ordinality t(x, o)
    join public.erfolg_familien f on f.id = split_part(t.x, '@', 1)
   where p.id = p_user;
$$;
revoke all on function public.abzeichen_info(uuid) from public, anon, authenticated;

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
                  where ee.user_id = v_uid and ee.familie = split_part(x, '@', 1) and ee.spiel = split_part(x, '@', 2));
  if cardinality(v) > 3 then raise exception 'Höchstens 3 Abzeichen.' using errcode = 'P0001'; end if;
  update public.profiles set abzeichen = v where id = v_uid;
  return v;
end;
$$;
revoke all on function public.abzeichen_setzen(text[]) from public, anon;
grant execute on function public.abzeichen_setzen(text[]) to authenticated;

-- razina i značke drugih igrača (samo igrači s kojima dijelim ligu ili duel)
create or replace function public.spieler_info(p_users uuid[])
returns jsonb
language sql stable security definer set search_path = public
as $$
  with ich as (select (select auth.uid()) as id),
       erlaubt as (
         select u from unnest(coalesce(p_users, '{}')) u, ich
          where u = ich.id
             or exists (select 1 from public.liga_mitglieder m1 join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id
                         where m1.user_id = ich.id and m2.user_id = u)
             or exists (select 1 from public.duelle d
                         where (d.spieler_a = ich.id and d.spieler_b = u) or (d.spieler_b = ich.id and d.spieler_a = u)))
  select coalesce(jsonb_object_agg(e.u, jsonb_build_object(
           'summe', public.fs_summe(e.u),
           'stufe', public.fs_stufe(public.fs_summe(e.u)) - 'naechste',
           'abzeichen', public.abzeichen_info(e.u))), '{}'::jsonb)
    from erlaubt e;
$$;
revoke all on function public.spieler_info(uuid[]) from public, anon;
grant execute on function public.spieler_info(uuid[]) to authenticated;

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
                                                                  'name', f.name, 'stufe', x.stufe, 'punkte', coalesce(f.punkte[x.stufe], 0))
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

-- zamjena Guthabena za karte: 200 = 1 Fahrschein, 500 = 1 Gruppenfahrschein; vrijede kao besplatne (rok i zaliha kao besplatne)
create or replace function public.bahnpunkte_tauschen(p_art text, p_anzahl integer)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  pk jsonb := (select punkte from public.fortschritt_konfig where id = 1);
  v_n integer := coalesce(p_anzahl, 0);
  v_gruppe boolean := p_art = 'gruppe';
  v_preis integer;
  v_kosten integer;
  v_platz integer;
  v_fs uuid;
begin
  if v_uid is null or not public.ist_angemeldet(v_uid) then raise exception 'bp:konto' using errcode = 'P0001'; end if;
  if p_art is null or p_art not in ('fahrschein', 'gruppe') or v_n < 1 or v_n > 50 then raise exception 'bp:anzahl' using errcode = 'P0001'; end if;
  v_preis := greatest(coalesce((pk->>case when v_gruppe then 'tausch_gruppe' else 'tausch_fahrschein' end)::int, 0), 1);
  v_kosten := v_preis * v_n;
  perform pg_advisory_xact_lock(hashtext('bp_tausch:' || v_uid::text));
  if public.fs_guthaben(v_uid) < v_kosten then raise exception 'bp:guthaben' using errcode = 'P0001'; end if;
  perform public.fahrscheine_auffuellen(v_uid);
  v_platz := greatest(public.fs_wert(case when v_gruppe then 'gruppe_max' else 'frei_max' end) - public.fs_frei_bestand(v_uid, v_gruppe), 0);
  if v_n > v_platz then raise exception 'bp:zaliha' using errcode = 'P0001'; end if;
  insert into public.fahrscheine (user_id, art, grund, gruppe, menge, rest, gueltig_bis)
  values (v_uid, 'frei', 'tausch', v_gruppe, v_n, v_n, now() + make_interval(days => public.fs_wert('frei_tage')))
  returning id into v_fs;
  insert into public.bahnpunkte_tausch (user_id, art, anzahl, punkte, fahrschein_id) values (v_uid, p_art, v_n, v_kosten, v_fs);
  return jsonb_build_object('guthaben', public.fs_guthaben(v_uid), 'anzahl', v_n, 'punkte', v_kosten);
end;
$$;
revoke all on function public.bahnpunkte_tauschen(text, integer) from public, anon;
grant execute on function public.bahnpunkte_tauschen(text, integer) to authenticated;

-- DSGVO izvoz: + razine Erfolga i zamjene
create or replace function public.daten_export_fortschritt()
returns jsonb
language sql stable security definer set search_path = public
as $$
  select jsonb_build_object(
    'bahnpunkte', coalesce((select jsonb_agg(jsonb_build_object('spiel', spiel, 'quelle', quelle, 'punkte', punkte, 'am', am) order by am)
                              from public.punkte_buchungen where user_id = (select auth.uid())), '[]'::jsonb),
    'erfolge', coalesce((select jsonb_agg(jsonb_build_object('erfolg', familie, 'spiel', spiel, 'stufe', stufe, 'am', am) order by am)
                           from public.erfolg_stufen_erreicht where user_id = (select auth.uid())), '[]'::jsonb),
    'erfolge_alt', coalesce((select jsonb_agg(jsonb_build_object('erfolg', erfolg_id, 'spiel', spiel, 'am', am) order by am)
                               from public.erfolge_erreicht where user_id = (select auth.uid())), '[]'::jsonb),
    'tausch', coalesce((select jsonb_agg(jsonb_build_object('art', art, 'anzahl', anzahl, 'punkte', punkte, 'am', am) order by am)
                          from public.bahnpunkte_tausch where user_id = (select auth.uid())), '[]'::jsonb),
    'abzeichen', (select abzeichen from public.profiles where id = (select auth.uid())));
$$;
revoke all on function public.daten_export_fortschritt() from public, anon;
grant execute on function public.daten_export_fortschritt() to authenticated;

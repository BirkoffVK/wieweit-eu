-- Sprint 44-05 (odluke Kresimira 28. 11. 2026): profil igrača – jezik sučelja (ui_sprache) i igre igrača (do 3, „Sprache 01–03“).
-- Funkcije su prepisane iz zadnje migracije u kojoj su definirane – mijenja se SAMO izraz igre; sve ostalo je doslovna kopija.
-- Danas svaki igrač ima jednu igru (de) – ponašanje se ne mijenja. Izvori (zadnja definicija):
--   fs_alle_fahrten: 20261128110000_sprint44_03a_spiel_zone.sql
--   fs_fahrten_fenster: 20261128110000_sprint44_03a_spiel_zone.sql
--   mein_fortschritt: 20261128110000_sprint44_03a_spiel_zone.sql

-- ---------- profil: jezik sučelja i igre igrača ----------
-- ui_sprache: jezik gumba i natpisa (de-DE, hr-HR …); null = jezik igre (O2). Pseudo-jezik xx je samo u pregledniku (Testmodus), ne ovdje.
-- spiele: glavne igre igrača redom (do 3); null = zadana igra (standard_spiel). Bahnpunkte i Stufe su zbroj preko svih igara, ljestvice po igri.
alter table public.profiles
  add column if not exists ui_sprache text check (ui_sprache is null or ui_sprache ~ '^[a-z]{2}-[A-Z]{2}$'),
  add column if not exists spiele text[] check (spiele is null or cardinality(spiele) between 1 and 3);
comment on column public.profiles.ui_sprache is '44-05: jezik sučelja (null = jezik igre)';
comment on column public.profiles.spiele is '44-05: glavne igre igrača redom, do 3 (null = zadana igra)';

-- igre igrača: samo postojeće glavne igre, redom kako ih je igrač dodao; bez izbora → zadana igra
create or replace function public.meine_spiele(p_user uuid)
returns text[] language sql stable set search_path = ''
as $$
  select coalesce(
    (select array_agg(u.x order by u.o)
       from unnest((select p.spiele from public.profiles p where p.id = p_user)) with ordinality as u(x, o)
      where exists (select 1 from public.spiele s where s.id = u.x and s.art = 'haupt')),
    array[public.standard_spiel()])
$$;

-- igrač sprema jezik sučelja i svoje igre (Fahrgast → Sprache); vraća spremljeno stanje
create or replace function public.sprachen_einstellen(p_ui text, p_spiele text[])
returns jsonb language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_ui text := nullif(btrim(coalesce(p_ui, '')), '');
  v_spiele text[];
begin
  if v_uid is null then raise exception 'Nicht angemeldet' using errcode = 'P0001'; end if;
  if v_ui is not null and v_ui !~ '^[a-z]{2}-[A-Z]{2}$' then
    raise exception 'sprache:ui_ungueltig' using errcode = 'P0001';
  end if;
  -- bez ponavljanja, redoslijed kako je igrač poslao
  v_spiele := array(select z.x from (select u.x, min(u.o) as o from unnest(coalesce(p_spiele, '{}')) with ordinality as u(x, o) group by u.x) z order by z.o);
  if cardinality(v_spiele) > 3 then
    raise exception 'sprache:zu_viele' using errcode = 'P0001', detail = json_build_object('n', 3)::text;
  end if;
  if exists (select 1 from unnest(v_spiele) as u(x)
              where not exists (select 1 from public.spiele s where s.id = u.x and s.art = 'haupt' and s.aktiv)) then
    raise exception 'sprache:spiel_unbekannt' using errcode = 'P0001';
  end if;
  update public.profiles
     set ui_sprache = v_ui, spiele = nullif(v_spiele, '{}')
   where id = v_uid;
  return jsonb_build_object('ui_sprache', v_ui, 'spiele', to_jsonb(public.meine_spiele(v_uid)));
end;
$$;
revoke all on function public.sprachen_einstellen(text, text[]) from public, anon;
grant execute on function public.sprachen_einstellen(text, text[]) to authenticated;

-- ---------- funkcije ----------

create or replace function public.fs_alle_fahrten(p_user uuid, p_datum date)
returns boolean
language sql stable security definer set search_path = public
as $$
  with noetig as (
    select o.id from public.daily_offers o
     where o.game_date = p_datum and o.status <> 'draft'
       and (o.country = any (public.meine_spiele(p_user))
            or (o.country = any (public.regio_offen(p_datum)) and public.spiel_haupt(o.country) = any (public.meine_spiele(p_user)))))
  select exists (select 1 from noetig)
     and not exists (select 1 from noetig n
                      where not exists (select 1 from public.journeys j
                                         where j.daily_offer_id = n.id and j.owner_id = p_user and j.superseded_at is null));
$$;

create or replace function public.fs_fahrten_fenster(p_user uuid, p_datum date, p_tz text)
returns text
language sql stable security definer set search_path = public
as $$
  with noetig as (
    select o.id from public.daily_offers o
     where o.game_date = p_datum and o.status <> 'draft'
       and (o.country = any (public.meine_spiele(p_user))
            or (o.country = any (public.regio_offen(p_datum)) and public.spiel_haupt(o.country) = any (public.meine_spiele(p_user))))),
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
$$;

create or replace function public.mein_fortschritt()
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_summe integer;
  v_monat date := date_trunc('month', now() at time zone public.fs_zone(v_uid))::date;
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
               where user_id = v_uid and (am at time zone public.fs_zone(v_uid))::date >= v_monat),
    'pro_spiel', coalesce((select jsonb_object_agg(spiel, s) from (
                   select spiel, sum(punkte)::int s from public.punkte_buchungen where user_id = v_uid group by spiel) x), '{}'::jsonb),
    'letzte', coalesce((select jsonb_agg(jsonb_build_object('spiel', spiel, 'quelle', quelle, 'punkte', punkte, 'am', am,
                                                            'erfolg', case when quelle = 'erfolg' then split_part(ref, ':', 1) end,
                                                            'stufe', case when quelle = 'erfolg' then nullif(split_part(ref, ':', 2), '')::int end)
                                         order by am desc)
                          from (select * from public.punkte_buchungen where user_id = v_uid order by am desc limit 15) b), '[]'::jsonb),
    'verlauf', coalesce((select jsonb_agg(jsonb_build_object('tag', tag, 'quelle', quelle, 'punkte', p) order by tag desc, p desc)
                           from (select (am at time zone public.fs_zone(v_uid))::date as tag, quelle, sum(punkte)::int as p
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
             order by f.reihenfolge, public.spiel_haupt(sp.spiel) <> sp.spiel, sp.spiel)
        from public.erfolg_familien f
        cross join lateral (select 'global'::text as spiel where f.scope = 'global'
                            union all
                            select s.spiel from (select distinct x.spiel from public.fortschritt_stand x where x.user_id = v_uid and x.spiel <> 'global'
                                                 union select unnest(public.meine_spiele(v_uid))) s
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

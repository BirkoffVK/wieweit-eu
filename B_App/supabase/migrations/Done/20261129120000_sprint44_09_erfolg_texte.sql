-- Sprint 44-09 (odluka Kresimira 28. 11. 2026, O3): tekstovi Erfolga u bazi PO JEZIKU – admin ih uređuje; jezični paket samo za fiksne tekstove.
-- Osnova ostaje u erfolg_familien (de-DE); prijevodi u erfolg_texte; igrač vidi tekst na svom jeziku sučelja, javna stranica na jeziku zahtjeva.
-- Funkcije su prepisane iz zadnje migracije u kojoj su definirane – f./t.name|text|text_eins|hinweis → erfolg_text(…); ostalo doslovno.
-- Danas nema prijevoda → svi vide isti njemački tekst kao prije. Zamjena tekstova po funkciji: mein_fortschritt 7, erfolge_neu 5, fahrt_punkte 1, abzeichen_info 1, erfolge_oeffentlich 6
-- Izvori (zadnja definicija):
--   mein_fortschritt: 20261129100000_sprint44_05_profil_sprachen.sql
--   erfolge_neu: 20261127160000_sprint37_08b_proslava_liste.sql
--   fahrt_punkte: 20261127130000_sprint37_07b_andenken_zaehlen.sql
--   abzeichen_info: 20261127100000_sprint37_06_erfolge.sql
--   erfolge_oeffentlich: 20261127140000_sprint37_08_proslava_erfolge_seite.sql
--   admin_erfolge: 20261127120000_sprint37_07_katalog.sql
--   admin_erfolg_setzen: 20261127120000_sprint37_07_katalog.sql

-- ---------- prijevodi tekstova Erfolga ----------
-- Prazno polje = tekst osnove (erfolg_familien, de-DE). Čitaju ga samo funkcije (security definer).
create table if not exists public.erfolg_texte (
  familie text not null references public.erfolg_familien (id) on delete cascade,
  sprache text not null check (sprache ~ '^[a-z]{2}-[A-Z]{2}$'),
  name text,
  text text,
  text_eins text,
  hinweis text,
  geaendert timestamptz not null default now(),
  primary key (familie, sprache)
);
comment on table public.erfolg_texte is '44-09: tekstovi Erfolga po jeziku (O3); osnova u erfolg_familien (de-DE), uređuje admin → Erfolge';
alter table public.erfolg_texte enable row level security;
revoke all on public.erfolg_texte from anon, authenticated;

-- jezik osnove (tekstovi u erfolg_familien)
create or replace function public.erfolg_basis_sprache()
returns text language sql immutable set search_path = ''
as $$ select 'de-DE'::text $$;

-- jezik sučelja igrača: izbor u profilu (44-05), inače jezik njegove prve igre
create or replace function public.ui_sprache_von(p_user uuid)
returns text language sql stable security definer set search_path = ''
as $$
  select coalesce((select p.ui_sprache from public.profiles p where p.id = p_user),
                  (select s.sprache from public.spiele s where s.id = (public.meine_spiele(p_user))[1]),
                  public.erfolg_basis_sprache())
$$;

-- tekst Erfolga na jeziku (prijevod → osnova jezika bez zemlje, npr. de-AT → de-DE osnova → osnova)
create or replace function public.erfolg_text(p_familie text, p_sprache text, p_feld text)
returns text language sql stable security definer set search_path = ''
as $$
  select case p_feld
           when 'name' then coalesce(t.name, f.name)
           when 'text' then coalesce(t.text, f.text)
           when 'text_eins' then coalesce(t.text_eins, f.text_eins)
           when 'hinweis' then coalesce(t.hinweis, f.hinweis)
         end
    from public.erfolg_familien f
    left join public.erfolg_texte t on t.familie = f.id and t.sprache = p_sprache
   where f.id = p_familie
$$;
revoke all on function public.ui_sprache_von(uuid) from public, anon;
grant execute on function public.ui_sprache_von(uuid) to authenticated, service_role;

-- ---------- funkcije ----------
drop function if exists public.erfolge_oeffentlich();

create or replace function public.mein_fortschritt()
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_sprache text := public.ui_sprache_von((select auth.uid())); -- 44-09: jezik sučelja igrača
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
               'name', case when f.geheim and er.max is null then null else public.erfolg_text(f.id, v_sprache, 'name') end,
               'text', case when f.geheim and er.max is null then null else public.erfolg_text(f.id, v_sprache, 'text') end,
               'text_eins', case when f.geheim and er.max is null then null else public.erfolg_text(f.id, v_sprache, 'text_eins') end,
               'teile', case when exists (select 1 from public.erfolg_familien t where t.sammlung = f.id) then (
                          select jsonb_agg(jsonb_build_object(
                                   'id', t.id, 'ikona', coalesce(nullif(t.ikona, ''), t.id), 'geheim', t.geheim,
                                   'verdeckt', t.geheim and x.am is null,
                                   'name', case when t.geheim and x.am is null then null else public.erfolg_text(t.id, v_sprache, 'name') end,
                                   'text', case when t.geheim and x.am is null then null else public.erfolg_text(t.id, v_sprache, 'text') end,
                                   'hinweis', case when t.geheim and x.am is null then public.erfolg_text(t.id, v_sprache, 'hinweis') end,
                                   'anzahl', case when t.geheim and x.am is null then null
                                                  else public.andenken_anzahl(t.stufen[1], (st.werte->>t.metrik)::numeric, x.am is not null) end,
                                   'erreicht', x.am) order by x.am is null, t.reihenfolge)
                            from public.erfolg_familien t
                            left join lateral (select min(e.am) as am from public.erfolg_stufen_erreicht e
                                                where e.user_id = v_uid and e.familie = t.id) x on true
                           where t.sammlung = f.id and t.aktiv) end,
               'hinweis', case when f.geheim and er.max is null then public.erfolg_text(f.id, v_sprache, 'hinweis') end,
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

create or replace function public.erfolge_neu()
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_sprache text := public.ui_sprache_von((select auth.uid())); -- 44-09: jezik sučelja igrača
  v_seit timestamptz;
  v_tag date;
  v_n integer;
  v_bis timestamptz;
  v_liste jsonb;
begin
  if v_uid is null then return null; end if;
  select coalesce(erfolge_gesehen, '-infinity'::timestamptz), proslava_tag into v_seit, v_tag from public.profiles where id = v_uid;
  if not found then return null; end if;

  with neu as (            -- po Erfolgu najviša nova razina i vrijeme
    select x.familie, max(x.stufe) as stufe, max(x.am) as am
      from public.erfolg_stufen_erreicht x
     where x.user_id = v_uid and x.am > v_seit
     group by x.familie
  ), z as (
    select f.id, public.erfolg_text(f.id, v_sprache, 'name') as name, f.gruppe, coalesce(nullif(f.ikona, ''), f.id) as ikona, f.sammlung,
           n.stufe, n.am, case when f.sammlung is null then f.stufen[n.stufe] end as prag,
           case when f.sammlung is not null then public.erfolg_text(f.id, v_sprache, 'text')
                when f.sammlung is null and f.stufen[n.stufe] = 1 and public.erfolg_text(f.id, v_sprache, 'text_eins') is not null then public.erfolg_text(f.id, v_sprache, 'text_eins')
                else public.erfolg_text(f.id, v_sprache, 'text') end as text,
           row_number() over (order by (f.sammlung is null) desc, n.stufe desc, coalesce(f.punkte[n.stufe], 0) desc, n.am desc, f.id) as nr
      from neu n join public.erfolg_familien f on f.id = n.familie and f.aktiv
  )
  select count(*), max(am),
         coalesce(jsonb_agg(jsonb_build_object(
           'id', id, 'name', name, 'gruppe', gruppe, 'ikona', ikona,
           'teil', sammlung is not null,
           'seite', coalesce(sammlung, id),            -- stavka zbirke: stranica zbirke; inače stranica Erfolga
           'stufe', case when sammlung is null then stufe end,
           'prag', prag, 'text', text) order by nr) filter (where nr <= 40), '[]'::jsonb)
    into v_n, v_bis, v_liste
    from z;

  if coalesce(v_n, 0) = 0 then return jsonb_build_object('feiern', false, 'anzahl', 0); end if;
  return jsonb_build_object(
    'feiern', v_tag is distinct from public.game_today(),
    'anzahl', v_n,
    'bis', v_bis,
    'haupt', v_liste -> 0,
    'liste', v_liste);
end;
$$;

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
                                                                  'name', public.erfolg_text(f.id, public.ui_sprache_von((select auth.uid())), 'name'), 'teil', f.sammlung is not null,
                                                                  'stufe', case when f.sammlung is null then x.stufe end, 'punkte', coalesce(f.punkte[x.stufe], 0))
                                               order by f.reihenfolge, x.stufe)
                                from public.erfolg_stufen_erreicht x join public.erfolg_familien f on f.id = x.familie, ich, j
                               where x.user_id = ich.id and x.spiel in (p_spiel, 'global')
                                 and x.am >= j.hin_completed_at - interval '2 minutes'
                                 and x.am <= j.hin_completed_at + interval '10 minutes'), '[]'::jsonb),
    'summe', public.fs_summe((select id from ich)),
    'stufe', public.fs_stufe(public.fs_summe((select id from ich))));
$$;

create or replace function public.abzeichen_info(p_user uuid)
returns jsonb
language sql stable security definer set search_path = public
as $$
  select coalesce(jsonb_agg(jsonb_build_object(
           'ikona', coalesce(nullif(f.ikona, ''), f.id), 'gruppe', f.gruppe, 'name', public.erfolg_text(f.id, public.ui_sprache_von((select auth.uid())), 'name'),
           'stufe', (select max(x.stufe) from public.erfolg_stufen_erreicht x
                      where x.user_id = p_user and x.familie = f.id and x.spiel = split_part(t.x, '@', 2))) order by t.o), '[]'::jsonb)
    from public.profiles p
    cross join lateral unnest(p.abzeichen) with ordinality t(x, o)
    join public.erfolg_familien f on f.id = split_part(t.x, '@', 1)
   where p.id = p_user;
$$;

create function public.erfolge_oeffentlich(p_sprache text default null)
returns jsonb
language sql stable security definer set search_path = public
as $$
  with spieler as (
    select greatest(count(*), 1)::numeric as n from public.fortschritt_stand
     where spiel = 'global' and coalesce((werte->>'fahrten')::int, 0) + coalesce((werte->>'duelle')::int, 0) > 0
  ), anteil as (
    select x.familie, x.stufe, round(100.0 * count(distinct x.user_id) / (select n from spieler), 1) as p
      from public.erfolg_stufen_erreicht x group by x.familie, x.stufe
  )
  select jsonb_build_object(
    'familien', coalesce((
      select jsonb_agg(jsonb_build_object(
               'id', f.id, 'gruppe', f.gruppe, 'name', public.erfolg_text(f.id, coalesce(p_sprache, public.erfolg_basis_sprache()), 'name'), 'text', public.erfolg_text(f.id, coalesce(p_sprache, public.erfolg_basis_sprache()), 'text'), 'text_eins', public.erfolg_text(f.id, coalesce(p_sprache, public.erfolg_basis_sprache()), 'text_eins'),
               'ikona', coalesce(nullif(f.ikona, ''), f.id), 'stufen', to_jsonb(f.stufen), 'punkte', to_jsonb(f.punkte),
               'anteil', (select jsonb_object_agg(a.stufe, a.p) from anteil a where a.familie = f.id),
               'teile', case when exists (select 1 from public.erfolg_familien t where t.sammlung = f.id and t.aktiv) then (
                          select jsonb_agg(jsonb_build_object(
                                   'id', t.id, 'ikona', case when t.geheim then 'geheim' else coalesce(nullif(t.ikona, ''), t.id) end,
                                   'geheim', t.geheim,
                                   'name', case when t.geheim then null else public.erfolg_text(t.id, coalesce(p_sprache, public.erfolg_basis_sprache()), 'name') end,
                                   'text', case when t.geheim then null else public.erfolg_text(t.id, coalesce(p_sprache, public.erfolg_basis_sprache()), 'text') end,
                                   'hinweis', case when t.geheim then public.erfolg_text(t.id, coalesce(p_sprache, public.erfolg_basis_sprache()), 'hinweis') end,
                                   'anteil', coalesce((select a.p from anteil a where a.familie = t.id and a.stufe = 1), 0))
                                 order by t.geheim, t.reihenfolge)
                            from public.erfolg_familien t where t.sammlung = f.id and t.aktiv) end)
             order by f.reihenfolge)
        from public.erfolg_familien f where f.aktiv and f.sammlung is null), '[]'::jsonb));
$$;

create or replace function public.admin_erfolge()
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'familien', coalesce((select jsonb_agg(jsonb_build_object(
                  'id', f.id, 'gruppe', f.gruppe, 'reihenfolge', f.reihenfolge, 'name', f.name, 'text', f.text, 'text_eins', f.text_eins,
                  'hinweis', f.hinweis, 'sammlung', f.sammlung,
                  -- 44-09: prijevodi po jeziku (osnova = tekst iznad, de-DE)
                  'texte', (select jsonb_object_agg(et.sprache, jsonb_build_object('name', et.name, 'text', et.text, 'text_eins', et.text_eins, 'hinweis', et.hinweis))
                              from public.erfolg_texte et where et.familie = f.id),
                  'metrik', f.metrik, 'scope', f.scope, 'stufen', to_jsonb(f.stufen), 'punkte', to_jsonb(f.punkte),
                  'ikona', coalesce(nullif(f.ikona, ''), f.id), 'geheim', f.geheim, 'aktiv', f.aktiv, 'geaendert', f.geaendert,
                  'erreicht', (select jsonb_object_agg(s.stufe, s.n) from (select stufe, count(distinct user_id) as n
                                 from public.erfolg_stufen_erreicht x where x.familie = f.id group by stufe) s))
                  order by f.sammlung is not null, f.reihenfolge) from public.erfolg_familien f), '[]'::jsonb),
    'konfig', (select punkte from public.fortschritt_konfig where id = 1),
    'stufen_beispiel', (select jsonb_agg(jsonb_build_object('nr', n, 'ab', public.fs_stufe_ab(n)) order by n)
                          from unnest(array[2, 5, 10, 20, 30, 50, 75, 99]) n),
    'spieler', (select count(*) from public.fortschritt_stand where spiel = 'global'));
end;
$$;

create or replace function public.admin_erfolg_setzen(p jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_id text := p->>'id';
  v_sprache text := nullif(btrim(coalesce(p->>'sprache', '')), ''); -- 44-09: jezik teksta (bez = osnova)
  v_stufen numeric[];
  v_punkte integer[];
  v_soll integer;
  i integer;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.erfolg_familien where id = v_id) then raise exception 'erfolg_unbekannt' using errcode = 'P0001'; end if;
  -- 44-09: tekst na drugom jeziku ide u erfolg_texte (prazno = osnova); osnova (erfolg_familien) se tada ne dira
  if v_sprache is not null and v_sprache <> public.erfolg_basis_sprache() then
    if v_sprache !~ '^[a-z]{2}-[A-Z]{2}$' then raise exception 'sprache:ui_ungueltig' using errcode = 'P0001'; end if;
    if length(btrim(coalesce(p->>'name', ''))) > 60 then raise exception 'erfolg_name' using errcode = 'P0001'; end if;
    if length(btrim(coalesce(p->>'text', ''))) > 200 then raise exception 'erfolg_text' using errcode = 'P0001'; end if;
    insert into public.erfolg_texte as et (familie, sprache, name, text, text_eins, hinweis)
    values (v_id, v_sprache, nullif(btrim(p->>'name'), ''), nullif(btrim(p->>'text'), ''), nullif(btrim(p->>'text_eins'), ''), nullif(btrim(p->>'hinweis'), ''))
    on conflict (familie, sprache) do update set
      name = case when p ? 'name' then excluded.name else et.name end,
      text = case when p ? 'text' then excluded.text else et.text end,
      text_eins = case when p ? 'text_eins' then excluded.text_eins else et.text_eins end,
      hinweis = case when p ? 'hinweis' then excluded.hinweis else et.hinweis end,
      geaendert = now();
    p := p - 'name' - 'text' - 'text_eins' - 'hinweis';
  end if;
  if p ? 'name' and length(btrim(coalesce(p->>'name', ''))) not between 1 and 60 then raise exception 'erfolg_name' using errcode = 'P0001'; end if;
  if p ? 'text' and length(btrim(coalesce(p->>'text', ''))) not between 1 and 200 then raise exception 'erfolg_text' using errcode = 'P0001'; end if;
  if p ? 'stufen' then
    begin
      select array_agg(x::numeric order by o) into v_stufen from jsonb_array_elements_text(p->'stufen') with ordinality t(x, o);
    exception when others then raise exception 'erfolg_stufen' using errcode = 'P0001';
    end;
    -- 37-07: uniformnost – Erfolg ima točno 8 razina, stavka zbirke točno 1 prag
    v_soll := coalesce((select 1 from public.erfolg_familien where id = v_id and sammlung is not null), 8);
    if v_stufen is null or cardinality(v_stufen) <> v_soll then
      raise exception 'erfolg_stufen' using errcode = 'P0001';
    end if;
    for i in 1 .. cardinality(v_stufen) loop
      if v_stufen[i] <= 0 or (i > 1 and v_stufen[i] <= v_stufen[i - 1]) then raise exception 'erfolg_stufen' using errcode = 'P0001'; end if;
    end loop;
  else
    select stufen into v_stufen from public.erfolg_familien where id = v_id;
  end if;
  if p ? 'punkte' then
    begin
      select array_agg(x::int order by o) into v_punkte from jsonb_array_elements_text(p->'punkte') with ordinality t(x, o);
    exception when others then raise exception 'erfolg_punkte' using errcode = 'P0001';
    end;
  else
    select punkte into v_punkte from public.erfolg_familien where id = v_id;
  end if;
  if v_punkte is null or cardinality(v_punkte) <> cardinality(v_stufen) or exists (select 1 from unnest(v_punkte) x where x < 0 or x > 10000) then
    raise exception 'erfolg_punkte' using errcode = 'P0001';
  end if;
  update public.erfolg_familien set
    name = coalesce(nullif(btrim(p->>'name'), ''), name),
    text = coalesce(nullif(btrim(p->>'text'), ''), text),
    hinweis = case when p ? 'hinweis' then nullif(btrim(p->>'hinweis'), '') else hinweis end,
    text_eins = case when p ? 'text_eins' then nullif(btrim(p->>'text_eins'), '') else text_eins end,
    stufen = v_stufen, punkte = v_punkte,
    geheim = coalesce((p->>'geheim')::boolean, geheim),
    aktiv = coalesce((p->>'aktiv')::boolean, aktiv),
    reihenfolge = coalesce((p->>'reihenfolge')::int, reihenfolge),
    geaendert = now()
   where id = v_id;
  return public.admin_erfolge();
end;
$$;

revoke all on function public.erfolge_oeffentlich(text) from public;
grant execute on function public.erfolge_oeffentlich(text) to anon, authenticated;

-- Sprint 44-03a (odluke Kresimira 28. 11. 2026): zona i igra iz tablice spiele umjesto upisanog 'Europe/Berlin' i 'de'.
-- Funkcije su prepisane iz zadnje migracije u kojoj su definirane – mijenjaju se SAMO izrazi zone i igre; sve ostalo je doslovna kopija.
-- Ponašanje se ne mijenja: sve igre su danas de/Europe/Berlin. Izvori (zadnja definicija):
--   admin_fahrscheine: 20261126100000_sprint37_05_gruppen_fahrscheine.sql
--   statistik_aktiv: 20261124100000_sprint22_statistik.sql
--   statistik_tagesbeginn: 20261124100000_sprint22_statistik.sql
--   test_heute_loeschen: 20261124170000_test_heute_loeschen.sql
--   game_today: 20261117170000_sprint02_basis.sql
--   game_date_open: 20261117170000_sprint02_basis.sql
--   fs_zone: 20261126100000_sprint37_05_gruppen_fahrscheine.sql
--   duell_fahrtenbuch: 20261123100000_sprint19b_duell.sql
--   fahrscheine_stand: 20261126100000_sprint37_05_gruppen_fahrscheine.sql
--   fs_duell_heute: 20261125230000_sprint37_04_fahrscheine.sql
--   mein_fortschritt: 20261127130000_sprint37_07b_andenken_zaehlen.sql
--   fortschritt_berechnen: 20261127130000_sprint37_07b_andenken_zaehlen.sql
--   liga_monat: 20261128100000_sprint44_02_fehler_codes.sql
--   meine_ligen_heute: 20261125210000_sprint37_02_ligen_zeile.sql
--   startseite_gesehen: 20261127150000_sprint37_09_partner.sql
--   regio_offen: 20261124180000_regio_dreieck.sql
--   meine_statistik: 20261127190000_sprint37_12b_statistik.sql
--   liga_antworten: 20261125235000_sprint37_02_antworten_vergleich.sql
--   liga_statistik: 20261125200000_sprint37_02_statistik_karte.sql
--   liga_tabelle: 20261128100000_sprint44_02_fehler_codes.sql
--   meine_fahrt_gleich: 20261127190000_sprint37_12b_statistik.sql
--   recht: 20261126100000_sprint37_05_gruppen_fahrscheine.sql
--   spieler_karte: 20261127100000_sprint37_06_erfolge.sql
--   fs_alle_fahrten: 20261125230000_sprint37_04_fahrscheine.sql
--   fs_fahrten_fenster: 20261126100000_sprint37_05_gruppen_fahrscheine.sql
--   complete_hin: 20261118190000_sprint03b_preracun.sql
--   complete_rueck: 20261118190000_sprint03b_preracun.sql
--   upsert_day: 20261117170000_sprint02_basis.sql

-- ---------- tablica spiele: jezik, zona, glavna igra (kao content/spiele.yaml) ----------
-- sprache/zeitzone vrijede za glavnu igru; Regio igra ih nasljeđuje od svoje glavne igre (haupt) – kao u spiele.yaml.
alter table public.spiele
  add column if not exists sprache text not null default 'de-DE',
  add column if not exists zeitzone text not null default 'Europe/Berlin',
  add column if not exists haupt text references public.spiele (id);
comment on column public.spiele.sprache is '44-03a: jezik igre (de-DE, de-AT, hr-HR …) – content/spiele.yaml sprache';
comment on column public.spiele.zeitzone is '44-03a: zona domicilne države (promjena dana u ponoć) – content/spiele.yaml zeitzone';
comment on column public.spiele.haupt is '44-03a: glavna igra Regio igre (de-regio-nord → de); kod glavne igre null';

update public.spiele set haupt = regexp_replace(id, '-regio-.*$', '') where art = 'regio' and haupt is null;
-- 44-01: naziv „WieWeit?“ (vidi se u adminu → Statistik)
update public.spiele set name = replace(name, 'Wie weit?', 'WieWeit?') where name like '%Wie weit?%';

-- ---------- pomoćne funkcije: jedino mjesto gdje stoji zadana igra i zona ----------
-- zadana igra = prva aktivna glavna igra po redoslijedu (danas de)
create or replace function public.standard_spiel()
returns text language sql stable set search_path = ''
as $$
  select coalesce((select id from public.spiele where art = 'haupt' order by (not aktiv), reihenfolge, id limit 1), 'de')
$$;

-- zona zadane igre (admin, statistika cijele igre, funkcije bez igre)
create or replace function public.standard_zone()
returns text language sql stable set search_path = ''
as $$
  select coalesce((select zeitzone from public.spiele where id = public.standard_spiel()), 'Europe/Berlin')
$$;

-- zona igre; Regio igra → zona glavne igre; nepoznata igra → zadana zona
create or replace function public.spiel_zone(p_spiel text)
returns text language sql stable set search_path = ''
as $$
  select coalesce((select coalesce(h.zeitzone, s.zeitzone)
                     from public.spiele s left join public.spiele h on h.id = s.haupt
                    where s.id = p_spiel), public.standard_zone())
$$;

-- glavna igra: de-regio-nord → de, de → de; nepoznata igra → ona sama
create or replace function public.spiel_haupt(p_spiel text)
returns text language sql stable set search_path = ''
as $$
  select coalesce((select coalesce(haupt, id) from public.spiele where id = p_spiel), p_spiel)
$$;

-- igra Freundeslige (ligen.basis_spiel)
create or replace function public.liga_spiel(p_liga uuid)
returns text language sql stable set search_path = ''
as $$
  select coalesce((select basis_spiel from public.ligen where id = p_liga), public.standard_spiel())
$$;

-- dan igre po zoni te igre (game_today() bez igre = zadana zona; pozivi prelaze na ovu inačicu
-- najkasnije s prvom igrom izvan srednjoeuropske zone)
create or replace function public.game_today(p_spiel text)
returns date language sql stable set search_path = ''
as $$ select (now() at time zone public.spiel_zone(p_spiel))::date $$;

create or replace function public.game_date_open(p_date date, p_spiel text)
returns boolean language sql stable set search_path = ''
as $$
  select p_date = public.game_today(p_spiel)
      or (p_date = public.game_today(p_spiel) - 1
          and (now() at time zone public.spiel_zone(p_spiel))::time < time '00:15')
$$;

-- ---------- funkcije ----------

create or replace function public.admin_fahrscheine(p_von date, p_bis date)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'tage', coalesce((
      select jsonb_agg(z order by z.tag) from (
        select d::date as tag,
               (select coalesce(sum(menge), 0) from public.fahrscheine f where (f.erstellt at time zone public.standard_zone())::date = d and not f.gruppe and f.art = 'frei' and f.grund <> 'rueck') as frei,
               (select coalesce(sum(menge), 0) from public.fahrscheine f where (f.erstellt at time zone public.standard_zone())::date = d and f.gruppe and f.art = 'frei') as frei_gruppe,
               (select coalesce(sum(menge), 0) from public.fahrscheine f where (f.erstellt at time zone public.standard_zone())::date = d and f.art = 'abo' and not f.gruppe) as abo,
               (select coalesce(sum(menge), 0) from public.fahrscheine f where (f.erstellt at time zone public.standard_zone())::date = d and f.art = 'abo' and f.gruppe) as abo_gruppe,
               (select count(*) from public.fahrscheine f where (f.erstellt at time zone public.standard_zone())::date = d and f.art = 'paket' and not f.gruppe) as pakete,
               (select coalesce(-sum(b.delta) filter (where b.delta < 0), 0) from public.fahrschein_buchungen b join public.fahrscheine p on p.id = b.posten_id
                 where (b.am at time zone public.standard_zone())::date = d and not p.gruppe) as verbraucht,
               (select coalesce(sum(b.delta) filter (where b.delta > 0), 0) from public.fahrschein_buchungen b join public.fahrscheine p on p.id = b.posten_id
                 where (b.am at time zone public.standard_zone())::date = d and not p.gruppe) as zurueck,
               (select coalesce(-sum(b.delta), 0) from public.fahrschein_buchungen b join public.fahrscheine p on p.id = b.posten_id
                 where (b.am at time zone public.standard_zone())::date = d and p.gruppe) as verbraucht_gruppe,
               (select count(*) from public.fahrscheine f where f.datum = d and f.grund = 'fahrten' and f.fenster = 'fruehzug') as fruehzug,
               (select count(*) from public.fahrscheine f where f.datum = d and f.grund = 'fahrten' and f.fenster = 'pendlerzug') as pendlerzug,
               (select count(*) from public.fahrscheine f where f.datum = d and f.grund = 'fenster' and f.fenster = 'mittagszug') as mittagszug,
               (select count(*) from public.fahrscheine f where f.datum = d and f.grund = 'fenster' and f.fenster = 'feierabendzug') as feierabendzug,
               (select count(*) from public.gruppen_duelle g where (g.erstellt at time zone public.standard_zone())::date = d) as gruppen,
               (select count(*) from public.gruppen_teilnehmer t join public.gruppen_duelle g on g.id = t.gruppe_id
                 where (g.erstellt at time zone public.standard_zone())::date = d and t.rolle = 'gast') as gruppen_eingeladen
          from generate_series(p_von, p_bis, interval '1 day') d) z), '[]'::jsonb),
    'bestand', (select jsonb_build_object(
        'frei', coalesce(sum(rest) filter (where art = 'frei' and not gruppe), 0),
        'abo', coalesce(sum(rest) filter (where art = 'abo' and not gruppe), 0),
        'paket', coalesce(sum(rest) filter (where art = 'paket' and not gruppe), 0),
        'frei_gruppe', coalesce(sum(rest) filter (where art = 'frei' and gruppe), 0),
        'abo_gruppe', coalesce(sum(rest) filter (where art = 'abo' and gruppe), 0),
        'paket_gruppe', coalesce(sum(rest) filter (where art = 'paket' and gruppe), 0),
        'spieler', count(distinct user_id))
      from public.fahrscheine where rest > 0 and (gueltig_bis is null or gueltig_bis > now())));
end;
$$;

create or replace function public.statistik_aktiv(p_von date, p_bis date)
returns table (user_id uuid, datum date, spiel text)
language sql stable security definer set search_path = ''
as $$
  select j.owner_id, o.game_date, o.country
    from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
   where j.superseded_at is null and o.game_date between p_von and p_bis
  union
  select a.user_id, (a.gezeigt_um at time zone public.standard_zone())::date, 'duell'
    from public.duell_antworten a
   where a.gezeigt_um >= public.statistik_tagesbeginn(p_von)
     and a.gezeigt_um < public.statistik_tagesbeginn(p_bis + 1)
$$;

create or replace function public.statistik_tagesbeginn(p_d date)
returns timestamptz language sql stable set search_path = ''
as $$ select (p_d::timestamp at time zone public.standard_zone()) $$;

create or replace function public.test_heute_loeschen(p_user uuid)
returns integer
language plpgsql security definer set search_path = public
as $$
declare
  v_heute date := (now() at time zone public.standard_zone())::date;
  v_n integer;
begin
  delete from public.journeys j
   using public.daily_offers o
   where o.id = j.daily_offer_id
     and j.owner_id = p_user
     and o.game_date = v_heute;
  get diagnostics v_n = row_count;

  delete from public.erfolge_erreicht
   where user_id = p_user
     and am >= (v_heute::timestamp at time zone public.standard_zone());

  perform public.fortschritt_berechnen(p_user);
  return v_n;
end;
$$;

create or replace function public.game_today()
returns date
language sql
stable
set search_path = ''
as $$ select (now() at time zone public.standard_zone())::date $$;

create or replace function public.game_date_open(p_date date)
returns boolean
language sql
stable
set search_path = ''
as $$
  select p_date = public.game_today()
      or (p_date = public.game_today() - 1
          and (now() at time zone public.standard_zone())::time < time '00:15')
$$;

create or replace function public.fs_zone(p_user uuid)
returns text
language sql stable security definer set search_path = public
as $$
  select coalesce((select zeitzone from public.profiles where id = p_user), public.standard_zone());
$$;

create or replace function public.duell_fahrtenbuch(p_von date, p_bis date)
returns jsonb
language sql stable security definer set search_path = public
as $$
  select coalesce(jsonb_agg(jsonb_build_object(
           'id', d.id, 'tag', (d.beendet at time zone public.fs_zone((select auth.uid())))::date,
           'gegner', public.anzeige_name(case when d.spieler_a = (select auth.uid()) then d.spieler_b else d.spieler_a end),
           'punkte_ich', case when d.spieler_a = (select auth.uid()) then d.punkte_a else d.punkte_b end,
           'punkte_gegner', case when d.spieler_a = (select auth.uid()) then d.punkte_b else d.punkte_a end,
           'ergebnis', case when d.ergebnis = 'remis' then 'remis'
                            when (d.ergebnis = 'a') = (d.spieler_a = (select auth.uid())) then 'sieg' else 'niederlage' end
         ) order by d.beendet), '[]'::jsonb)
    from public.duelle d
   where (d.spieler_a = (select auth.uid()) or d.spieler_b = (select auth.uid()))
     and d.status = 'beendet'
     and (d.beendet at time zone public.fs_zone((select auth.uid())))::date between p_von and p_bis;
$$;

create or replace function public.fahrscheine_stand()
returns jsonb
language plpgsql volatile security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_heute date := public.game_today();
  v_tz text;
  v_frei integer; v_abo_n integer; v_paket integer;
  g_frei integer; g_abo integer; g_paket integer;
  v_ist_abo boolean;
  v_monat date := date_trunc('month', now() at time zone public.fs_zone(v_uid))::date;
begin
  if v_uid is null or not public.ist_angemeldet(v_uid) then
    return jsonb_build_object('angemeldet', false);
  end if;
  perform public.fahrscheine_auffuellen(v_uid);
  v_tz := public.fs_zone(v_uid);
  select coalesce(sum(rest) filter (where art = 'frei' and not gruppe), 0)::int,
         coalesce(sum(rest) filter (where art = 'abo' and not gruppe), 0)::int,
         coalesce(sum(rest) filter (where art = 'paket' and not gruppe), 0)::int,
         coalesce(sum(rest) filter (where art = 'frei' and gruppe), 0)::int,
         coalesce(sum(rest) filter (where art = 'abo' and gruppe), 0)::int,
         coalesce(sum(rest) filter (where art = 'paket' and gruppe), 0)::int
    into v_frei, v_abo_n, v_paket, g_frei, g_abo, g_paket
    from public.fahrscheine
   where user_id = v_uid and rest > 0 and (gueltig_bis is null or gueltig_bis > now());
  v_ist_abo := public.fs_abo(v_uid);
  return jsonb_build_object(
    'angemeldet', true,
    'gesamt', v_frei + v_abo_n + v_paket,
    'frei', v_frei,
    'abo', v_abo_n,
    'paket', v_paket,
    'gruppe', jsonb_build_object('gesamt', g_frei + g_abo + g_paket, 'frei', g_frei, 'abo', g_abo, 'paket', g_paket,
                                 'max', public.fs_wert('gruppe_max'), 'start', public.fs_wert('start_gruppe'),
                                 'pro_karte', greatest(public.fs_wert('gruppe_pro_karte'), 1)),
    'frei_max', public.fs_wert('frei_max'),
    'start', public.fs_wert('start'),
    'frei_tage', public.fs_wert('frei_tage'),
    'ist_abo', v_ist_abo,
    'abo_monat', public.fs_wert('abo_monat'),
    'abo_gruppe', public.fs_wert('abo_gruppe'),
    -- po vrsti, skupini i danu isteka (najraniji prvi; paket zadnji)
    'posten', coalesce((
      select jsonb_agg(jsonb_build_object('art', t.art, 'gruppe', t.gruppe, 'anzahl', t.anzahl, 'bis', t.bis)
                       order by t.gruppe, case t.art when 'frei' then 0 when 'abo' then 1 else 2 end, t.bis nulls last)
        from (select art, gruppe, sum(rest)::int as anzahl, max(gueltig_bis) as bis
                from public.fahrscheine
               where user_id = v_uid and rest > 0 and (gueltig_bis is null or gueltig_bis > now())
               group by art, gruppe, (gueltig_bis at time zone public.fs_zone(v_uid))::date) t), '[]'::jsonb),
    'heute', jsonb_build_object(
      'fahrten', exists (select 1 from public.fahrscheine where user_id = v_uid and not gruppe and grund = 'fahrten' and datum = v_heute),
      'fenster', (select fenster from public.fahrscheine where user_id = v_uid and not gruppe and grund = 'fahrten' and datum = v_heute limit 1),
      'plus', public.fs_wert('tag_fahrten'),
      'mittagszug', exists (select 1 from public.fahrscheine where user_id = v_uid and grund = 'fenster' and datum = v_heute and fenster = 'mittagszug'),
      'feierabendzug', exists (select 1 from public.fahrscheine where user_id = v_uid and grund = 'fenster' and datum = v_heute and fenster = 'feierabendzug')),
    -- prozori za prikaz (vrijeme u zoni igrača)
    'zone', v_tz,
    'fenster', jsonb_build_array(
      jsonb_build_object('id', 'fruehzug', 'von', public.fs_text('fruehzug_von'), 'bis', public.fs_text('fruehzug_bis'), 'art', 'fahrten', 'wert', public.fs_wert('fruehzug_faktor')),
      jsonb_build_object('id', 'pendlerzug', 'von', public.fs_text('pendlerzug_von'), 'bis', public.fs_text('pendlerzug_bis'), 'art', 'fahrten', 'wert', public.fs_wert('pendlerzug_faktor')),
      jsonb_build_object('id', 'mittagszug', 'von', public.fs_text('mittagszug_von'), 'bis', public.fs_text('mittagszug_bis'), 'art', 'gruppe', 'wert', public.fs_wert('mittagszug_gruppe')),
      jsonb_build_object('id', 'feierabendzug', 'von', public.fs_text('feierabendzug_von'), 'bis', public.fs_text('feierabendzug_bis'), 'art', 'gruppe', 'wert', public.fs_wert('feierabendzug_gruppe'))),
    -- pregled: ovaj mjesec (bez povrata kao „dobiveno“)
    'monat', jsonb_build_object(
      'erhalten', (select coalesce(sum(menge), 0) from public.fahrscheine
                    where user_id = v_uid and not gruppe and grund <> 'rueck' and (erstellt at time zone public.fs_zone(v_uid))::date >= v_monat),
      'verbraucht', (select coalesce(-sum(b.delta), 0) from public.fahrschein_buchungen b join public.fahrscheine p on p.id = b.posten_id
                      where b.user_id = v_uid and not p.gruppe and (b.am at time zone public.fs_zone(v_uid))::date >= v_monat),
      'gruppe_erhalten', (select coalesce(sum(menge), 0) from public.fahrscheine
                           where user_id = v_uid and gruppe and (erstellt at time zone public.fs_zone(v_uid))::date >= v_monat),
      'gruppe_verbraucht', (select coalesce(-sum(b.delta), 0) from public.fahrschein_buchungen b join public.fahrscheine p on p.id = b.posten_id
                             where b.user_id = v_uid and p.gruppe and (b.am at time zone public.fs_zone(v_uid))::date >= v_monat)),
    'paket_menge', public.fs_wert('paket'),
    'paket_gruppe', public.fs_wert('paket_gruppe'),
    'paket_kaufbar', v_ist_abo and v_frei = 0 and v_abo_n < public.fs_wert('paket_ab_abo_unter')
                     and public.fs_text('paddle_paket_preis') <> ''
  );
end;
$$;

create or replace function public.fs_duell_heute(p_user uuid, p_datum date)
returns boolean
language sql stable security definer set search_path = public
as $$
  select exists (select 1 from public.duell_antworten a
                  where a.user_id = p_user and a.beantwortet_um is not null
                    and (a.beantwortet_um at time zone public.fs_zone(p_user))::date = p_datum);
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
                                                 union select public.standard_spiel()) s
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

create or replace function public.fortschritt_berechnen(p_user uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  pk jsonb := (select punkte from public.fortschritt_konfig where id = 1);
  v_heute date := public.game_today();
  v_heimat text;
  r record;
  w jsonb;
  v_min integer;
  v_ligen integer;
  v_gmin integer;
  v_gmax integer;
begin
  if p_user is null or not exists (select 1 from public.profiles where id = p_user) then return; end if;
  if pk is null then return; end if;
  v_min := coalesce((pk->>'min_fahrten_tag')::int, 10);
  v_gmin := coalesce((pk->>'gruppe_min_fertig')::int, 3);
  v_gmax := coalesce((pk->>'gruppe_max_tag')::int, 3);
  v_ligen := greatest((select count(*) from public.spiele where aktiv)::int, 2);
  select heimat_station into v_heimat from public.profiles where id = p_user;

  -- 1) službene vožnje igrača (sve lige)
  create temp table if not exists _fs_j (
    id uuid, spiel text, offer bigint, datum date, origin text, destination text, stations text[], radar boolean,
    km numeric, proz numeric, roh numeric, station text, ids jsonb, start_ts timestamptz, ende_ts timestamptz,
    raketen integer, perfekt boolean) on commit drop;
  truncate _fs_j;
  insert into _fs_j
  select j.id, o.country, o.id, o.game_date, j.origin, j.destination, o.stations,
         coalesce((j.hin_result->>'radar')::boolean, false),
         coalesce((j.hin_result->>'km')::numeric, 0), coalesce((j.hin_result->>'proz')::numeric, 0),
         coalesce((j.hin_result->>'roh')::numeric, 0), j.hin_result->>'station',
         case when jsonb_typeof(j.hin_result->'ids') = 'array' then j.hin_result->'ids' else '[]'::jsonb end,
         coalesce(j.hin_started_at, j.hin_completed_at), j.hin_completed_at,
         (select count(*) from public.journey_answers a where a.journey_id = j.id and a.direction = 'hin' and a.vehicle = 'rakete')::int,
         (select count(*) >= 6 and count(*) = count(a.answer_index) from public.journey_answers a
           where a.journey_id = j.id and a.direction = 'hin')
    from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
   where j.owner_id = p_user and j.superseded_at is null;

  -- priznati predloženi odgovori
  create temp table if not exists _fs_aa (journey uuid, spiel text, pos integer, am timestamptz) on commit drop;
  truncate _fs_aa;
  insert into _fs_aa
  select j.id, j.spiel, a.position, j.ende_ts
    from _fs_j j join public.journey_answers a on a.journey_id = j.id
   where a.candidate_no is not null and not a.candidate_auto
     and exists (select 1 from public.answer_entries e join public.answer_reviews rv on rv.id = e.review_id
                  where e.journey_id = a.journey_id and e.direction = a.direction and e.position = a.position
                    and e.attempt_no = a.candidate_no and rv.status in ('heute', 'dauerhaft', 'alias'));

  -- 2) duel, grupni izazov, dnevne pobjede u Freundeslizi
  create temp table if not exists _fs_d (id uuid, beendet timestamptz, sieg boolean, remis boolean, ich integer, gegner integer, elo integer) on commit drop;
  truncate _fs_d;
  insert into _fs_d
  select d.id, d.beendet,
         (d.ergebnis = 'a' and d.spieler_a = p_user) or (d.ergebnis = 'b' and d.spieler_b = p_user),
         d.ergebnis = 'remis',
         case when d.spieler_a = p_user then d.punkte_a else d.punkte_b end,
         case when d.spieler_a = p_user then d.punkte_b else d.punkte_a end,
         case when d.spieler_a = p_user then d.elo_a_nachher else d.elo_b_nachher end
    from public.duelle d
   where d.status = 'beendet' and (d.spieler_a = p_user or d.spieler_b = p_user);

  create temp table if not exists _fs_g (id uuid, fertig timestamptz, gespielt boolean, sieg boolean, fertig_n integer, voll boolean, herausf boolean) on commit drop;
  truncate _fs_g;
  insert into _fs_g
  select g.id, t.fertig_um, t.status = 'fertig',
         t.status = 'fertig' and g.status in ('beendet', 'abgelaufen')
           and not exists (select 1 from public.gruppen_teilnehmer o
                            where o.gruppe_id = g.id and o.user_id <> p_user and o.status = 'fertig'
                              and (o.punkte > t.punkte or (o.punkte = t.punkte and o.zeit_ms < t.zeit_ms))),
         (select count(*) from public.gruppen_teilnehmer o where o.gruppe_id = g.id and o.status = 'fertig')::int,
         t.status = 'fertig'
           and (select count(*) from public.gruppen_antworten a where a.gruppe_id = g.id and a.user_id = p_user and a.richtig) >= cardinality(g.fragen),
         t.rolle = 'herausforderer'
    from public.gruppen_duelle g join public.gruppen_teilnehmer t on t.gruppe_id = g.id and t.user_id = p_user;

  create temp table if not exists _fs_ts (liga_id uuid, datum date) on commit drop;
  truncate _fs_ts;
  insert into _fs_ts
  with meine as (select m.liga_id from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id and l.archiviert_at is null
                  where m.user_id = p_user),
       f as (select ml.liga_id, j.daily_offer_id as offer, o.game_date as datum, j.owner_id,
                    coalesce((j.hin_result->>'radar')::boolean, false) as radar, coalesce((j.hin_result->>'proz')::numeric, 0) as proz
               from meine ml
               join public.liga_mitglieder m on m.liga_id = ml.liga_id
               join public.journeys j on j.owner_id = m.user_id and j.superseded_at is null
               join public.daily_offers o on o.id = j.daily_offer_id and o.country = public.liga_spiel(ml.liga_id) and o.game_date < v_heute),
       t as (select liga_id, offer, count(*) as n, max(proz) filter (where not radar) as mx from f group by 1, 2)
  select f.liga_id, f.datum from f join t on t.liga_id = f.liga_id and t.offer = f.offer
   where f.owner_id = p_user and not f.radar and t.n >= 3 and f.proz = t.mx and f.proz > 0;

  -- 3) metrike – zajedno za sve lige ('global')
  w := (select jsonb_build_object(
          'fahrten', count(*) filter (where not radar),
          'ziele', count(*) filter (where not radar and station = destination),
          'km', round(coalesce(sum(km) filter (where not radar), 0)),
          'raketen', coalesce(sum(raketen) filter (where not radar), 0),
          'perfekt', count(*) filter (where not radar and perfekt),
          'geblitzt', count(*) filter (where radar),
          'mitternacht', count(*) filter (where (start_ts at time zone public.spiel_zone(spiel))::time >= time '23:55'
                                             or (start_ts at time zone public.spiel_zone(spiel))::time < time '00:05'),
          'fruehaufsteher', count(*) filter (where not radar and (ende_ts at time zone public.spiel_zone(spiel))::time >= time '04:00'
                                                and (ende_ts at time zone public.spiel_zone(spiel))::time < time '06:00'),
          'punktlandung', count(*) filter (where not radar and station = destination and roh > 0 and roh <= km * 1.005),
          'knapp_daneben', count(*) filter (where not radar and station is distinct from destination and proz >= 95),
          'doppelrakete', count(*) filter (where not radar and raketen >= 2),
          'heimspiel', count(*) filter (where v_heimat is not null and origin = v_heimat),
          'feiertag', count(*) filter (where to_char(datum, 'MM-DD') in ('12-24', '12-25', '12-26', '01-01')),
          'antworten_anerkannt', (select count(*) from _fs_aa),
          'serie_max', (select coalesce(max(n), 0) from (
                          select count(*) n from (
                            select datum - (row_number() over (order by datum))::int as g
                              from (select distinct datum from _fs_j x where not x.radar) d) y
                           group by g) z),
          'grosser_tag', (select count(*) from (select datum from _fs_j x where not x.radar group by datum
                                                  having count(distinct spiel) >= v_ligen) z),
          'regio_ligen', (select count(distinct x.spiel) from _fs_j x join public.spiele s on s.id = x.spiel and s.art = 'regio'
                           where not x.radar))
        from _fs_j);

  -- zatvoreni dani s dovoljno vožnji: Rarität, Einsamer Wolf, Tagesbester
  w := w || (
    with tage as (select x.offer, x.id, x.proz from _fs_j x
                   where x.datum < v_heute and not x.radar
                     and (select count(*) from public.journeys q where q.daily_offer_id = x.offer and q.superseded_at is null) >= v_min),
         cnt as (select q.daily_offer_id as offer, a.question_id, a.answer_index, count(distinct q.owner_id) as n
                   from public.journey_answers a join public.journeys q on q.id = a.journey_id
                  where q.daily_offer_id in (select offer from tage) and q.superseded_at is null
                    and a.direction = 'hin' and a.answer_index is not null
                  group by 1, 2, 3),
         mine as (select t.offer, a.question_id, a.answer_index from tage t
                    join public.journey_answers a on a.journey_id = t.id and a.direction = 'hin' and a.answer_index is not null),
         m as (select mine.offer, c.n, (select min(c2.n) from cnt c2 where c2.offer = mine.offer) as mn
                 from mine join cnt c on c.offer = mine.offer and c.question_id = mine.question_id and c.answer_index = mine.answer_index)
    select jsonb_build_object(
      'einsamer_wolf', count(distinct m.offer) filter (where m.n = 1),
      'seltenste', count(distinct m.offer) filter (where m.n = m.mn),
      'tagesbester', (select count(*) from tage t
                       where t.proz > 0
                         and t.proz >= (select max(coalesce((q.hin_result->>'proz')::numeric, 0)) from public.journeys q
                                         where q.daily_offer_id = t.offer and q.superseded_at is null
                                           and not coalesce((q.hin_result->>'radar')::boolean, false))))
      from m);

  w := w || jsonb_build_object(
    'duelle', (select count(*) from _fs_d),
    'duell_siege', (select count(*) from _fs_d where sieg),
    'duell_remis', (select count(*) from _fs_d where remis),
    'duell_perfekt', (select count(*) from _fs_d where ich >= 15),
    'duell_serie_max', (select coalesce(max(n), 0) from (
                          select count(*) n from (
                            select sieg, sum(case when sieg then 0 else 1 end) over (order by beendet, id) as g from _fs_d) x
                           where sieg group by g) y),
    'duell_elo_max', (select coalesce(max(elo), 0) from _fs_d),
    'aufholjagd', (select count(*) from _fs_d d where d.sieg
                     and (select count(*) from public.duell_antworten a where a.duell_id = d.id and a.user_id = p_user and a.runde <= 3 and a.richtig)
                       < (select count(*) from public.duell_antworten a where a.duell_id = d.id and a.user_id <> p_user and a.runde <= 3 and a.richtig)),
    'gruppen_gestartet', (select count(*) from _fs_g where herausf),
    'gruppensiege', (select count(*) from _fs_g where sieg and fertig_n >= v_gmin),
    'volle_zehn', (select count(*) from _fs_g where voll),
    'ligen', (select count(*) from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id and l.archiviert_at is null where m.user_id = p_user),
    'ligen_gegruendet', (select count(*) from public.ligen l where l.besitzer = p_user and l.archiviert_at is null),
    'mitspieler', (select count(distinct m2.user_id) from public.liga_mitglieder m1
                     join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id and m2.user_id <> p_user
                     join public.ligen l on l.id = m1.liga_id and l.archiviert_at is null
                    where m1.user_id = p_user),
    'liga_tagessiege', (select count(*) from _fs_ts),
    'werber', 0,
    'fruehzug', (select count(*) from public.fahrscheine where user_id = p_user and grund = 'fahrten' and fenster = 'fruehzug'),
    'pendlerzug', (select count(*) from public.fahrscheine where user_id = p_user and grund = 'fahrten' and fenster = 'pendlerzug'),
    'duell_fenster', (select count(*) from public.fahrscheine where user_id = p_user and grund = 'fenster'),
    'fenster', (select count(*) from public.fahrscheine where user_id = p_user and fenster is not null
                  and ((grund = 'fahrten' and fenster in ('fruehzug', 'pendlerzug')) or grund = 'fenster')));
  insert into public.fortschritt_stand (user_id, spiel, werte, aktualisiert) values (p_user, 'global', w, now())
    on conflict (user_id, spiel) do update set werte = excluded.werte, aktualisiert = now();

  -- 4) karta po ligi: osvojena polja, kolodvori, cijele savezne zemlje
  for r in select distinct spiel from _fs_j loop
    w := (
      with ids as (select distinct jsonb_array_elements_text(x.ids) as id from _fs_j x where x.spiel = r.spiel and not x.radar),
           f as (select * from public.spiel_felder sf where sf.spiel = r.spiel),
           b as (select f.bl, bool_and(f.id in (select id from ids)) as alle from f where f.bl is not null group by f.bl)
      select jsonb_build_object(
        'flaeche_proz', case when (select sum(km2) from f) > 0
                             then round(100.0 * coalesce((select sum(km2) from f where f.id in (select id from ids)), 0) / (select sum(km2) from f), 1)
                             else 0 end,
        'bahnhoefe_proz', case when (select count(*) from f) > 0
                               then round(100.0 * (select count(*) from f where f.id in (select id from ids)) / (select count(*) from f), 1)
                               else 0 end,
        'laender_ganz', case when (select count(*) from b) > 0 and (select bool_and(alle) from b) then 999
                             else (select count(*) from b where alle) end,
        'bahnhoefe_n', (select count(*) from f where f.id in (select id from ids))));
    insert into public.fortschritt_stand (user_id, spiel, werte, aktualisiert) values (p_user, r.spiel, w, now())
      on conflict (user_id, spiel) do update set werte = excluded.werte, aktualisiert = now();
  end loop;

  -- 4b) zajedno iz liga: kolodvori u svim ligama, cijela savezna zemlja, cijela karta (37-07)
  update public.fortschritt_stand g
     set werte = g.werte || (select jsonb_build_object(
                   'bahnhoefe_alle', coalesce(sum((s.werte->>'bahnhoefe_n')::int), 0),
                   'laender_ganz_max', coalesce(max(case when (s.werte->>'laender_ganz')::int > 0 then 1 else 0 end), 0),
                   'karte_komplett', count(*) filter (where (s.werte->>'flaeche_proz')::numeric >= 99.95))
                   from public.fortschritt_stand s
                  where s.user_id = p_user and s.spiel <> 'global' and s.spiel in (select distinct spiel from _fs_j))
   where g.user_id = p_user and g.spiel = 'global';

  -- 5) dosegnute razine i stavke zbirki (nikad se ne brišu); zatim zbirka = zbroj svih događaja stavki (37-07b)
  insert into public.erfolg_stufen_erreicht (user_id, familie, spiel, stufe)
  select p_user, f.id, st.spiel, k.k
    from public.erfolg_familien f
    join public.fortschritt_stand st on st.user_id = p_user
                                    and ((f.scope = 'global' and st.spiel = 'global') or (f.scope = 'liga' and st.spiel <> 'global'))
    cross join lateral generate_subscripts(f.stufen, 1) k(k)
   where f.aktiv and coalesce((st.werte->>f.metrik)::numeric, 0) >= f.stufen[k.k]
  on conflict do nothing;
  update public.fortschritt_stand g
     set werte = g.werte || coalesce((select jsonb_object_agg(z.id, (select coalesce(sum(public.andenken_anzahl(t.stufen[1], (g.werte->>t.metrik)::numeric,
                                                                                exists (select 1 from public.erfolg_stufen_erreicht x
                                                                                         where x.user_id = p_user and x.familie = t.id))), 0)
                                                                     from public.erfolg_familien t
                                                                    where t.aktiv and t.sammlung = z.id))
                                        from public.erfolg_familien z
                                       where z.aktiv and exists (select 1 from public.erfolg_familien t where t.sammlung = z.id)), '{}'::jsonb)
   where g.user_id = p_user and g.spiel = 'global';
  insert into public.erfolg_stufen_erreicht (user_id, familie, spiel, stufe)
  select p_user, f.id, 'global', k.k
    from public.erfolg_familien f
    join public.fortschritt_stand st on st.user_id = p_user and st.spiel = 'global'
    cross join lateral generate_subscripts(f.stufen, 1) k(k)
   where f.aktiv and f.sammlung is null and exists (select 1 from public.erfolg_familien t where t.sammlung = f.id)
     and coalesce((st.werte->>f.metrik)::numeric, 0) >= f.stufen[k.k]
  on conflict do nothing;

  -- 6) Bahnpunkte: željeno stanje → punkte_buchungen (ispravci i brisanja, npr. nakon preračuna)
  create temp table if not exists _fs_soll (spiel text, quelle text, ref text, punkte integer, am timestamptz) on commit drop;
  truncate _fs_soll;
  insert into _fs_soll
  select spiel, 'fahrt', id::text, round(km / greatest(coalesce((pk->>'fahrt_km_teiler')::numeric, 20), 1))::int, ende_ts
    from _fs_j where not radar and km > 0;
  insert into _fs_soll
  select spiel, 'ziel', id::text, coalesce((pk->>'ziel')::int, 0), ende_ts from _fs_j where not radar and station = destination;
  insert into _fs_soll
  select spiel, 'rakete', id::text, raketen * coalesce((pk->>'rakete')::int, 0), ende_ts from _fs_j where not radar and raketen > 0;
  insert into _fs_soll
  select spiel, 'serie', spiel || ':' || datum, coalesce((pk->>'serie_7')::int, 0), (datum + time '12:00') at time zone public.spiel_zone(spiel)
    from (select spiel, datum, row_number() over (partition by spiel, g order by datum) as n
            from (select spiel, datum, datum - (row_number() over (partition by spiel order by datum))::int as g
                    from (select distinct spiel, datum from _fs_j where not radar) d) x) y
   where n % 7 = 0;
  insert into _fs_soll
  select spiel, 'antwort', journey || ':' || pos, coalesce((pk->>'antwort_anerkannt')::int, 0), am from _fs_aa;
  insert into _fs_soll
  select 'global', 'duell', id::text,
         case when sieg then coalesce((pk->>'duell_sieg')::int, 0) when remis then coalesce((pk->>'duell_remis')::int, 0)
              else coalesce((pk->>'duell_niederlage')::int, 0) end,
         beendet
    from _fs_d;
  insert into _fs_soll
  select public.liga_spiel(liga_id), 'liga', liga_id || ':' || datum, coalesce((pk->>'liga_tagessieg')::int, 0), (datum + time '23:00') at time zone public.spiel_zone(public.liga_spiel(liga_id))
    from _fs_ts;
  -- grupni izazov: odigran + 1. mjesto (od v_gmin gotovih), najviše v_gmax izazova dnevno
  insert into _fs_soll
  select 'global', 'gruppe', id::text, coalesce((pk->>'gruppe_gespielt')::int, 0), fertig
    from (select g.*, row_number() over (partition by (g.fertig at time zone public.fs_zone(p_user))::date order by g.fertig, g.id) as n
            from _fs_g g where g.gespielt and g.fertig is not null) x
   where n <= v_gmax;
  insert into _fs_soll
  select 'global', 'gruppe', id || ':sieg', coalesce((pk->>'gruppe_sieg')::int, 0), fertig
    from (select g.*, row_number() over (partition by (g.fertig at time zone public.fs_zone(p_user))::date order by g.fertig, g.id) as n
            from _fs_g g where g.gespielt and g.fertig is not null) x
   where n <= v_gmax and sieg and fertig_n >= v_gmin;
  -- razine Erfolga
  insert into _fs_soll
  select es.spiel, 'erfolg', es.familie || ':' || es.stufe, coalesce(f.punkte[es.stufe], 0), es.am
    from public.erfolg_stufen_erreicht es join public.erfolg_familien f on f.id = es.familie
   where es.user_id = p_user and coalesce(f.punkte[es.stufe], 0) > 0;
  delete from _fs_soll where punkte <= 0;

  delete from public.punkte_buchungen b
   where b.user_id = p_user
     and not exists (select 1 from _fs_soll s where s.spiel = b.spiel and s.quelle = b.quelle and s.ref = b.ref);
  insert into public.punkte_buchungen (user_id, spiel, quelle, ref, punkte, am)
  select p_user, spiel, quelle, ref, max(punkte), min(am) from _fs_soll group by spiel, quelle, ref
  on conflict (user_id, spiel, quelle, ref) do update set punkte = excluded.punkte, am = excluded.am
   where public.punkte_buchungen.punkte is distinct from excluded.punkte or public.punkte_buchungen.am is distinct from excluded.am;
end;
$$;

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
        from (select m.user_id, coalesce((select sum(b.punkte) from public.punkte_buchungen b
                                            where b.user_id = m.user_id
                                              and (b.am at time zone public.spiel_zone(public.liga_spiel(p_liga)))::date >= v_von
                                              and (b.am at time zone public.spiel_zone(public.liga_spiel(p_liga)))::date < v_bis), 0)::int as p
                from public.liga_mitglieder m where m.liga_id = p_liga) z), '[]'::jsonb));
end;
$$;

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
           coalesce((select sum(b.punkte) from public.punkte_buchungen b
                      where b.user_id = m.user_id
                        and (b.am at time zone public.spiel_zone(me.basis_spiel))::date >= date_trunc('month', (select heute from ich))::date), 0) as p
      from meine me join public.liga_mitglieder m on m.liga_id = me.id),
  monr as (select mon.*, rank() over (partition by mon.liga_id order by mon.p desc)::int as platz from mon where mon.p > 0),
  regio as (
    select me.id as liga_id, jsonb_agg(distinct o.country) as spiele
      from meine me
      join public.liga_mitglieder m on m.liga_id = me.id
      join public.journeys j on j.owner_id = m.user_id and j.superseded_at is null
      join public.daily_offers o on o.id = j.daily_offer_id and o.game_date = (select heute from ich) and o.country <> me.basis_spiel
     where public.spiel_haupt(o.country) = me.basis_spiel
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

create or replace function public.startseite_gesehen(p_spiel text, p_geraet text)
returns void
language plpgsql security definer set search_path = ''
as $$
declare v_uid uuid := (select auth.uid());
begin
  if v_uid is null or not public.partner_zaehlt(v_uid) then return; end if;
  if not exists (select 1 from public.profiles p where p.id = v_uid) then return; end if;
  if not exists (select 1 from public.spiele s where s.id = p_spiel) then return; end if;
  insert into public.partner_start (datum, spiel, user_id, geraet, stunde)
  values (public.game_today(), p_spiel, v_uid, case when p_geraet = 'mobil' then 'mobil' else 'desktop' end,
          extract(hour from now() at time zone public.spiel_zone(p_spiel))::smallint)
  on conflict do nothing;
end;
$$;

create or replace function public.regio_offen(p_datum date default null)
returns text[]
language sql stable security definer set search_path = public
as $$
  select coalesce(array_agg(distinct s.id order by s.id), '{}')
  from public.daily_offers o
  cross join lateral unnest(o.stations) as st(id)
  join public.bahnhof_land b on b.id = st.id
  join public.spiele s on s.art = 'regio' and s.haupt = o.country and b.land = any (s.laender)   -- bez s.aktiv: to je zastavica objave (kao dosad u recht)
  where o.status <> 'draft'
    and o.game_date = coalesce(p_datum, (now() at time zone public.spiel_zone(o.country))::date);
$$;

create or replace function public.meine_statistik(p_spiel text default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_spiel text := nullif(p_spiel, '');
  v_karte text := coalesce(nullif(p_spiel, ''), public.standard_spiel());
  v_voll boolean;
  v_zone text;
  v_heute date := public.game_today();
  v_j jsonb;          -- službene vožnje (odabrane lige) kao niz – osnova za sve odjeljke
  v_a jsonb;          -- odgovori tih vožnji (samo za punu statistiku)
  v_tage jsonb;       -- nizovi (od–do, dana)
  v_bereiche jsonb;
  v_karte_j jsonb;
  v_out jsonb;
  v_q jsonb;          -- po vožnji: % drugih nižih (q) i prosjek svih tog dana
  -- najbolji mogući udio km po odgovoru = km_anteil_max iz content/regeln.yaml (0,125); Raketa se reže na 100 %
  c_max constant numeric := 0.125;
begin
  if v_uid is null or not public.ist_angemeldet(v_uid) then
    return jsonb_build_object('stufe', 'gast');
  end if;
  v_voll := public.recht(v_uid, 'premium');
  select coalesce(nullif(zeitzone, ''), public.standard_zone()) into v_zone from public.profiles where id = v_uid;
  v_zone := coalesce(v_zone, public.standard_zone());

  select coalesce(jsonb_agg(jsonb_build_object(
           'id', j.id, 'spiel', o.country, 'd', o.game_date, 'von', j.origin, 'nach', j.destination,
           'proz', coalesce((j.hin_result->>'proz')::numeric, 0),
           'km', coalesce((j.hin_result->>'km')::numeric, 0),
           'radar', coalesce((j.hin_result->>'radar')::boolean, false),
           'ids', coalesce(j.hin_result->'ids', '[]'::jsonb),
           'start', j.hin_started_at, 'ende', j.hin_completed_at, 'offer', o.id, 'nr', o.day_no,
           'l', nullif(o.public_day->'trassen'->(j.origin || '>' || j.destination)->>'km', '')::numeric)), '[]'::jsonb)
    into v_j
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
   where j.owner_id = v_uid and j.superseded_at is null
     and (v_spiel is null or o.country = v_spiel);

  -- nizovi uzastopnih dana (sve odabrane lige: dan s barem jednom službenom vožnjom)
  with t as (select distinct (x->>'d')::date as d from jsonb_array_elements(v_j) x),
       g as (select d, d - (row_number() over (order by d))::int as grp from t),
       s as (select min(d) as von, max(d) as bis, count(*) as tage from g group by grp)
  select coalesce(jsonb_agg(jsonb_build_object('von', von, 'bis', bis, 'tage', tage) order by bis desc), '[]'::jsonb)
    into v_tage from s;

  -- karta: osvojena polja odabrane lige (sve lige → Bundesliga); vožnje s radarom ne osvajaju
  with ids as (select distinct jsonb_array_elements_text(x->'ids') as id
                 from jsonb_array_elements(v_j) x
                where x->>'spiel' = v_karte and not (x->>'radar')::boolean),
       f as (select * from public.spiel_felder sf where sf.spiel = v_karte)
  select jsonb_build_object(
           'spiel', v_karte,
           'proz', case when (select sum(km2) from f) > 0
                        then round(100.0 * coalesce((select sum(km2) from f where f.id in (select id from ids)), 0) / (select sum(km2) from f), 1)
                        else 0 end,
           'bahnhoefe', (select count(*) from f where f.id in (select id from ids)),
           'bahnhoefe_alle', (select count(*) from f),
           'laender', coalesce((select jsonb_agg(jsonb_build_object('bl', b.bl, 'proz', b.proz) order by b.proz desc, b.bl)
                                  from (select f.bl, round(100.0 * coalesce(sum(f.km2) filter (where f.id in (select id from ids)), 0) / nullif(sum(f.km2), 0), 1) as proz
                                          from f where f.bl is not null group by f.bl) b), '[]'::jsonb))
    into v_karte_j;

  v_out := jsonb_build_object(
    'stufe', case when v_voll then 'voll' else 'konto' end,
    'probe_moeglich', not v_voll and not exists (select 1 from public.entitlements e where e.user_id = v_uid and e.entitlement_key = 'probe'),
    'spiel', v_spiel,
    -- lige u kojima je igrač ikad vozio (čipovi), Bundesliga prva
    'spiele', coalesce((select jsonb_agg(s.country order by (public.spiel_haupt(s.country) = s.country) desc, s.country)
                          from (select distinct o.country from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
                                 where j.owner_id = v_uid and j.superseded_at is null) s), '[]'::jsonb),
    'uebersicht', (select jsonb_build_object(
        'fahrten', count(*),
        'gesamt_km', coalesce(round(sum((x->>'km')::numeric)), 0),
        'weiteste', coalesce(max((x->>'km')::numeric) filter (where not (x->>'radar')::boolean), 0),
        'erobert', (v_karte_j->>'proz')::numeric,
        'karte', v_karte,
        'serie', coalesce((select (s->>'tage')::int from jsonb_array_elements(v_tage) s
                            where (s->>'bis')::date >= v_heute - 1 order by (s->>'bis')::date desc limit 1), 0),
        'laengste', coalesce((select max((s->>'tage')::int) from jsonb_array_elements(v_tage) s), 0),
        'geblitzt', count(*) filter (where (x->>'radar')::boolean),
        -- 37-12b: datum i Tag N uz rekorde
        'weiteste_d', (select jsonb_build_object('d', y->>'d', 'nr', (y->>'nr')::int, 'spiel', y->>'spiel') from jsonb_array_elements(v_j) y
                        where not (y->>'radar')::boolean order by (y->>'km')::numeric desc, (y->>'d')::date desc limit 1),
        'bester_d', (select jsonb_build_object('d', y->>'d', 'nr', (y->>'nr')::int, 'spiel', y->>'spiel') from jsonb_array_elements(v_j) y
                      order by (y->>'proz')::numeric desc, (y->>'d')::date desc limit 1),
        'schnitt', coalesce(round(avg((x->>'proz')::numeric), 1), 0),
        'bester', coalesce(max((x->>'proz')::numeric), 0))
      from jsonb_array_elements(v_j) x));

  -- odgovori (područje, udio od najboljeg mogućeg, rijetkost, vrijeme) – za Wissen
  select coalesce(jsonb_agg(jsonb_build_object(
           'j', a.journey_id, 'pos', a.position, 'd', o.game_date, 'q', a.question_id,
           'antwort', a.canonical, 'km', a.km, 'fz', a.vehicle, 'erk', a.recognition, 'am', a.answered_at,
           'roh', nullif(btrim(a.raw_answer), ''), 'vers', jsonb_array_length(coalesce(a.attempts, '[]'::jsonb)),
           'zuletzt', nullif(btrim(a.attempts->-1->>'text'), ''),
           'start', jj.hin_started_at,
           -- područje pitanja (lokalna pitanja s rute: 'route' → 'regional'); grupa Kataloga iz šifre kat_[regio_]eNN_GG_PP_QQ (37-10b)
           'bereich', (select case when b = 'route' then 'regional' else b end from (select coalesce(
                         (select e->>'bereich' from jsonb_array_elements(o.public_day->'hin') e where e->>'id' = a.question_id limit 1),
                         o.public_day->'routenfragen'->a.question_id->>'bereich', 'regional') as b) bb),
           'gruppe', substring(a.question_id from '^kat_(?:[a-z]+_)?e[0-9]{2}_([0-9]{2})_[0-9]{2}_[0-9]{2}$'),
           'frage', coalesce((select e->>'frage' from jsonb_array_elements(o.public_day->'hin') e where e->>'id' = a.question_id limit 1),
                             o.public_day->'routenfragen'->a.question_id->>'frage', a.question_id),
           'anteil', case when a.canonical is null then 0
                          else least(1, a.km / nullif(c_max * nullif(o.public_day->'trassen'->(jj.origin || '>' || jj.destination)->>'km', '')::numeric, 0)) end,
           'share', (select s.share from public.answer_daily_stats s
                      where s.daily_offer_id = o.id and s.direction = 'hin' and s.question_id = a.question_id and s.canonical = a.canonical),
           'gleich', (select s.n from public.answer_daily_stats s
                      where s.daily_offer_id = o.id and s.direction = 'hin' and s.question_id = a.question_id and s.canonical = a.canonical))), '[]'::jsonb)
    into v_a
    from public.journey_answers a
    join public.journeys jj on jj.id = a.journey_id
    join public.daily_offers o on o.id = jj.daily_offer_id
   where a.direction = 'hin'
     and a.journey_id in (select (x->>'id')::uuid from jsonb_array_elements(v_j) x);

  -- 37-10b (odluka Kresimira 27. 11. 2026): dva stupnja – područje i u njemu grupe Kataloga
  select coalesce(jsonb_agg(jsonb_build_object('bereich', b.bereich, 'n', b.n, 'anteil', b.anteil, 'leer', b.leer,
                    'richtig', b.richtig,
                    'gruppen', coalesce((select jsonb_agg(jsonb_build_object('gruppe', g.gruppe, 'n', g.n, 'anteil', g.anteil, 'richtig', g.richtig)
                                                          order by g.anteil desc, g.gruppe)
                                           from (select y->>'gruppe' as gruppe, count(*) as n,
                                                        round(100 * avg(coalesce((y->>'anteil')::numeric, 0)), 1) as anteil,
                                                        round(100.0 * count(*) filter (where y->>'antwort' is not null) / count(*), 1) as richtig
                                                   from jsonb_array_elements(v_a) y
                                                  where y->>'bereich' = b.bereich and y->>'gruppe' is not null group by 1) g), '[]'::jsonb))
                            order by b.anteil desc nulls last, b.bereich), '[]'::jsonb)
    into v_bereiche
    from (select x->>'bereich' as bereich, count(*) as n,
                 round(100 * avg(coalesce((x->>'anteil')::numeric, 0)), 1) as anteil,
                 count(*) filter (where x->>'antwort' is null) as leer,
                 round(100.0 * count(*) filter (where x->>'antwort' is not null) / count(*), 1) as richtig
            from jsonb_array_elements(v_a) x group by 1) b;

  -- Wissen ukratko (i za Konto): najjače i najslabije područje (barem 3 odgovora)
  v_out := v_out || jsonb_build_object('wissen_kurz', (
    select jsonb_build_object(
      'stark', (select b->>'bereich' from jsonb_array_elements(v_bereiche) b where (b->>'n')::int >= 3
                 order by (b->>'anteil')::numeric desc limit 1),
      'schwach', (select b->>'bereich' from jsonb_array_elements(v_bereiche) b where (b->>'n')::int >= 3
                   order by (b->>'anteil')::numeric asc limit 1))));

  if not v_voll then
    return v_out;
  end if;

  -- 37-12: po vožnji udio drugih službenih vožnji istog dana s nižim % (q) i prosjek svih (daily_summary)
  select coalesce(jsonb_agg(jsonb_build_object('d', x->>'d', 'proz', (x->>'proz')::numeric, 'alle', ds.hin_proz_avg,
           'q', (select count(*) filter (where (o2.hin_result->>'proz')::numeric < (x->>'proz')::numeric)::numeric / nullif(count(*), 0)
                   from public.journeys o2
                  where o2.daily_offer_id = (x->>'offer')::bigint and o2.superseded_at is null and o2.owner_id <> v_uid))), '[]'::jsonb)
    into v_q
    from jsonb_array_elements(v_j) x
    left join public.daily_summary ds on ds.daily_offer_id = (x->>'offer')::bigint;

  v_out := v_out || jsonb_build_object(
    -- B Fahrten: kalendar (zadnjih 365 dana), po ligi, doba dana, trajanje
    'kalender', coalesce((select jsonb_agg(jsonb_build_object('d', d, 'proz', proz, 'n', n) order by d)
                            from (select (x->>'d')::date as d, round(avg((x->>'proz')::numeric), 1) as proz, count(*) as n
                                    from jsonb_array_elements(v_j) x where (x->>'d')::date > v_heute - 365 group by 1) k), '[]'::jsonb),
    'ligen', coalesce((select jsonb_agg(jsonb_build_object('spiel', spiel, 'n', n, 'schnitt', schnitt) order by n desc, spiel)
                         from (select x->>'spiel' as spiel, count(*) as n, round(avg((x->>'proz')::numeric), 1) as schnitt
                                 from jsonb_array_elements(v_j) x group by 1) l), '[]'::jsonb),
    'tageszeit', (select jsonb_build_object(
                    'morgen', count(*) filter (where h between 5 and 10),
                    'mittag', count(*) filter (where h between 11 and 16),
                    'abend', count(*) filter (where h between 17 and 22),
                    'nacht', count(*) filter (where h >= 23 or h <= 4))
                    from (select extract(hour from (coalesce(x->>'start', x->>'ende'))::timestamptz at time zone v_zone)::int as h
                            from jsonb_array_elements(v_j) x where coalesce(x->>'start', x->>'ende') is not null) z),
    'dauer_s', (select round(avg(s)) from (select extract(epoch from (x->>'ende')::timestamptz - (x->>'start')::timestamptz) as s
                                             from jsonb_array_elements(v_j) x where x->>'start' is not null and x->>'ende' is not null) z
                 where s between 10 and 3600),
    -- C najboljih 5
    'beste', coalesce((select jsonb_agg(b) from (
                 select jsonb_build_object('d', x->>'d', 'spiel', x->>'spiel', 'von', x->>'von', 'nach', x->>'nach',
                                           'km', (x->>'km')::numeric, 'proz', (x->>'proz')::numeric) as b
                   from jsonb_array_elements(v_j) x where not (x->>'radar')::boolean
                  order by (x->>'proz')::numeric desc, (x->>'d')::date desc limit 5) t), '[]'::jsonb),
    -- D karta
    'karte_info', v_karte_j || jsonb_build_object(
        'von', coalesce((select jsonb_agg(jsonb_build_object('id', id, 'n', n)) from (
                 select x->>'von' as id, count(*) as n from jsonb_array_elements(v_j) x group by 1 order by 2 desc, 1 limit 3) t), '[]'::jsonb),
        'nach', coalesce((select jsonb_agg(jsonb_build_object('id', id, 'n', n)) from (
                 select x->>'nach' as id, count(*) as n from jsonb_array_elements(v_j) x group by 1 order by 2 desc, 1 limit 3) t), '[]'::jsonb)),
    -- E nizovi od 3 dana (najdulji prvi, najviše 10)
    'serien', coalesce((select jsonb_agg(s order by (s->>'tage')::int desc, (s->>'bis')::date desc)
                          from (select s from jsonb_array_elements(v_tage) s where (s->>'tage')::int >= 3
                                 order by (s->>'tage')::int desc, (s->>'bis')::date desc limit 10) t), '[]'::jsonb),
    -- F radar
    'blitz', coalesce((select jsonb_agg(jsonb_build_object('d', x->>'d', 'spiel', x->>'spiel', 'von', x->>'von', 'nach', x->>'nach')
                                        order by (x->>'d')::date desc)
                         from jsonb_array_elements(v_j) x where (x->>'radar')::boolean), '[]'::jsonb),
    -- G tjedni prosjek: ti i svi igrači na iste dane (daily_summary)
    'verlauf', coalesce((select jsonb_agg(jsonb_build_object('woche', w, 'ich', ich, 'alle', alle) order by w) from (
                 select date_trunc('week', (x->>'d')::date)::date as w,
                        round(avg((x->>'proz')::numeric), 1) as ich,
                        round(avg(ds.hin_proz_avg), 1) as alle
                   from jsonb_array_elements(v_j) x
                   left join public.daily_summary ds on ds.daily_offer_id = (x->>'offer')::bigint
                  where (x->>'d')::date > v_heute - 364
                  group by 1) t), '[]'::jsonb),
    -- „besser als x % der Spieler“: po vožnji udio drugih službenih vožnji istog dana s nižim %, prosjek
    'besser_als', (select round(100 * avg((y->>'q')::numeric), 0) from jsonb_array_elements(v_q) y where y->>'q' is not null),
    -- 37-12: dani iznad prosjeka svih i dani u najboljih 10 %
    'vergleich', (select jsonb_build_object(
                    'ueber', count(*) filter (where (y->>'alle') is not null and (y->>'proz')::numeric > (y->>'alle')::numeric),
                    'von', count(*) filter (where (y->>'alle') is not null),
                    'top10', count(*) filter (where (y->>'q')::numeric >= 0.9),
                    'top_von', count(*) filter (where (y->>'q') is not null))
                    from jsonb_array_elements(v_q) y),
    -- H Wissen
    'wissen', jsonb_build_object(
        'bereiche', v_bereiche,
        'seltenste', coalesce((select jsonb_agg(z) from (
                        select jsonb_build_object('d', x->>'d', 'frage', x->>'frage', 'antwort', x->>'antwort', 'share', (x->>'share')::numeric) as z
                          from jsonb_array_elements(v_a) x
                         where x->>'antwort' is not null and x->>'share' is not null
                         order by (x->>'share')::numeric asc, (x->>'d')::date desc limit 10) t), '[]'::jsonb),
        'fahrzeuge', coalesce((select jsonb_object_agg(fz, n) from (
                        select x->>'fz' as fz, count(*) as n from jsonb_array_elements(v_a) x where x->>'fz' is not null group by 1) t), '{}'::jsonb),
        'zeit_s', (select round(avg(s), 1) from (
                     select extract(epoch from (x->>'am')::timestamptz
                              - coalesce(lag((x->>'am')::timestamptz) over (partition by x->>'j' order by (x->>'pos')::int), (x->>'start')::timestamptz)) as s
                       from jsonb_array_elements(v_a) x where x->>'am' is not null) t where s between 1 and 120),
        'gesamt', jsonb_array_length(v_a),
        'leer', (select count(*) from jsonb_array_elements(v_a) x where x->>'antwort' is null),
        'verziehen', (select count(*) from jsonb_array_elements(v_a) x where x->>'antwort' is not null and coalesce(x->>'erk', '') <> 'exakt')));

  -- 37-12: vožnje – medijan, najkraća, do cilja; gdje staneš (% duljine rute); km po danu u tjednu
  v_out := v_out || jsonb_build_object(
    'fahrten_mehr', (select jsonb_build_object(
        'median', coalesce(round((percentile_cont(0.5) within group (order by (x->>'km')::numeric))::numeric), 0),
        'kuerzeste', coalesce(round(min((x->>'km')::numeric)), 0),
        -- Kresimir 12:34: prikaz u % (ne u km)
        'median_proz', coalesce(round((percentile_cont(0.5) within group (order by (x->>'proz')::numeric))::numeric, 1), 0),
        'schwaechste', coalesce(min((x->>'proz')::numeric), 0),
        'ziel', count(*) filter (where (x->>'l')::numeric > 0 and (x->>'km')::numeric >= (x->>'l')::numeric))
      from jsonb_array_elements(v_j) x),
    'halt', (select coalesce(jsonb_agg(coalesce(c.n, 0) order by g.b), '[]'::jsonb)
               from generate_series(0, 10) g(b)
               left join (select case when (x->>'km')::numeric >= (x->>'l')::numeric then 10
                                      else least(9, floor(10 * (x->>'km')::numeric / (x->>'l')::numeric))::int end as b, count(*) as n
                            from jsonb_array_elements(v_j) x where (x->>'l')::numeric > 0 group by 1) c on c.b = g.b),
    'wochentage', (select coalesce(jsonb_agg(jsonb_build_object('tag', g.t, 'km', coalesce(w.km, 0), 'proz', coalesce(w.proz, 0), 'n', coalesce(w.n, 0)) order by g.t), '[]'::jsonb)
                     from generate_series(1, 7) g(t)
                     left join (select extract(isodow from (x->>'d')::date)::int as t, round(avg((x->>'km')::numeric)) as km,
                                       round(avg((x->>'proz')::numeric), 1) as proz, count(*) as n
                                  from jsonb_array_elements(v_j) x group by 1) w on w.t = g.t),
    -- 37-12: odgovori
    'antworten', (select jsonb_build_object(
        'gesamt', count(*),
        'richtig', count(*) filter (where x->>'antwort' is not null),
        'erste', count(*) filter (where x->>'antwort' is not null and (x->>'vers')::int = 0),
        'versuche', round(avg((x->>'vers')::int + case when x->>'antwort' is not null then 1 else 0 end), 1),
        'einzig', count(*) filter (where (x->>'gleich')::int = 1),
        -- 37-12b: krivo upisano / bez upisa; priznate prijave (kandidati)
        'falsch', count(*) filter (where x->>'antwort' is null and coalesce(x->>'roh', x->>'zuletzt') is not null),
        'ohne', count(*) filter (where x->>'antwort' is null and coalesce(x->>'roh', x->>'zuletzt') is null),
        'anerkannt', (select count(distinct r.id) from public.answer_entries ae join public.answer_reviews r on r.id = ae.review_id
                       where r.status in ('heute', 'dauerhaft', 'alias')
                         and ae.journey_id in (select (y->>'id')::uuid from jsonb_array_elements(v_j) y)),
        'gleich_schnitt', round(100 * avg((x->>'share')::numeric), 1),
        'meiste_km', (select jsonb_build_object('antwort', y->>'antwort', 'frage', y->>'frage', 'km', round((y->>'km')::numeric), 'd', y->>'d')
                        from jsonb_array_elements(v_a) y where y->>'antwort' is not null
                       order by (y->>'km')::numeric desc, (y->>'d')::date desc limit 1),
        'laengste', (select jsonb_build_object('antwort', y->>'antwort', 'frage', y->>'frage', 'd', y->>'d')
                       from jsonb_array_elements(v_a) y where y->>'antwort' is not null
                      order by char_length(y->>'antwort') desc, (y->>'d')::date desc limit 1),
        'schnellste', (select jsonb_build_object('antwort', t.antwort, 'frage', t.frage, 's', round(t.s::numeric, 1), 'd', t.d)
                         from (select y->>'antwort' as antwort, y->>'frage' as frage, y->>'d' as d,
                                      extract(epoch from (y->>'am')::timestamptz
                                        - coalesce(lag((y->>'am')::timestamptz) over (partition by y->>'j' order by (y->>'pos')::int), (y->>'start')::timestamptz)) as s
                                 from jsonb_array_elements(v_a) y where y->>'am' is not null) t
                        where t.antwort is not null and t.s between 0.5 and 120 order by t.s asc limit 1),
        'fehler', coalesce((select jsonb_agg(f) from (
                     select jsonb_build_object('d', y->>'d', 'frage', y->>'frage', 'text', coalesce(y->>'roh', y->>'zuletzt')) as f
                       from jsonb_array_elements(v_a) y
                      where y->>'antwort' is null and coalesce(y->>'roh', y->>'zuletzt') is not null
                      order by (y->>'d')::date desc, (y->>'pos')::int desc limit 5) t), '[]'::jsonb),
        'buchstaben', coalesce((select jsonb_agg(jsonb_build_object('b', b, 'n', n) order by n desc, b) from (
                         select upper(left(y->>'antwort', 1)) as b, count(*) as n
                           from jsonb_array_elements(v_a) y where coalesce(y->>'antwort', '') <> ''
                          group by 1 order by 2 desc, 1 limit 5) t), '[]'::jsonb))
      from jsonb_array_elements(v_a) x),
    -- 37-12: po redu pitanja (Ø km po mjestu pitanja)
    -- (Kresimir 12:16: u % ostvarenih najviše mogućih km – kao „vom Max.“ u Wissen)
    'positionen', coalesce((select jsonb_agg(jsonb_build_object('pos', p, 'km', km, 'proz', proz, 'n', n) order by p) from (
                     select (x->>'pos')::int as p, round(avg((x->>'km')::numeric)) as km,
                            round(100 * avg(coalesce((x->>'anteil')::numeric, 0)), 1) as proz, count(*) as n
                       from jsonb_array_elements(v_a) x group by 1) t), '[]'::jsonb));

  -- 37-12b: zadnjih 14 dana – ti i prosjek svih (po danu); vožnje po satu (24); Raketen (jackpot vozilo iz regeln.yaml: id 'rakete')
  v_out := v_out || jsonb_build_object(
    'tage14', coalesce((select jsonb_agg(z order by z->>'d') from (
                 select jsonb_build_object('d', y->>'d', 'ich', round(avg((y->>'proz')::numeric), 1), 'alle', round(avg((y->>'alle')::numeric), 1)) as z
                   from jsonb_array_elements(v_q) y group by y->>'d' order by y->>'d' desc limit 14) t), '[]'::jsonb),
    'stunden', (select coalesce(jsonb_agg(coalesce(c.n, 0) order by g.h), '[]'::jsonb)
                  from generate_series(0, 23) g(h)
                  left join (select extract(hour from (coalesce(x->>'start', x->>'ende'))::timestamptz at time zone v_zone)::int as h, count(*) as n
                               from jsonb_array_elements(v_j) x where coalesce(x->>'start', x->>'ende') is not null group by 1) c on c.h = g.h),
    'raketen', jsonb_build_object(
        'n', (select count(*) from jsonb_array_elements(v_a) x where x->>'fz' = 'rakete'),
        'letzte', (select jsonb_build_object('d', x->>'d', 'antwort', x->>'antwort', 'frage', x->>'frage')
                     from jsonb_array_elements(v_a) x where x->>'fz' = 'rakete' order by (x->>'d')::date desc, (x->>'pos')::int desc limit 1),
        -- Kresimir 12:58: pločica otvara popis (najviše 30, najnovije prve)
        'liste', coalesce((select jsonb_agg(z) from (
                   select jsonb_build_object('d', x->>'d', 'antwort', x->>'antwort', 'frage', x->>'frage') as z
                     from jsonb_array_elements(v_a) x where x->>'fz' = 'rakete'
                    order by (x->>'d')::date desc, (x->>'pos')::int desc limit 30) t), '[]'::jsonb)),
    -- Kresimir 12:58: odgovori koje je dao samo igrač (pločica „nur du“ otvara popis; najviše 30)
    'einzig_liste', coalesce((select jsonb_agg(z) from (
                   select jsonb_build_object('d', x->>'d', 'antwort', x->>'antwort', 'frage', x->>'frage') as z
                     from jsonb_array_elements(v_a) x where (x->>'gleich')::int = 1
                    order by (x->>'d')::date desc, (x->>'pos')::int desc limit 30) t), '[]'::jsonb));
  return v_out;
end;
$$;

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
  if v_spiel <> l.basis_spiel and public.spiel_haupt(v_spiel) <> l.basis_spiel then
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
               -- Sprint 37-02 dopuna 6: usporedba s drugima na istom pitanju (isti dan, ista igra)
               -- mjesto u ligi po km (jednaki km = isto mjesto) i broj članova lige s tim pitanjem
               'liga_platz', 1 + (select count(*) from public.journey_answers y
                   join public.journeys jy on jy.id = y.journey_id and jy.superseded_at is null and jy.daily_offer_id = v_offer
                   join public.liga_mitglieder m on m.liga_id = p_liga and m.user_id = jy.owner_id
                  where y.direction = 'hin' and y.question_id = a.question_id and y.km > a.km),
               'liga_n', (select count(*) from public.journey_answers y
                   join public.journeys jy on jy.id = y.journey_id and jy.superseded_at is null and jy.daily_offer_id = v_offer
                   join public.liga_mitglieder m on m.liga_id = p_liga and m.user_id = jy.owner_id
                  where y.direction = 'hin' and y.question_id = a.question_id),
               -- najbolji priznati odgovor u ligi (najviše km)
               'liga_beste', (select jsonb_build_object('antwort', y.canonical, 'km', y.km) from public.journey_answers y
                   join public.journeys jy on jy.id = y.journey_id and jy.superseded_at is null and jy.daily_offer_id = v_offer
                   join public.liga_mitglieder m on m.liga_id = p_liga and m.user_id = jy.owner_id
                  where y.direction = 'hin' and y.question_id = a.question_id and y.canonical is not null
                  order by y.km desc, y.canonical limit 1),
               -- najčešći priznati odgovor svih igrača i udio bez odgovora
               'haeufigste', (select jsonb_build_object('antwort', h.canonical, 'anteil', round(h.anteil, 4)) from (
                   select x.canonical, count(*)::numeric / sum(count(*)) over () as anteil
                     from public.journey_answers x
                     join public.journeys jx on jx.id = x.journey_id and jx.superseded_at is null and jx.daily_offer_id = v_offer
                    where x.direction = 'hin' and x.question_id = a.question_id
                    group by x.canonical) h
                  where h.canonical is not null order by h.anteil desc, h.canonical limit 1),
               'ohne', (select round((count(*) filter (where x.canonical is null))::numeric / nullif(count(*), 0), 4)
                   from public.journey_answers x
                   join public.journeys jx on jx.id = x.journey_id and jx.superseded_at is null and jx.daily_offer_id = v_offer
                  where x.direction = 'hin' and x.question_id = a.question_id),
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

create or replace function public.liga_statistik(p_liga uuid, p_spiel text default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_heute date := public.game_today();
  v_abo boolean;
  v_von date;
  v_spiel text;
  l public.ligen;
begin
  select * into l from public.ligen where id = p_liga and archiviert_at is null;
  if l.id is null or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'liga_kein_mitglied' using errcode = 'P0001';
  end if;
  v_abo := public.recht(v_uid, 'premium');
  v_von := case when v_abo then date '2000-01-01' else date_trunc('month', v_heute)::date end;
  -- dopuna 37-02 (odluka Kresimira 25. 11. 2026): statistika i po Regio ligama (bez p_spiel: osnovna igra lige = Bundesliga)
  v_spiel := coalesce(nullif(p_spiel, ''), l.basis_spiel);
  if v_spiel <> l.basis_spiel and public.spiel_haupt(v_spiel) <> l.basis_spiel then
    raise exception 'liga_spiel_unbekannt' using errcode = 'P0001';
  end if;
  return (
    with f as (
      select m.user_id, o.game_date as tag,
             case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else coalesce((j.hin_result->>'proz')::numeric, 0) end as proz,
             j.origin as von, j.destination as nach, (j.hin_result->>'km')::numeric as km,
             coalesce((j.hin_result->>'radar')::boolean, false) as radar
        from public.liga_mitglieder m
        join public.journeys j on j.owner_id = m.user_id and j.superseded_at is null
        join public.daily_offers o on o.id = j.daily_offer_id and o.country = v_spiel and o.game_date between v_von and v_heute
       where m.liga_id = p_liga),
    s as (select f.*, (f.proz > 0 and f.proz = max(f.proz) over (partition by f.tag)) as sieg from f),
    g as (select f.user_id, f.tag, f.tag - (row_number() over (partition by f.user_id order by f.tag))::int as grp from f),
    sl as (select g.user_id, count(*)::int as laenge, max(g.tag) as bis from g group by g.user_id, g.grp),
    p as (select s.user_id, count(*)::int as tage, round(avg(s.proz), 1) as schnitt, max(s.proz) as beste,
                 (count(*) filter (where s.sieg))::int as siege
            from s group by s.user_id)
    select jsonb_build_object(
      'zeitraum', case when v_abo then 'alle' else 'monat' end,
      'spiel', v_spiel,
      'heute', v_heute,
      -- dopuna 3: vožnje razdoblja za kartu lige (trase i polja računa igra): [igrač, dan, od, do, km], bez radara
      'fahrten', coalesce((select jsonb_agg(jsonb_build_array(f.user_id, f.tag, f.von, f.nach, f.km) order by f.tag)
                             from f where not f.radar and f.von is not null and f.nach is not null and f.km is not null), '[]'::jsonb),
      -- igre u kojima su članovi vozili u razdoblju: prvo osnovna (Bundesliga), zatim Regio lige
      'spiele', (select coalesce(jsonb_agg(x.c order by x.c <> l.basis_spiel, x.c), jsonb_build_array(l.basis_spiel))
                   from (select distinct o2.country as c
                           from public.liga_mitglieder m2
                           join public.journeys j2 on j2.owner_id = m2.user_id and j2.superseded_at is null
                           join public.daily_offers o2 on o2.id = j2.daily_offer_id and o2.game_date between v_von and v_heute
                          where m2.liga_id = p_liga
                            and (o2.country = l.basis_spiel or public.spiel_haupt(o2.country) = l.basis_spiel)
                         union select l.basis_spiel) x),
      'von', case when v_abo then null else v_von end,
      'tage', (select count(distinct f.tag) from f),
      'mitglieder', coalesce((
        select jsonb_agg(jsonb_build_object(
                 'user', m.user_id, 'name', public.anzeige_name(m.user_id), 'ich', m.user_id = v_uid,
                 'tage', coalesce(p.tage, 0), 'schnitt', p.schnitt, 'beste', p.beste, 'siege', coalesce(p.siege, 0),
                 'serie_max', coalesce((select max(sl.laenge) from sl where sl.user_id = m.user_id), 0),
                 'serie', coalesce((select sl.laenge from sl where sl.user_id = m.user_id and sl.bis >= v_heute - 1
                                     order by sl.bis desc limit 1), 0))
               order by coalesce(p.siege, 0) desc, p.schnitt desc nulls last, m.user_id)
          from public.liga_mitglieder m left join p on p.user_id = m.user_id
         where m.liga_id = p_liga), '[]'::jsonb),
      'rekord', (select jsonb_build_object('name', public.anzeige_name(s.user_id), 'proz', s.proz, 'tag', s.tag)
                   from s order by s.proz desc, s.tag limit 1))
  );
end;
$$;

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
        where m.liga_id = p_liga
      ) t
    ), '[]'::jsonb)
  );
end;
$$;

create or replace function public.meine_fahrt_gleich(p_datum date, p_spiel text)
returns jsonb
language sql stable security definer set search_path = public
as $$
  select coalesce(jsonb_agg(jsonb_build_object('pos', a.position, 'share', s.share, 'final', s.final) order by a.position), '[]'::jsonb)
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
    join public.journey_answers a on a.journey_id = j.id and a.direction = 'hin'
    left join public.answer_daily_stats s
      on s.daily_offer_id = o.id and s.direction = 'hin' and s.question_id = a.question_id and s.canonical = a.canonical
   where j.owner_id = (select auth.uid()) and (select auth.uid()) is not null
     and j.superseded_at is null and o.game_date = p_datum and o.country = coalesce(nullif(p_spiel, ''), public.standard_spiel());
$$;

create or replace function public.recht(p_user uuid, p_was text, p_spiel text default null)
returns boolean
language sql stable security definer set search_path = public
as $$
  select case p_was
    when 'fahrtenbuch' then exists (
      select 1 from public.rechte_aktiv(p_user) r where r.entitlement_key in ('abo', 'probe', 'fahrtenbuch_archive'))
    when 'spiel' then
      not exists (select 1 from public.spiele s where s.id = coalesce(p_spiel, public.standard_spiel()) and s.premium)
      or (public.ist_angemeldet(p_user)
          and coalesce(p_spiel, public.standard_spiel()) = any (public.regio_offen()))
    when 'premium' then exists (
      select 1 from public.rechte_aktiv(p_user) r where r.entitlement_key in ('abo', 'probe'))
    when 'abo' then exists (
      select 1 from public.rechte_aktiv(p_user) r where r.entitlement_key = 'abo')
    else false
  end;
$$;

create or replace function public.spieler_karte(p_user uuid)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  k jsonb := public.duell_konst();
  pr public.profiles;
  v_abo boolean;
  v_stufe text;
  v_liga boolean;
  v_nah boolean;
  v_privat boolean;
  v_ich boolean;
begin
  if v_uid is null then raise exception 'spieler_karte_ohne_sitzung' using errcode = 'P0001'; end if;
  select * into pr from public.profiles where id = p_user;
  if pr.id is null then raise exception 'spieler_karte_unbekannt' using errcode = 'P0001'; end if;
  v_ich := p_user = v_uid;
  v_abo := public.recht(v_uid, 'premium');
  v_stufe := case when v_abo then 'abo' when public.ist_angemeldet(v_uid) then 'konto' else 'gast' end;
  v_liga := v_ich or exists (select 1 from public.liga_mitglieder m1
                               join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id
                               join public.ligen l on l.id = m1.liga_id and l.archiviert_at is null
                              where m1.user_id = v_uid and m2.user_id = p_user);
  v_nah := v_liga or exists (select 1 from public.duelle d
                              where (d.spieler_a = v_uid and d.spieler_b = p_user) or (d.spieler_a = p_user and d.spieler_b = v_uid));
  v_privat := coalesce(pr.statistik_privat, false) and not v_ich;
  return jsonb_build_object(
    'user', p_user,
    'name', public.anzeige_name(p_user),
    'ich', v_ich,
    'gast', not public.ist_angemeldet(p_user),
    'sicht', v_stufe,
    'stufe', public.fs_stufe(public.fs_summe(p_user)) - 'naechste',
    'abzeichen', public.abzeichen_info(p_user),
    'duell', coalesce((select jsonb_build_object('rating', w.rating, 'duelle', w.duelle, 'siege', w.siege, 'remis', w.remis, 'niederlagen', w.niederlagen)
                         from public.duell_wertung w where w.user_id = p_user),
                      jsonb_build_object('rating', (k->>'elo_start')::int, 'duelle', 0, 'siege', 0, 'remis', 0, 'niederlagen', 0)),
    'ligen', case when v_liga and not v_ich then coalesce((
               select jsonb_agg(jsonb_build_object('id', l.id, 'name', l.name) order by l.name)
                 from public.ligen l
                 join public.liga_mitglieder m1 on m1.liga_id = l.id and m1.user_id = v_uid
                 join public.liga_mitglieder m2 on m2.liga_id = l.id and m2.user_id = p_user
                where l.archiviert_at is null), '[]'::jsonb) else '[]'::jsonb end,
    'blockiert', exists (select 1 from public.blockiert b where b.user_id = v_uid and b.blockiert = p_user),
    'duell_offen', (select d.id from public.duelle d
                     where d.status in ('angefragt', 'angebot', 'laeuft')
                       and least(d.spieler_a, d.spieler_b) = least(v_uid, p_user) and greatest(d.spieler_a, d.spieler_b) = greatest(v_uid, p_user)
                     limit 1),
    -- Konto i Abo
    'bahnpunkte', case when v_stufe <> 'gast' then public.fs_summe(p_user) end,
    'heimat', case when v_stufe <> 'gast' and v_nah then coalesce(nullif(pr.heimat_ort, ''), pr.heimat_station) end,
    'heimat_station', case when v_stufe <> 'gast' and v_nah and coalesce(pr.heimat_ort, '') = '' then pr.heimat_station end,
    'h2h', case when v_stufe <> 'gast' and not v_ich then
             (select jsonb_build_object('s', count(*) filter (where b.erg = 's'), 'r', count(*) filter (where b.erg = 'r'),
                                        'n', count(*) filter (where b.erg = 'n'))
                from public.duell_beendete(v_uid) b where b.gegner = p_user) end,
    'heute', case when v_stufe <> 'gast' and v_liga then
               (select jsonb_build_object('von', j.origin, 'nach', j.destination, 'station', j.hin_result->>'station',
                                          'km', (j.hin_result->>'km')::numeric, 'radar', coalesce((j.hin_result->>'radar')::boolean, false),
                                          'proz', case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else (j.hin_result->>'proz')::numeric end)
                  from public.daily_offers o
                  join public.journeys j on j.daily_offer_id = o.id and j.owner_id = p_user and j.superseded_at is null
                 where o.country = public.standard_spiel() and o.game_date = public.game_today() limit 1) end,
    -- samo Abo, osim ako je igrač sakrio detaljnu statistiku
    'privat', v_privat and v_stufe = 'abo',
    'details', case when v_stufe = 'abo' and not v_privat then jsonb_build_object(
                 'fahrten', (select count(*) from public.journeys j where j.owner_id = p_user and j.superseded_at is null and j.hin_result is not null),
                 'schnitt', (select round(avg(case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else (j.hin_result->>'proz')::numeric end), 1)
                               from public.journeys j where j.owner_id = p_user and j.superseded_at is null and j.hin_result is not null),
                 'beste', (select max((j.hin_result->>'proz')::numeric) from public.journeys j
                            where j.owner_id = p_user and j.superseded_at is null and not coalesce((j.hin_result->>'radar')::boolean, false)),
                 'treffer', (select case when count(*) > 0 then round((count(*) filter (where a.richtig))::numeric / count(*), 3) end
                               from public.duell_antworten a where a.user_id = p_user and a.richtig is not null),
                 'thema', (select jsonb_build_object('bereich', t.bereich, 'n', t.n, 'r', t.r) from public.duell_themen_stat(p_user) t
                            where t.n >= 6 order by t.r::numeric / t.n desc, t.n desc limit 1)) end
  );
end;
$$;

create or replace function public.fs_alle_fahrten(p_user uuid, p_datum date)
returns boolean
language sql stable security definer set search_path = public
as $$
  with noetig as (
    select o.id from public.daily_offers o
     where o.game_date = p_datum and o.status <> 'draft'
       and (o.country = public.standard_spiel() or o.country = any (public.regio_offen(p_datum))))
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
       and (o.country = public.standard_spiel() or o.country = any (public.regio_offen(p_datum)))),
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

create or replace function public.complete_hin(p_owner uuid, p jsonb)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_offer public.daily_offers;
  v_request uuid := (p ->> 'request_id')::uuid;
  v_journey public.journeys;
begin
  select * into v_journey from public.journeys where hin_request_id = v_request;
  if found then
    if v_journey.owner_id <> p_owner then raise exception 'request_id gehört zu einem anderen Nutzer'; end if;
    return jsonb_build_object('status', 'repeat', 'journey', to_jsonb(v_journey));
  end if;

  select * into v_offer from public.daily_offers
   where country = coalesce(p ->> 'country', public.standard_spiel()) and game_date = (p ->> 'game_date')::date;
  if not found or v_offer.status <> 'published' then raise exception 'Tag nicht veröffentlicht'; end if;
  if not public.game_date_open(v_offer.game_date) then raise exception 'Tag ist schon vorbei'; end if;
  if not (p ->> 'origin' = any (v_offer.stations) and p ->> 'destination' = any (v_offer.stations))
     or p ->> 'origin' = p ->> 'destination' then
    raise exception 'Von/Nach gehören nicht zum Tagesdreieck';
  end if;

  insert into public.journeys
    (owner_id, daily_offer_id, origin, destination, hin_started_at, calc_version, hin_result, hin_request_id)
  values (
    p_owner, v_offer.id, p ->> 'origin', p ->> 'destination',
    (p ->> 'started_at')::timestamptz, (p ->> 'calc_version')::integer, p -> 'result', v_request
  )
  on conflict (owner_id, daily_offer_id) where superseded_at is null do nothing
  returning * into v_journey;

  if v_journey.id is null then
    select * into v_journey from public.journeys
     where owner_id = p_owner and daily_offer_id = v_offer.id and superseded_at is null;
    return jsonb_build_object('status', 'other_device', 'journey', to_jsonb(v_journey));
  end if;

  insert into public.journey_answers
    (journey_id, direction, position, question_id, raw_answer, normalized, canonical, answer_index,
     recognition, vehicle, km, attempts, answered_at, rules_version, confirmed)
  select v_journey.id, 'hin', a.position, a.question_id, coalesce(a.raw_answer, ''), coalesce(a.normalized, ''),
         a.canonical, a.answer_index, a.recognition, a.vehicle, coalesce(a.km, 0), coalesce(a.attempts, '[]'),
         a.answered_at, p ->> 'rules_version', coalesce(a.confirmed, false)
    from jsonb_to_recordset(p -> 'answers') as a(
      position smallint, question_id text, raw_answer text, normalized text, canonical text, answer_index integer,
      recognition text, vehicle text, km numeric, attempts jsonb, answered_at timestamptz, confirmed boolean);

  insert into public.journey_events (journey_id, owner_id, event, data)
  values (v_journey.id, p_owner, 'hin_completed',
          jsonb_build_object('request_id', v_request, 'origin', v_journey.origin, 'destination', v_journey.destination));

  return jsonb_build_object('status', 'official', 'journey', to_jsonb(v_journey));
end;
$$;

create or replace function public.complete_rueck(p_owner uuid, p jsonb)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_request uuid := (p ->> 'request_id')::uuid;
  v_journey public.journeys;
begin
  select j.* into v_journey
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
   where j.owner_id = p_owner
     and j.superseded_at is null
     and o.country = coalesce(p ->> 'country', public.standard_spiel())
     and o.game_date = (p ->> 'game_date')::date
   for update of j;
  if not found then raise exception 'keine offizielle Hinfahrt für diesen Tag'; end if;

  if v_journey.rueck_request_id = v_request then
    return jsonb_build_object('status', 'repeat', 'journey', to_jsonb(v_journey));
  end if;
  if v_journey.status <> 'hin_completed' then
    return jsonb_build_object('status', 'already_completed', 'journey', to_jsonb(v_journey));
  end if;
  if not public.game_date_open((p ->> 'game_date')::date) then raise exception 'Tag ist schon vorbei'; end if;
  if (p ->> 'started_at')::timestamptz < v_journey.hin_completed_at then
    raise exception 'Rückfahrt vor dem Ende der Hinfahrt';
  end if;

  update public.journeys set
    status = 'completed',
    rueck_started_at = (p ->> 'started_at')::timestamptz,
    rueck_completed_at = now(),
    rueck_result = p -> 'result',
    rueck_request_id = v_request
  where id = v_journey.id
  returning * into v_journey;

  insert into public.journey_answers
    (journey_id, direction, position, question_id, raw_answer, normalized, canonical, answer_index,
     recognition, vehicle, km, attempts, answered_at, rules_version, confirmed)
  select v_journey.id, 'rueck', a.position, a.question_id, coalesce(a.raw_answer, ''), coalesce(a.normalized, ''),
         a.canonical, a.answer_index, a.recognition, a.vehicle, coalesce(a.km, 0), coalesce(a.attempts, '[]'),
         a.answered_at, p ->> 'rules_version', coalesce(a.confirmed, false)
    from jsonb_to_recordset(p -> 'answers') as a(
      position smallint, question_id text, raw_answer text, normalized text, canonical text, answer_index integer,
      recognition text, vehicle text, km numeric, attempts jsonb, answered_at timestamptz, confirmed boolean);

  insert into public.journey_events (journey_id, owner_id, event, data)
  values (v_journey.id, p_owner, 'rueck_completed', jsonb_build_object('request_id', v_request));

  return jsonb_build_object('status', 'completed', 'journey', to_jsonb(v_journey));
end;
$$;

create or replace function public.upsert_day(p jsonb)
returns bigint
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_country text := coalesce(p ->> 'country', public.standard_spiel());
  v_date date := (p ->> 'game_date')::date;
  v_status public.offer_status := coalesce(p ->> 'status', 'published')::public.offer_status;
  v_id bigint;
  v_old text;
begin
  select o.id, o.plan_version into v_id, v_old
    from public.daily_offers o
   where o.country = v_country and o.game_date = v_date;

  if v_id is not null
     and v_old is distinct from p ->> 'plan_version'
     and exists (select 1 from public.journeys j where j.daily_offer_id = v_id)
     and not coalesce((p ->> 'force')::boolean, false) then
    raise exception 'Tag % (%) hat schon offizielle Fahrten – Inhalt wird nicht geändert', p ->> 'day_no', v_date;
  end if;

  insert into public.daily_offers as o
    (country, game_date, day_no, stations, plan_version, rules_version, status, public_day, published_at, updated_at)
  values (
    v_country, v_date, (p ->> 'day_no')::integer,
    array(select jsonb_array_elements_text(p -> 'stations')),
    p ->> 'plan_version', p ->> 'rules_version', v_status, p -> 'public_day',
    case when v_status <> 'draft' then now() end, now()
  )
  on conflict (country, game_date) do update set
    day_no = excluded.day_no,
    stations = excluded.stations,
    plan_version = excluded.plan_version,
    rules_version = excluded.rules_version,
    status = excluded.status,
    public_day = excluded.public_day,
    published_at = coalesce(o.published_at, excluded.published_at),
    updated_at = now()
  returning o.id into v_id;

  insert into public.daily_offer_content as c (daily_offer_id, full_day, updated_at)
  values (v_id, p -> 'full_day', now())
  on conflict (daily_offer_id) do update set full_day = excluded.full_day, updated_at = now();

  return v_id;
end;
$$;

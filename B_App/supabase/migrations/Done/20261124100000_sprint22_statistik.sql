-- Wie weit? – Sprint 22: statistika igre (Mediadaten, za sada samo admin).
-- Odluke Kresimira 23. 11. 2026 (A_Doku/AC_Sprint/22_Sprint_Statistik_Mediadaten.md):
--   - samo admin; javna stranica tek kad se imamo čime hvaliti
--   - izvori: ova baza (igrači, vožnje, povratak) + Cloudflare Web Analytics (posjete, samo online)
--   - aktivni igrač = taj dan barem jedna vožnja ILI barem jedno duel-pitanje; svaki igrač se broji jednom
--   - regije: Regio lige kao približna slika; igrače ne pitamo gdje žive
-- Statistika su samo zbrojevi po danu – nikad pojedinačni igrači, bez IP-adresa, bez kolačića.
--
-- statistik_tag: noćni snimak po danu (spiel 'alle' + svaka igra), da povijest ostane i kad se računi obrišu.
-- Stanja (lige, Abo) računaju se za kraj dana; kod naknadnog popunjavanja prošlih dana to je približno (današnji podaci).
-- Pokrenuti NAKON 20261123160100_sprint20_zeitplan.sql; zatim 20261124100100_sprint22_zeitplan.sql.

create table if not exists public.statistik_tag (
  datum date not null,
  spiel text not null,                 -- 'alle' | de | de-regio-…
  werte jsonb not null,
  berechnet timestamptz not null default now(),
  primary key (datum, spiel)
);
alter table public.statistik_tag enable row level security;
revoke all on public.statistik_tag from anon, authenticated;
grant all on public.statistik_tag to service_role;

create index if not exists duell_antworten_gezeigt_idx on public.duell_antworten (gezeigt_um);
create index if not exists daily_offers_game_date_idx on public.daily_offers (game_date);

-- početak dana d po Europe/Berlin kao timestamptz
create or replace function public.statistik_tagesbeginn(p_d date)
returns timestamptz language sql stable set search_path = ''
as $$ select (p_d::timestamp at time zone 'Europe/Berlin') $$;

-- aktivnost: (igrač, dan, igra) – vožnja (službena, nezamijenjena) ili prikazano duel-pitanje (igra 'duell')
create or replace function public.statistik_aktiv(p_von date, p_bis date)
returns table (user_id uuid, datum date, spiel text)
language sql stable security definer set search_path = ''
as $$
  select j.owner_id, o.game_date, o.country
    from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
   where j.superseded_at is null and o.game_date between p_von and p_bis
  union
  select a.user_id, (a.gezeigt_um at time zone 'Europe/Berlin')::date, 'duell'
    from public.duell_antworten a
   where a.gezeigt_um >= public.statistik_tagesbeginn(p_von)
     and a.gezeigt_um < public.statistik_tagesbeginn(p_bis + 1)
$$;

-- vrijednosti jednog dana (bez spremanja); p_spiel 'alle' ili id igre
create or replace function public.statistik_tag_werte(p_d date, p_spiel text default 'alle')
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  v_beg timestamptz := public.statistik_tagesbeginn(p_d);
  v_end timestamptz := public.statistik_tagesbeginn(p_d + 1);
  w jsonb;
  v_fahrt jsonb;
begin
  -- vožnje toga dana (za 'alle' sve igre)
  select jsonb_build_object(
           'fahrten', count(*),
           'fahrten_rueck', count(*) filter (where j.rueck_completed_at is not null),
           'fahrer', count(distinct j.owner_id),
           'km_schnitt', round(avg((j.hin_result->>'km')::numeric) filter (where not coalesce((j.hin_result->>'radar')::boolean, false)), 1),
           'proz_schnitt', round(avg((j.hin_result->>'proz')::numeric) filter (where not coalesce((j.hin_result->>'radar')::boolean, false)), 1),
           'perfekt', count(*) filter (where not coalesce((j.hin_result->>'radar')::boolean, false) and (
                        select count(*) >= 6 and count(*) = count(a.answer_index) from public.journey_answers a
                         where a.journey_id = j.id and a.direction = 'hin')))
    into v_fahrt
    from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
   where j.superseded_at is null and o.game_date = p_d and (p_spiel = 'alle' or o.country = p_spiel);

  if p_spiel <> 'alle' then
    -- igra: aktivni = vozači te igre; novi = prva vožnja u toj igri
    return v_fahrt || jsonb_build_object(
      'aktive', v_fahrt->'fahrer',
      'neue', (select count(*) from (
                 select j.owner_id from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
                  where j.superseded_at is null and o.country = p_spiel
                  group by j.owner_id having min(o.game_date) = p_d) x));
  end if;

  with akt as (select distinct a.user_id from public.statistik_aktiv(p_d, p_d) a),
       neu as (select k.user_id from akt k
                where not exists (select 1 from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
                                   where j.owner_id = k.user_id and j.superseded_at is null and o.game_date < p_d)
                  and not exists (select 1 from public.duell_antworten a where a.user_id = k.user_id and a.gezeigt_um < v_beg)),
       ser as (select u, max(g) ende, count(*) n from (
                 select u, g, g - (row_number() over (partition by u order by g))::int grp
                   from (select distinct j.owner_id u, o.game_date g from public.journeys j
                           join public.daily_offers o on o.id = j.daily_offer_id
                          where j.superseded_at is null and o.game_date between p_d - 400 and p_d) d) x
                group by u, grp)
  select jsonb_build_object(
           'aktive', (select count(*) from akt),
           'neue', (select count(*) from neu),
           'aktive_gaeste', (select count(*) from akt k join auth.users u on u.id = k.user_id where u.is_anonymous),
           'aktive_angemeldet', (select count(*) from akt k join auth.users u on u.id = k.user_id where not u.is_anonymous),
           'wau', (select count(distinct a.user_id) from public.statistik_aktiv(p_d - 6, p_d) a),
           'mau', (select count(distinct a.user_id) from public.statistik_aktiv(p_d - 29, p_d) a),
           'duell_spieler', (select count(distinct a.user_id) from public.duell_antworten a
                              where a.gezeigt_um >= v_beg and a.gezeigt_um < v_end),
           'duelle_neu', (select count(*) from public.duelle d where d.erstellt >= v_beg and d.erstellt < v_end),
           'duelle_beendet', (select count(*) from public.duelle d
                               where d.status = 'beendet' and d.beendet >= v_beg and d.beendet < v_end),
           'serie_7', (select count(*) from ser where ende = p_d and n >= 7),
           'serie_30', (select count(*) from ser where ende = p_d and n >= 30),
           'antworten_neu', (select count(*) from public.answer_reviews r where r.created_at >= v_beg and r.created_at < v_end),
           'moderiert', (select count(*) from public.answer_reviews r
                          where not r.auto and r.decided_at >= v_beg and r.decided_at < v_end),
           'ligen_neu', (select count(*) from public.ligen l where l.created_at >= v_beg and l.created_at < v_end),
           'ligen_aktiv', (select count(*) from public.ligen l
                            where l.created_at < v_end and (l.archiviert_at is null or l.archiviert_at >= v_end)),
           'liga_beitritte', (select count(*) from public.liga_mitglieder m where m.beigetreten_at >= v_beg and m.beigetreten_at < v_end),
           'liga_mitglieder', (select count(distinct m.user_id) from public.liga_mitglieder m where m.beigetreten_at < v_end),
           'abo_aktiv', (select count(distinct e.user_id) from public.entitlements e
                          where e.source = 'abo' and e.status in ('active', 'grace')
                            and e.starts_at < v_end and (e.ends_at is null or e.ends_at >= v_end)))
    into w;
  return v_fahrt || w;
end;
$$;

-- spremi dan d: 'alle' + svaka igra koja taj dan ima ponudu (idempotentno)
create or replace function public.statistik_tag_berechnen(p_d date)
returns integer
language plpgsql security definer set search_path = ''
as $$
declare
  r record;
  n integer := 0;
begin
  insert into public.statistik_tag (datum, spiel, werte, berechnet)
  values (p_d, 'alle', public.statistik_tag_werte(p_d, 'alle'), now())
  on conflict (datum, spiel) do update set werte = excluded.werte, berechnet = excluded.berechnet;
  n := 1;
  for r in select distinct o.country from public.daily_offers o where o.game_date = p_d loop
    insert into public.statistik_tag (datum, spiel, werte, berechnet)
    values (p_d, r.country, public.statistik_tag_werte(p_d, r.country), now())
    on conflict (datum, spiel) do update set werte = excluded.werte, berechnet = excluded.berechnet;
    n := n + 1;
  end loop;
  return n;
end;
$$;

-- popuni raspon dana (povijest od Tag 1 ili ponovni izračun)
create or replace function public.statistik_nachholen(p_von date, p_bis date)
returns integer
language plpgsql security definer set search_path = ''
as $$
declare
  d date := p_von;
  n integer := 0;
begin
  while d <= p_bis loop
    perform public.statistik_tag_berechnen(d);
    n := n + 1;
    d := d + 1;
  end loop;
  return n;
end;
$$;

-- noću (pg_cron): jučer i prekjučer (kasne vožnje, preračuni)
create or replace function public.statistik_nacht()
returns void
language plpgsql security definer set search_path = ''
as $$
begin
  perform public.statistik_nachholen(public.game_today() - 2, public.game_today() - 1);
end;
$$;

-- ───────── admin ─────────
-- p_gruppe: tag | woche | monat; p_spiel: alle | id igre. Dani prije danas iz snimka, danas uživo.
create or replace function public.admin_statistik(p_von date, p_bis date, p_gruppe text default 'tag', p_spiel text default 'alle')
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  v_heute date := public.game_today();
  v_bis date := least(p_bis, v_heute);
  v_von date := least(p_von, v_bis);
  v_zeilen jsonb;
  v_kenn jsonb;
  v_spiele jsonb;
  v_rueck jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_gruppe not in ('tag', 'woche', 'monat') then raise exception 'gruppe: tag | woche | monat'; end if;
  if v_bis - v_von > 800 then raise exception 'Zeitraum zu lang (max. 800 Tage)'; end if;

  create temp table if not exists _st (datum date, w jsonb) on commit drop;
  truncate _st;
  insert into _st
  select s.datum, s.werte from public.statistik_tag s
   where s.spiel = p_spiel and s.datum between v_von and v_bis and s.datum < v_heute;
  if v_bis = v_heute then insert into _st values (v_heute, public.statistik_tag_werte(v_heute, p_spiel)); end if;

  -- redovi po razdoblju
  with g as (
    select case p_gruppe when 'tag' then datum
                         when 'woche' then date_trunc('week', datum)::date
                         else date_trunc('month', datum)::date end as periode,
           datum, w from _st),
       agg as (
    select periode, min(datum) von, max(datum) bis, count(*) tage,
           round(avg((w->>'aktive')::numeric), 1) aktive_schnitt,
           sum((w->>'neue')::int) neue,
           sum((w->>'fahrten')::int) fahrten,
           sum((w->>'fahrten_rueck')::int) fahrten_rueck,
           round(avg((w->>'km_schnitt')::numeric), 1) km_schnitt,
           round(avg((w->>'proz_schnitt')::numeric), 1) proz_schnitt,
           sum((w->>'perfekt')::int) perfekt,
           round(avg((w->>'aktive_gaeste')::numeric), 1) gaeste_schnitt,
           round(avg((w->>'aktive_angemeldet')::numeric), 1) angemeldet_schnitt,
           round(avg((w->>'duell_spieler')::numeric), 1) duell_spieler_schnitt,
           sum((w->>'duelle_neu')::int) duelle_neu,
           sum((w->>'duelle_beendet')::int) duelle_beendet,
           sum((w->>'antworten_neu')::int) antworten_neu,
           sum((w->>'moderiert')::int) moderiert,
           sum((w->>'ligen_neu')::int) ligen_neu,
           sum((w->>'liga_beitritte')::int) liga_beitritte
      from g group by periode)
  select coalesce(jsonb_agg(to_jsonb(agg) || jsonb_build_object(
           -- različiti igrači u razdoblju (uživo; za dan = aktivni toga dana)
           'aktive_gesamt', (select count(distinct a.user_id) from public.statistik_aktiv(agg.von, agg.bis) a
                              where p_spiel = 'alle' or a.spiel = p_spiel))
         order by periode), '[]'::jsonb)
    into v_zeilen from agg;

  -- glavne brojke za kraj razdoblja
  select jsonb_build_object(
           'stichtag', v_bis,
           'dau_schnitt_30', (select round(avg(z.a), 1) from (
                                select (s.werte->>'aktive')::numeric a from public.statistik_tag s
                                 where s.spiel = p_spiel and s.datum between v_bis - 29 and v_bis and s.datum < v_heute
                                union all
                                select (w->>'aktive')::numeric from _st where datum = v_heute) z),
           'dau_heute', (select (w->>'aktive')::int from _st where datum = v_bis),
           'wau', (select count(distinct a.user_id) from public.statistik_aktiv(v_bis - 6, v_bis) a where p_spiel = 'alle' or a.spiel = p_spiel),
           'mau', (select count(distinct a.user_id) from public.statistik_aktiv(v_bis - 29, v_bis) a where p_spiel = 'alle' or a.spiel = p_spiel),
           'aktive_zeitraum', (select count(distinct a.user_id) from public.statistik_aktiv(v_von, v_bis) a where p_spiel = 'alle' or a.spiel = p_spiel),
           'neue_zeitraum', (select sum((w->>'neue')::int) from _st),
           'fahrten_zeitraum', (select sum((w->>'fahrten')::int) from _st),
           'duelle_zeitraum', (select sum((w->>'duelle_neu')::int) from _st),
           'serie_7', (select (w->>'serie_7')::int from _st order by datum desc limit 1),
           'serie_30', (select (w->>'serie_30')::int from _st order by datum desc limit 1),
           'ligen_aktiv', (select (w->>'ligen_aktiv')::int from _st order by datum desc limit 1),
           'liga_mitglieder', (select (w->>'liga_mitglieder')::int from _st order by datum desc limit 1),
           'abo_aktiv', (select (w->>'abo_aktiv')::int from _st order by datum desc limit 1),
           'spieler_gesamt', (select count(*) from (select distinct a.user_id from public.statistik_aktiv(date '2000-01-01', v_bis) a
                                                     where p_spiel = 'alle' or a.spiel = p_spiel) x))
    into v_kenn;
  v_kenn := v_kenn || jsonb_build_object('klebrigkeit',
    case when coalesce((v_kenn->>'mau')::numeric, 0) > 0
         then round(100 * (v_kenn->>'dau_schnitt_30')::numeric / (v_kenn->>'mau')::numeric, 1) end);

  -- povratak: igrači čiji je prvi dan u razdoblju; udio koji je igrao dan X+1 / X+7 / X+30
  -- (broje se samo igrači kojima je taj dan već prošao)
  with akt as (select a.user_id, a.datum from public.statistik_aktiv(v_von, v_heute) a
                where p_spiel = 'alle' or a.spiel = p_spiel),
       erst as (select a.user_id, min(a.datum) erster from public.statistik_aktiv(date '2000-01-01', v_heute) a
                 where p_spiel = 'alle' or a.spiel = p_spiel
                 group by a.user_id having min(a.datum) between v_von and v_bis)
  select jsonb_build_object(
           'kohorte', (select count(*) from erst),
           'd1_n', count(*) filter (where e.erster + 1 < v_heute),
           'd1', round(100.0 * count(*) filter (where e.erster + 1 < v_heute and exists (select 1 from akt k where k.user_id = e.user_id and k.datum = e.erster + 1))
                       / nullif(count(*) filter (where e.erster + 1 < v_heute), 0), 1),
           'd7_n', count(*) filter (where e.erster + 7 < v_heute),
           'd7', round(100.0 * count(*) filter (where e.erster + 7 < v_heute and exists (select 1 from akt k where k.user_id = e.user_id and k.datum = e.erster + 7))
                       / nullif(count(*) filter (where e.erster + 7 < v_heute), 0), 1),
           'd30_n', count(*) filter (where e.erster + 30 < v_heute),
           'd30', round(100.0 * count(*) filter (where e.erster + 30 < v_heute and exists (select 1 from akt k where k.user_id = e.user_id and k.datum = e.erster + 30))
                       / nullif(count(*) filter (where e.erster + 30 < v_heute), 0), 1))
    into v_rueck from erst e;

  -- igre u razdoblju (Regio = približna slika regija)
  select coalesce(jsonb_agg(jsonb_build_object('spiel', x.spiel, 'name', coalesce(sp.name, x.spiel),
                                               'spieler', x.spieler, 'fahrten', x.fahrten)
                            order by coalesce(sp.reihenfolge, 999), x.spiel), '[]'::jsonb)
    into v_spiele
    from (select o.country spiel, count(distinct j.owner_id) spieler, count(*) fahrten
            from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
           where j.superseded_at is null and o.game_date between v_von and v_bis
           group by o.country) x
    left join public.spiele sp on sp.id = x.spiel;

  return jsonb_build_object('von', v_von, 'bis', v_bis, 'gruppe', p_gruppe, 'spiel', p_spiel,
                            'zeilen', v_zeilen, 'kennzahlen', v_kenn, 'rueckkehr', v_rueck, 'spiele', v_spiele,
                            'stand', (select max(s.berechnet) from public.statistik_tag s),
                            'tage_im_snapshot', (select count(*) from public.statistik_tag s where s.spiel = 'alle'));
end;
$$;

-- igre za filter (sve koje su ikad imale ponudu)
create or replace function public.admin_statistik_spiele()
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (select coalesce(jsonb_agg(jsonb_build_object('spiel', x.country, 'name', coalesce(sp.name, x.country))
                                    order by coalesce(sp.reihenfolge, 999), x.country), '[]'::jsonb)
            from (select distinct o.country from public.daily_offers o) x
            left join public.spiele sp on sp.id = x.country);
end;
$$;

-- ponovni izračun iz admina (npr. nakon preračuna); najviše 400 dana
create or replace function public.admin_statistik_nachholen(p_von date, p_bis date)
returns integer
language plpgsql security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_bis - p_von > 400 then raise exception 'max. 400 Tage auf einmal'; end if;
  return public.statistik_nachholen(p_von, least(p_bis, public.game_today() - 1));
end;
$$;

revoke execute on function public.statistik_tagesbeginn(date), public.statistik_aktiv(date, date),
  public.statistik_tag_werte(date, text), public.statistik_tag_berechnen(date),
  public.statistik_nachholen(date, date), public.statistik_nacht()
  from public, anon, authenticated;
grant execute on function public.statistik_tagesbeginn(date), public.statistik_aktiv(date, date),
  public.statistik_tag_werte(date, text), public.statistik_tag_berechnen(date),
  public.statistik_nachholen(date, date), public.statistik_nacht()
  to service_role;
revoke execute on function public.admin_statistik(date, date, text, text), public.admin_statistik_spiele(),
  public.admin_statistik_nachholen(date, date) from public, anon;
grant execute on function public.admin_statistik(date, date, text, text), public.admin_statistik_spiele(),
  public.admin_statistik_nachholen(date, date) to authenticated, service_role;

-- povijest od prvog dana igre do jučer
select public.statistik_nachholen(
  coalesce((select min(game_date) from public.daily_offers where status <> 'draft'), public.game_today() - 1),
  public.game_today() - 1);

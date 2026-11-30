-- Sprint 45-01d1 (Kresimir 29. 11. 2026: Betrieb › Zahlen → „statement timeout“): admin_statistik brža.
-- Izvor: 20261124100000_sprint22_statistik.sql – doslovna kopija, jedna izmjena: kod grupiranja po danu „aktive_gesamt“ dolazi iz snimka dana
-- (isti broj: različiti aktivni igrači tog dana), umjesto posebnog upita nad vožnjama i duelima za svaki prikazani dan.
-- Tjedan i mjesec ostaju kao prije (različiti igrači u razdoblju se ne mogu zbrojiti iz dana).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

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
           -- 45-01d1: po danu je to već u snimku dana (aktive) – bez posebnog upita za svaki dan (prije: 30 upita za 30 dana)
           'aktive_gesamt', case when p_gruppe = 'tag' then agg.aktive_schnitt::int
                                 else (select count(distinct a.user_id) from public.statistik_aktiv(agg.von, agg.bis) a
                                        where p_spiel = 'alle' or a.spiel = p_spiel) end)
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

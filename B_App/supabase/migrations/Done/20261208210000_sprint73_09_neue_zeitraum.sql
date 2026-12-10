-- Sprint 73-09 (8. 12. 2026): admin › Brojevi – „Novi u razdoblju“ (352) bio je veći od „Ukupno igrača“ (307).
-- Uzrok: neue_zeitraum = zbroj dnevnog brojača „neue“, koji broji i račune obrisane poslije (testni podaci, gost spojen s računom) –
-- u bazi 8. 12.: zbroj „neue“ 596, a aktiv_erst (stvarni igrači) 305. Novo: broj iz aktiv_erst (prvi aktivni dan u razdoblju) – ista
-- osnova kao „Ukupno igrača“. Ostatak funkcije nepromijenjen (preuzet iz baze, pg_get_functiondef).
CREATE OR REPLACE FUNCTION public.admin_statistik(p_von date, p_bis date, p_gruppe text DEFAULT 'tag'::text, p_spiel text DEFAULT 'alle'::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_heute date := public.game_today();
  v_bis date := least(p_bis, v_heute);
  v_von date := least(p_von, v_bis);
  v_zeilen jsonb;
  v_kenn jsonb;
  v_spiele jsonb;
  v_rueck jsonb;
  v_gesamt_tag date;
  v_gesamt integer;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_gruppe not in ('tag', 'woche', 'monat') then raise exception 'gruppe: tag | woche | monat'; end if;
  if v_bis - v_von > 800 then raise exception 'Zeitraum zu lang (max. 800 Tage)'; end if;

  create temp table if not exists _st (datum date, w jsonb) on commit drop;
  truncate _st;
  insert into _st
  select s.datum, s.werte from public.statistik_tag s
   where s.spiel = p_spiel and s.datum between v_von and v_bis;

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
           sum((w->>'liga_beitritte')::int) liga_beitritte,
           -- različiti igrači u razdoblju: zadnja zaključena vrijednost u razdoblju (tjedan: WAU, mjesec: MAU)
           (array_agg((w->>'wau')::int order by datum desc) filter (where w ? 'wau'))[1] wau_letzt,
           (array_agg((w->>'mau')::int order by datum desc) filter (where w ? 'mau'))[1] mau_letzt
      from g group by periode)
  select coalesce(jsonb_agg((to_jsonb(agg) - 'wau_letzt' - 'mau_letzt') || jsonb_build_object(
           'aktive_gesamt', case p_gruppe when 'tag' then agg.aktive_schnitt::int when 'woche' then agg.wau_letzt else agg.mau_letzt end)
         order by periode), '[]'::jsonb)
    into v_zeilen from agg;

  -- igrača ukupno: zadnji zaključeni dan + novi nakon njega (današnji brojač)
  select s.datum, (s.werte->>'spieler_gesamt')::int into v_gesamt_tag, v_gesamt
    from public.statistik_tag s
   where s.spiel = p_spiel and s.datum <= v_bis and s.werte ? 'spieler_gesamt'
   order by s.datum desc limit 1;
  v_gesamt := coalesce(v_gesamt, 0) + coalesce((select sum((s.werte->>'neue')::int) from public.statistik_tag s
                                                 where s.spiel = p_spiel and s.datum <= v_bis
                                                   and s.datum > coalesce(v_gesamt_tag, date '2000-01-01')), 0);

  -- glavne brojke za kraj razdoblja; stanja (WAU, MAU, nizovi, lige, Abo) = zadnji zaključeni dan do kraja razdoblja
  select jsonb_build_object(
           'stichtag', v_bis,
           'dau_schnitt_30', (select round(avg((s.werte->>'aktive')::numeric), 1) from public.statistik_tag s
                               where s.spiel = p_spiel and s.datum between v_bis - 29 and v_bis),
           'dau_heute', (select (w->>'aktive')::int from _st where datum = v_bis),
           'wau', (select (s.werte->>'wau')::int from public.statistik_tag s
                    where s.spiel = p_spiel and s.datum <= v_bis and s.werte ? 'wau' order by s.datum desc limit 1),
           'mau', (select (s.werte->>'mau')::int from public.statistik_tag s
                    where s.spiel = p_spiel and s.datum <= v_bis and s.werte ? 'mau' order by s.datum desc limit 1),
           'aktive_zeitraum', null,
           'neue_zeitraum', (select count(*) from public.aktiv_erst e where e.spiel = p_spiel and e.datum between v_von and v_bis), -- 73-09: postojeći igrači (bez obrisanih testnih računa i spojenih gostiju)
           'fahrten_zeitraum', (select sum((w->>'fahrten')::int) from _st),
           'duelle_zeitraum', (select sum((w->>'duelle_neu')::int) from _st),
           'serie_7', (select (s.werte->>'serie_7')::int from public.statistik_tag s
                        where s.spiel = p_spiel and s.datum <= v_bis and s.werte ? 'serie_7' order by s.datum desc limit 1),
           'serie_30', (select (s.werte->>'serie_30')::int from public.statistik_tag s
                         where s.spiel = p_spiel and s.datum <= v_bis and s.werte ? 'serie_30' order by s.datum desc limit 1),
           'ligen_aktiv', (select (s.werte->>'ligen_aktiv')::int from public.statistik_tag s
                            where s.spiel = p_spiel and s.datum <= v_bis and s.werte ? 'ligen_aktiv' order by s.datum desc limit 1),
           'liga_mitglieder', (select (s.werte->>'liga_mitglieder')::int from public.statistik_tag s
                                where s.spiel = p_spiel and s.datum <= v_bis and s.werte ? 'liga_mitglieder' order by s.datum desc limit 1),
           'abo_aktiv', (select (s.werte->>'abo_aktiv')::int from public.statistik_tag s
                          where s.spiel = p_spiel and s.datum <= v_bis and s.werte ? 'abo_aktiv' order by s.datum desc limit 1),
           'spieler_gesamt', v_gesamt)
    into v_kenn;
  v_kenn := v_kenn || jsonb_build_object('klebrigkeit',
    case when coalesce((v_kenn->>'mau')::numeric, 0) > 0
         then round(100 * (v_kenn->>'dau_schnitt_30')::numeric / (v_kenn->>'mau')::numeric, 1) end);

  -- povratak: igrači čiji je prvi dan u razdoblju; udio koji je bio aktivan dan X+1 / X+7 / X+30 (upisuje noćno zaključivanje)
  select jsonb_build_object(
           'kohorte', coalesce(sum((w->>'neue')::int), 0),
           'd1_n', coalesce(sum((w->>'rk_d1_n')::int), 0),
           'd1', round(100.0 * sum((w->>'rk_d1')::int) / nullif(sum((w->>'rk_d1_n')::int), 0), 1),
           'd7_n', coalesce(sum((w->>'rk_d7_n')::int), 0),
           'd7', round(100.0 * sum((w->>'rk_d7')::int) / nullif(sum((w->>'rk_d7_n')::int), 0), 1),
           'd30_n', coalesce(sum((w->>'rk_d30_n')::int), 0),
           'd30', round(100.0 * sum((w->>'rk_d30')::int) / nullif(sum((w->>'rk_d30_n')::int), 0), 1))
    into v_rueck from _st;

  -- lige u razdoblju: vožnje (zbroj) i aktivni igrači po danu (prosjek) – iz redaka liga
  select coalesce(jsonb_agg(jsonb_build_object('spiel', x.spiel, 'name', coalesce(sp.name, x.spiel),
                                               'spieler', x.spieler, 'fahrten', x.fahrten)
                            order by coalesce(sp.reihenfolge, 999), x.spiel), '[]'::jsonb)
    into v_spiele
    from (select s.spiel, round(avg((s.werte->>'aktive')::numeric))::int spieler, coalesce(sum((s.werte->>'fahrten')::int), 0) fahrten
            from public.statistik_tag s
           where s.spiel <> 'alle' and s.datum between v_von and v_bis
           group by s.spiel) x
    left join public.spiele sp on sp.id = x.spiel;

  return jsonb_build_object('von', v_von, 'bis', v_bis, 'gruppe', p_gruppe, 'spiel', p_spiel,
                            'zeilen', v_zeilen, 'kennzahlen', v_kenn, 'rueckkehr', v_rueck, 'spiele', v_spiele,
                            'stand', (select max(s.berechnet) from public.statistik_tag s),
                            'tage_im_snapshot', (select count(*) from public.statistik_tag s where s.spiel = 'alle'));
end;
$function$;

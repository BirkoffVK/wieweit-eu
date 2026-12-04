-- Sprint 45-K1b (odluka Kresimira 29. 11. 2026: brojači): statistika se više NE računa iz vožnji.
--   • statistik_tag_aktivzahlen(dan) – brojke koje se ne mogu zbrojiti iz dana, iz male tablice aktivnosti: WAU, MAU, igrača ukupno,
--     povratak nakon 1 / 7 / 30 dana (upisuje se u redak dana prve aktivnosti: rk_d1, rk_d1_n …).
--   • statistik_tag_schliessen(dan) – noćno zaključivanje dana (jednom): gornje + nizovi, moderacija, lige, Abo (kao statistik_tag_werte, Sprint 22).
--   • statistik_nacht() – zaključuje jučerašnji dan (i osvježi povratak za prekjučer); statistika vozila partnera i zaključivanje zakupa kao prije.
--   • admin_statistik(…) – čita SAMO retke statistik_tag (današnji = živi brojači iz K1a). Oblik odgovora isti kao prije.
--   • „Zeitraum neu berechnen“ (admin_statistik_nachholen) se ukida – stari dani se ne slažu iznova iz vožnji.
-- Promjene značenja (svjesno): po tjednu / mjesecu „aktive_gesamt“ = WAU / MAU zadnjeg dana razdoblja (MAU = zadnjih 30 dana, ne kalendarski mjesec);
-- WAU, MAU, nizovi, lige i Abo tijekom dana pokazuju stanje zadnjeg zaključenog dana; „Spiele im Zeitraum → Spieler“ = prosjek aktivnih po danu.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run, nakon K1a (ponovno pokretanje je bezopasno).

-- ---------- brojke iz tablice aktivnosti ----------
create or replace function public.statistik_tag_aktivzahlen(p_d date)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  v_n integer;
  v_x date;
begin
  -- redak dana za 'alle' i svaku ligu koja je taj dan imala igru (i bez ijedne vožnje)
  insert into public.statistik_tag (datum, spiel, werte, berechnet)
  select p_d, z.spiel, '{}'::jsonb, now()
    from (select 'alle' as spiel union select o.country from public.daily_offers o where o.game_date = p_d) z
  on conflict (datum, spiel) do nothing;

  update public.statistik_tag st
     set werte = jsonb_build_object('aktive', 0, 'neue', 0, 'fahrten', 0, 'fahrten_rueck', 0, 'perfekt', 0) || st.werte || jsonb_build_object(
           'wau', (select count(distinct t.user_id) from public.aktiv_tag t where t.spiel = st.spiel and t.datum between p_d - 6 and p_d),
           'mau', (select count(distinct t.user_id) from public.aktiv_tag t where t.spiel = st.spiel and t.datum between p_d - 29 and p_d),
           'spieler_gesamt', (select count(*) from public.aktiv_erst e where e.spiel = st.spiel and e.datum <= p_d))
   where st.datum = p_d;

  -- povratak: igrači čiji je prvi dan bio prije 1 / 7 / 30 dana – koliko ih je aktivno na dan p_d (isti opseg: liga ili 'alle')
  foreach v_n in array array[1, 7, 30] loop
    v_x := p_d - v_n;
    update public.statistik_tag st
       set werte = st.werte || jsonb_build_object(
             'rk_d' || v_n || '_n', (select count(*) from public.aktiv_erst e where e.spiel = st.spiel and e.datum = v_x),
             'rk_d' || v_n, (select count(*) from public.aktiv_erst e
                               join public.aktiv_tag t on t.user_id = e.user_id and t.spiel = e.spiel and t.datum = p_d
                              where e.spiel = st.spiel and e.datum = v_x))
     where st.datum = v_x;
  end loop;
end;
$$;

-- ---------- noćno zaključivanje dana ----------
create or replace function public.statistik_tag_schliessen(p_d date)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  v_beg timestamptz := public.statistik_tagesbeginn(p_d);
  v_end timestamptz := public.statistik_tagesbeginn(p_d + 1);
  v_schon boolean;
begin
  v_schon := coalesce((select (st.werte->>'geschlossen')::boolean from public.statistik_tag st where st.datum = p_d and st.spiel = 'alle'), false);
  perform public.statistik_tag_aktivzahlen(p_d);
  if v_schon then return; end if; -- već zaključen: osvježe se samo brojke aktivnosti (povratak)

  -- 'alle': brojke stanja na kraju dana (jedan prolaz po malim tablicama, jednom dnevno). Mjerila: statistik_tag_werte (Sprint 22);
  -- nizovi iz stanja brojanja Erfolga (fortschritt_stand.zustand, 45-P2): niz završava na p_d (ili je igrač već vozio i sljedeći dan).
  update public.statistik_tag st
     set werte = jsonb_build_object('aktive_gaeste', 0, 'aktive_angemeldet', 0, 'duell_spieler', 0, 'duelle_neu', 0, 'duelle_beendet', 0)
               || st.werte || jsonb_build_object(
           'serie_7', (select count(*) from public.fortschritt_stand f where f.spiel = 'global'
                        and (((f.zustand->>'serie_tag')::date = p_d and (f.zustand->>'serie_akt')::int >= 7)
                          or ((f.zustand->>'serie_tag')::date = p_d + 1 and (f.zustand->>'serie_akt')::int >= 8))),
           'serie_30', (select count(*) from public.fortschritt_stand f where f.spiel = 'global'
                         and (((f.zustand->>'serie_tag')::date = p_d and (f.zustand->>'serie_akt')::int >= 30)
                           or ((f.zustand->>'serie_tag')::date = p_d + 1 and (f.zustand->>'serie_akt')::int >= 31))),
           'antworten_neu', (select count(*) from public.answer_reviews r where r.created_at >= v_beg and r.created_at < v_end),
           'moderiert', (select count(*) from public.answer_reviews r where not r.auto and r.decided_at >= v_beg and r.decided_at < v_end),
           'ligen_neu', (select count(*) from public.ligen l where l.created_at >= v_beg and l.created_at < v_end),
           'ligen_aktiv', (select count(*) from public.ligen l where l.created_at < v_end and (l.archiviert_at is null or l.archiviert_at >= v_end)),
           'liga_beitritte', (select count(*) from public.liga_mitglieder m where m.beigetreten_at >= v_beg and m.beigetreten_at < v_end),
           'liga_mitglieder', (select count(distinct m.user_id) from public.liga_mitglieder m where m.beigetreten_at < v_end),
           'abo_aktiv', (select count(distinct e.user_id) from public.entitlements e
                          where e.source = 'abo' and e.status in ('active', 'grace')
                            and e.starts_at < v_end and (e.ends_at is null or e.ends_at >= v_end)))
   where st.datum = p_d and st.spiel = 'alle';

  update public.statistik_tag st set werte = st.werte || jsonb_build_object('geschlossen', true), berechnet = now() where st.datum = p_d;
end;
$$;

-- Izvor: 20261127150000_sprint37_09_partner.sql (statistik_nacht) – umjesto ponovnog izračuna dva dana iz vožnji: zaključivanje iz brojača.
-- Statistika vozila partnera (statistik_fahrzeuge_berechnen) i zaključivanje zakupa ostaju kao prije.
create or replace function public.statistik_nacht()
returns void
language plpgsql security definer set search_path = ''
as $$
declare
  d date;
begin
  for d in select generate_series(public.game_today() - 2, public.game_today() - 1, interval '1 day')::date loop
    perform public.statistik_tag_schliessen(d);
    perform public.statistik_fahrzeuge_berechnen(d);
  end loop;
  perform public.partner_abschliessen();
end;
$$;

-- ---------- čitanje: samo retci dana ----------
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
           'neue_zeitraum', (select sum((w->>'neue')::int) from _st),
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
$$;

-- ---------- prava ----------
revoke all on function public.statistik_tag_aktivzahlen(date), public.statistik_tag_schliessen(date) from public, anon, authenticated;
grant execute on function public.statistik_tag_aktivzahlen(date), public.statistik_tag_schliessen(date) to service_role;
-- „Zeitraum neu berechnen“ ukinut (funkcija ostaje u bazi, admin je više ne može pozvati)
revoke execute on function public.admin_statistik_nachholen(date, date) from public, anon, authenticated;

-- ---------- prijelaz (jednom) ----------
-- svi dosadašnji dani: brojke aktivnosti iz tablice (WAU, MAU, ukupno, povratak) u postojeće retke; ostale brojke starih dana ostaju iz dosadašnjeg izračuna
do $$
declare d date;
begin
  for d in select generate_series((select min(datum) from public.statistik_tag), public.game_today() - 1, interval '1 day')::date loop
    perform public.statistik_tag_aktivzahlen(d);
  end loop;
end $$;
update public.statistik_tag st set werte = st.werte || jsonb_build_object('geschlossen', true)
 where st.datum < public.game_today();   -- stari dani su zaključeni dosadašnjim izračunom; današnji zaključuje noćni posao

-- provjera:
--   select datum, werte->>'aktive' aktive, werte->>'wau' wau, werte->>'mau' mau, werte->>'spieler_gesamt' gesamt, werte->>'rk_d1' d1, werte->>'rk_d1_n' d1_n
--     from public.statistik_tag where spiel = 'alle' order by datum desc limit 10;

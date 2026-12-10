-- Sprint 75-06d (9. 12. 2026): admin_partner vraća i ciljnu skupinu zakupa (mreža tjedana po skupini).
begin;

CREATE OR REPLACE FUNCTION public.admin_partner(p_von date, p_wochen integer DEFAULT 12)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_heute date := public.game_today();
  v_start date := date_trunc('week', p_von)::date;                      -- ponedjeljak
  v_ende date;
  v_w integer := least(greatest(coalesce(p_wochen, 12), 1), 53);
  v_p_von date := v_heute - 29;   -- prognoza: 28 dana do dana −2
  v_p_bis date := v_heute - 2;
begin
  if not public.is_admin() then raise exception 'partner:admin'; end if;
  v_ende := v_start + v_w * 7 - 1;
  return jsonb_build_object(
    'heute', v_heute, 'von', v_start, 'bis', v_ende,
    'wochen', (select jsonb_agg(to_char(v_start + i * 7, 'YYYY-MM-DD') order by i) from generate_series(0, v_w - 1) i),
    'konfig', (select jsonb_build_object('tkp_standard', k.tkp_standard, 'kontakt_url', k.kontakt_url, 'fahrzeuge', to_jsonb(k.fahrzeuge))
                 from public.sponsor_konfig k where k.id = 1),
    'spiele', (select coalesce(jsonb_agg(jsonb_build_object('id', s.id, 'name', s.name) order by s.reihenfolge, s.id), '[]'::jsonb)
                 from public.spiele s),
    'buchungen', (select coalesce(jsonb_agg(jsonb_build_object(
                     'id', b.id, 'spiel', b.spiel, 'zielgruppe', coalesce(b.zielgruppe, public.haupt_zielgruppe()), 'fahrzeug', b.fahrzeug, 'name', b.name, 'url', b.url, 'logo', b.logo,
                     'logo_url', b.logo_url, 'von', b.von, 'bis', b.bis, 'storniert', b.storniert, 'test', b.test,
                     'archiv_ausblenden', b.archiv_ausblenden, 'preis_woche', b.preis_woche, 'tkp', b.tkp, 'garantie', b.garantie,
                     'notiz', b.notiz, 'abgeschlossen', b.abgeschlossen, 'begonnen', b.von <= v_heute) order by b.von), '[]'::jsonb)
                    from public.sponsor_buchungen b where b.bis >= v_start - 366 and b.von <= v_ende),
    -- prognoza po tjednu: prikazi u vožnji po ligi i vozilu, naslovnica po ligi
    'prognose_fahrt', (select coalesce(jsonb_agg(jsonb_build_object('spiel', q.spiel, 'fahrzeug', q.fahrzeug, 'anzeigen', q.a, 'spieler', q.sp)), '[]'::jsonb)
                         from (select s.spiel, s.fahrzeug, round(sum(s.anzeigen) * 7.0 / 28) a, round(avg(s.spieler)) sp
                                 from public.statistik_fahrzeug_tag s where s.datum between v_p_von and v_p_bis group by s.spiel, s.fahrzeug) q),
    'prognose_start', (select coalesce(jsonb_agg(jsonb_build_object('spiel', q.spiel, 'anzeigen', q.a)), '[]'::jsonb)
                         from (select s.spiel, round(sum(s.spieler) * 7.0 / 28) a
                                 from public.statistik_start_tag s where s.datum between v_p_von and v_p_bis group by s.spiel) q),
    'geraet', (select jsonb_build_object('mobil', coalesce(sum(s.mobil), 0), 'desktop', coalesce(sum(s.desktop), 0))
                 from public.statistik_start_tag s where s.datum between v_p_von and v_p_bis),
    'stunden', (select coalesce(jsonb_agg(x.n order by x.h), '[]'::jsonb)
                  from (select h, coalesce(sum(s.stunden[h + 1]), 0) n
                          from generate_series(0, 23) h
                          left join public.statistik_start_tag s on s.datum between v_p_von and v_p_bis
                         group by h) x),
    -- tjedni doseg zadnjih 8 punih tjedana: različiti igrači (vožnja ili naslovnica)
    'wochen_spieler', (select coalesce(jsonb_agg(jsonb_build_object('woche', w.mo, 'spieler', w.n) order by w.mo), '[]'::jsonb)
                         from (select mo, (select count(*) from (
                                  select j.owner_id u from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
                                   where j.superseded_at is null and o.game_date between mo and mo + 6
                                     and coalesce((j.hin_result->>'testdaten')::boolean, false) = false and public.partner_zaehlt(j.owner_id)
                                  union
                                  select s.user_id from public.partner_start s where s.datum between mo and mo + 6) u) n
                                 from (select (date_trunc('week', v_heute)::date - 7 * i) mo from generate_series(1, 8) i) m) w));
end;
$function$;

commit;

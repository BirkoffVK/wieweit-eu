-- 91-03: duell_detail vraća broj rundi (runden_n) i pitanja po rundi (n) – prikaz u igri bez fiksnih 5 × 3
CREATE OR REPLACE FUNCTION public.duell_detail(p_duell uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  k jsonb := public.duell_konst();
  d public.duelle;
  v_gegner uuid;
  v_ich_a boolean;
  v_sp text;             -- 63-02: jezik igre duela
begin
  perform public.duell_ablauf();
  select * into d from public.duelle where id = p_duell;
  if d.id is null or v_uid not in (d.spieler_a, coalesce(d.spieler_b, d.spieler_a)) then
    raise exception 'duell:gibt_es_nicht' using errcode = 'P0001';
  end if;
  v_ich_a := d.spieler_a = v_uid;
  v_sp := coalesce(public.anzeige_sprache(), public.spiel_sprache(d.spiel)); -- 65-05: jezik igrača
  v_gegner := public.duell_gegner(d, v_uid);
  if v_ich_a then update public.duelle set da_a = now() where id = d.id;
  else update public.duelle set da_b = now() where id = d.id; end if;
  if d.modus = 'runden' and d.status = 'laeuft' and v_gegner is not null and d.am_zug = v_gegner
     and coalesce(case when v_ich_a then d.da_b else d.da_a end, d.erstellt) < now() - interval '60 seconds' then
    if v_ich_a and exists (select 1 from generate_series(1, 5) n where public.duell_anzahl(d.id, n, v_uid) < 3) then
      update public.duelle set modus = 'ganz', am_zug = v_uid, frist = now() + make_interval(hours => (k->>'frist_h')::int) where id = d.id;
      perform public.duell_runde_vorbereiten(d.id, (select min(n) from generate_series(1, 5) n where public.duell_anzahl(d.id, n, v_uid) < 3));
    else
      update public.duelle set modus = 'ganz' where id = d.id;
    end if;
    select * into d from public.duelle where id = p_duell;
  end if;
  return jsonb_build_object(
    'id', d.id, 'art', d.art, 'status', d.status, 'modus', d.modus, 'runde', d.runde,
    'variante', d.variante, 'weiche_bereiche', to_jsonb(d.weiche_bereiche),   -- 85
    'runden_n', coalesce(d.runden_n, 5),   -- 91-03: broj rundi duela
    'liga', (select name from public.ligen where id = d.liga_id),
    'ich', jsonb_build_object('name', public.anzeige_name(v_uid),
            'rating', case when d.variante = 'weiche'
                           then coalesce((select rating from public.weiche_wertung where user_id = v_uid), (k->>'elo_start')::int)
                           else coalesce((select rating from public.duell_wertung where user_id = v_uid), (k->>'elo_start')::int) end),
    'gegner', case when v_gegner is null then null else jsonb_build_object('user', v_gegner, 'name', public.anzeige_name(v_gegner),
            'rating', case when d.variante = 'weiche'
                           then coalesce((select rating from public.weiche_wertung where user_id = v_gegner), (k->>'elo_start')::int)
                           else coalesce((select rating from public.duell_wertung where user_id = v_gegner), (k->>'elo_start')::int) end) end,
    'ich_eroeffne_runde_1', v_ich_a,
    'schritt', public.duell_schritt(d, v_uid),
    'frist', d.frist, 'angebot_bis', d.angebot_bis,
    'punkte_ich', case when v_ich_a then d.punkte_a else d.punkte_b end,
    'punkte_gegner', case when d.status = 'beendet' then case when v_ich_a then d.punkte_b else d.punkte_a end end,
    'ergebnis', case when d.ergebnis is null then null when d.ergebnis = 'remis' then 'remis'
                     when (d.ergebnis = 'a') = v_ich_a then 'sieg' else 'niederlage' end,
    'elo_vorher', case when v_ich_a then d.elo_a_vorher else d.elo_b_vorher end,
    'elo_nachher', case when v_ich_a then d.elo_a_nachher else d.elo_b_nachher end,
    'erstellt', d.erstellt, 'beendet', d.beendet,
    'runden', coalesce((
      select jsonb_agg(jsonb_build_object(
        'nr', r.nr, 'bereich', r.bereich, 'n', coalesce(cardinality(r.fragen), 3),   -- 91-03: pitanja u rundi
        'eroeffner_ich', public.duell_eroeffner(d, r.nr) = v_uid,
        'ich', (select coalesce(jsonb_agg(x.richtig order by x.pos), '[]') from public.duell_antworten x
                 where x.duell_id = d.id and x.runde = r.nr and x.user_id = v_uid and x.beantwortet_um is not null),
        'gegner', case when d.status = 'beendet'
                       then (select coalesce(jsonb_agg(x.richtig order by x.pos), '[]') from public.duell_antworten x
                              where x.duell_id = d.id and x.runde = r.nr and x.user_id = v_gegner and x.beantwortet_um is not null)
                       else null end,
        'fragen', case when public.duell_anzahl(d.id, r.nr, v_uid) = coalesce(cardinality(r.fragen), 3) then (   -- 91-03
          select jsonb_agg(jsonb_build_object(
                   'frage', z.fx ->> 'frage', 'typ', f.typ,
                   'antworten', (select jsonb_agg(jsonb_build_object(
                                   'text', z.fx -> 'antworten' -> ((r.mischung -> (p.pos - 1) ->> (i - 1))::int) ->> 'text',
                                   'richtig', coalesce((z.fx -> 'antworten' -> ((r.mischung -> (p.pos - 1) ->> (i - 1))::int) ->> 'richtig')::boolean, false),
                                   'erklaerung', z.fx -> 'antworten' -> ((r.mischung -> (p.pos - 1) ->> (i - 1))::int) ->> 'erklaerung') order by i)
                                 from generate_series(1, 4) i),
                   'meine', (select x.antwort from public.duell_antworten x
                              where x.duell_id = d.id and x.runde = r.nr and x.pos = p.pos and x.user_id = v_uid),
                   'gegner', (select x.antwort from public.duell_antworten x
                               where x.duell_id = d.id and x.runde = r.nr and x.pos = p.pos and x.user_id = v_gegner
                                 and x.beantwortet_um is not null and d.status = 'beendet')
                 ) order by p.pos)
            from generate_series(1, coalesce(cardinality(r.fragen), 3)) p(pos) join public.duell_fragen f on f.id = r.fragen[p.pos]
                 cross join lateral (select public.duell_inhalt(f.id, v_sp) as fx) z
        ) else null end
      ) order by r.nr)
      from public.duell_runden r where r.duell_id = d.id and r.bereich is not null
    ), '[]'::jsonb));
end;
$function$
;

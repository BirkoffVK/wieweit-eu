-- Sprint 85-08: popis duela nosi vrstu (Klassisch / Weiche); ostalo nepromijenjeno
CREATE OR REPLACE FUNCTION public.meine_duelle()
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  k jsonb := public.duell_konst();
  v_abo boolean := public.recht(public.duell_uid(), 'premium');
begin
  perform public.duell_ablauf();
  return jsonb_build_object(
    'grenzen', public.duell_grenzen(v_uid),
    'wertung', coalesce((select jsonb_build_object('rating', w.rating, 'duelle', w.duelle, 'siege', w.siege,
                                                    'remis', w.remis, 'niederlagen', w.niederlagen)
                           from public.duell_wertung w where w.user_id = v_uid),
                        jsonb_build_object('rating', (k->>'elo_start')::int, 'duelle', 0, 'siege', 0, 'remis', 0, 'niederlagen', 0)),
    'dran', (select count(*) from public.duelle d
              where (d.spieler_a = v_uid or d.spieler_b = v_uid) and d.status in ('angefragt', 'laeuft', 'offen')
                and d.am_zug = v_uid),
    'suche', exists (select 1 from public.duell_suche where user_id = v_uid),
    'duelle', coalesce((
      select jsonb_agg(jsonb_build_object(
        'id', d.id, 'art', d.art, 'status', d.status, 'runde', d.runde,
        'variante', d.variante,   -- 85: Klassisch / Weiche u popisu
        'liga', (select name from public.ligen where id = d.liga_id),
        'gegner', case when public.duell_gegner(d, v_uid) is null then null
                       else jsonb_build_object('user', public.duell_gegner(d, v_uid), 'name', public.anzeige_name(public.duell_gegner(d, v_uid))) end,
        'dran', d.am_zug = v_uid and d.status in ('angefragt', 'laeuft', 'offen'),
        'schritt', public.duell_schritt(d, v_uid)->>'schritt',
        'frist', d.frist,
        'punkte_ich', case when d.spieler_a = v_uid then d.punkte_a else d.punkte_b end,
        'punkte_gegner', case when d.status = 'beendet' then case when d.spieler_a = v_uid then d.punkte_b else d.punkte_a end end,
        'ergebnis', case when d.ergebnis is null then null when d.ergebnis = 'remis' then 'remis'
                         when (d.ergebnis = 'a') = (d.spieler_a = v_uid) then 'sieg' else 'niederlage' end,
        'elo_diff', case when d.spieler_a = v_uid then d.elo_a_nachher - d.elo_a_vorher else d.elo_b_nachher - d.elo_b_vorher end,
        'erstellt', d.erstellt, 'beendet', d.beendet
      ) order by (d.am_zug = v_uid) desc nulls last, d.status in ('angefragt', 'angebot', 'offen', 'laeuft') desc,
                 coalesce(d.beendet, d.erstellt) desc)
        from (select * from public.duelle x
               where (x.spieler_a = v_uid or x.spieler_b = v_uid)
                 and (x.status in ('angefragt', 'offen', 'laeuft')
                      or (x.status in ('beendet', 'abgelaufen', 'abgelehnt', 'zurueckgezogen') and (v_abo or x.beendet > now() - interval '30 days')))
               order by coalesce(x.beendet, x.erstellt) desc limit case when v_abo then 200 else 60 end) d
    ), '[]'::jsonb));
end;
$function$;

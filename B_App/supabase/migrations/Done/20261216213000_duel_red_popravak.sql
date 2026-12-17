-- 16. 12. 2026 (Kresimir: „neće da otvori duel“): duell_red (91-02) je uvijek padao – „column y.erstellt must appear in the GROUP BY clause“:
-- vanjski `order by y.erstellt limit 3` stajao je uz jsonb_agg (agregat), pa Postgres odbija upit i kad je red prazan. Igra pokazuje
-- „Nešto nije uspjelo“ na „Izazovi nekoga“. Sada: najstarija 3 duela u podupitu, agregat nad njima (isti redoslijed, isto ograničenje).
begin;

create or replace function public.duell_red()
 returns jsonb
 language plpgsql
 security definer
 set search_path to 'public'
as $function$
declare
  v_uid uuid := public.duell_uid();
  v_jezik text := public.spieler_duell_jezik(public.duell_uid());
begin
  perform public.duell_ablauf();
  return coalesce((
    select jsonb_agg(jsonb_build_object('id', z.id, 'name', public.anzeige_name(z.spieler_a), 'variante', z.variante) order by z.erstellt)
      from (select y.* from (select distinct on (x.spieler_a) x.id, x.spieler_a, x.variante, x.erstellt   -- jedan duel po autoru (najstariji)
                               from public.duelle x
                              where x.art = 'offen' and x.status = 'offen' and x.spieler_b is null and x.am_zug is null   -- autor je završio (O4)
                                and x.frist > now() and x.link_code is null
                                and x.spieler_a <> v_uid and not public.duell_blockiert(v_uid, x.spieler_a)
                                and coalesce(x.jezik, public.spieler_duell_jezik(x.spieler_a)) = v_jezik
                                and not exists (select 1 from public.duelle z
                                                 where z.status in ('angefragt', 'angebot', 'laeuft')
                                                   and least(z.spieler_a, z.spieler_b) = least(v_uid, x.spieler_a)
                                                   and greatest(z.spieler_a, z.spieler_b) = greatest(v_uid, x.spieler_a))
                              order by x.spieler_a, x.erstellt) y
             order by y.erstellt
             limit 3) z), '[]'::jsonb);
end;
$function$;

commit;

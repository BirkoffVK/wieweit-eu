-- Sprint 106-01 (27. 12. 2026): klasični duel ne kreće – duell_themen_waehlen prelazi granicu od 8 s (HTTP 500).
-- Uzrok: duell_frei je jezik duela uspoređivala kroz spajanje s CTE-om, pa je svaki poziv čitao cijelu tablicu duell_fragen
-- (oko milijun redaka, 1,8 s po pozivu, najmanje tri poziva po duelu).
-- Popravak: jezik duela je podupit s jednom vrijednošću, pa se koristi postojeći indeks duell_fragen_jezik_idx.
-- Pravila izbora pitanja, prava i potpis funkcije ostaju isti; mijenja se samo redak označen 106-01. Bez novog indeksa.

create or replace function public.duell_frei(p_duell uuid, p_bereich text, p_stufe integer)
 returns setof text
 language sql
 stable security definer
 set search_path to 'public'
as $function$
  with d as (select x.*, coalesce(x.jezik, public.spiel_sprache(public.standard_spiel())) as dj from public.duelle x where x.id = p_duell),
       k as (select public.duell_konst() as c),
       schon as (select unnest(r.fragen) as id from public.duell_runden r where r.duell_id = p_duell and r.fragen is not null)
  select f.id
    from public.duell_fragen f, d, k
   where f.aktiv and coalesce(f.thema, f.bereich) = p_bereich   -- Sprint 30: tema = grupa Kataloga (01–24)
     and public.duell_quelle_jezik(f.zielgruppe) = (select dj from d)   -- 77-06d: samo pitanja jezika duela; 106-01: podupit zbog indeksa
     and f.id not in (select id from schon)
     and (p_stufe >= 3 or f.gespielt < (k.c->>'stat_min')::int
          or (f.richtig_n::numeric / f.gespielt between (k.c->>'stat_zu_schwer')::numeric and (k.c->>'stat_zu_leicht')::numeric))
     and (p_stufe >= 2 or not exists (
           select 1 from public.duell_gesehen g
            where g.frage_id = f.id and g.user_id in (d.spieler_a, d.spieler_b)
              and g.am > now() - make_interval(days => (k.c->>'wiederholung_tage')::int)))
     and (p_stufe >= 3 or d.spieler_b is null or f.id not in (
           select unnest(r.fragen) from public.duell_runden r join public.duelle x on x.id = r.duell_id
            where r.fragen is not null and x.id <> d.id
              and least(x.spieler_a, x.spieler_b) = least(d.spieler_a, d.spieler_b)
              and greatest(x.spieler_a, x.spieler_b) = greatest(d.spieler_a, d.spieler_b)));
$function$;

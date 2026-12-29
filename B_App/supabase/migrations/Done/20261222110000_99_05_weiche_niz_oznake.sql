-- Sprint 99-05 (22. 12. 2026): Skretnica bira netočnu tvrdnju samo među distraktorima koji nisu označeni kao očiti
-- (duell_optionen.weiche = false). Neocijenjeni (null) ponašaju se kao dosad.
CREATE OR REPLACE FUNCTION public.weiche_niz_bauen(p_duell uuid)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  d public.duelle;
  k jsonb := public.weiche_konst();
  kd jsonb := public.duell_konst();
  v_jezik text;
  v_stufe int;
  v_pro int;
  v_n int;
  v_pos int := 0;
  v_b text;
  v_letzte text[] := '{}';
  v_moegl text[];
  v_f text;
  v_will boolean;
begin
  select * into d from public.duelle where id = p_duell;
  v_jezik := coalesce(d.jezik, public.spiel_sprache(public.standard_spiel()));
  v_pro := ceil((k->>'niz')::numeric / cardinality(d.weiche_bereiche))::int;
  delete from public.weiche_niz where duell_id = p_duell;
  create temp table if not exists weiche_kand (bereich text, frage_id text, r double precision) on commit drop;
  for v_stufe in 1..2 loop
    truncate weiche_kand;
    insert into weiche_kand
    select x.bereich, x.frage_id, random() from (
      select w.bereich, w.frage_id, row_number() over (partition by w.bereich order by random()) rn
        from public.weiche_fragen w join public.duell_fragen f on f.id = w.frage_id and f.aktiv
       where w.grund is null and w.jezik = v_jezik and w.bereich = any (d.weiche_bereiche)
         and (v_stufe >= 2 or not exists (
               select 1 from public.duell_gesehen g
                where g.frage_id = w.frage_id and g.user_id in (d.spieler_a, d.spieler_b)
                  and g.am > now() - make_interval(days => (kd->>'wiederholung_tage')::int)))) x
     where x.rn <= v_pro;
    select count(*) into v_n from weiche_kand;
    exit when v_n >= (k->>'niz')::int * 0.75;
  end loop;
  if v_n < (k->>'min_pro_bereich')::int then
    raise exception 'duell:zu_wenige_fragen' using errcode = 'P0001';
  end if;
  -- miješanje: nasumično područje među preostalima, ali ne treći put zaredom isto (osim kad drugo ne preostaje)
  loop
    select array_agg(distinct bereich) into v_moegl from weiche_kand;
    exit when v_moegl is null or v_pos >= (k->>'niz')::int;
    if cardinality(v_letzte) >= 2 and v_letzte[1] = v_letzte[2] and cardinality(v_moegl) > 1 then
      v_moegl := array_remove(v_moegl, v_letzte[1]);
    end if;
    v_b := v_moegl[1 + floor(random() * cardinality(v_moegl))::int];
    select frage_id into v_f from weiche_kand where bereich = v_b order by r limit 1;
    delete from weiche_kand where frage_id = v_f;
    v_pos := v_pos + 1;
    v_will := random() < 0.5;                                  -- ≈ pola tvrdnji točnih (W7)
    insert into public.weiche_niz (duell_id, pos, frage_id, opcija, richtig, bereich)
    select p_duell, v_pos, v_f, o.code, o.richtig, v_b
      from (select o.code, o.richtig from public.duell_optionen o
             where o.frage_id = v_f
               and o.richtig = v_will
               and (o.richtig or o.weiche is not false)        -- 99-05: distraktor koji je sam očito kriv ne ide u Skretnicu
             order by random() limit 1) o;
    if not found then                                          -- nema uvjerljivog distraktora – točna tvrdnja
      insert into public.weiche_niz (duell_id, pos, frage_id, opcija, richtig, bereich)
      select p_duell, v_pos, v_f, o.code, o.richtig, v_b from public.duell_optionen o where o.frage_id = v_f order by o.richtig desc, random() limit 1;
    end if;
    v_letzte := array[v_b] || v_letzte[1:1];
  end loop;
  return v_pos;
end;
$function$;

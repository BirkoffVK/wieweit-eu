-- ==== duell_ablauf
CREATE OR REPLACE FUNCTION public.duell_ablauf()
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  n integer;
  m integer;
begin
  -- istekao rok poteza / izazova / otvorenog duela → poništen (bez rezultata, bez ranga)
  update public.duelle set status = 'abgelaufen', am_zug = null, beendet = now()
   where status in ('angefragt', 'offen', 'laeuft') and frist < now();
  get diagnostics n = row_count;
  -- nasumični par nije potvrđen na vrijeme
  update public.duelle set status = 'abgebrochen', beendet = now()
   where status = 'angebot' and angebot_bis < now();
  get diagnostics m = row_count;
  -- par otpao (odbijen / istekao) → traži dalje; par je već krenuo i završio → redak traženja je star, briše se
  delete from public.duell_suche s
   where angebot is not null and exists (select 1 from public.duelle d where d.id = s.angebot and d.status not in ('angebot', 'laeuft', 'abgebrochen'));
  update public.duell_suche s set angebot = null
   where angebot is not null and not exists (select 1 from public.duelle d where d.id = s.angebot and d.status in ('angebot', 'laeuft'));
  delete from public.duell_suche where zuletzt_da < now() - interval '2 minutes';
  return n + m;
end;
$function$


-- ==== duell_ablehnen
CREATE OR REPLACE FUNCTION public.duell_ablehnen(p_duell uuid)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
begin
  -- protivnik odbija izazov (angefragt); izazivač ga povlači dok protivnik još nije počeo
  update public.duelle set status = case when spieler_b = v_uid then 'abgelehnt' else 'zurueckgezogen' end,
         am_zug = null, beendet = now()
   where id = p_duell and art = 'liga'
     and ((status = 'angefragt' and (spieler_a = v_uid or spieler_b = v_uid))
          or (status = 'laeuft' and spieler_a = v_uid and am_zug = v_uid));
  if not found then
    raise exception 'duell:herausforderung_weg' using errcode = 'P0001';
  end if;
end;
$function$


-- ==== duell_abschliessen
CREATE OR REPLACE FUNCTION public.duell_abschliessen(p_duell uuid)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  d public.duelle;
  k jsonb := public.duell_konst();
  wa public.duell_wertung;
  wb public.duell_wertung;
  sa numeric;
  ea numeric;
  ka integer;
  kb integer;
  v_erg text;
begin
  select * into d from public.duelle where id = p_duell for update;
  if d.status <> 'laeuft' then return; end if;
  v_erg := case when d.punkte_a > d.punkte_b then 'a' when d.punkte_b > d.punkte_a then 'b' else 'remis' end;
  sa := case v_erg when 'a' then 1 when 'b' then 0 else 0.5 end;
  if d.spieler_a is not null and d.spieler_b is not null then
    insert into public.duell_wertung (user_id, rating) values (d.spieler_a, (k->>'elo_start')::int), (d.spieler_b, (k->>'elo_start')::int)
      on conflict do nothing;
    select * into wa from public.duell_wertung where user_id = d.spieler_a for update;
    select * into wb from public.duell_wertung where user_id = d.spieler_b for update;
    ea := 1 / (1 + power(10::numeric, (wb.rating - wa.rating) / 400.0));
    ka := case when wa.duelle < (k->>'k_grenze')::int then (k->>'k_neu')::int else (k->>'k')::int end;
    kb := case when wb.duelle < (k->>'k_grenze')::int then (k->>'k_neu')::int else (k->>'k')::int end;
    update public.duell_wertung set
      rating = round(wa.rating + ka * (sa - ea))::int, duelle = duelle + 1,
      siege = siege + (v_erg = 'a')::int, remis = remis + (v_erg = 'remis')::int, niederlagen = niederlagen + (v_erg = 'b')::int,
      aktualisiert = now()
     where user_id = d.spieler_a;
    update public.duell_wertung set
      rating = round(wb.rating + kb * ((1 - sa) - (1 - ea)))::int, duelle = duelle + 1,
      siege = siege + (v_erg = 'b')::int, remis = remis + (v_erg = 'remis')::int, niederlagen = niederlagen + (v_erg = 'a')::int,
      aktualisiert = now()
     where user_id = d.spieler_b;
  end if;
  update public.duelle set
    status = 'beendet', ergebnis = v_erg, am_zug = null, frist = null, beendet = now(),
    elo_a_vorher = wa.rating, elo_b_vorher = wb.rating,
    elo_a_nachher = (select rating from public.duell_wertung where user_id = d.spieler_a),
    elo_b_nachher = (select rating from public.duell_wertung where user_id = d.spieler_b)
   where id = p_duell;
end;
$function$


-- ==== duell_aktive
CREATE OR REPLACE FUNCTION public.duell_aktive(p_user uuid)
 RETURNS integer
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select count(*)::integer from public.duelle
   where (spieler_a = p_user or spieler_b = p_user) and status in ('angefragt', 'angebot', 'offen', 'laeuft');
$function$


-- ==== duell_annehmen
CREATE OR REPLACE FUNCTION public.duell_annehmen(p_duell uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  d public.duelle;
begin
  perform public.duell_ablauf();
  select * into d from public.duelle where id = p_duell for update;
  if d.id is null or d.spieler_b is distinct from v_uid or d.status <> 'angefragt' then
    raise exception 'duell:herausforderung_weg' using errcode = 'P0001';
  end if;
  perform public.duell_grenze_pruefen(v_uid, p_duell);
  -- izazivač je već odigrao; prihvaćanjem protivnik igra iste pitanje svojim tempom (24 h)
  update public.duelle set status = 'laeuft', am_zug = spieler_b,
         frist = now() + make_interval(hours => (public.duell_konst()->>'frist_h')::int)
   where id = p_duell;
  return public.duell_detail(p_duell);
end;
$function$


-- ==== duell_antwort_intern
CREATE OR REPLACE FUNCTION public.duell_antwort_intern(p_duell uuid, p_uid uuid, p_nr integer, p_pos integer, p_antwort integer)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  d public.duelle;
  r public.duell_runden;
  a public.duell_antworten;
  f public.duell_fragen;
  fx jsonb;              -- 63-02: pitanje na jeziku igre (duell_inhalt)
  k jsonb := public.duell_konst();
  v_ms integer;
  v_spaet boolean;
  v_ant integer := p_antwort;
  v_orig integer;
  v_richtig boolean;
  v_richtige integer;
  v_gegner uuid;
begin
  select * into d from public.duelle where id = p_duell for update;
  select * into r from public.duell_runden where duell_id = p_duell and nr = p_nr;
  select * into a from public.duell_antworten
   where duell_id = p_duell and runde = p_nr and pos = p_pos and user_id = p_uid for update;
  if a.duell_id is null or a.beantwortet_um is not null then
    raise exception 'duell:schon_beantwortet' using errcode = 'P0001';
  end if;
  select * into f from public.duell_fragen where id = a.frage_id;
  fx := public.duell_inhalt(f.id, coalesce(public.anzeige_sprache(), public.spiel_sprache(d.spiel))); -- 65-05: jezik igrača
  v_ms := (extract(epoch from (now() - a.gezeigt_um)) * 1000)::int;
  v_spaet := coalesce((k->>'zeitlimit')::boolean, false)
             and v_ms > ((k->>'sekunden')::int + (k->>'toleranz_s')::int) * 1000;
  if v_spaet or v_ant is null or v_ant not between 0 and 3 then v_ant := null; end if;
  -- prikazani indeks → izvorni indeks pitanja
  if v_ant is not null then
    v_orig := (r.mischung -> (p_pos - 1) ->> v_ant)::int;
    v_richtig := coalesce((fx -> 'antworten' -> v_orig ->> 'richtig')::boolean, false);
  else
    v_richtig := false;
  end if;
  select i - 1 into v_richtige from generate_series(1, 4) i
   where coalesce((fx -> 'antworten' -> ((r.mischung -> (p_pos - 1) ->> (i - 1))::int) ->> 'richtig')::boolean, false);
  update public.duell_antworten
     set beantwortet_um = now(), antwort = v_ant, richtig = v_richtig, zeit_ms = least(v_ms, 2000000000)
   where duell_id = p_duell and runde = p_nr and pos = p_pos and user_id = p_uid;
  update public.duell_fragen set gespielt = gespielt + 1, richtig_n = richtig_n + v_richtig::int where id = f.id;
  if v_richtig then
    update public.duelle set punkte_a = punkte_a + coalesce(spieler_a = p_uid, false)::int,
                            punkte_b = punkte_b + coalesce(spieler_b = p_uid, false)::int
     where id = p_duell;
  end if;

  -- runda gotova za mene? (23. 11. 2026: izazivač A igra svih 5 rundi, zatim protivnik B iste runde)
  if public.duell_anzahl(p_duell, p_nr, p_uid) = 3 then
    v_gegner := public.duell_gegner(d, p_uid);
    -- Sprint 30 (I4, odluka Kresimira 23. 11. 2026): oba online (nasumični par) → igra se po rundama:
    -- A odigra rundu, zatim B istu rundu, pa sljedeća runda (A bira temu)
    if d.modus = 'runden' and v_gegner is not null then
      if p_uid = d.spieler_a then
        update public.duelle set am_zug = v_gegner, frist = now() + make_interval(hours => (k->>'frist_h')::int) where id = p_duell;
      elsif p_nr < 5 then
        update public.duelle set am_zug = d.spieler_a, runde = p_nr + 1,
               frist = now() + make_interval(hours => (k->>'frist_h')::int) where id = p_duell;
        perform public.duell_runde_vorbereiten(p_duell, p_nr + 1);
      else
        perform public.duell_abschliessen(p_duell);
      end if;
    elsif p_nr < 5 then
      update public.duelle set runde = greatest(runde, p_nr + 1) where id = p_duell;
      if p_uid = d.spieler_a then perform public.duell_runde_vorbereiten(p_duell, p_nr + 1); end if;
    elsif p_uid = d.spieler_a then
      -- izazivač je gotov: sada je protivnik na potezu (rok 24 h)
      if v_gegner is null then
        update public.duelle set am_zug = null where id = p_duell;              -- otvoreni duel: čeka se tko će ga preuzeti
      elsif d.art = 'liga' then
        update public.duelle set status = 'angefragt', am_zug = v_gegner, runde = 1,
               frist = now() + make_interval(hours => (k->>'frist_h')::int)
         where id = p_duell;                                                 -- izazov stiže protivniku tek sada
      else
        update public.duelle set am_zug = v_gegner, runde = 1,
               frist = now() + make_interval(hours => (k->>'frist_h')::int)
         where id = p_duell;
      end if;
    else
      perform public.duell_abschliessen(p_duell);                           -- protivnik gotov → rezultat za oba
    end if;
  end if;

  return jsonb_build_object(
    'runde', p_nr, 'pos', p_pos, 'richtig', v_richtig, 'zu_spaet', v_spaet,
    'deine', v_ant, 'richtige', v_richtige,
    'erklaerungen', (select jsonb_agg(fx -> 'antworten' -> ((r.mischung -> (p_pos - 1) ->> (i - 1))::int) ->> 'erklaerung' order by i)
                       from generate_series(1, 4) i));
end;
$function$


-- ==== duell_antworten
CREATE OR REPLACE FUNCTION public.duell_antworten(p_duell uuid, p_runde integer, p_pos integer, p_antwort integer)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  d public.duelle;
  v_erg jsonb;
begin
  select * into d from public.duelle where id = p_duell;
  if d.id is null or v_uid not in (d.spieler_a, coalesce(d.spieler_b, d.spieler_a)) or d.status not in ('laeuft', 'offen') then
    raise exception 'duell:laeuft_nicht' using errcode = 'P0001';
  end if;
  v_erg := public.duell_antwort_intern(p_duell, v_uid, p_runde, p_pos, p_antwort);
  select * into d from public.duelle where id = p_duell;
  return v_erg || jsonb_build_object('schritt', public.duell_schritt(d, v_uid),
    'punkte_ich', case when d.spieler_a = v_uid then d.punkte_a else d.punkte_b end);
end;
$function$


-- ==== duell_anzahl
CREATE OR REPLACE FUNCTION public.duell_anzahl(p_duell uuid, p_nr integer, p_user uuid)
 RETURNS integer
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select count(*)::integer from public.duell_antworten
   where duell_id = p_duell and runde = p_nr and user_id = p_user and beantwortet_um is not null;
$function$


-- ==== duell_beendete
CREATE OR REPLACE FUNCTION public.duell_beendete(p_user uuid)
 RETURNS TABLE(id uuid, gegner uuid, erg text, vorher integer, nachher integer, punkte integer, beendet timestamp with time zone)
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select d.id, public.duell_gegner(d, p_user),
         case when d.ergebnis = 'remis' then 'r' when (d.ergebnis = 'a') = (d.spieler_a = p_user) then 's' else 'n' end,
         case when d.spieler_a = p_user then d.elo_a_vorher else d.elo_b_vorher end,
         case when d.spieler_a = p_user then d.elo_a_nachher else d.elo_b_nachher end,
         (case when d.spieler_a = p_user then d.punkte_a else d.punkte_b end)::integer,
         d.beendet
    from public.duelle d
   where (d.spieler_a = p_user or d.spieler_b = p_user) and d.status = 'beendet' and d.ergebnis is not null;
$function$


-- ==== duell_bestaetigen
CREATE OR REPLACE FUNCTION public.duell_bestaetigen(p_duell uuid, p_ja boolean)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  d public.duelle;
begin
  perform public.duell_ablauf();
  select * into d from public.duelle where id = p_duell for update;
  if d.id is null or d.status <> 'angebot' or v_uid not in (d.spieler_a, d.spieler_b) then
    return jsonb_build_object('status', 'weg');
  end if;
  if not coalesce(p_ja, false) then
    update public.duelle set status = 'abgebrochen', beendet = now() where id = p_duell;
    update public.duell_suche set angebot = null where angebot = p_duell;
    delete from public.duell_suche where user_id = v_uid;     -- tko odbije, prestaje tražiti; drugi traži dalje
    return jsonb_build_object('status', 'abgebrochen');
  end if;
  update public.duelle set bestaetigt_a = bestaetigt_a or spieler_a = v_uid, bestaetigt_b = bestaetigt_b or spieler_b = v_uid
   where id = p_duell returning * into d;
  if d.bestaetigt_a and d.bestaetigt_b then
    update public.duelle set status = 'laeuft', am_zug = spieler_a, angebot_bis = null, modus = 'runden',   -- Sprint 30: oba online
           frist = now() + make_interval(hours => (public.duell_konst()->>'frist_h')::int)
     where id = p_duell;
    -- moj redak traženja briše se; protivnikov ostaje (angebot = ovaj duel) dok ga njegov ekran ne pročita → „start“
    delete from public.duell_suche where user_id = v_uid;
    perform public.duell_runde_vorbereiten(p_duell, 1);
    return jsonb_build_object('status', 'start', 'duell', p_duell);
  end if;
  return jsonb_build_object('status', 'gefunden', 'duell', p_duell, 'ich_bestaetigt', true, 'bis', d.angebot_bis);
end;
$function$


-- ==== duell_blockiert
CREATE OR REPLACE FUNCTION public.duell_blockiert(p_a uuid, p_b uuid)
 RETURNS boolean
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select exists (select 1 from public.blockiert b
                  where (b.user_id = p_a and b.blockiert = p_b) or (b.user_id = p_b and b.blockiert = p_a))
      or public.sperre_stufe(p_a) is not null
      or public.sperre_stufe(p_b) is not null;
$function$


-- ==== duell_detail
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
        'nr', r.nr, 'bereich', r.bereich,
        'eroeffner_ich', public.duell_eroeffner(d, r.nr) = v_uid,
        'ich', (select coalesce(jsonb_agg(x.richtig order by x.pos), '[]') from public.duell_antworten x
                 where x.duell_id = d.id and x.runde = r.nr and x.user_id = v_uid and x.beantwortet_um is not null),
        'gegner', case when d.status = 'beendet'
                       then (select coalesce(jsonb_agg(x.richtig order by x.pos), '[]') from public.duell_antworten x
                              where x.duell_id = d.id and x.runde = r.nr and x.user_id = v_gegner and x.beantwortet_um is not null)
                       else null end,
        'fragen', case when public.duell_anzahl(d.id, r.nr, v_uid) = 3 then (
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
            from generate_series(1, 3) p(pos) join public.duell_fragen f on f.id = r.fragen[p.pos]
                 cross join lateral (select public.duell_inhalt(f.id, v_sp) as fx) z
        ) else null end
      ) order by r.nr)
      from public.duell_runden r where r.duell_id = d.id and r.bereich is not null
    ), '[]'::jsonb));
end;
$function$


-- ==== duell_dran
CREATE OR REPLACE FUNCTION public.duell_dran()
 RETURNS integer
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select case when (select auth.uid()) is null
                 or (not coalesce((public.duell_konst()->>'gaeste')::boolean, false) and not public.ist_angemeldet((select auth.uid())))
              then 0 else (
    select count(*)::integer from public.duelle d
     where (d.spieler_a = (select auth.uid()) or d.spieler_b = (select auth.uid()))
       and d.status in ('angefragt', 'laeuft', 'offen') and d.am_zug = (select auth.uid())
       and (d.frist is null or d.frist > now())
       -- Sprint 30 (I8): brojka = netko čeka na tebe, ne duel koji sam upravo igraš kao izazivač
       and not (d.spieler_a = (select auth.uid()) and d.modus = 'ganz' and d.status in ('laeuft', 'offen'))) end;
$function$


-- ==== duell_einladbare_ligen
CREATE OR REPLACE FUNCTION public.duell_einladbare_ligen(p_duell uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  d public.duelle;
  v_gegner uuid;
begin
  select * into d from public.duelle where id = p_duell;
  if d.id is null or v_uid not in (d.spieler_a, coalesce(d.spieler_b, d.spieler_a)) then
    raise exception 'duell:gibt_es_nicht' using errcode = 'P0001';
  end if;
  v_gegner := public.duell_gegner(d, v_uid);
  return jsonb_build_object(
    'angemeldet', public.ist_angemeldet(v_uid),
    'gemeinsam', v_gegner is not null and exists (
       select 1 from public.liga_mitglieder m1 join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id and m2.user_id = v_gegner
         join public.ligen l on l.id = m1.liga_id and l.archiviert_at is null
        where m1.user_id = v_uid),
    'ligen', coalesce((
      select jsonb_agg(jsonb_build_object('id', l.id, 'name', l.name,
               'eingeladen', exists (select 1 from public.liga_direkt_einladungen e where e.liga_id = l.id and e.an = v_gegner and e.status = 'offen'))
             order by l.name)
        from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id and l.archiviert_at is null
       where m.user_id = v_uid and v_gegner is not null
         and not exists (select 1 from public.liga_mitglieder x where x.liga_id = l.id and x.user_id = v_gegner)
    ), '[]'::jsonb));
end;
$function$


-- ==== duell_eroeffner
CREATE OR REPLACE FUNCTION public.duell_eroeffner(d duelle, p_nr integer)
 RETURNS uuid
 LANGUAGE sql
 IMMUTABLE
AS $function$ select d.spieler_a; $function$


-- ==== duell_fahrtenbuch
CREATE OR REPLACE FUNCTION public.duell_fahrtenbuch(p_von date, p_bis date)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select coalesce(jsonb_agg(jsonb_build_object(
           'id', d.id, 'tag', (d.beendet at time zone public.fs_zone((select auth.uid())))::date,
           'gegner', public.anzeige_name(case when d.spieler_a = (select auth.uid()) then d.spieler_b else d.spieler_a end),
           'punkte_ich', case when d.spieler_a = (select auth.uid()) then d.punkte_a else d.punkte_b end,
           'punkte_gegner', case when d.spieler_a = (select auth.uid()) then d.punkte_b else d.punkte_a end,
           'ergebnis', case when d.ergebnis = 'remis' then 'remis'
                            when (d.ergebnis = 'a') = (d.spieler_a = (select auth.uid())) then 'sieg' else 'niederlage' end
         ) order by d.beendet), '[]'::jsonb)
    from public.duelle d
   where (d.spieler_a = (select auth.uid()) or d.spieler_b = (select auth.uid()))
     and d.status = 'beendet'
     and (d.beendet at time zone public.fs_zone((select auth.uid())))::date between p_von and p_bis;
$function$


-- ==== duell_frage
CREATE OR REPLACE FUNCTION public.duell_frage(p_duell uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  k jsonb := public.duell_konst();
  d public.duelle;
  v_s jsonb;
  v_nr integer;
  v_pos integer;
  r public.duell_runden;
  a public.duell_antworten;
  f public.duell_fragen;
  fx jsonb;              -- 63-02: pitanje na jeziku igre (duell_inhalt)
  v_rest numeric;
begin
  perform public.duell_ablauf();
  loop
    select * into d from public.duelle where id = p_duell;
    if d.id is null or v_uid not in (d.spieler_a, coalesce(d.spieler_b, d.spieler_a)) then
      raise exception 'duell:gibt_es_nicht' using errcode = 'P0001';
    end if;
    v_s := public.duell_schritt(d, v_uid);
    if v_s->>'schritt' <> 'frage' then
      return jsonb_build_object('schritt', v_s, 'duell', public.duell_detail(p_duell));
    end if;
    v_nr := (v_s->>'runde')::int;
    v_pos := (v_s->>'pos')::int;
    select * into a from public.duell_antworten
     where duell_id = p_duell and runde = v_nr and pos = v_pos and user_id = v_uid;
    if a.duell_id is not null then
      if not coalesce((k->>'zeitlimit')::boolean, false) then v_rest := null; exit; end if;   -- bez vremenskog ograničenja
      v_rest := (k->>'sekunden')::int - extract(epoch from (now() - a.gezeigt_um));
      if v_rest > -(k->>'toleranz_s')::int then exit; end if;
      perform public.duell_antwort_intern(p_duell, v_uid, v_nr, v_pos, null);   -- vrijeme isteklo (npr. zatvoren preglednik)
      continue;
    end if;
    select * into r from public.duell_runden where duell_id = p_duell and nr = v_nr;
    insert into public.duell_antworten (duell_id, runde, pos, user_id, frage_id)
    values (p_duell, v_nr, v_pos, v_uid, r.fragen[v_pos]);
    insert into public.duell_gesehen (user_id, frage_id) values (v_uid, r.fragen[v_pos])
      on conflict (user_id, frage_id) do update set am = now();
    v_rest := case when coalesce((k->>'zeitlimit')::boolean, false) then (k->>'sekunden')::int end;
    exit;
  end loop;
  select * into r from public.duell_runden where duell_id = p_duell and nr = v_nr;
  select * into f from public.duell_fragen where id = r.fragen[v_pos];
  fx := public.duell_inhalt(f.id, coalesce(public.anzeige_sprache(), public.spiel_sprache(d.spiel))); -- 65-05: jezik igrača
  return jsonb_build_object(
    'schritt', v_s,
    'runde', v_nr, 'pos', v_pos, 'bereich', r.bereich,
    'frage', fx ->> 'frage', 'typ', f.typ, 'schwierigkeit', f.schwierigkeit,
    'antworten', (select jsonb_agg(fx -> 'antworten' -> ((r.mischung -> (v_pos - 1) ->> (i - 1))::int) ->> 'text' order by i)
                    from generate_series(1, 4) i),
    'sekunden', case when v_rest is null then null else greatest(0, round(v_rest, 1)) end);   -- null = bez ograničenja
end;
$function$


-- ==== duell_frage_passt
CREATE OR REPLACE FUNCTION public.duell_frage_passt(p_frage_zg text, p_duell_zg text)
 RETURNS boolean
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select coalesce(public.duell_quelle_jezik(p_frage_zg), '') = coalesce(p_duell_zg, public.spiel_sprache(public.standard_spiel()));
$function$


-- ==== duell_frei
CREATE OR REPLACE FUNCTION public.duell_frei(p_duell uuid, p_bereich text, p_stufe integer)
 RETURNS SETOF text
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  with d as (select x.*, coalesce(x.jezik, public.spiel_sprache(public.standard_spiel())) as dj from public.duelle x where x.id = p_duell),
       k as (select public.duell_konst() as c),
       schon as (select unnest(r.fragen) as id from public.duell_runden r where r.duell_id = p_duell and r.fragen is not null)
  select f.id
    from public.duell_fragen f, d, k
   where f.aktiv and coalesce(f.thema, f.bereich) = p_bereich   -- Sprint 30: tema = grupa Kataloga (01–24)
     and public.duell_quelle_jezik(f.zielgruppe) = d.dj             -- 77-06d: samo pitanja jezika duela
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
$function$


-- ==== duell_gegner
CREATE OR REPLACE FUNCTION public.duell_gegner(d duelle, p_uid uuid)
 RETURNS uuid
 LANGUAGE sql
 IMMUTABLE
AS $function$ select case when d.spieler_a = p_uid then d.spieler_b else d.spieler_a end; $function$


-- ==== duell_grenze_pruefen
CREATE OR REPLACE FUNCTION public.duell_grenze_pruefen(p_user uuid, p_ohne uuid DEFAULT NULL::uuid)
 RETURNS void
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_g jsonb := public.duell_grenzen(p_user);
  v_n integer;
begin
  select count(*) into v_n from public.duelle
   where (spieler_a = p_user or spieler_b = p_user) and status in ('angefragt', 'angebot', 'offen', 'laeuft')
     and id is distinct from p_ohne;
  if v_n >= (v_g->>'gleichzeitig')::int then
    raise exception 'duell:zu_viele' using errcode = 'P0001', detail = json_build_object('n', v_n)::text;
  end if;
end;
$function$


-- ==== duell_grenzen
CREATE OR REPLACE FUNCTION public.duell_grenzen(p_user uuid)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select jsonb_build_object(
    'gleichzeitig', case when public.recht(p_user, 'premium')
                         then (public.duell_konst()->>'gleichzeitig_premium')::int
                         else (public.duell_konst()->>'gleichzeitig')::int end,
    'aktiv', public.duell_aktive(p_user),
    'premium', public.recht(p_user, 'premium'));
$function$


-- ==== duell_herausfordern
CREATE OR REPLACE FUNCTION public.duell_herausfordern(p_user uuid)
 RETURNS uuid
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  v_liga uuid;
  v_id uuid;
begin
  perform public.duell_ablauf();
  if p_user is null or p_user = v_uid then
    raise exception 'duell:selbst' using errcode = 'P0001';
  end if;
  select m1.liga_id into v_liga
    from public.liga_mitglieder m1
    join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id and m2.user_id = p_user
    join public.ligen l on l.id = m1.liga_id and l.archiviert_at is null
   where m1.user_id = v_uid
   order by l.name limit 1;
  -- Sprint 37-03 (odluka Kresimira 25. 11. 2026): izazov svakom igraču – zajednička liga više nije uvjet (upisuje se ako postoji)
  if not exists (select 1 from public.profiles where id = p_user) then
    raise exception 'duell:fahrgast_unbekannt' using errcode = 'P0001';
  end if;
  if public.duell_blockiert(v_uid, p_user) then
    raise exception 'duell:nicht_moeglich' using errcode = 'P0001';
  end if;
  if not coalesce((public.duell_konst()->>'gaeste')::boolean, false) and not public.ist_angemeldet(p_user) then
    raise exception 'duell:mitspieler_ohne_konto' using errcode = 'P0001';
  end if;
  if exists (select 1 from public.duelle
              where status in ('angefragt', 'angebot', 'laeuft')
                and least(spieler_a, spieler_b) = least(v_uid, p_user) and greatest(spieler_a, spieler_b) = greatest(v_uid, p_user)) then
    raise exception 'duell:mitspieler_laeuft' using errcode = 'P0001';
  end if;
  perform public.duell_grenze_pruefen(v_uid);
  -- 23. 11. 2026: izazivač odmah igra cijeli duel; protivnik dobiva izazov tek kad izazivač završi (status angefragt)
  insert into public.duelle (art, liga_id, spieler_a, spieler_b, status, am_zug, frist)
  values ('liga', v_liga, v_uid, p_user, 'laeuft', v_uid,
          now() + make_interval(hours => (public.duell_konst()->>'frist_h')::int))
  returning id into v_id;
  perform public.duell_runde_vorbereiten(v_id, 1);
  return v_id;
end;
$function$


-- ==== duell_konst
CREATE OR REPLACE FUNCTION public.duell_konst()
 RETURNS jsonb
 LANGUAGE sql
 IMMUTABLE
AS $function$
  select jsonb_build_object(
    'runden', 5, 'fragen_pro_runde', 3,
    'sekunden', 20, 'toleranz_s', 3,
    'zeitlimit', true,                                    -- odluka Kresimira 23. 11. 2026 (2.): 20 s po pitanju, bez odgovora = netočno
    'frist_h', 24,
    'online_s', 15, 'bestaetigen_s', 30, 'warten_s', 60,
    'wiederholung_tage', 60,
    'gleichzeitig', 5, 'gleichzeitig_premium', 5,        -- pretplata: odluka u fazi pretplate
    'offen_max', 1,
    'gaeste', true,                                       -- odluka Kresimira 23. 11. 2026: dueli i za goste (prekidač)
    'elo_start', 1000, 'k_neu', 32, 'k', 16, 'k_grenze', 20,
    'rangliste_min', 10,                                  -- Sprint 37-01: ljestvica svih igrača od 10 završenih duela (ne mijenja rang)
    'stat_min', 50, 'stat_zu_leicht', 0.97, 'stat_zu_schwer', 0.05,
    'bereiche', jsonb_build_array('geografie', 'natur', 'essen', 'sport', 'kultur', 'wissenschaft', 'alltag', 'offen', 'regional')
  );
$function$


-- ==== duell_liga_einladen
CREATE OR REPLACE FUNCTION public.duell_liga_einladen(p_duell uuid, p_liga uuid)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  d public.duelle;
  v_gegner uuid;
begin
  select * into d from public.duelle where id = p_duell;
  if d.id is null or v_uid not in (d.spieler_a, coalesce(d.spieler_b, d.spieler_a)) then
    raise exception 'duell:gibt_es_nicht' using errcode = 'P0001';
  end if;
  if not public.ist_angemeldet(v_uid) then
    raise exception 'duell:einladen_konto' using errcode = 'P0001';
  end if;
  v_gegner := public.duell_gegner(d, v_uid);
  if v_gegner is null then raise exception 'duell:gegner_weg' using errcode = 'P0001'; end if;
  if public.duell_blockiert(v_uid, v_gegner) then
    raise exception 'duell:einladen_nicht' using errcode = 'P0001';
  end if;
  if not exists (select 1 from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id and l.archiviert_at is null
                  where m.liga_id = p_liga and m.user_id = v_uid) then
    raise exception 'duell:einladen_liga' using errcode = 'P0001';
  end if;
  if exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_gegner) then
    raise exception 'duell:gegner_dabei' using errcode = 'P0001';
  end if;
  insert into public.liga_direkt_einladungen (liga_id, von, an, duell_id) values (p_liga, v_uid, v_gegner, p_duell)
    on conflict do nothing;
end;
$function$


-- ==== duell_link_annehmen
CREATE OR REPLACE FUNCTION public.duell_link_annehmen(p_code text)
 RETURNS uuid
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  d public.duelle;
begin
  perform public.duell_ablauf();
  select * into d from public.duelle where link_code = upper(trim(p_code)) for update;
  if d.id is null then
    raise exception 'duell:link_weg' using errcode = 'P0001';
  end if;
  if d.spieler_a = v_uid then
    return d.id;                                   -- vlastita poveznica: samo otvori duel
  end if;
  if d.spieler_b = v_uid then
    return d.id;                                   -- već preuzeto (ponovno otvaranje poveznice)
  end if;
  if d.spieler_b is not null or d.status <> 'offen' then
    raise exception 'duell:link_vergeben' using errcode = 'P0001';
  end if;
  if d.am_zug is not null then
    raise exception 'duell:link_gegner_spielt' using errcode = 'P0001';
  end if;
  if public.duell_blockiert(v_uid, d.spieler_a) then
    raise exception 'duell:nicht_moeglich' using errcode = 'P0001';
  end if;
  if exists (select 1 from public.duelle y
              where y.status in ('angefragt', 'angebot', 'laeuft')
                and least(y.spieler_a, y.spieler_b) = least(v_uid, d.spieler_a)
                and greatest(y.spieler_a, y.spieler_b) = greatest(v_uid, d.spieler_a)) then
    raise exception 'duell:fahrgast_laeuft' using errcode = 'P0001';
  end if;
  perform public.duell_grenze_pruefen(v_uid);
  update public.duelle set spieler_b = v_uid, status = 'laeuft', am_zug = v_uid,
         frist = now() + make_interval(hours => (public.duell_konst()->>'frist_h')::int)
   where id = d.id;
  return d.id;
end;
$function$


-- ==== duell_link_code
CREATE OR REPLACE FUNCTION public.duell_link_code(p_duell uuid)
 RETURNS text
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select link_code from public.duelle where id = p_duell and spieler_a = public.duell_uid() and spieler_b is null and status = 'offen'
$function$


-- ==== duell_link_erstellen
CREATE OR REPLACE FUNCTION public.duell_link_erstellen()
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  v_id uuid;
  v_code text;
begin
  perform public.duell_ablauf();
  perform public.duell_suche_beenden();
  if (select count(*) from public.duelle where spieler_a = v_uid and status = 'offen' and spieler_b is null and link_code is not null) >= 3 then
    raise exception 'duell:link_zu_viele' using errcode = 'P0001';
  end if;
  perform public.duell_grenze_pruefen(v_uid);
  loop
    select string_agg(substr('ABCDEFGHJKMNPQRSTUVWXYZ23456789', 1 + floor(random() * 31)::int, 1), '') into v_code
      from generate_series(1, 8);
    exit when not exists (select 1 from public.duelle where link_code = v_code);
  end loop;
  insert into public.duelle (art, spieler_a, status, am_zug, frist, link_code)
  values ('offen', v_uid, 'offen', v_uid, now() + make_interval(hours => (public.duell_konst()->>'frist_h')::int), v_code)
  returning id into v_id;
  perform public.duell_runde_vorbereiten(v_id, 1);
  return jsonb_build_object('duell', v_id, 'code', v_code);
end;
$function$


-- ==== duell_merge
CREATE OR REPLACE FUNCTION public.duell_merge(p_alt uuid, p_neu uuid)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  n integer;
begin
  if p_alt is null or p_neu is null or p_alt = p_neu then return 0; end if;
  -- duel između starog i novog identiteta (isti igrač) nema smisla → prekinut
  update public.duelle set status = 'abgebrochen', am_zug = null, beendet = now()
   where status in ('angefragt', 'angebot', 'offen', 'laeuft')
     and ((spieler_a = p_alt and spieler_b = p_neu) or (spieler_a = p_neu and spieler_b = p_alt));
  -- isti protivnik aktivan na oba identiteta (u paru smije biti samo jedan aktivan duel) → stari se prekida
  update public.duelle d set status = 'abgebrochen', am_zug = null, beendet = now()
   where d.status in ('angefragt', 'angebot', 'laeuft') and (d.spieler_a = p_alt or d.spieler_b = p_alt)
     and exists (select 1 from public.duelle x
                  where x.status in ('angefragt', 'angebot', 'laeuft') and (x.spieler_a = p_neu or x.spieler_b = p_neu)
                    and public.duell_gegner(x, p_neu) = public.duell_gegner(d, p_alt));
  update public.duelle set spieler_a = p_neu where spieler_a = p_alt;
  get diagnostics n = row_count;
  update public.duelle set spieler_b = p_neu where spieler_b = p_alt;
  update public.duelle set am_zug = p_neu where am_zug = p_alt;
  update public.duell_runden set gewaehlt_von = p_neu where gewaehlt_von = p_alt;
  update public.duell_antworten set user_id = p_neu where user_id = p_alt;
  insert into public.duell_gesehen (user_id, frage_id, am)
    select p_neu, frage_id, am from public.duell_gesehen where user_id = p_alt
    on conflict (user_id, frage_id) do update set am = greatest(public.duell_gesehen.am, excluded.am);
  delete from public.duell_gesehen where user_id = p_alt;
  -- rang: ako račun još nema rang, preuzima rang gosta; inače ostaje rang računa
  if not exists (select 1 from public.duell_wertung where user_id = p_neu) then
    update public.duell_wertung set user_id = p_neu where user_id = p_alt;
  else
    delete from public.duell_wertung where user_id = p_alt;
  end if;
  delete from public.duell_suche where user_id = p_alt;
  -- Sprint 19c (nakon duela): izravne pozivnice u Freundesligu idu na račun
  update public.liga_direkt_einladungen set an = p_neu
   where an = p_alt and not exists (select 1 from public.liga_direkt_einladungen x where x.liga_id = liga_direkt_einladungen.liga_id and x.an = p_neu and x.status = 'offen');
  update public.liga_direkt_einladungen set von = p_neu where von = p_alt;
  delete from public.liga_direkt_einladungen where an = p_alt;
  return n;
end;
$function$


-- ==== duell_offen_erstellen
CREATE OR REPLACE FUNCTION public.duell_offen_erstellen()
 RETURNS uuid
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  v_id uuid;
begin
  perform public.duell_ablauf();
  perform public.duell_suche_beenden();
  if (select count(*) from public.duelle where spieler_a = v_uid and status = 'offen' and spieler_b is null)
     >= (public.duell_konst()->>'offen_max')::int then
    raise exception 'duell:offen_schon' using errcode = 'P0001';
  end if;
  perform public.duell_grenze_pruefen(v_uid);
  insert into public.duelle (art, spieler_a, status, am_zug, frist)
  values ('offen', v_uid, 'offen', v_uid, now() + make_interval(hours => (public.duell_konst()->>'frist_h')::int))
  returning id into v_id;
  perform public.duell_runde_vorbereiten(v_id, 1);
  return v_id;
end;
$function$


-- ==== duell_quelle_jezik
CREATE OR REPLACE FUNCTION public.duell_quelle_jezik(p_zielgruppe text)
 RETURNS text
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  select case p_zielgruppe
           when 'de-DE' then 'de'
           when 'de-AT' then 'at'
           when 'de-CH' then 'chd'
           when 'hr-HR' then 'hr'
           when 'en-GB' then 'en'
           when 'en-US' then 'us'
           when 'en-AU' then 'au'
           when 'en-CA' then 'cae'
           when 'sr-RS' then 'sr'
           when 'bs-BA' then 'bs'
           else nullif(split_part(p_zielgruppe, '-', 1), '')
         end;
$function$


-- ==== duell_revanche
CREATE OR REPLACE FUNCTION public.duell_revanche(p_duell uuid)
 RETURNS uuid
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  d public.duelle;
  v_gegner uuid;
  v_id uuid;
begin
  perform public.duell_ablauf();
  select * into d from public.duelle where id = p_duell;
  if d.id is null or v_uid not in (d.spieler_a, coalesce(d.spieler_b, d.spieler_a))
     or d.status not in ('beendet', 'abgelaufen', 'abgelehnt', 'zurueckgezogen') then
    raise exception 'duell:revanche_danach' using errcode = 'P0001';
  end if;
  v_gegner := public.duell_gegner(d, v_uid);
  if v_gegner is null then
    raise exception 'duell:gegner_weg' using errcode = 'P0001';
  end if;
  if public.duell_blockiert(v_uid, v_gegner) then
    raise exception 'duell:nicht_moeglich' using errcode = 'P0001';
  end if;
  if not coalesce((public.duell_konst()->>'gaeste')::boolean, false) and not public.ist_angemeldet(v_gegner) then
    raise exception 'duell:gegner_ohne_konto' using errcode = 'P0001';
  end if;
  if exists (select 1 from public.duelle
              where status in ('angefragt', 'angebot', 'laeuft')
                and least(spieler_a, spieler_b) = least(v_uid, v_gegner) and greatest(spieler_a, spieler_b) = greatest(v_uid, v_gegner)) then
    raise exception 'duell:gegner_laeuft' using errcode = 'P0001';
  end if;
  perform public.duell_grenze_pruefen(v_uid);
  -- art 'liga' = izazov (prihvati/odbij), i kad nema zajedničke lige
  insert into public.duelle (art, liga_id, spieler_a, spieler_b, status, am_zug, frist)
  values ('liga', d.liga_id, v_uid, v_gegner, 'laeuft', v_uid,
          now() + make_interval(hours => (public.duell_konst()->>'frist_h')::int))
  returning id into v_id;
  perform public.duell_runde_vorbereiten(v_id, 1);
  return v_id;
end;
$function$


-- ==== duell_runde_vorbereiten
CREATE OR REPLACE FUNCTION public.duell_runde_vorbereiten(p_duell uuid, p_nr integer)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_angebot text[] := '{}';
  v_schon_angeboten text[];
  v_schon_gewaehlt text[];
  v_ausschluss text[];
  v_b text;
  v_stufe integer;
  v_runde integer;
  v_jezik text := coalesce((select jezik from public.duelle where id = p_duell), public.spiel_sprache(public.standard_spiel())); -- 77-06d: jezik duela
begin
  if p_nr > 5 or exists (select 1 from public.duell_runden where duell_id = p_duell and nr = p_nr) then return; end if;
  -- Sprint 30 (I7, odluke Kresimira 23./24. 11. 2026): teme = grupe Kataloga; jednom ponuđena tema se u duelu više ne nudi.
  -- Ako za to nema dovoljno tema s pitanjima, vrijedi blaže pravilo: odigrana (izabrana) tema se ne nudi ponovno.
  select coalesce(array_agg(distinct x), '{}') into v_schon_angeboten from public.duell_runden r, unnest(r.angebot) x where r.duell_id = p_duell;
  select coalesce(array_agg(distinct r.bereich), '{}') into v_schon_gewaehlt from public.duell_runden r where r.duell_id = p_duell and r.bereich is not null;
  for v_runde in 1..2 loop
    v_ausschluss := case when v_runde = 1 then v_schon_angeboten else v_schon_gewaehlt end;
    v_angebot := '{}';
    for v_stufe in 1..3 loop
      for v_b in
        select t from (select distinct coalesce(f.thema, f.bereich) t from public.duell_fragen f
                        where f.aktiv and public.duell_quelle_jezik(f.zielgruppe) = v_jezik) x
         where not t = any (v_angebot) and not t = any (v_ausschluss)
         order by random()
      loop
        exit when cardinality(v_angebot) >= 3;
        if (select count(*) from public.duell_frei(p_duell, v_b, v_stufe)) >= 3 then
          v_angebot := v_angebot || v_b;
        end if;
      end loop;
      exit when cardinality(v_angebot) >= 3;
    end loop;
    exit when cardinality(v_angebot) >= 3;
  end loop;
  if cardinality(v_angebot) = 0 then
    raise exception 'duell:zu_wenige_fragen' using errcode = 'P0001';
  end if;
  insert into public.duell_runden (duell_id, nr, angebot) values (p_duell, p_nr, v_angebot) on conflict do nothing;
end;
$function$


-- ==== duell_runde_waehlen
CREATE OR REPLACE FUNCTION public.duell_runde_waehlen(p_duell uuid, p_bereich text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  d public.duelle;
  v_s jsonb;
  v_nr integer;
  v_fragen text[];
  v_stufe integer;
begin
  perform public.duell_ablauf();
  select * into d from public.duelle where id = p_duell for update;
  if d.id is null or v_uid not in (d.spieler_a, coalesce(d.spieler_b, d.spieler_a)) then
    raise exception 'duell:gibt_es_nicht' using errcode = 'P0001';
  end if;
  v_s := public.duell_schritt(d, v_uid);
  if v_s->>'schritt' <> 'waehlen' then
    raise exception 'duell:kein_gebiet' using errcode = 'P0001';
  end if;
  v_nr := (v_s->>'runde')::int;
  perform public.duell_runde_vorbereiten(p_duell, v_nr);
  if not exists (select 1 from public.duell_runden where duell_id = p_duell and nr = v_nr and p_bereich = any (angebot)) then
    raise exception 'duell:gebiet_nicht' using errcode = 'P0001';
  end if;
  for v_stufe in 1..3 loop
    select array_agg(x.fid) into v_fragen from (select fid from public.duell_frei(p_duell, p_bereich, v_stufe) fid order by random() limit 3) x;
    exit when cardinality(v_fragen) = 3;
  end loop;
  if coalesce(cardinality(v_fragen), 0) < 3 then
    raise exception 'duell:gebiet_leer' using errcode = 'P0001';
  end if;
  update public.duell_runden set
    bereich = p_bereich, gewaehlt_von = v_uid, fragen = v_fragen, gewaehlt = now(),
    mischung = (select jsonb_agg((select jsonb_agg(i order by random()) from generate_series(0, 3) i)) from generate_series(1, 3))
   where duell_id = p_duell and nr = v_nr;
  update public.duelle set runde = v_nr where id = p_duell;
  return public.duell_frage(p_duell);
end;
$function$


-- ==== duell_schritt
CREATE OR REPLACE FUNCTION public.duell_schritt(d duelle, p_uid uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_nr integer;
  v_r public.duell_runden;
begin
  if d.variante = 'weiche' then return public.weiche_schritt(d, p_uid); end if;   -- 85
  if d.status = 'angefragt' then
    return jsonb_build_object('schritt', case when d.spieler_b = p_uid then 'annehmen' else 'warten' end);
  elsif d.status = 'angebot' then
    return jsonb_build_object('schritt', case when (d.spieler_a = p_uid and d.bestaetigt_a) or (d.spieler_b = p_uid and d.bestaetigt_b)
                                              then 'warten' else 'bestaetigen' end);
  elsif d.status not in ('laeuft', 'offen') then
    return jsonb_build_object('schritt', 'fertig');
  elsif d.am_zug is distinct from p_uid then
    return jsonb_build_object('schritt', 'warten');
  end if;
  select min(n) into v_nr from generate_series(1, 5) n where public.duell_anzahl(d.id, n, p_uid) < 3;
  if v_nr is null then return jsonb_build_object('schritt', 'warten'); end if;
  select * into v_r from public.duell_runden where duell_id = d.id and nr = v_nr;
  -- izazivač (A) bira područje svake runde; protivnik (B) igra iste runde, sve su već izabrane
  if (v_r.duell_id is null or v_r.bereich is null) and p_uid is distinct from d.spieler_a then
    return jsonb_build_object('schritt', 'warten');
  end if;
  if v_r.duell_id is null or v_r.bereich is null then
    return jsonb_build_object('schritt', 'waehlen', 'runde', v_nr, 'angebot', to_jsonb(coalesce(v_r.angebot, '{}'::text[])),
      -- 85: prije prvog odgovora izazivač bira vrstu (Klassisch / Weiche)
      'weiche', v_nr = 1 and p_uid = d.spieler_a and not exists (select 1 from public.duell_antworten x where x.duell_id = d.id));
  end if;
  return jsonb_build_object('schritt', 'frage', 'runde', v_nr, 'pos', public.duell_anzahl(d.id, v_nr, p_uid) + 1,
                            'bereich', v_r.bereich);
end;
$function$


-- ==== duell_suche_beenden
CREATE OR REPLACE FUNCTION public.duell_suche_beenden()
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  v_angebot uuid;
begin
  select angebot into v_angebot from public.duell_suche where user_id = v_uid;
  if v_angebot is not null then
    update public.duelle set status = 'abgebrochen', beendet = now() where id = v_angebot and status = 'angebot';
    update public.duell_suche set angebot = null where angebot = v_angebot;
  end if;
  delete from public.duell_suche where user_id = v_uid;
end;
$function$


-- ==== duell_suchen
CREATE OR REPLACE FUNCTION public.duell_suchen()
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  k jsonb := public.duell_konst();
  s public.duell_suche;
  d public.duelle;
  v_rating integer;
  v_partner uuid;
  v_id uuid;
  v_jezik text := public.spieler_duell_jezik(public.duell_uid()); -- 77-06d: samo igrači istog jezika
begin
  perform public.duell_ablauf();
  insert into public.duell_suche (user_id) values (v_uid)
    on conflict (user_id) do update set zuletzt_da = now();
  select * into s from public.duell_suche where user_id = v_uid for update;

  -- već postoji par?
  if s.angebot is not null then
    select * into d from public.duelle where id = s.angebot;
    if d.status = 'laeuft' then
      -- protivnik je potvrdio zadnji: duel je krenuo
      delete from public.duell_suche where user_id = v_uid;
      return jsonb_build_object('status', 'start', 'duell', d.id);
    elsif d.status = 'angebot' then
      return jsonb_build_object('status', 'gefunden', 'duell', d.id,
        'gegner', jsonb_build_object('name', public.anzeige_name(public.duell_gegner(d, v_uid)),
                                     'rating', coalesce((select rating from public.duell_wertung where user_id = public.duell_gegner(d, v_uid)), (k->>'elo_start')::int)),
        'bis', d.angebot_bis,
        'ich_bestaetigt', case when d.spieler_a = v_uid then d.bestaetigt_a else d.bestaetigt_b end);
    end if;
    update public.duell_suche set angebot = null where user_id = v_uid;   -- par otpao (odbijen / istekao)
  end if;

  perform public.duell_grenze_pruefen(v_uid);

  -- otvoreni duel nekog drugog (1. runda već odigrana)
  select * into d from public.duelle x
   where x.status = 'offen' and x.spieler_b is null and x.am_zug is null and x.frist > now()
     and x.link_code is null   -- Sprint 28: izazov poveznicom ne ide slučajnom tražitelju
     and x.spieler_a is not null and x.spieler_a <> v_uid and not public.duell_blockiert(v_uid, x.spieler_a)
     and coalesce(x.jezik, public.spieler_duell_jezik(x.spieler_a)) = v_jezik   -- 77-06d: jezik duela
     and not exists (select 1 from public.duelle y
                      where y.status in ('angefragt', 'angebot', 'laeuft')
                        and least(y.spieler_a, y.spieler_b) = least(v_uid, x.spieler_a)
                        and greatest(y.spieler_a, y.spieler_b) = greatest(v_uid, x.spieler_a))
   order by x.erstellt
   limit 1 for update skip locked;
  if d.id is not null then
    update public.duelle set spieler_b = v_uid, status = 'laeuft', am_zug = v_uid,
           frist = now() + make_interval(hours => (k->>'frist_h')::int)
     where id = d.id;
    delete from public.duell_suche where user_id = v_uid;
    return jsonb_build_object('status', 'start', 'duell', d.id);
  end if;

  -- drugi online tražitelj, najbliži po rangu
  v_rating := coalesce((select rating from public.duell_wertung where user_id = v_uid), (k->>'elo_start')::int);
  select x.user_id into v_partner from public.duell_suche x
   where x.user_id <> v_uid and x.angebot is null
     and x.zuletzt_da > now() - make_interval(secs => (k->>'online_s')::int)
     and not public.duell_blockiert(v_uid, x.user_id)
     and public.spieler_duell_jezik(x.user_id) = v_jezik   -- 77-06d: isti jezik
     and public.duell_aktive(x.user_id) < (public.duell_grenzen(x.user_id)->>'gleichzeitig')::int
     and not exists (select 1 from public.duelle y
                      where y.status in ('angefragt', 'angebot', 'laeuft')
                        and least(y.spieler_a, y.spieler_b) = least(v_uid, x.user_id)
                        and greatest(y.spieler_a, y.spieler_b) = greatest(v_uid, x.user_id))
   order by abs(coalesce((select w.rating from public.duell_wertung w where w.user_id = x.user_id), (k->>'elo_start')::int) - v_rating),
            x.seit
   limit 1 for update skip locked;
  if v_partner is not null then
    -- Sprint 30 (I3, odluka Kresimira 24. 11. 2026): tko je upravo dodirnuo „Duell starten“, ne potvrđuje ponovno;
    -- partner potvrđuje samo ako čeka dulje od 20 s (možda više nije tu) – inače duel kreće odmah, po rundama
    if (select now() - x.seit <= interval '20 seconds' from public.duell_suche x where x.user_id = v_partner) then
      insert into public.duelle (art, spieler_a, spieler_b, status, am_zug, modus, bestaetigt_a, bestaetigt_b, frist, jezik)
      values ('zufall', v_partner, v_uid, 'laeuft', v_partner, 'runden', true, true,
              now() + make_interval(hours => (k->>'frist_h')::int), v_jezik)
      returning id into v_id;
      perform public.duell_runde_vorbereiten(v_id, 1);
      update public.duell_suche set angebot = v_id where user_id = v_partner;   -- partnerov ekran pročita „start“
      delete from public.duell_suche where user_id = v_uid;
      return jsonb_build_object('status', 'start', 'duell', v_id);
    end if;
    insert into public.duelle (art, spieler_a, spieler_b, status, angebot_bis, bestaetigt_b, jezik)
    values ('zufall', v_partner, v_uid, 'angebot', now() + make_interval(secs => (k->>'bestaetigen_s')::int), true, v_jezik)
    returning id into v_id;
    update public.duell_suche set angebot = v_id where user_id in (v_uid, v_partner);
    return public.duell_suchen();
  end if;

  return jsonb_build_object('status', 'warten',
    'sekunden', floor(extract(epoch from (now() - s.seit)))::int,
    'offen_moeglich', now() - s.seit >= make_interval(secs => (k->>'warten_s')::int));
end;
$function$


-- ==== duell_themen_stat
CREATE OR REPLACE FUNCTION public.duell_themen_stat(p_user uuid)
 RETURNS TABLE(bereich text, n integer, r integer)
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select ru.bereich, count(*)::integer, (count(*) filter (where a.richtig))::integer
    from public.duell_antworten a
    join public.duell_runden ru on ru.duell_id = a.duell_id and ru.nr = a.runde
   where a.user_id = p_user and a.richtig is not null and ru.bereich is not null
   group by ru.bereich;
$function$


-- ==== duell_uid
CREATE OR REPLACE FUNCTION public.duell_uid()
 RETURNS uuid
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
begin
  if v_uid is null
     or (not coalesce((public.duell_konst()->>'gaeste')::boolean, false) and not public.ist_angemeldet(v_uid)) then
    raise exception 'duell:konto' using errcode = 'P0001';
  end if;
  return v_uid;
end;
$function$


-- ==== duell_zielgruppe_pruefen
CREATE OR REPLACE FUNCTION public.duell_zielgruppe_pruefen()
 RETURNS trigger
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if tg_op = 'INSERT' and new.jezik is null then
    new.jezik := public.spieler_duell_jezik(coalesce(new.spieler_a, new.spieler_b));
  end if;
  if new.jezik is not null and new.spieler_a is not null and new.spieler_b is not null
     and (tg_op = 'INSERT' or old.spieler_a is distinct from new.spieler_a or old.spieler_b is distinct from new.spieler_b)
     and (public.spieler_duell_jezik(new.spieler_a) <> new.jezik or public.spieler_duell_jezik(new.spieler_b) <> new.jezik) then
    raise exception 'duell:andere_gruppe' using errcode = 'P0001';   -- kod greške ostaje radi sučelja
  end if;
  return new;
end;
$function$


-- ==== meine_duelle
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
$function$


-- ==== weiche_abschliessen
CREATE OR REPLACE FUNCTION public.weiche_abschliessen(p_duell uuid)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  d public.duelle;
  kd jsonb := public.duell_konst();
  a public.weiche_spiel;
  b public.weiche_spiel;
  wa public.weiche_wertung;
  wb public.weiche_wertung;
  v_erg text;
  sa numeric;
  ea numeric;
  ka int;
  kb int;
begin
  select * into d from public.duelle where id = p_duell for update;
  if d.status not in ('laeuft', 'offen') then return; end if;
  select * into a from public.weiche_spiel where duell_id = p_duell and user_id = d.spieler_a;
  select * into b from public.weiche_spiel where duell_id = p_duell and user_id = d.spieler_b;
  v_erg := case when coalesce(a.richtig_n, 0) > coalesce(b.richtig_n, 0) then 'a'
                when coalesce(b.richtig_n, 0) > coalesce(a.richtig_n, 0) then 'b'
                when coalesce(a.fehler_n, 0) < coalesce(b.fehler_n, 0) then 'a'
                when coalesce(b.fehler_n, 0) < coalesce(a.fehler_n, 0) then 'b'
                else 'remis' end;
  sa := case v_erg when 'a' then 1 when 'b' then 0 else 0.5 end;
  if d.spieler_a is not null and d.spieler_b is not null then
    insert into public.weiche_wertung (user_id, rating) values (d.spieler_a, (kd->>'elo_start')::int), (d.spieler_b, (kd->>'elo_start')::int)
      on conflict do nothing;
    select * into wa from public.weiche_wertung where user_id = d.spieler_a for update;
    select * into wb from public.weiche_wertung where user_id = d.spieler_b for update;
    ea := 1 / (1 + power(10::numeric, (wb.rating - wa.rating) / 400.0));
    ka := case when wa.duelle < (kd->>'k_grenze')::int then (kd->>'k_neu')::int else (kd->>'k')::int end;
    kb := case when wb.duelle < (kd->>'k_grenze')::int then (kd->>'k_neu')::int else (kd->>'k')::int end;
    update public.weiche_wertung set rating = round(wa.rating + ka * (sa - ea))::int, duelle = duelle + 1,
           siege = siege + (v_erg = 'a')::int, remis = remis + (v_erg = 'remis')::int, niederlagen = niederlagen + (v_erg = 'b')::int,
           aktualisiert = now() where user_id = d.spieler_a;
    update public.weiche_wertung set rating = round(wb.rating + kb * ((1 - sa) - (1 - ea)))::int, duelle = duelle + 1,
           siege = siege + (v_erg = 'b')::int, remis = remis + (v_erg = 'remis')::int, niederlagen = niederlagen + (v_erg = 'a')::int,
           aktualisiert = now() where user_id = d.spieler_b;
  end if;
  update public.duelle set
    status = 'beendet', ergebnis = v_erg, am_zug = null, frist = null, beendet = now(),
    punkte_a = coalesce(a.richtig_n, 0), punkte_b = coalesce(b.richtig_n, 0),
    elo_a_vorher = wa.rating, elo_b_vorher = wb.rating,
    elo_a_nachher = (select rating from public.weiche_wertung where user_id = d.spieler_a),
    elo_b_nachher = (select rating from public.weiche_wertung where user_id = d.spieler_b)
   where id = p_duell;
end;
$function$


-- ==== weiche_detail
CREATE OR REPLACE FUNCTION public.weiche_detail(p_duell uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  d public.duelle;
  v_gegner uuid;
  v_sp text;
  s public.weiche_spiel;
  g public.weiche_spiel;
begin
  select * into d from public.duelle where id = p_duell;
  if d.id is null or v_uid not in (d.spieler_a, coalesce(d.spieler_b, d.spieler_a)) or d.variante <> 'weiche' then
    raise exception 'duell:gibt_es_nicht' using errcode = 'P0001';
  end if;
  v_gegner := public.duell_gegner(d, v_uid);
  v_sp := coalesce(public.anzeige_sprache(), public.spiel_sprache(d.spiel));
  select * into s from public.weiche_spiel where duell_id = p_duell and user_id = v_uid;
  select * into g from public.weiche_spiel where duell_id = p_duell and user_id = v_gegner;
  if s.fertig is null and d.status <> 'beendet' then
    return jsonb_build_object('bereiche', to_jsonb(d.weiche_bereiche), 'aussagen', '[]'::jsonb);
  end if;
  return jsonb_build_object(
    'bereiche', to_jsonb(d.weiche_bereiche),
    'ich', jsonb_build_object('richtig', coalesce(s.richtig_n, 0), 'fehler', coalesce(s.fehler_n, 0)),
    'gegner', case when d.status = 'beendet' and g.duell_id is not null
                   then jsonb_build_object('richtig', g.richtig_n, 'fehler', g.fehler_n) end,
    'aussagen', coalesce((
      select jsonb_agg(jsonb_build_object(
               'pos', n.pos, 'bereich', n.bereich,
               'frage', coalesce(tf.text, qf.text),
               'antwort', coalesce(ta.text, qa.text),
               'aussage_richtig', n.richtig,
               'richtige', (select coalesce(t.text, q.text) from public.duell_optionen o
                              left join public.duell_texte t on t.code = o.code and t.sprache = v_sp
                              left join public.duell_texte q on q.code = o.code and q.sprache = f.sprache
                             where o.frage_id = n.frage_id and o.richtig limit 1),
               'erklaerung', (select coalesce(t.erklaerung, q.erklaerung) from public.duell_optionen o
                                left join public.duell_texte t on t.code = o.code and t.sprache = v_sp
                                left join public.duell_texte q on q.code = o.code and q.sprache = f.sprache
                               where o.frage_id = n.frage_id and o.richtig limit 1),
               'ich', ai.richtig,
               'gegner', case when d.status = 'beendet' then ag.richtig end
             ) order by n.pos)
        from public.weiche_niz n
        join public.duell_fragen f on f.id = n.frage_id
        left join public.duell_texte tf on tf.code = n.frage_id and tf.sprache = v_sp
        left join public.duell_texte qf on qf.code = n.frage_id and qf.sprache = f.sprache
        left join public.duell_texte ta on ta.code = n.opcija and ta.sprache = v_sp
        left join public.duell_texte qa on qa.code = n.opcija and qa.sprache = f.sprache
        left join public.weiche_antworten ai on ai.duell_id = n.duell_id and ai.pos = n.pos and ai.user_id = v_uid
        left join public.weiche_antworten ag on ag.duell_id = n.duell_id and ag.pos = n.pos and ag.user_id = v_gegner
       where n.duell_id = p_duell and (ai.pos is not null or (d.status = 'beendet' and ag.pos is not null))), '[]'::jsonb));
end;
$function$


-- ==== weiche_ende
CREATE OR REPLACE FUNCTION public.weiche_ende(p_duell uuid, p_uid uuid)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  d public.duelle;
  kd jsonb := public.duell_konst();
  v_gegner uuid;
begin
  update public.weiche_spiel set fertig = coalesce(fertig, now()) where duell_id = p_duell and user_id = p_uid;
  select * into d from public.duelle where id = p_duell for update;
  v_gegner := public.duell_gegner(d, p_uid);
  if p_uid = d.spieler_a then
    if v_gegner is null then
      update public.duelle set am_zug = null where id = p_duell;     -- otvoreni duel: čeka tko će ga preuzeti
    elsif exists (select 1 from public.weiche_spiel s where s.duell_id = p_duell and s.user_id = v_gegner and s.fertig is not null) then
      perform public.weiche_abschliessen(p_duell);
    elsif d.art = 'liga' then
      update public.duelle set status = 'angefragt', am_zug = v_gegner, frist = now() + make_interval(hours => (kd->>'frist_h')::int)
       where id = p_duell;                                            -- izazov stiže protivniku tek sada
    else
      update public.duelle set am_zug = v_gegner, frist = now() + make_interval(hours => (kd->>'frist_h')::int) where id = p_duell;
    end if;
  else
    perform public.weiche_abschliessen(p_duell);
  end if;
end;
$function$


-- ==== weiche_konst
CREATE OR REPLACE FUNCTION public.weiche_konst()
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select jsonb_build_object(
    'sekunden', 90, 'strafe_s', 5, 'toleranz_s', 3,  -- 47 W2: 90 s, netočno −5 s
    'niz', coalesce(nullif(public.fs_wert('weiche_niz'), 0), 40), 'bereiche_wahl', 3,  -- 91-01: broj tvrdnji iz admina (Pravila › Duel)
    'bereiche', jsonb_build_array('geografie', 'natur', 'essen', 'sport', 'kultur', 'wissenschaft', 'alltag', 'offen', 'regional'),
    'min_pro_bereich', 20);
$function$


-- ==== weiche_niz_bauen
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
             order by random() limit 1) o;
    if not found then                                          -- pitanje bez tražene vrste odgovora – bilo koji
      insert into public.weiche_niz (duell_id, pos, frage_id, opcija, richtig, bereich)
      select p_duell, v_pos, v_f, o.code, o.richtig, v_b from public.duell_optionen o where o.frage_id = v_f order by random() limit 1;
    end if;
    v_letzte := array[v_b] || v_letzte[1:1];
  end loop;
  return v_pos;
end;
$function$


-- ==== weiche_schritt
CREATE OR REPLACE FUNCTION public.weiche_schritt(d duelle, p_uid uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
begin
  if d.status = 'angefragt' then
    return jsonb_build_object('schritt', case when d.spieler_b = p_uid then 'annehmen' else 'warten' end);
  elsif d.status = 'angebot' then
    return jsonb_build_object('schritt', case when (d.spieler_a = p_uid and d.bestaetigt_a) or (d.spieler_b = p_uid and d.bestaetigt_b)
                                              then 'warten' else 'bestaetigen' end);
  elsif d.status not in ('laeuft', 'offen') then
    return jsonb_build_object('schritt', 'fertig');
  elsif d.am_zug is distinct from p_uid
        or exists (select 1 from public.weiche_spiel s where s.duell_id = d.id and s.user_id = p_uid and s.fertig is not null) then
    return jsonb_build_object('schritt', 'warten');
  end if;
  return jsonb_build_object('schritt', 'weiche');
end;
$function$


-- ==== weiche_starten
CREATE OR REPLACE FUNCTION public.weiche_starten(p_duell uuid, p_bereiche text[])
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  k jsonb := public.weiche_konst();
  d public.duelle;
  v_b text[];
begin
  perform public.duell_ablauf();
  select * into d from public.duelle where id = p_duell for update;
  if d.id is null or d.spieler_a is distinct from v_uid then
    raise exception 'duell:gibt_es_nicht' using errcode = 'P0001';
  end if;
  if d.variante <> 'klassisch' or d.status not in ('laeuft', 'offen') or d.am_zug is distinct from v_uid
     or exists (select 1 from public.duell_antworten a where a.duell_id = p_duell) then
    raise exception 'duell:weiche_nicht' using errcode = 'P0001';
  end if;
  v_b := array(select distinct x from unnest(coalesce(p_bereiche, '{}')) x
                where x in (select jsonb_array_elements_text(k->'bereiche')));
  if cardinality(v_b) <> (k->>'bereiche_wahl')::int then
    raise exception 'duell:weiche_bereiche' using errcode = 'P0001';
  end if;
  delete from public.duell_runden where duell_id = p_duell;          -- pripremljena 1. runda klasičnog duela (bez odgovora)
  update public.duelle set variante = 'weiche', weiche_bereiche = v_b, modus = 'ganz', runde = 1 where id = p_duell;   -- uvijek asinkrono (47 W11)
  perform public.weiche_niz_bauen(p_duell);
  return public.weiche_zug(p_duell, null);
end;
$function$


-- ==== weiche_verweis
CREATE OR REPLACE FUNCTION public.weiche_verweis(p_text text)
 RETURNS boolean
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  select coalesce(p_text, '') ~* '\m(dieser|diese|dieses|diesen|folgenden|folgende|folgender|davon|genannten|aufgezählten|of these|of the following|the following|listed|these|ovih|ovog|ovo|ove|navedenih|sljedećih|ponuđenih|od njih|parmi|suivants|suivantes|ces|tra questi|tra queste|seguenti|questi|queste)\M';
$function$


-- ==== weiche_zug
CREATE OR REPLACE FUNCTION public.weiche_zug(p_duell uuid, p_antwort boolean)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := public.duell_uid();
  k jsonb := public.weiche_konst();
  d public.duelle;
  s public.weiche_spiel;
  n public.weiche_niz;
  v_sp text;
  v_rest numeric;
  v_max int;
  v_erg jsonb := null;
  v_ok boolean;
  v_richtige text;
begin
  perform public.duell_ablauf();
  select * into d from public.duelle where id = p_duell for update;
  if d.id is null or v_uid not in (d.spieler_a, coalesce(d.spieler_b, d.spieler_a)) or d.variante <> 'weiche' then
    raise exception 'duell:gibt_es_nicht' using errcode = 'P0001';
  end if;
  if public.weiche_schritt(d, v_uid)->>'schritt' <> 'weiche' then
    return jsonb_build_object('ende', true, 'schritt', public.weiche_schritt(d, v_uid), 'duell', public.duell_detail(p_duell));
  end if;
  v_sp := coalesce(public.anzeige_sprache(), public.spiel_sprache(d.spiel));
  insert into public.weiche_spiel (duell_id, user_id) values (p_duell, v_uid) on conflict do nothing;
  select * into s from public.weiche_spiel where duell_id = p_duell and user_id = v_uid for update;
  select count(*) into v_max from public.weiche_niz where duell_id = p_duell;
  v_rest := (k->>'sekunden')::int - extract(epoch from (now() - s.start)) - (k->>'strafe_s')::int * s.fehler_n;

  if p_antwort is not null and s.pos <= v_max and v_rest > -(k->>'toleranz_s')::int then
    select * into n from public.weiche_niz where duell_id = p_duell and pos = s.pos;
    v_ok := (p_antwort = n.richtig);
    insert into public.weiche_antworten (duell_id, user_id, pos, antwort, richtig, ms)
    values (p_duell, v_uid, s.pos, p_antwort, v_ok, least((extract(epoch from (now() - s.gezeigt)) * 1000)::int, 2000000000))
    on conflict do nothing;
    update public.weiche_spiel set pos = pos + 1, gezeigt = now(),
           richtig_n = richtig_n + v_ok::int, fehler_n = fehler_n + (not v_ok)::int
     where duell_id = p_duell and user_id = v_uid
    returning * into s;
    update public.duell_fragen set gespielt = gespielt + 1, richtig_n = richtig_n + v_ok::int where id = n.frage_id;
    if v_ok then
      update public.duelle set punkte_a = punkte_a + (spieler_a = v_uid)::int, punkte_b = punkte_b + coalesce(spieler_b = v_uid, false)::int
       where id = p_duell;
    end if;
    -- kod netočnog: koji je točan odgovor pitanja (kratko, na jeziku igrača)
    if not n.richtig then
      select coalesce(t.text, q.text) into v_richtige
        from public.duell_optionen o join public.duell_fragen f on f.id = o.frage_id
        left join public.duell_texte t on t.code = o.code and t.sprache = v_sp
        left join public.duell_texte q on q.code = o.code and q.sprache = f.sprache
       where o.frage_id = n.frage_id and o.richtig limit 1;
    end if;
    v_erg := jsonb_build_object('richtig', v_ok, 'aussage_richtig', n.richtig, 'richtige', v_richtige);
    v_rest := (k->>'sekunden')::int - extract(epoch from (now() - s.start)) - (k->>'strafe_s')::int * s.fehler_n;
  end if;

  if v_rest <= 0 or s.pos > v_max then
    perform public.weiche_ende(p_duell, v_uid);
    select * into s from public.weiche_spiel where duell_id = p_duell and user_id = v_uid;
    return jsonb_build_object('ende', true, 'letzte', v_erg, 'richtig_n', s.richtig_n, 'fehler_n', s.fehler_n,
                              'duell', public.duell_detail(p_duell));
  end if;

  select * into n from public.weiche_niz where duell_id = p_duell and pos = s.pos;
  if p_antwort is not null or s.pos = 1 then
    update public.weiche_spiel set gezeigt = now() where duell_id = p_duell and user_id = v_uid;
  end if;
  insert into public.duell_gesehen (user_id, frage_id) values (v_uid, n.frage_id)
    on conflict (user_id, frage_id) do update set am = now();
  return jsonb_build_object(
    'ende', false, 'letzte', v_erg,
    'pos', s.pos, 'bereich', n.bereich,
    'frage', (select coalesce(t.text, q.text) from public.duell_fragen f
                left join public.duell_texte t on t.code = f.id and t.sprache = v_sp
                left join public.duell_texte q on q.code = f.id and q.sprache = f.sprache
               where f.id = n.frage_id),
    'antwort', (select coalesce(t.text, q.text) from public.duell_optionen o join public.duell_fragen f on f.id = o.frage_id
                  left join public.duell_texte t on t.code = o.code and t.sprache = v_sp
                  left join public.duell_texte q on q.code = o.code and q.sprache = f.sprache
                 where o.code = n.opcija),
    'sekunden', greatest(0, round(v_rest, 1)), 'strafe_s', (k->>'strafe_s')::int,
    'richtig_n', s.richtig_n, 'fehler_n', s.fehler_n);
end;
$function$

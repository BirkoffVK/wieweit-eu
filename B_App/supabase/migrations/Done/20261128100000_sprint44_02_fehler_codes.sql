-- Sprint 44-02 (odluka Kresimira 28. 11. 2026, O4): poruke iz baze kao KODOVI umjesto njemačkog teksta.
-- Oblik koda: 'područje:kod' (kao fs:/gruppe:/bp: od 37-04); vrijednosti u DETAIL kao JSON ({"n": …}).
-- Igra prevodi kod preko db.<područje>_<kod> u web/texte/<jezik>.json (lib/server.ts → dbText).
-- Funkcije su prepisane iz zadnje migracije u kojoj su definirane – mijenjaju se SAMO raise poruke
-- (i tekst 'fehler' u einladung_info); sve ostalo je doslovna kopija. Interne poruke (admin, cron, provjere) ostaju.
-- Izvori (zadnja definicija):
--   abzeichen_setzen: 20261127130000_sprint37_07b_andenken_zaehlen.sql
--   duell_ablehnen: 20261123120000_sprint19c_duell_ganz.sql
--   duell_annehmen: 20261123120000_sprint19c_duell_ganz.sql
--   duell_antwort_intern: 20261124150000_sprint30_duell_v2.sql
--   duell_antworten: 20261123100000_sprint19b_duell.sql
--   duell_detail: 20261124150000_sprint30_duell_v2.sql
--   duell_einladbare_ligen: 20261123140000_sprint19c_duell_danach.sql
--   duell_frage: 20261123120000_sprint19c_duell_ganz.sql
--   duell_grenze_pruefen: 20261123100000_sprint19b_duell.sql
--   duell_herausfordern: 20261125160000_sprint37_03_spieler_karte.sql
--   duell_liga_einladen: 20261123140000_sprint19c_duell_danach.sql
--   duell_link_annehmen: 20261124130000_sprint28_duell_link.sql
--   duell_link_erstellen: 20261124130000_sprint28_duell_link.sql
--   duell_offen_erstellen: 20261123100000_sprint19b_duell.sql
--   duell_revanche: 20261123140000_sprint19c_duell_danach.sql
--   duell_runde_vorbereiten: 20261124150000_sprint30_duell_v2.sql
--   duell_runde_waehlen: 20261123100000_sprint19b_duell.sql
--   duell_uid: 20261123110000_sprint19c_duell_gaeste.sql
--   kandidat_waehlen: 20261119100000_sprint04a_kandidat.sql
--   liga_beitreten: 20261120240000_sprint13_ligen.sql
--   liga_einladung_antworten: 20261123140000_sprint19c_duell_danach.sql
--   liga_erstellen: 20261120240000_sprint13_ligen.sql
--   liga_monat: 20261123160000_sprint20_bahnpunkte_erfolge.sql
--   liga_tabelle: 20261125180000_sprint37_02_liga_regio.sql
--   liga_verwalten: 20261120240000_sprint13_ligen.sql
--   einladung_info: 20261120240000_sprint13_ligen.sql
--   probe_starten: 20261126100000_sprint37_05_gruppen_fahrscheine.sql
--   spieler_blockieren: 20261122200000_sprint18_freundesligen.sql

create or replace function public.abzeichen_setzen(p_liste text[])
returns text[]
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v text[];
begin
  if v_uid is null then raise exception 'Nicht angemeldet' using errcode = 'P0001'; end if;
  select coalesce(array_agg(x order by o), '{}') into v from (
    select distinct on (x) x, o from unnest(coalesce(p_liste, '{}')) with ordinality t(x, o) order by x, o) u
   where exists (select 1 from public.erfolg_stufen_erreicht ee
                  where ee.user_id = v_uid and ee.familie = split_part(x, '@', 1) and ee.spiel = split_part(x, '@', 2)
                    and exists (select 1 from public.erfolg_familien f where f.id = ee.familie and f.sammlung is null and f.aktiv));
  if cardinality(v) > 3 then raise exception 'abzeichen:hoechstens' using errcode = 'P0001'; end if;
  update public.profiles set abzeichen = v where id = v_uid;
  return v;
end;
$$;

create or replace function public.duell_ablehnen(p_duell uuid)
returns void
language plpgsql security definer set search_path = public
as $$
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
$$;

create or replace function public.duell_annehmen(p_duell uuid)
returns jsonb
language plpgsql security definer set search_path = public
as $$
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
$$;

create or replace function public.duell_antwort_intern(p_duell uuid, p_uid uuid, p_nr integer, p_pos integer, p_antwort integer)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  d public.duelle;
  r public.duell_runden;
  a public.duell_antworten;
  f public.duell_fragen;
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
  v_ms := (extract(epoch from (now() - a.gezeigt_um)) * 1000)::int;
  v_spaet := coalesce((k->>'zeitlimit')::boolean, false)
             and v_ms > ((k->>'sekunden')::int + (k->>'toleranz_s')::int) * 1000;
  if v_spaet or v_ant is null or v_ant not between 0 and 3 then v_ant := null; end if;
  -- prikazani indeks → izvorni indeks pitanja
  if v_ant is not null then
    v_orig := (r.mischung -> (p_pos - 1) ->> v_ant)::int;
    v_richtig := coalesce((f.antworten -> v_orig ->> 'richtig')::boolean, false);
  else
    v_richtig := false;
  end if;
  select i - 1 into v_richtige from generate_series(1, 4) i
   where coalesce((f.antworten -> ((r.mischung -> (p_pos - 1) ->> (i - 1))::int) ->> 'richtig')::boolean, false);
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
    'erklaerungen', (select jsonb_agg(f.antworten -> ((r.mischung -> (p_pos - 1) ->> (i - 1))::int) ->> 'erklaerung' order by i)
                       from generate_series(1, 4) i));
end;
$$;

create or replace function public.duell_antworten(p_duell uuid, p_runde integer, p_pos integer, p_antwort integer)
returns jsonb
language plpgsql security definer set search_path = public
as $$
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
$$;

create or replace function public.duell_detail(p_duell uuid)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  k jsonb := public.duell_konst();
  d public.duelle;
  v_gegner uuid;
  v_ich_a boolean;
begin
  perform public.duell_ablauf();
  select * into d from public.duelle where id = p_duell;
  if d.id is null or v_uid not in (d.spieler_a, coalesce(d.spieler_b, d.spieler_a)) then
    raise exception 'duell:gibt_es_nicht' using errcode = 'P0001';
  end if;
  v_ich_a := d.spieler_a = v_uid;
  v_gegner := public.duell_gegner(d, v_uid);
  -- Sprint 30: prisutnost (zaslon duela osvježava se svakih nekoliko sekundi)
  if v_ich_a then update public.duelle set da_a = now() where id = d.id;
  else update public.duelle set da_b = now() where id = d.id; end if;
  -- igrač je otišao usred duela po rundama (odluka Kresimira 24. 11. 2026) → način „kad stigne“ (24 h);
  -- izazivač A može odmah nastaviti svoje runde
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
    'liga', (select name from public.ligen where id = d.liga_id),
    'ich', jsonb_build_object('name', public.anzeige_name(v_uid),
            'rating', coalesce((select rating from public.duell_wertung where user_id = v_uid), (k->>'elo_start')::int)),
    'gegner', case when v_gegner is null then null else jsonb_build_object('user', v_gegner, 'name', public.anzeige_name(v_gegner),
            'rating', coalesce((select rating from public.duell_wertung where user_id = v_gegner), (k->>'elo_start')::int)) end,
    'ich_eroeffne_runde_1', v_ich_a,
    'schritt', public.duell_schritt(d, v_uid),
    'frist', d.frist, 'angebot_bis', d.angebot_bis,
    'punkte_ich', case when v_ich_a then d.punkte_a else d.punkte_b end,
    -- 23. 11. 2026: protivnikovi bodovi i odgovori tek kad su oba gotova (duel završen)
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
                   'frage', f.frage, 'typ', f.typ,
                   'antworten', (select jsonb_agg(jsonb_build_object(
                                   'text', f.antworten -> ((r.mischung -> (p.pos - 1) ->> (i - 1))::int) ->> 'text',
                                   'richtig', coalesce((f.antworten -> ((r.mischung -> (p.pos - 1) ->> (i - 1))::int) ->> 'richtig')::boolean, false),
                                   'erklaerung', f.antworten -> ((r.mischung -> (p.pos - 1) ->> (i - 1))::int) ->> 'erklaerung') order by i)
                                 from generate_series(1, 4) i),
                   'meine', (select x.antwort from public.duell_antworten x
                              where x.duell_id = d.id and x.runde = r.nr and x.pos = p.pos and x.user_id = v_uid),
                   'gegner', (select x.antwort from public.duell_antworten x
                               where x.duell_id = d.id and x.runde = r.nr and x.pos = p.pos and x.user_id = v_gegner
                                 and x.beantwortet_um is not null and d.status = 'beendet')
                 ) order by p.pos)
            from generate_series(1, 3) p(pos) join public.duell_fragen f on f.id = r.fragen[p.pos]
        ) else null end
      ) order by r.nr)
      from public.duell_runden r where r.duell_id = d.id and r.bereich is not null
    ), '[]'::jsonb));
end;
$$;

create or replace function public.duell_einladbare_ligen(p_duell uuid)
returns jsonb
language plpgsql security definer set search_path = public
as $$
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
$$;

create or replace function public.duell_frage(p_duell uuid)
returns jsonb
language plpgsql security definer set search_path = public
as $$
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
  return jsonb_build_object(
    'schritt', v_s,
    'runde', v_nr, 'pos', v_pos, 'bereich', r.bereich,
    'frage', f.frage, 'typ', f.typ, 'schwierigkeit', f.schwierigkeit,
    'antworten', (select jsonb_agg(f.antworten -> ((r.mischung -> (v_pos - 1) ->> (i - 1))::int) ->> 'text' order by i)
                    from generate_series(1, 4) i),
    'sekunden', case when v_rest is null then null else greatest(0, round(v_rest, 1)) end);   -- null = bez ograničenja
end;
$$;

create or replace function public.duell_grenze_pruefen(p_user uuid, p_ohne uuid default null)
returns void
language plpgsql stable security definer set search_path = public
as $$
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
$$;

create or replace function public.duell_herausfordern(p_user uuid)
returns uuid
language plpgsql security definer set search_path = public
as $$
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
$$;

create or replace function public.duell_liga_einladen(p_duell uuid, p_liga uuid)
returns void
language plpgsql security definer set search_path = public
as $$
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
$$;

create or replace function public.duell_link_annehmen(p_code text)
returns uuid
language plpgsql security definer set search_path = public
as $$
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
$$;

create or replace function public.duell_link_erstellen()
returns jsonb
language plpgsql security definer set search_path = public
as $$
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
$$;

create or replace function public.duell_offen_erstellen()
returns uuid
language plpgsql security definer set search_path = public
as $$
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
$$;

create or replace function public.duell_revanche(p_duell uuid)
returns uuid
language plpgsql security definer set search_path = public
as $$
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
$$;

create or replace function public.duell_runde_vorbereiten(p_duell uuid, p_nr integer)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  v_angebot text[] := '{}';
  v_schon_angeboten text[];
  v_schon_gewaehlt text[];
  v_ausschluss text[];
  v_b text;
  v_stufe integer;
  v_runde integer;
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
        select t from (select distinct coalesce(f.thema, f.bereich) t from public.duell_fragen f where f.aktiv) x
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
$$;

create or replace function public.duell_runde_waehlen(p_duell uuid, p_bereich text)
returns jsonb
language plpgsql security definer set search_path = public
as $$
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
$$;

create or replace function public.duell_uid()
returns uuid
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
begin
  if v_uid is null
     or (not coalesce((public.duell_konst()->>'gaeste')::boolean, false) and not public.ist_angemeldet(v_uid)) then
    raise exception 'duell:konto' using errcode = 'P0001';
  end if;
  return v_uid;
end;
$$;

create or replace function public.kandidat_waehlen(p_owner uuid, p_journey uuid, p_direction text, p_position smallint, p_nr smallint)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_j public.journeys;
  v_date date;
  v_a public.journey_answers;
  v_dir public.direction;
  v_review bigint;
  v_status public.review_status;
begin
  if p_direction not in ('hin', 'rueck') then raise exception 'Unbekannte Richtung'; end if;
  v_dir := p_direction::public.direction;

  select j.* into v_j from public.journeys j where j.id = p_journey for update;
  if not found or v_j.owner_id <> p_owner then raise exception 'Fahrt nicht gefunden'; end if;
  if v_j.superseded_at is not null then raise exception 'Nur für die offizielle Fahrt'; end if;
  select o.game_date into v_date from public.daily_offers o where o.id = v_j.daily_offer_id;
  if v_date <> public.game_today() then raise exception 'kandidat:zu_spaet'; end if;

  select * into v_a from public.journey_answers
   where journey_id = p_journey and direction = v_dir and position = p_position
   for update;
  if not found then raise exception 'Frage nicht gefunden'; end if;
  if v_a.candidate_no is not null then raise exception 'kandidat:schon'; end if;
  if coalesce(jsonb_array_length(v_a.kandidat_upisi), 0) = 0 then raise exception 'kandidat:nichts'; end if;
  if not exists (select 1 from jsonb_array_elements(v_a.kandidat_upisi) e where (e ->> 'nr')::smallint = p_nr) then
    raise exception 'Antwort nicht gefunden';
  end if;

  update public.journey_answers set
    candidate_no = p_nr,
    candidate_auto = false,
    candidate_at = now()
  where journey_id = p_journey and direction = v_dir and position = p_position;

  v_review := public.kandidat_eintragen(p_journey, v_dir, p_position);
  select status into v_status from public.answer_reviews where id = v_review;

  insert into public.journey_events (journey_id, owner_id, event, data)
  values (p_journey, p_owner, 'kandidat',
          jsonb_build_object('direction', p_direction, 'position', p_position, 'nr', p_nr, 'review', v_review));

  return jsonb_build_object('review', v_review, 'status', v_status);
end;
$$;

create or replace function public.liga_beitreten(p_code text)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_info jsonb := public.einladung_info(p_code);
  v_liga uuid;
  v_g jsonb;
begin
  if v_info ? 'fehler' then raise exception '%', v_info->>'fehler' using errcode = 'P0001'; end if;
  if v_info->>'art' <> 'liga' then raise exception 'liga:keine_einladung' using errcode = 'P0001'; end if;
  v_liga := (v_info->>'liga_id')::uuid;
  if (v_info->>'schon_dabei')::boolean then return jsonb_build_object('liga_id', v_liga, 'neu', false); end if;
  v_g := public.liga_grenzen(v_uid);
  -- zaključati ligu dok se broje članovi (dva istodobna ulaska ne smiju prijeći 100)
  perform 1 from public.ligen where id = v_liga for update;
  if (select count(*) from public.liga_mitglieder where liga_id = v_liga) >= (v_g->>'mitglieder_pro_liga')::int then
    raise exception 'liga:voll' using errcode = 'P0001', detail = json_build_object('n', v_g->>'mitglieder_pro_liga')::text;
  end if;
  if (select count(*) from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id
      where m.user_id = v_uid and l.archiviert_at is null) >= (v_g->>'mitglied')::int then
    raise exception '%', case when (v_g->>'premium')::boolean
      then 'liga:mitglied_max'
      else 'liga:mitglied_ohne_abo' end
      using errcode = 'P0001', detail = json_build_object('n', v_g->>'mitglied')::text;
  end if;
  insert into public.liga_mitglieder (liga_id, user_id) values (v_liga, v_uid) on conflict do nothing;
  update public.einladungen set genutzt = genutzt + 1 where code = v_info->>'code';
  return jsonb_build_object('liga_id', v_liga, 'neu', true);
end;
$$;

create or replace function public.liga_einladung_antworten(p_id uuid, p_ja boolean)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  e public.liga_direkt_einladungen;
  v_code text;
begin
  select * into e from public.liga_direkt_einladungen where id = p_id and an = v_uid and status = 'offen' for update;
  if e.id is null then
    raise exception 'liga:einladung_weg' using errcode = 'P0001';
  end if;
  if not coalesce(p_ja, false) then
    update public.liga_direkt_einladungen set status = 'abgelehnt', beantwortet = now() where id = p_id;
    return jsonb_build_object('liga_id', null);
  end if;
  -- ulazak kao preko poveznice (granice članstva, puna liga …): aktivni kod lige
  select code into v_code from public.einladungen where liga_id = e.liga_id and art = 'liga' and aktiv limit 1;
  if v_code is null then
    raise exception 'liga:nimmt_niemanden' using errcode = 'P0001';
  end if;
  perform public.liga_beitreten(v_code);
  update public.liga_direkt_einladungen set status = 'angenommen', beantwortet = now() where id = p_id;
  return jsonb_build_object('liga_id', e.liga_id);
end;
$$;

create or replace function public.liga_erstellen(p_name text)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_g jsonb;
  v_id uuid;
  v_code text;
  v_name text := btrim(regexp_replace(coalesce(p_name, ''), '\s+', ' ', 'g'));
begin
  if not public.ist_angemeldet(v_uid) then
    raise exception 'liga:gruenden_konto' using errcode = 'P0001';
  end if;
  if char_length(v_name) < 3 or char_length(v_name) > 40 then
    raise exception 'liga:name_laenge' using errcode = 'P0001';
  end if;
  v_g := public.liga_grenzen(v_uid);
  if (select count(*) from public.ligen where besitzer = v_uid and archiviert_at is null) >= (v_g->>'erstellen')::int then
    raise exception '%', case when (v_g->>'premium')::boolean
      then 'liga:erstellen_max'
      else 'liga:erstellen_ohne_abo' end
      using errcode = 'P0001', detail = json_build_object('n', v_g->>'erstellen')::text;
  end if;
  if (select count(*) from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id
      where m.user_id = v_uid and l.archiviert_at is null) >= (v_g->>'mitglied')::int then
    raise exception 'liga:mitglied_max' using errcode = 'P0001', detail = json_build_object('n', v_g->>'mitglied')::text;
  end if;
  insert into public.ligen (name, besitzer) values (v_name, v_uid) returning id into v_id;
  insert into public.liga_mitglieder (liga_id, user_id, rolle) values (v_id, v_uid, 'besitzer');
  v_code := public.einladung_code();
  insert into public.einladungen (code, art, liga_id, erstellt_von) values (v_code, 'liga', v_id, v_uid);
  return jsonb_build_object('id', v_id, 'code', v_code);
end;
$$;

create or replace function public.liga_monat(p_liga uuid, p_monat date default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_von date := date_trunc('month', coalesce(p_monat, public.game_today()))::date;
  v_bis date := (date_trunc('month', coalesce(p_monat, public.game_today())) + interval '1 month')::date;
begin
  if not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'liga:kein_zugang' using errcode = 'P0001';
  end if;
  return jsonb_build_object(
    'monat', v_von,
    'zeilen', coalesce((
      select jsonb_agg(jsonb_build_object('user', z.user_id, 'name', public.anzeige_name(z.user_id), 'ich', z.user_id = v_uid,
                                          'punkte', z.p, 'stufe', public.fs_stufe(public.fs_summe(z.user_id)) - 'naechste')
                       order by z.p desc, lower(public.anzeige_name(z.user_id)))
        from (select m.user_id, coalesce((select sum(b.punkte) from public.punkte_buchungen b
                                            where b.user_id = m.user_id
                                              and (b.am at time zone 'Europe/Berlin')::date >= v_von
                                              and (b.am at time zone 'Europe/Berlin')::date < v_bis), 0)::int as p
                from public.liga_mitglieder m where m.liga_id = p_liga) z), '[]'::jsonb));
end;
$$;

create or replace function public.liga_tabelle(p_liga uuid, p_datum date default null, p_spiel text default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_heute date := public.game_today();
  v_datum date := coalesce(p_datum, public.game_today());
  l public.ligen;
  v_spiel text;
  v_spiele text[];
begin
  select * into l from public.ligen where id = p_liga and archiviert_at is null;
  if l.id is null or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'liga:kein_zugang' using errcode = 'P0001';
  end if;
  if v_datum > v_heute then raise exception 'liga:tag_zukunft' using errcode = 'P0001'; end if;
  if v_datum < v_heute - 1 and not public.recht(v_uid, 'premium') then
    raise exception 'liga:aeltere_abo' using errcode = 'P0001';
  end if;
  -- Sprint 37-02 (dopuna, odluka Kresimira 25. 11. 2026): uz Bundesligu i Regio lige otvorene taj dan (iste za sve igrače)
  v_spiele := array[l.basis_spiel] || case when l.basis_spiel = 'de' then public.regio_offen(v_datum) else '{}'::text[] end;
  v_spiel := coalesce(nullif(p_spiel, ''), l.basis_spiel);
  if not (v_spiel = any (v_spiele)) then
    raise exception 'liga_spiel_nicht_offen' using errcode = 'P0001';
  end if;
  return jsonb_build_object(
    'liga', jsonb_build_object('id', l.id, 'name', l.name, 'basis', l.basis_spiel),
    'spiel', v_spiel,
    'spiele', to_jsonb(v_spiele),
    'datum', v_datum,
    'heute', v_heute,
    'premium', public.recht(v_uid, 'premium'),
    'ich_besitzer', l.besitzer = v_uid,
    'zeilen', coalesce((
      select jsonb_agg(z order by (z->>'gefahren')::boolean desc, (z->>'radar')::boolean, (z->>'proz')::numeric desc nulls last,
                       (z->>'km2')::numeric desc nulls last, z->>'name')
      from (
        select jsonb_build_object(
          'user', m.user_id,
          'name', public.anzeige_name(m.user_id),
          'ich', m.user_id = v_uid,
          'besitzer', m.rolle = 'besitzer',
          'gast', not public.ist_angemeldet(m.user_id),
          'gefahren', j.id is not null,
          'radar', coalesce((j.hin_result->>'radar')::boolean, false),
          'proz', case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else (j.hin_result->>'proz')::numeric end,
          'km2', (j.hin_result->>'km2')::numeric,
          'km', (j.hin_result->>'km')::numeric,
          'station', j.hin_result->>'station',
          'von', j.origin,
          'nach', j.destination
        ) as z
        from public.liga_mitglieder m
        left join public.daily_offers o on o.country = v_spiel and o.game_date = v_datum
        left join public.journeys j on j.daily_offer_id = o.id and j.owner_id = m.user_id and j.superseded_at is null
        where m.liga_id = p_liga
      ) t
    ), '[]'::jsonb)
  );
end;
$$;

create or replace function public.liga_verwalten(p_liga uuid, p_aktion text, p_wert text default null)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_name text;
  v_code text;
begin
  if not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid and rolle = 'besitzer') then
    raise exception 'liga:nur_organisator' using errcode = 'P0001';
  end if;
  if p_aktion = 'umbenennen' then
    v_name := btrim(regexp_replace(coalesce(p_wert, ''), '\s+', ' ', 'g'));
    if char_length(v_name) < 3 or char_length(v_name) > 40 then
      raise exception 'liga:name_laenge' using errcode = 'P0001';
    end if;
    update public.ligen set name = v_name where id = p_liga;
    return jsonb_build_object('name', v_name);
  elsif p_aktion = 'link_neu' then
    update public.einladungen set aktiv = false where liga_id = p_liga and art = 'liga' and aktiv;
    v_code := public.einladung_code();
    insert into public.einladungen (code, art, liga_id, erstellt_von) values (v_code, 'liga', p_liga, v_uid);
    return jsonb_build_object('code', v_code);
  elsif p_aktion = 'entfernen' then
    if p_wert is null or p_wert::uuid = v_uid then
      raise exception 'liga:organisator_bleibt' using errcode = 'P0001';
    end if;
    delete from public.liga_mitglieder where liga_id = p_liga and user_id = p_wert::uuid;
    return jsonb_build_object('entfernt', p_wert);
  end if;
  raise exception 'Unbekannte Aktion' using errcode = 'P0001';
end;
$$;

create or replace function public.einladung_info(p_code text)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_code text := upper(btrim(coalesce(p_code, '')));
  e public.einladungen;
  l public.ligen;
begin
  if (select count(*) from public.einladung_fehlversuche where user_id = v_uid and zeit > now() - interval '1 hour') >= 20 then
    return jsonb_build_object('fehler', 'einladung:zu_viele');
  end if;
  select * into e from public.einladungen where code = v_code;
  if e.code is null or not e.aktiv or (e.gueltig_bis is not null and e.gueltig_bis < now())
     or (e.max_nutzungen is not null and e.genutzt >= e.max_nutzungen) then
    insert into public.einladung_fehlversuche (user_id) values (v_uid);
    return jsonb_build_object('fehler', 'einladung:unbekannt');
  end if;
  if e.art = 'liga' then
    select * into l from public.ligen where id = e.liga_id;
    if l.id is null or l.archiviert_at is not null then
      return jsonb_build_object('fehler', 'einladung:liga_weg');
    end if;
    return jsonb_build_object(
      'art', 'liga', 'code', e.code, 'liga_id', l.id, 'name', l.name,
      'von', public.anzeige_name(coalesce(e.erstellt_von, l.besitzer)),
      'mitglieder', (select count(*) from public.liga_mitglieder where liga_id = l.id),
      'voll', (select count(*) from public.liga_mitglieder where liga_id = l.id) >= (public.liga_grenzen(v_uid)->>'mitglieder_pro_liga')::int,
      'schon_dabei', exists (select 1 from public.liga_mitglieder where liga_id = l.id and user_id = v_uid)
    );
  end if;
  return jsonb_build_object('art', e.art, 'code', e.code);
end;
$$;

create or replace function public.probe_starten(p_regio text default null)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
begin
  if v_uid is null or not public.ist_angemeldet(v_uid) then
    raise exception 'probe:konto' using errcode = 'P0001';
  end if;
  if exists (select 1 from public.entitlements where user_id = v_uid and entitlement_key = 'probe') then
    raise exception 'probe:genutzt' using errcode = 'P0001';
  end if;
  if public.recht(v_uid, 'abo') then
    raise exception 'probe:abo' using errcode = 'P0001';
  end if;
  insert into public.entitlements (user_id, entitlement_key, status, starts_at, ends_at, source, note)
  values (v_uid, 'probe', 'active', now(), now() + make_interval(days => greatest(public.fs_wert('probe_tage'), 1)), 'promo',
          'Probe ' || greatest(public.fs_wert('probe_tage'), 1) || ' Tage');
  return public.mein_status();
exception when unique_violation then
  raise exception 'probe:genutzt' using errcode = 'P0001';
end;
$$;

create or replace function public.spieler_blockieren(p_user uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
begin
  if p_user is null or p_user = v_uid then
    raise exception 'spieler:selbst' using errcode = 'P0001';
  end if;
  if not exists (select 1 from public.profiles where id = p_user) then
    raise exception 'spieler:unbekannt' using errcode = 'P0001';
  end if;
  insert into public.blockiert (user_id, blockiert) values (v_uid, p_user) on conflict do nothing;
end;
$$;

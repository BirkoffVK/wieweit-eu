-- Wie weit? – Sprint 19c: duel „cijeli odjednom“, svatko svojim tempom (odluka Kresimira 23. 11. 2026).
--   - izazivač odmah igra cijeli duel (5 rundi × 3 pitanja) i sam bira područje svake runde; ne čeka protivnika
--   - protivnik dobiva izazov tek kad izazivač završi; prihvati → igra ista pitanja kad hoće i kojom brzinom hoće (24 h)
--   - nitko ne vidi tuđe odgovore ni bodove dok oba ne završe; tada oba vide rezultat (Elo kao prije)
--   - bez vremena po pitanju (prekidač duell_konst()->'zeitlimit' = false; 20 s kasnije, npr. kad su oba online)
--   - nasumični par i otvoreni duel: isto – izazivač (A) igra prvi cijeli duel, zatim B
-- Mijenja tok iz 19b (izmjena rundi, izbor područja naizmjence, 20 s). Postojeći aktivni (testni) dueli se prekidaju.
-- Pokretanje: SQL Editor → cijela datoteka → Run (nakon …110000_sprint19c_duell_gaeste.sql). Idempotentno.

-- stari tok: aktivni testni dueli prekinuti (nisu igrivi u novom toku)
update public.duelle set status = 'abgebrochen', am_zug = null, beendet = now()
 where status in ('angefragt', 'angebot', 'offen', 'laeuft')
   and not exists (select 1 from pg_proc where proname = 'duell_konst' and prosrc like '%zeitlimit%');
delete from public.duell_suche;

create or replace function public.duell_konst()
returns jsonb
language sql immutable
as $$
  select jsonb_build_object(
    'runden', 5, 'fragen_pro_runde', 3,
    'sekunden', 20, 'toleranz_s', 3,
    'zeitlimit', false,                                   -- odluka Kresimira 23. 11. 2026: svatko svojim tempom (20 s kasnije, kad su oba online)
    'frist_h', 24,
    'online_s', 15, 'bestaetigen_s', 30, 'warten_s', 60,
    'wiederholung_tage', 60,
    'gleichzeitig', 5, 'gleichzeitig_premium', 5,        -- pretplata: odluka u fazi pretplate
    'offen_max', 1,
    'gaeste', true,                                       -- odluka Kresimira 23. 11. 2026: dueli i za goste (prekidač)
    'elo_start', 1000, 'k_neu', 32, 'k', 16, 'k_grenze', 20,
    'stat_min', 50, 'stat_zu_leicht', 0.97, 'stat_zu_schwer', 0.05,
    'bereiche', jsonb_build_array('geografie', 'natur', 'essen', 'sport', 'kultur', 'wissenschaft', 'alltag', 'offen', 'regional')
  );
$$;
revoke all on function public.duell_konst() from public, anon;
grant execute on function public.duell_konst() to authenticated, service_role;

create or replace function public.duell_eroeffner(d public.duelle, p_nr integer)
returns uuid
language sql immutable
as $$ select d.spieler_a; $$;   -- 23. 11. 2026: izazivač bira sva područja
revoke all on function public.duell_eroeffner(public.duelle, integer) from public, anon, authenticated;

create or replace function public.duell_schritt(d public.duelle, p_uid uuid)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_nr integer;
  v_r public.duell_runden;
begin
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
    return jsonb_build_object('schritt', 'waehlen', 'runde', v_nr, 'angebot', to_jsonb(coalesce(v_r.angebot, '{}'::text[])));
  end if;
  return jsonb_build_object('schritt', 'frage', 'runde', v_nr, 'pos', public.duell_anzahl(d.id, v_nr, p_uid) + 1,
                            'bereich', v_r.bereich);
end;
$$;
revoke all on function public.duell_schritt(public.duelle, uuid) from public, anon, authenticated;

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
    raise exception 'Gegen dich selbst kannst du nicht spielen.' using errcode = 'P0001';
  end if;
  select m1.liga_id into v_liga
    from public.liga_mitglieder m1
    join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id and m2.user_id = p_user
    join public.ligen l on l.id = m1.liga_id and l.archiviert_at is null
   where m1.user_id = v_uid
   order by l.name limit 1;
  if v_liga is null then
    raise exception 'Herausfordern kannst du nur Mitspieler aus deinen Freundesligen.' using errcode = 'P0001';
  end if;
  if public.duell_blockiert(v_uid, p_user) then
    raise exception 'Mit diesem Fahrgast ist kein Duell möglich.' using errcode = 'P0001';
  end if;
  if not coalesce((public.duell_konst()->>'gaeste')::boolean, false) and not public.ist_angemeldet(p_user) then
    raise exception 'Dieser Mitspieler hat noch kein Konto – Duelle gibt es nur mit Konto.' using errcode = 'P0001';
  end if;
  if exists (select 1 from public.duelle
              where status in ('angefragt', 'angebot', 'laeuft')
                and least(spieler_a, spieler_b) = least(v_uid, p_user) and greatest(spieler_a, spieler_b) = greatest(v_uid, p_user)) then
    raise exception 'Mit diesem Mitspieler läuft schon ein Duell.' using errcode = 'P0001';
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
revoke all on function public.duell_herausfordern(uuid) from public, anon;
grant execute on function public.duell_herausfordern(uuid) to authenticated;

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
    raise exception 'Diese Herausforderung gibt es nicht mehr.' using errcode = 'P0001';
  end if;
  perform public.duell_grenze_pruefen(v_uid, p_duell);
  -- izazivač je već odigrao; prihvaćanjem protivnik igra iste pitanje svojim tempom (24 h)
  update public.duelle set status = 'laeuft', am_zug = spieler_b,
         frist = now() + make_interval(hours => (public.duell_konst()->>'frist_h')::int)
   where id = p_duell;
  return public.duell_detail(p_duell);
end;
$$;
revoke all on function public.duell_annehmen(uuid) from public, anon;
grant execute on function public.duell_annehmen(uuid) to authenticated;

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
    raise exception 'Diese Herausforderung gibt es nicht mehr.' using errcode = 'P0001';
  end if;
end;
$$;
revoke all on function public.duell_ablehnen(uuid) from public, anon;
grant execute on function public.duell_ablehnen(uuid) to authenticated;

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
    raise exception 'Diese Frage ist schon beantwortet.' using errcode = 'P0001';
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
    if p_nr < 5 then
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
revoke all on function public.duell_antwort_intern(uuid, uuid, integer, integer, integer) from public, anon, authenticated;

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
      raise exception 'Dieses Duell gibt es nicht.' using errcode = 'P0001';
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
revoke all on function public.duell_frage(uuid) from public, anon;
grant execute on function public.duell_frage(uuid) to authenticated;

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
    raise exception 'Dieses Duell gibt es nicht.' using errcode = 'P0001';
  end if;
  v_ich_a := d.spieler_a = v_uid;
  v_gegner := public.duell_gegner(d, v_uid);
  return jsonb_build_object(
    'id', d.id, 'art', d.art, 'status', d.status,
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
revoke all on function public.duell_detail(uuid) from public, anon;
grant execute on function public.duell_detail(uuid) to authenticated;

create or replace function public.meine_duelle()
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  k jsonb := public.duell_konst();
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
                      or (x.status in ('beendet', 'abgelaufen', 'abgelehnt', 'zurueckgezogen') and x.beendet > now() - interval '30 days'))
               order by coalesce(x.beendet, x.erstellt) desc limit 60) d
    ), '[]'::jsonb));
end;
$$;
revoke all on function public.meine_duelle() from public, anon;
grant execute on function public.meine_duelle() to authenticated;

-- rokovi: redak traženja čiji je par već odigran se briše (inače bi igrač ponovno bio „online“ za uparivanje)
create or replace function public.duell_ablauf()
returns integer
language plpgsql security definer set search_path = public
as $$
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
$$;
revoke all on function public.duell_ablauf() from public, anon, authenticated;
grant execute on function public.duell_ablauf() to service_role;

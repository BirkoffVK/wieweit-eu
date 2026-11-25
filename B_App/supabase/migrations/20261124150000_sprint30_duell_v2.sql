-- Sprint 30 – Duell V2 (odluke Kresimira 23. i 24. 11. 2026, A_Doku/AC_Sprint/30_Sprint_Duell_V2.md):
--   · teme duela = 24 grupe Kataloga (duell_fragen.thema = „01“…„24“); jednom ponuđena tema se u duelu više ne nudi
--     (blaže pravilo kad tema nema dovoljno: odigrana se ne nudi); Regio bez „regional“ (importer šalje temu i za Regio)
--   · oba online (nasumični par) → po rundama (modus 'runden'); igrač ode (> 60 s) → „kad stigne“ (modus 'ganz', 24 h)
--   · I3: tko je upravo kliknuo ne potvrđuje; partner samo ako čeka > 20 s
--   · I8: brojka „dran“ bez vlastitog duela koji igrač upravo igra
-- Funkcije su kopije iz 19b / 19c / 28 s označenim izmjenama. Pokretanje: SQL Editor → Run (nakon …140000_sprint29_gast_name.sql).

alter table public.duell_fragen add column if not exists thema text;
create index if not exists duell_fragen_thema_idx on public.duell_fragen (thema) where aktiv;
alter table public.duelle add column if not exists modus text not null default 'ganz';
alter table public.duelle drop constraint if exists duelle_modus_check;
alter table public.duelle add constraint duelle_modus_check check (modus in ('ganz', 'runden'));
alter table public.duelle add column if not exists da_a timestamptz;
alter table public.duelle add column if not exists da_b timestamptz;

create or replace function public.duell_fragen_laden(p_fragen jsonb, p_alle boolean default true)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  q jsonb;
  n_neu integer := 0;
  n_alt integer := 0;
  n_aus integer := 0;
  v_ids text[] := '{}';
  v_neu boolean;
begin
  for q in select * from jsonb_array_elements(p_fragen) loop
    if (select count(*) from jsonb_array_elements(q->'antworten') a where (a->>'richtig')::boolean) <> 1 then
      raise exception 'Pitanje % nema točno jedan točan odgovor.', q->>'id';
    end if;
    insert into public.duell_fragen (id, liga, paket, typ, frage, bereich, thema, schwierigkeit, antworten, quelle, test, aktiv, geladen)
    values (q->>'id', q->>'liga', q->>'paket', q->>'typ', q->>'frage', q->>'bereich', nullif(q->>'thema', ''), nullif(q->>'schwierigkeit', ''),
            q->'antworten', q->>'quelle', coalesce((q->>'test')::boolean, false), true, now())
    on conflict (id) do update set
      liga = excluded.liga, paket = excluded.paket, typ = excluded.typ, frage = excluded.frage, bereich = excluded.bereich, thema = excluded.thema,
      schwierigkeit = excluded.schwierigkeit, antworten = excluded.antworten, quelle = excluded.quelle, test = excluded.test,
      aktiv = true, geladen = now()
    returning (xmax = 0) into v_neu;
    if v_neu then n_neu := n_neu + 1; else n_alt := n_alt + 1; end if;
  end loop;
  select coalesce(array_agg(x->>'id'), '{}') into v_ids from jsonb_array_elements(p_fragen) x;
  if p_alle then
    update public.duell_fragen set aktiv = false where aktiv and not (id = any (v_ids));
    get diagnostics n_aus = row_count;
  end if;
  return jsonb_build_object('neu', n_neu, 'aktualisiert', n_alt, 'deaktiviert', n_aus,
    'aktiv_pro_bereich', (select jsonb_object_agg(t, n) from (
       select coalesce(thema, bereich) t, count(*) n from public.duell_fragen where aktiv group by 1) x));
end;
$$;
revoke all on function public.duell_fragen_laden(jsonb, boolean) from public, anon, authenticated;
grant execute on function public.duell_fragen_laden(jsonb, boolean) to service_role;

create or replace function public.duell_frei(p_duell uuid, p_bereich text, p_stufe integer)
returns setof text
language sql stable security definer set search_path = public
as $$
  with d as (select * from public.duelle where id = p_duell),
       k as (select public.duell_konst() as c),
       schon as (select unnest(r.fragen) as id from public.duell_runden r where r.duell_id = p_duell and r.fragen is not null)
  select f.id
    from public.duell_fragen f, d, k
   where f.aktiv and coalesce(f.thema, f.bereich) = p_bereich   -- Sprint 30: tema = grupa Kataloga (01–24)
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
$$;
revoke all on function public.duell_frei(uuid, text, integer) from public, anon, authenticated;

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
    raise exception 'Gerade gibt es zu wenige Duell-Fragen. Bitte versuche es später noch einmal.' using errcode = 'P0001';
  end if;
  insert into public.duell_runden (duell_id, nr, angebot) values (p_duell, p_nr, v_angebot) on conflict do nothing;
end;
$$;
revoke all on function public.duell_runde_vorbereiten(uuid, integer) from public, anon, authenticated;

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
revoke all on function public.duell_antwort_intern(uuid, uuid, integer, integer, integer) from public, anon, authenticated;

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
revoke all on function public.duell_detail(uuid) from public, anon;
grant execute on function public.duell_detail(uuid) to authenticated;

create or replace function public.duell_bestaetigen(p_duell uuid, p_ja boolean)
returns jsonb
language plpgsql security definer set search_path = public
as $$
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
$$;
revoke all on function public.duell_bestaetigen(uuid, boolean) from public, anon;
grant execute on function public.duell_bestaetigen(uuid, boolean) to authenticated;

create or replace function public.duell_suchen()
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  k jsonb := public.duell_konst();
  s public.duell_suche;
  d public.duelle;
  v_rating integer;
  v_partner uuid;
  v_id uuid;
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
      insert into public.duelle (art, spieler_a, spieler_b, status, am_zug, modus, bestaetigt_a, bestaetigt_b, frist)
      values ('zufall', v_partner, v_uid, 'laeuft', v_partner, 'runden', true, true,
              now() + make_interval(hours => (k->>'frist_h')::int))
      returning id into v_id;
      perform public.duell_runde_vorbereiten(v_id, 1);
      update public.duell_suche set angebot = v_id where user_id = v_partner;   -- partnerov ekran pročita „start“
      delete from public.duell_suche where user_id = v_uid;
      return jsonb_build_object('status', 'start', 'duell', v_id);
    end if;
    insert into public.duelle (art, spieler_a, spieler_b, status, angebot_bis, bestaetigt_b)
    values ('zufall', v_partner, v_uid, 'angebot', now() + make_interval(secs => (k->>'bestaetigen_s')::int), true)
    returning id into v_id;
    update public.duell_suche set angebot = v_id where user_id in (v_uid, v_partner);
    return public.duell_suchen();
  end if;

  return jsonb_build_object('status', 'warten',
    'sekunden', floor(extract(epoch from (now() - s.seit)))::int,
    'offen_moeglich', now() - s.seit >= make_interval(secs => (k->>'warten_s')::int));
end;
$$;
revoke all on function public.duell_suchen() from public, anon;
grant execute on function public.duell_suchen() to authenticated;

create or replace function public.duell_dran()
returns integer
language sql stable security definer set search_path = public
as $$
  select case when (select auth.uid()) is null
                 or (not coalesce((public.duell_konst()->>'gaeste')::boolean, false) and not public.ist_angemeldet((select auth.uid())))
              then 0 else (
    select count(*)::integer from public.duelle d
     where (d.spieler_a = (select auth.uid()) or d.spieler_b = (select auth.uid()))
       and d.status in ('angefragt', 'laeuft', 'offen') and d.am_zug = (select auth.uid())
       and (d.frist is null or d.frist > now())
       -- Sprint 30 (I8): brojka = netko čeka na tebe, ne duel koji sam upravo igraš kao izazivač
       and not (d.spieler_a = (select auth.uid()) and d.modus = 'ganz' and d.status in ('laeuft', 'offen'))) end;
$$;
revoke all on function public.duell_dran() from public, anon;
grant execute on function public.duell_dran() to authenticated;

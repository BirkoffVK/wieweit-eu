-- Sprint 63-02 (odluke Kresimira 4. 12. 2026): igra za duel čita jedinstveni šifarski sustav – pitanje i odgovori po šifri,
-- tekst na JEZIKU IGRE (duell_texte). Isto pitanje radi u svakom jeziku za koji postoji tekst.
--   spiel_sprache(igra)           – jezik igre (de-DE → de), za Regio/izvedenu igru jezik glavne igre
--   duell_inhalt(šifra, jezik)    – pitanje u obliku koji funkcije duela već koriste: { frage, antworten: [{text, richtig, erklaerung}] po rednom broju }
--                                   (nema teksta na jeziku → tekst izvornog jezika; izbor pitanja po jeziku dolazi s prvim prijevodima)
--   duell_frage, duell_antwort_intern, duell_detail, gruppe_frage, gruppe_antwort_intern, gruppe_detail
--                                 – doslovne kopije zadnjih verzija (izvor naveden); promijenjeno samo čitanje teksta (f.frage / f.antworten → duell_inhalt)
--   testdaten_duell_fragen, duell_master_laden – bez starih stupaca
-- Na kraju otpadaju stari stupci duell_fragen.frage / antworten i stare funkcije učitavanja (duell_fragen_laden, duell_fragen_deaktivieren).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run.

create or replace function public.spiel_sprache(p_spiel text)
returns text
language sql stable security definer set search_path = ''
as $$
  select coalesce((select left(s.sprache, 2) from public.spiele s where s.id = public.spiel_haupt(coalesce(p_spiel, public.standard_spiel()))), 'de');
$$;

create or replace function public.duell_inhalt(p_id text, p_sprache text)
returns jsonb
language sql stable security definer set search_path = ''
as $$
  select jsonb_build_object(
    'frage', coalesce((select t.text from public.duell_texte t where t.code = f.id and t.sprache = p_sprache),
                      (select t.text from public.duell_texte t where t.code = f.id and t.sprache = f.sprache)),
    'antworten', (select jsonb_agg(jsonb_build_object(
                           'text', coalesce(t.text, q.text), 'richtig', o.richtig, 'erklaerung', coalesce(t.erklaerung, q.erklaerung))
                         order by o.nr)
                    from public.duell_optionen o
                    left join public.duell_texte t on t.code = o.code and t.sprache = p_sprache
                    left join public.duell_texte q on q.code = o.code and q.sprache = f.sprache
                   where o.frage_id = f.id))
    from public.duell_fragen f where f.id = p_id;
$$;
revoke all on function public.duell_inhalt(text, text) from public, anon, authenticated;
revoke all on function public.spiel_sprache(text) from public, anon, authenticated;
grant execute on function public.duell_inhalt(text, text) to service_role;
grant execute on function public.spiel_sprache(text) to service_role;

-- ===== duell_frage (izvor: 20261128100000_sprint44_02_fehler_codes.sql)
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
  fx := public.duell_inhalt(f.id, public.spiel_sprache(d.spiel));
  return jsonb_build_object(
    'schritt', v_s,
    'runde', v_nr, 'pos', v_pos, 'bereich', r.bereich,
    'frage', fx ->> 'frage', 'typ', f.typ, 'schwierigkeit', f.schwierigkeit,
    'antworten', (select jsonb_agg(fx -> 'antworten' -> ((r.mischung -> (v_pos - 1) ->> (i - 1))::int) ->> 'text' order by i)
                    from generate_series(1, 4) i),
    'sekunden', case when v_rest is null then null else greatest(0, round(v_rest, 1)) end);   -- null = bez ograničenja
end;
$$;


-- ===== duell_antwort_intern (izvor: 20261128100000_sprint44_02_fehler_codes.sql)
create or replace function public.duell_antwort_intern(p_duell uuid, p_uid uuid, p_nr integer, p_pos integer, p_antwort integer)
returns jsonb
language plpgsql security definer set search_path = public
as $$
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
  fx := public.duell_inhalt(f.id, public.spiel_sprache(d.spiel));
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
$$;


-- ===== duell_detail (izvor: 20261128100000_sprint44_02_fehler_codes.sql)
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
  v_sp text;             -- 63-02: jezik igre duela
begin
  perform public.duell_ablauf();
  select * into d from public.duelle where id = p_duell;
  if d.id is null or v_uid not in (d.spieler_a, coalesce(d.spieler_b, d.spieler_a)) then
    raise exception 'duell:gibt_es_nicht' using errcode = 'P0001';
  end if;
  v_ich_a := d.spieler_a = v_uid;
  v_sp := public.spiel_sprache(d.spiel);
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
$$;


-- ===== gruppe_frage (izvor: 20261126100000_sprint37_05_gruppen_fahrscheine.sql)
create or replace function public.gruppe_frage(p_gruppe uuid)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  k jsonb := public.duell_konst();
  v_zl boolean := coalesce((public.duell_konst()->>'zeitlimit')::boolean, false);
  g public.gruppen_duelle;
  t public.gruppen_teilnehmer;
  a public.gruppen_antworten;
  f public.duell_fragen;
  fx jsonb;              -- 63-02: pitanje na jeziku igre lige (duell_inhalt)
  v_pos integer;
  v_total integer;
  v_rest numeric;
begin
  perform public.gruppe_ablauf();
  select * into g from public.gruppen_duelle where id = p_gruppe;
  select * into t from public.gruppen_teilnehmer where gruppe_id = p_gruppe and user_id = v_uid;
  if g.id is null or t.user_id is null then raise exception 'gruppe:gibt_es_nicht' using errcode = 'P0001'; end if;
  if t.status = 'wartet' then raise exception 'gruppe:wartet' using errcode = 'P0001'; end if;
  if t.status in ('fertig', 'abgelehnt', 'abgelaufen') then
    return jsonb_build_object('fertig', true, 'gruppe', public.gruppe_detail(p_gruppe));
  end if;
  if t.status = 'offen' then
    update public.gruppen_teilnehmer set status = 'spielt' where gruppe_id = p_gruppe and user_id = v_uid;
  end if;
  v_total := cardinality(g.fragen);
  loop
    select count(*) + 1 into v_pos from public.gruppen_antworten
     where gruppe_id = p_gruppe and user_id = v_uid and beantwortet_um is not null;
    if v_pos > v_total then
      return jsonb_build_object('fertig', true, 'gruppe', public.gruppe_detail(p_gruppe));
    end if;
    select * into a from public.gruppen_antworten where gruppe_id = p_gruppe and user_id = v_uid and pos = v_pos;
    if a.gruppe_id is not null then
      if not v_zl then v_rest := null; exit; end if;
      v_rest := (k->>'sekunden')::int - extract(epoch from (now() - a.gezeigt_um));
      if v_rest > -(k->>'toleranz_s')::int then exit; end if;
      perform public.gruppe_antwort_intern(p_gruppe, v_uid, v_pos, null);   -- vrijeme isteklo (npr. zatvoren preglednik)
      continue;
    end if;
    insert into public.gruppen_antworten (gruppe_id, user_id, pos, frage_id) values (p_gruppe, v_uid, v_pos, g.fragen[v_pos]);
    insert into public.duell_gesehen (user_id, frage_id) values (v_uid, g.fragen[v_pos])
      on conflict (user_id, frage_id) do update set am = now();
    v_rest := case when v_zl then (k->>'sekunden')::int end;
    exit;
  end loop;
  select * into f from public.duell_fragen where id = g.fragen[v_pos];
  fx := public.duell_inhalt(f.id, public.spiel_sprache((select l.basis_spiel from public.ligen l where l.id = g.liga_id)));
  return jsonb_build_object(
    'fertig', false, 'pos', v_pos, 'total', v_total, 'thema', coalesce(f.thema, f.bereich),
    'frage', fx ->> 'frage', 'typ', f.typ,
    'antworten', (select jsonb_agg(fx -> 'antworten' -> ((g.mischung -> (v_pos - 1) ->> (i - 1))::int) ->> 'text' order by i)
                    from generate_series(1, 4) i),
    'sekunden', case when v_rest is null then null else greatest(0, round(v_rest, 1)) end);
end;
$$;


-- ===== gruppe_antwort_intern (izvor: 20261126100000_sprint37_05_gruppen_fahrscheine.sql)
create or replace function public.gruppe_antwort_intern(p_gruppe uuid, p_uid uuid, p_pos integer, p_antwort integer)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  g public.gruppen_duelle;
  t public.gruppen_teilnehmer;
  a public.gruppen_antworten;
  f public.duell_fragen;
  fx jsonb;              -- 63-02: pitanje na jeziku igre lige (duell_inhalt)
  k jsonb := public.duell_konst();
  v_ms integer;
  v_spaet boolean;
  v_ant integer := p_antwort;
  v_orig integer;
  v_richtig boolean;
  v_richtige integer;
  v_total integer;
  v_fertig boolean := false;
  v_frist timestamptz;
begin
  select * into g from public.gruppen_duelle where id = p_gruppe for update;
  select * into t from public.gruppen_teilnehmer where gruppe_id = p_gruppe and user_id = p_uid for update;
  select * into a from public.gruppen_antworten where gruppe_id = p_gruppe and user_id = p_uid and pos = p_pos for update;
  if a.gruppe_id is null or a.beantwortet_um is not null or t.status <> 'spielt' then
    raise exception 'gruppe:beantwortet' using errcode = 'P0001';
  end if;
  select * into f from public.duell_fragen where id = a.frage_id;
  fx := public.duell_inhalt(f.id, public.spiel_sprache((select l.basis_spiel from public.ligen l where l.id = g.liga_id)));
  v_ms := (extract(epoch from (now() - a.gezeigt_um)) * 1000)::int;
  v_spaet := coalesce((k->>'zeitlimit')::boolean, false)
             and v_ms > ((k->>'sekunden')::int + (k->>'toleranz_s')::int) * 1000;
  if v_spaet or v_ant is null or v_ant not between 0 and 3 then v_ant := null; end if;
  if v_ant is not null then
    v_orig := (g.mischung -> (p_pos - 1) ->> v_ant)::int;
    v_richtig := coalesce((fx -> 'antworten' -> v_orig ->> 'richtig')::boolean, false);
  else
    v_richtig := false;
  end if;
  select i - 1 into v_richtige from generate_series(1, 4) i
   where coalesce((fx -> 'antworten' -> ((g.mischung -> (p_pos - 1) ->> (i - 1))::int) ->> 'richtig')::boolean, false);
  update public.gruppen_antworten
     set beantwortet_um = now(), antwort = v_ant, richtig = v_richtig, zeit_ms = least(v_ms, 2000000000)
   where gruppe_id = p_gruppe and user_id = p_uid and pos = p_pos;
  update public.duell_fragen set gespielt = gespielt + 1, richtig_n = richtig_n + v_richtig::int where id = f.id;

  v_total := cardinality(g.fragen);
  if (select count(*) from public.gruppen_antworten where gruppe_id = p_gruppe and user_id = p_uid and beantwortet_um is not null) >= v_total then
    v_fertig := true;
    update public.gruppen_teilnehmer x
       set status = 'fertig', fertig_um = now(),
           punkte = (select count(*) from public.gruppen_antworten y where y.gruppe_id = p_gruppe and y.user_id = p_uid and y.richtig),
           zeit_ms = (select coalesce(sum(least(y.zeit_ms, ((k->>'sekunden')::int + (k->>'toleranz_s')::int) * 1000)), 0)
                        from public.gruppen_antworten y where y.gruppe_id = p_gruppe and y.user_id = p_uid)
     where x.gruppe_id = p_gruppe and x.user_id = p_uid;
    if t.rolle = 'herausforderer' then
      -- izazivač je gotov: sada izazov stiže ostalima (rok od sada)
      v_frist := now() + make_interval(hours => greatest(public.fs_wert('gruppe_frist_h'), 1));
      update public.gruppen_teilnehmer set status = 'offen', frist = v_frist where gruppe_id = p_gruppe and status = 'wartet';
      update public.gruppen_duelle set frist = v_frist where id = p_gruppe;
    end if;
    perform public.gruppe_ende_pruefen(p_gruppe);
  end if;

  return jsonb_build_object(
    'pos', p_pos, 'total', v_total, 'richtig', v_richtig, 'zu_spaet', v_spaet,
    'deine', v_ant, 'richtige', v_richtige, 'fertig', v_fertig,
    'erklaerungen', (select jsonb_agg(fx -> 'antworten' -> ((g.mischung -> (p_pos - 1) ->> (i - 1))::int) ->> 'erklaerung' order by i)
                       from generate_series(1, 4) i));
end;
$$;


-- ===== gruppe_detail (izvor: 20261126100000_sprint37_05_gruppen_fahrscheine.sql)
create or replace function public.gruppe_detail(p_gruppe uuid)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  g public.gruppen_duelle;
  ich public.gruppen_teilnehmer;
  v_sehen boolean;
  v_sp text;             -- 63-02: jezik igre lige
begin
  select * into g from public.gruppen_duelle where id = p_gruppe;
  select * into ich from public.gruppen_teilnehmer where gruppe_id = p_gruppe and user_id = v_uid;
  if g.id is null or ich.user_id is null then raise exception 'gruppe:gibt_es_nicht' using errcode = 'P0001'; end if;
  v_sehen := ich.status in ('fertig', 'abgelehnt', 'abgelaufen');
  v_sp := public.spiel_sprache((select l.basis_spiel from public.ligen l where l.id = g.liga_id));
  return jsonb_build_object(
    'id', g.id, 'liga_id', g.liga_id, 'liga', (select name from public.ligen where id = g.liga_id),
    'von', public.anzeige_name(g.herausforderer), 'ich_herausforderer', g.herausforderer = v_uid,
    'status', g.status, 'erstellt', g.erstellt, 'themen', to_jsonb(g.themen), 'total', cardinality(g.fragen),
    'kosten', case when g.herausforderer = v_uid then g.kosten end,
    'mein_status', ich.status, 'meine_frist', ich.frist,
    'beantwortet', (select count(*) from public.gruppen_antworten where gruppe_id = p_gruppe and user_id = v_uid and beantwortet_um is not null),
    'teilnehmer', coalesce((
      select jsonb_agg(jsonb_build_object(
               'user', x.user_id, 'name', public.anzeige_name(x.user_id), 'ich', x.user_id = v_uid, 'rolle', x.rolle, 'status', x.status,
               'punkte', case when x.status = 'fertig' and (v_sehen or x.user_id = v_uid) then x.punkte end,
               'zeit_ms', case when x.status = 'fertig' and (v_sehen or x.user_id = v_uid) then x.zeit_ms end,
               'platz', case when x.status = 'fertig' and v_sehen then x.platz end)
             order by (x.status = 'fertig') desc, x.punkte desc, x.zeit_ms, x.name)
        from (select t.*, public.anzeige_name(t.user_id) as name,
                     rank() over (partition by (t.status = 'fertig') order by t.punkte desc, t.zeit_ms) as platz
                from public.gruppen_teilnehmer t where t.gruppe_id = p_gruppe) x), '[]'::jsonb),
    'fragen', case when v_sehen then coalesce((
      select jsonb_agg(jsonb_build_object(
               'pos', s.n, 'thema', coalesce(f.thema, f.bereich), 'frage', z.fx ->> 'frage',
               'richtige', (select a->>'text' from jsonb_array_elements(z.fx -> 'antworten') a where (a->>'richtig')::boolean limit 1),
               'meine', (select case when y.antwort is null then null
                                     else z.fx -> 'antworten' -> ((g.mischung -> (s.n - 1) ->> y.antwort::int)::int) ->> 'text' end
                           from public.gruppen_antworten y where y.gruppe_id = p_gruppe and y.user_id = v_uid and y.pos = s.n),
               'ergebnisse', (select coalesce(jsonb_agg(jsonb_build_object('user', y.user_id, 'richtig', y.richtig, 'zeit_ms', y.zeit_ms)), '[]'::jsonb)
                                from public.gruppen_antworten y join public.gruppen_teilnehmer t on t.gruppe_id = y.gruppe_id and t.user_id = y.user_id
                               where y.gruppe_id = p_gruppe and y.pos = s.n and t.status = 'fertig'))
             order by s.n)
        from generate_series(1, cardinality(g.fragen)) s(n)
        join public.duell_fragen f on f.id = g.fragen[s.n]
        cross join lateral (select public.duell_inhalt(f.id, v_sp) as fx) z), '[]'::jsonb) end);
end;
$$;

-- ===== testdaten_duell_fragen (izvor: 20261204220000_sprint61_06_testdaten.sql) – odgovori iz duell_optionen
create or replace function public.testdaten_duell_fragen(p_spiel text, p_pro_thema int default 400)
returns jsonb   -- jedan JSON niz (ne redci): PostgREST ograničava broj redaka odgovora
language sql stable security definer set search_path = ''
as $$
  select coalesce(jsonb_agg(jsonb_build_object('id', x.id, 'thema', x.thema, 'bereich', x.bereich,
           'antworten', (select jsonb_agg(jsonb_build_object('richtig', o.richtig) order by o.nr) from public.duell_optionen o where o.frage_id = x.id))), '[]'::jsonb)
    from (select f.id, coalesce(f.thema, f.bereich) as thema, f.bereich,
                 row_number() over (partition by coalesce(f.thema, f.bereich) order by random()) as rn
            from public.duell_fragen f
           where f.liga = p_spiel and f.aktiv and not f.test) x
   where x.rn <= p_pro_thema;
$$;

-- ===== duell_master_laden (izvor: 20261205100000_sprint63_01_duell_modell.sql) – bez starih stupaca frage / antworten
create or replace function public.duell_master_laden(p_fragen jsonb)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  n_neu int := 0;
  n_alt int := 0;
  v_schlecht text;
begin
  select q ->> 'id' into v_schlecht
    from jsonb_array_elements(p_fragen) q
   where jsonb_array_length(q -> 'optionen') <> 4
      or (select count(*) from jsonb_array_elements(q -> 'optionen') a where (a ->> 'richtig')::boolean) <> 1
      or (q ->> 'id') !~ '^D-\d{2}-\d{2}-\d{2}-\d{3}$'
   limit 1;
  if v_schlecht is not null then raise exception 'Pitanje % nije ispravno (4 odgovora, točno jedan točan, šifra D-GG-PP-QQ-NNN).', v_schlecht; end if;

  with ins as (
    insert into public.duell_fragen as d (id, liga, paket, typ, bereich, thema, schwierigkeit, quelle, test, aktiv, geladen,
                                          sprache, katalog_code, edition, pruefung)
    select q ->> 'id', coalesce(q ->> 'liga', 'de'), 'master_' || (q ->> 'thema'), q ->> 'typ', q ->> 'bereich', q ->> 'thema',
           nullif(q ->> 'schwierigkeit', ''), 'duell-master', false, true, now(),
           coalesce(q ->> 'sprache', 'de'), q ->> 'katalog_code', q ->> 'edition', coalesce(q -> 'pruefung', '{}'::jsonb)
      from jsonb_array_elements(p_fragen) q
    on conflict (id) do update set
      typ = excluded.typ, bereich = excluded.bereich, thema = excluded.thema, schwierigkeit = excluded.schwierigkeit,
      aktiv = true, geladen = now(), sprache = excluded.sprache, katalog_code = excluded.katalog_code,
      edition = excluded.edition, pruefung = excluded.pruefung
    returning (xmax = 0) as neu
  )
  select count(*) filter (where neu), count(*) filter (where not neu) into n_neu, n_alt from ins;

  insert into public.duell_optionen (code, frage_id, nr, richtig)
  select q ->> 'id' || '-' || x.nr, q ->> 'id', x.nr, x.richtig
    from jsonb_array_elements(p_fragen) q
    cross join lateral (
      select row_number() over (order by md5((q ->> 'id') || ':' || a.i))::smallint as nr, (a.e ->> 'richtig')::boolean as richtig
        from jsonb_array_elements(q -> 'optionen') with ordinality a(e, i)) x
  on conflict (code) do update set richtig = excluded.richtig;

  insert into public.duell_texte as t (code, sprache, text)
  select q ->> 'id', coalesce(q ->> 'sprache', 'de'), q ->> 'frage' from jsonb_array_elements(p_fragen) q
  on conflict (code, sprache) do update set text = excluded.text, version = t.version + 1, geaendert = now()
    where t.text is distinct from excluded.text;

  insert into public.duell_texte as t (code, sprache, text, erklaerung)
  select q ->> 'id' || '-' || x.nr, coalesce(q ->> 'sprache', 'de'), x.e ->> 'text', x.e ->> 'erklaerung'
    from jsonb_array_elements(p_fragen) q
    cross join lateral (
      select row_number() over (order by md5((q ->> 'id') || ':' || a.i)) as nr, a.e
        from jsonb_array_elements(q -> 'optionen') with ordinality a(e, i)) x
  on conflict (code, sprache) do update set text = excluded.text, erklaerung = excluded.erklaerung, version = t.version + 1, geaendert = now()
    where t.text is distinct from excluded.text or t.erklaerung is distinct from excluded.erklaerung;

  return jsonb_build_object('neu', n_neu, 'aktualisiert', n_alt);
end;
$$;

-- ───────── stari oblik otpada ─────────
drop function if exists public.duell_fragen_laden(jsonb, boolean);
drop function if exists public.duell_fragen_deaktivieren(text[]);
alter table public.duell_fragen drop column if exists frage;
alter table public.duell_fragen drop column if exists antworten;

notify pgrst, 'reload schema';

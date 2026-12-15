-- Sprint 85-01/02 (12. 12. 2026, A_Doku/AC_Sprint/Done/Sprint-85/85_Sprint_Skretnica.md): Skretnica (Weiche) – duel točno / netočno iz duel-pitanja.
-- Odluke Kresimira 12. 12.: 9 velikih područja (izazivač bira 3), pitanja koja se pozivaju na ponuđene odgovore izostavljena; ostalo po Done/Sprint-85/47
-- (90 s, netočno −5 s, rezultat = broj točnih, jednako → manje grešaka, uvijek asinkrono, isti niz za oba, poseban Elo, Fahrschein kao klasični).
-- Skretnica je VRSTA postojećeg duela (duelle.variante): izazov, otvoreni duel, poveznica, Revanche, rokovi, Fahrschein, Bahnpunkte – isto.
-- Izazivač na početku (prije prvog odgovora) bira Klassisch ili Weiche; Weiche → 3 područja → weiche_starten složi niz od 80 tvrdnji.
-- Tvrdnja = (pitanje, jedan ponuđeni odgovor); tekst iz duell_texte na jeziku igrača – bez prijevoda, Skretnica postoji na svim jezicima duela.
begin;

-- ---------- pitanja za Skretnicu (izvedeno iz duell_fragen; osvježava weiche_fragen_auffrischen) ----------
create table if not exists public.weiche_fragen (
  frage_id    text primary key references public.duell_fragen (id) on update cascade on delete cascade,
  jezik       text not null,                 -- duell_quelle_jezik(zielgruppe) – isto kao filtar klasičnog duela
  bereich     text not null,
  grund       text check (grund in ('nicht_dazu', 'verweis')),   -- null = ide u Skretnicu; inače razlog izostavljanja
  aktualisiert timestamptz not null default now()
);
comment on table public.weiche_fragen is '85-01: duel-pitanja za Skretnicu (jezik, područje, razlog izostavljanja: nicht_dazu | verweis = poziva se na ponuđene odgovore)';
create index if not exists weiche_fragen_wahl on public.weiche_fragen (jezik, bereich) where grund is null;
alter table public.weiche_fragen enable row level security;

-- pitanje se poziva na ponuđene odgovore („Welches dieser …“, „Which of these …“, „Koji od ovih …“) – po jeziku izvora (mjereno 12. 12.: 7–16 %)
create or replace function public.weiche_verweis(p_text text)
returns boolean
language sql immutable set search_path = '' as $$
  select coalesce(p_text, '') ~* '\m(dieser|diese|dieses|diesen|folgenden|folgende|folgender|davon|genannten|aufgezählten|of these|of the following|the following|listed|these|ovih|ovog|ovo|ove|navedenih|sljedećih|ponuđenih|od njih|parmi|suivants|suivantes|ces|tra questi|tra queste|seguenti|questi|queste)\M';
$$;

create or replace function public.weiche_fragen_auffrischen()
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare v_n int;
begin
  insert into public.weiche_fragen (frage_id, jezik, bereich, grund, aktualisiert)
  select f.id, public.duell_quelle_jezik(f.zielgruppe), f.bereich,
         case when f.typ = 'nicht_dazu' then 'nicht_dazu'
              when public.weiche_verweis((select t.text from public.duell_texte t where t.code = f.id and t.sprache = f.sprache)) then 'verweis' end,
         now()
    from public.duell_fragen f
   where f.aktiv and f.bereich is not null and public.duell_quelle_jezik(f.zielgruppe) is not null
  on conflict (frage_id) do update set jezik = excluded.jezik, bereich = excluded.bereich, grund = excluded.grund, aktualisiert = now();
  delete from public.weiche_fragen w where not exists (select 1 from public.duell_fragen f where f.id = w.frage_id and f.aktiv);
  select count(*) into v_n from public.weiche_fragen where grund is null;
  return jsonb_build_object('fragen', v_n,
    'ohne', (select coalesce(jsonb_object_agg(g, n), '{}') from (select grund g, count(*) n from public.weiche_fragen where grund is not null group by grund) x));
end;
$$;
revoke all on function public.weiche_fragen_auffrischen() from public, anon;

-- admin: stanje po jeziku + osvježavanje (Izdanja › Duel)
create or replace function public.admin_weiche_stand()
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((select jsonb_agg(jsonb_build_object('jezik', jezik, 'fragen', n_ok, 'aussagen', 4 * n_ok, 'verweis', n_v, 'nicht_dazu', n_nd) order by jezik)
                     from (select jezik, count(*) filter (where grund is null) n_ok, count(*) filter (where grund = 'verweis') n_v,
                                  count(*) filter (where grund = 'nicht_dazu') n_nd
                             from public.weiche_fragen group by jezik) x), '[]'::jsonb);
end;
$$;
revoke all on function public.admin_weiche_stand() from public, anon;
grant execute on function public.admin_weiche_stand() to authenticated;

create or replace function public.admin_weiche_auffrischen()
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare v jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  v := public.weiche_fragen_auffrischen();
  perform public.admin_protokoll_schreiben('weiche_auffrischen', null, null, v);
  return v;
end;
$$;
revoke all on function public.admin_weiche_auffrischen() from public, anon;
grant execute on function public.admin_weiche_auffrischen() to authenticated;

-- ---------- duel: vrsta + niz tvrdnji + igra po igraču ----------
alter table public.duelle add column if not exists variante text not null default 'klassisch';
alter table public.duelle drop constraint if exists duelle_variante_check;
alter table public.duelle add constraint duelle_variante_check check (variante in ('klassisch', 'weiche'));
alter table public.duelle add column if not exists weiche_bereiche text[];

create table if not exists public.weiche_niz (
  duell_id  uuid not null references public.duelle (id) on delete cascade,
  pos       smallint not null,
  frage_id  text not null,
  opcija    text not null,          -- duell_optionen.code prikazanog odgovora
  richtig   boolean not null,       -- je li prikazani odgovor točan – nikad u preglednik prije odgovora
  bereich   text not null,
  primary key (duell_id, pos)
);
alter table public.weiche_niz enable row level security;

create table if not exists public.weiche_spiel (
  duell_id  uuid not null references public.duelle (id) on delete cascade,
  user_id   uuid not null,
  start     timestamptz not null default now(),
  pos       smallint not null default 1,      -- sljedeća tvrdnja
  gezeigt   timestamptz not null default now(),
  richtig_n smallint not null default 0,
  fehler_n  smallint not null default 0,
  fertig    timestamptz,
  primary key (duell_id, user_id)
);
alter table public.weiche_spiel enable row level security;

create table if not exists public.weiche_antworten (
  duell_id  uuid not null references public.duelle (id) on delete cascade,
  user_id   uuid not null,
  pos       smallint not null,
  antwort   boolean not null,       -- igrač: true = „richtig“, false = „falsch“
  richtig   boolean not null,       -- je li igrač pogodio
  ms        integer not null,
  primary key (duell_id, user_id, pos)
);
alter table public.weiche_antworten enable row level security;

-- 47 O2: poseban Elo za Skretnicu (klasični zadržava svoj)
create table if not exists public.weiche_wertung (
  user_id     uuid primary key,
  rating      integer not null default 1000,
  duelle      integer not null default 0,
  siege       integer not null default 0,
  remis       integer not null default 0,
  niederlagen integer not null default 0,
  aktualisiert timestamptz not null default now()
);
alter table public.weiche_wertung enable row level security;

create or replace function public.weiche_konst()
returns jsonb
language sql immutable as $$
  select jsonb_build_object(
    'sekunden', 90, 'strafe_s', 5, 'toleranz_s', 3,  -- 47 W2: 90 s, netočno −5 s
    'niz', 80, 'bereiche_wahl', 3,                   -- 47: ~80 tvrdnji (nitko ne stigne više od ~60), 3 od 9 područja
    'bereiche', jsonb_build_array('geografie', 'natur', 'essen', 'sport', 'kultur', 'wissenschaft', 'alltag', 'offen', 'regional'),
    'min_pro_bereich', 20);
$$;

-- slaganje niza: pitanja jezika duela iz 3 područja, bez nedavno viđenih (stupnjevi kao klasični), najviše 2 zaredom iz istog područja (W4),
-- iz svakog pitanja jedna tvrdnja (W7), omjer točno / netočno ≈ pola-pola
create or replace function public.weiche_niz_bauen(p_duell uuid)
returns integer
language plpgsql security definer set search_path = 'public' as $$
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
$$;
revoke all on function public.weiche_niz_bauen(uuid) from public, anon, authenticated;

-- izazivač pretvara svoj novi duel u Skretnicu (prije prvog odgovora); 3 različita područja
create or replace function public.weiche_starten(p_duell uuid, p_bereiche text[])
returns jsonb
language plpgsql security definer set search_path = 'public' as $$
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
$$;
revoke all on function public.weiche_starten(uuid, text[]) from public, anon;
grant execute on function public.weiche_starten(uuid, text[]) to authenticated;

-- korak u Skretnici (kao duell_schritt): weiche = igrač igra; ostalo isto kao klasični
create or replace function public.weiche_schritt(d public.duelle, p_uid uuid)
returns jsonb
language plpgsql stable security definer set search_path = 'public' as $$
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
$$;

-- igrač je gotov (vrijeme isteklo ili niz potrošen): kao klasični duel – izazivač → protivnik na potezu, protivnik → rezultat
create or replace function public.weiche_ende(p_duell uuid, p_uid uuid)
returns void
language plpgsql security definer set search_path = 'public' as $$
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
$$;
revoke all on function public.weiche_ende(uuid, uuid) from public, anon, authenticated;

-- rezultat: više točnih pobjeđuje; jednako → manje grešaka; i to jednako → neriješeno (47). Elo Skretnice (weiche_wertung).
create or replace function public.weiche_abschliessen(p_duell uuid)
returns void
language plpgsql security definer set search_path = 'public' as $$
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
$$;
revoke all on function public.weiche_abschliessen(uuid) from public, anon, authenticated;

-- potez: p_antwort null = početak / nastavak (sljedeća tvrdnja), true = „richtig“, false = „falsch“.
-- Server drži vrijeme: preostalo = 90 − proteklo − 5 × greške. Odgovor nosi rezultat i odmah sljedeću tvrdnju (bez praznog čekanja).
create or replace function public.weiche_zug(p_duell uuid, p_antwort boolean)
returns jsonb
language plpgsql security definer set search_path = 'public' as $$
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
$$;
revoke all on function public.weiche_zug(uuid, boolean) from public, anon;
grant execute on function public.weiche_zug(uuid, boolean) to authenticated;

-- pregled nakon igre: tvrdnje koje je igrač vidio, njegov odgovor, protivnikov (tek kad je duel gotov), točan odgovor i objašnjenje
create or replace function public.weiche_detail(p_duell uuid)
returns jsonb
language plpgsql security definer set search_path = 'public' as $$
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
$$;
revoke all on function public.weiche_detail(uuid) from public, anon;
grant execute on function public.weiche_detail(uuid) to authenticated;

-- ---------- klasični duel: korak zna za Skretnicu; izazivač na početku smije izabrati Skretnicu ----------
create or replace function public.duell_schritt(d public.duelle, p_uid uuid)
returns jsonb
language plpgsql stable security definer set search_path = 'public' as $$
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
$$;

-- duell_detail: + variante (rang po vrsti duela); ostalo nepromijenjeno
create or replace function public.duell_detail(p_duell uuid)
returns jsonb
language plpgsql security definer set search_path = 'public' as $$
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
$$;

-- prvo punjenje
select public.weiche_fragen_auffrischen();

commit;

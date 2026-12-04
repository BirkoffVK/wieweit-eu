-- Wie weit? – Sprint 19b: Duell – baza, funkcije, uparivanje, rang, rokovi.
-- Odluke Kresimira 20. i 22. 11. 2026 (A_Doku/AC_Sprint/19_Sprint_Duell.md, odjeljci 1 i 5):
--   - duel samo za prijavljene (e-pošta); prikazuje se ime igrača (Spitzname / Fahrgast-…), nikad e-pošta
--   - 5 rundi × 3 pitanja, 20 s po pitanju (mjeri server), tko otvara rundu bira jedno od 3 ponuđena područja
--     (8 područja igre + „regional“ za Regio pitanja); runde otvaraju naizmjence A, B, A, B, A
--   - asinkrono, rok 24 h po potezu; istekao rok → duel se poništava (bez rezultata i bez promjene ranga)
--   - protivnik: član zajedničke Freundeslige (izazov → prihvat) ili nasumično među online igračima uz potvrdu obojice;
--     nema li nikoga (do 60 s), igrač može ostaviti otvoreni duel – odigra 1. rundu, preuzme ga prvi sljedeći tražitelj
--   - blokirani (Sprint 18) se nikad ne izazivaju ni uparuju
--   - nikad isto pitanje u istom paru; istom igraču ponovno tek nakon 60 dana; prelaka/preteška pitanja van po statistici
--   - Elo za sve duele: start 1000, pobjeda 1, neriješeno ½, poraz 0; neriješeno ostaje neriješeno
--   - do 5 istodobnih duela bez pretplate (broj u duell_konst; konačno u fazi pretplate)
--   - nema e-pošte za duel; „Du bist dran“ samo u igri (duell_dran / meine_duelle)
-- Prijedlozi Claude (nisu odluke, lako promjenjivi u duell_konst): K = 32 za prvih 20 duela, zatim 16; tolerancija 3 s
-- na 20 s; „online“ = znak u zadnjih 15 s; potvrda para 30 s; najviše 1 vlastiti otvoreni duel; kad nema dovoljno
-- neviđenih pitanja, pravilo 60 dana se ublažava, zatim pravilo para (radije stara pitanja nego prekid duela).
-- Igrači nemaju izravan pristup tablicama – sve preko funkcija duell_* (security definer), kao lige.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (nakon Sprinta 18). Idempotentno.
-- Raspored (istek rokova): zasebna datoteka 20261123100100_sprint19b_duell_zeitplan.sql (pg_cron).
-- Pitanja: `npm run supabase:duell` u web/ (content/duell/**.yaml → duell_fragen).

-- ───────────────────────── konstante ─────────────────────────
create or replace function public.duell_konst()
returns jsonb
language sql immutable
as $$
  select jsonb_build_object(
    'runden', 5, 'fragen_pro_runde', 3,
    'sekunden', 20, 'toleranz_s', 3,
    'frist_h', 24,
    'online_s', 15, 'bestaetigen_s', 30, 'warten_s', 60,
    'wiederholung_tage', 60,
    'gleichzeitig', 5, 'gleichzeitig_premium', 5,        -- pretplata: odluka u fazi pretplate
    'offen_max', 1,
    'elo_start', 1000, 'k_neu', 32, 'k', 16, 'k_grenze', 20,
    'stat_min', 50, 'stat_zu_leicht', 0.97, 'stat_zu_schwer', 0.05,
    'bereiche', jsonb_build_array('geografie', 'natur', 'essen', 'sport', 'kultur', 'wissenschaft', 'alltag', 'offen', 'regional')
  );
$$;
revoke all on function public.duell_konst() from public, anon;
grant execute on function public.duell_konst() to authenticated, service_role;

-- ───────────────────────── tablice ─────────────────────────
create table if not exists public.duell_fragen (
  id text primary key,                         -- duell_<paket>_NNN (iz YAML-a)
  liga text not null,                          -- de | de-regio-<ime>
  paket text,
  typ text not null check (typ in ('dazu', 'nicht_dazu')),
  frage text not null,
  bereich text not null check (bereich in ('geografie', 'natur', 'essen', 'sport', 'kultur', 'wissenschaft', 'alltag', 'offen', 'regional')),
  schwierigkeit text check (schwierigkeit in ('leicht', 'mittel', 'schwer')),
  antworten jsonb not null check (jsonb_typeof(antworten) = 'array' and jsonb_array_length(antworten) = 4),
                                               -- [{text, richtig, erklaerung}] – NIKAD u preglednik prije odgovora
  quelle text,
  test boolean not null default false,         -- testna pitanja (content/duell/test) – van prije objave
  aktiv boolean not null default true,
  gespielt integer not null default 0,
  richtig_n integer not null default 0,
  geladen timestamptz not null default now()
);
create index if not exists duell_fragen_bereich_idx on public.duell_fragen (bereich) where aktiv;

create table if not exists public.duelle (
  id uuid primary key default gen_random_uuid(),
  art text not null check (art in ('liga', 'zufall', 'offen')),
  liga_id uuid references public.ligen (id) on delete set null,
  spieler_a uuid references public.profiles (id) on delete set null,   -- otvara runde 1, 3, 5
  spieler_b uuid references public.profiles (id) on delete set null,   -- otvara runde 2, 4 (otvoreni duel: null dok ga netko ne preuzme)
  status text not null check (status in ('angefragt', 'angebot', 'offen', 'laeuft', 'beendet', 'abgelaufen', 'abgelehnt', 'zurueckgezogen', 'abgebrochen')),
  runde smallint not null default 1,
  am_zug uuid,                                 -- tko je na potezu (angefragt: izazvani)
  frist timestamptz,                           -- rok poteza (24 h)
  angebot_bis timestamptz,                     -- nasumični par: rok za potvrdu
  bestaetigt_a boolean not null default false,
  bestaetigt_b boolean not null default false,
  punkte_a smallint not null default 0,
  punkte_b smallint not null default 0,
  ergebnis text check (ergebnis in ('a', 'b', 'remis')),
  elo_a_vorher integer, elo_a_nachher integer, elo_b_vorher integer, elo_b_nachher integer,
  erstellt timestamptz not null default now(),
  beendet timestamptz,
  check (spieler_a <> spieler_b)
);
create index if not exists duelle_a_idx on public.duelle (spieler_a);
create index if not exists duelle_b_idx on public.duelle (spieler_b);
create index if not exists duelle_aktiv_idx on public.duelle (status, frist) where status in ('angefragt', 'angebot', 'offen', 'laeuft');
-- u paru najviše jedan aktivan duel (i zaštita od dvostrukog izazova)
create unique index if not exists duelle_paar_aktiv on public.duelle (least(spieler_a, spieler_b), greatest(spieler_a, spieler_b))
  where status in ('angefragt', 'angebot', 'laeuft') and spieler_a is not null and spieler_b is not null;

create table if not exists public.duell_runden (
  duell_id uuid not null references public.duelle (id) on delete cascade,
  nr smallint not null check (nr between 1 and 5),
  angebot text[] not null,                     -- 3 ponuđena područja (spremljena – osvježavanje ne daje nova)
  bereich text,                                -- izabrano područje (null = još nije izabrano)
  gewaehlt_von uuid,
  fragen text[],                               -- 3 id-a iz duell_fragen
  mischung jsonb,                              -- po pitanju redoslijed prikaza: [[2,0,3,1], …] (isti za oba igrača)
  erstellt timestamptz not null default now(),
  gewaehlt timestamptz,
  primary key (duell_id, nr)
);

create table if not exists public.duell_antworten (
  duell_id uuid not null,
  runde smallint not null,
  pos smallint not null check (pos between 1 and 3),
  user_id uuid not null references public.profiles (id) on delete cascade,
  frage_id text not null,
  gezeigt_um timestamptz not null default now(),
  beantwortet_um timestamptz,                  -- null = pitanje prikazano, odgovor još nije stigao
  antwort smallint check (antwort between 0 and 3),   -- indeks u prikazanom redoslijedu; null = isteklo vrijeme
  richtig boolean,
  zeit_ms integer,
  primary key (duell_id, runde, pos, user_id),
  foreign key (duell_id, runde) references public.duell_runden (duell_id, nr) on delete cascade
);
create index if not exists duell_antworten_user_idx on public.duell_antworten (user_id);

create table if not exists public.duell_gesehen (
  user_id uuid not null references public.profiles (id) on delete cascade,
  frage_id text not null references public.duell_fragen (id) on delete cascade,
  am timestamptz not null default now(),
  primary key (user_id, frage_id)
);

create table if not exists public.duell_suche (
  user_id uuid primary key references public.profiles (id) on delete cascade,
  seit timestamptz not null default now(),
  zuletzt_da timestamptz not null default now(),   -- znak „online“ (ekran traženja šalje ga svakih ~5 s)
  angebot uuid references public.duelle (id) on delete set null
);

create table if not exists public.duell_wertung (
  user_id uuid primary key references public.profiles (id) on delete cascade,
  rating integer not null default 1000,
  duelle integer not null default 0,
  siege integer not null default 0,
  remis integer not null default 0,
  niederlagen integer not null default 0,
  aktualisiert timestamptz not null default now()
);

alter table public.duell_fragen enable row level security;
alter table public.duelle enable row level security;
alter table public.duell_runden enable row level security;
alter table public.duell_antworten enable row level security;
alter table public.duell_gesehen enable row level security;
alter table public.duell_suche enable row level security;
alter table public.duell_wertung enable row level security;
revoke all on public.duell_fragen, public.duelle, public.duell_runden, public.duell_antworten, public.duell_gesehen,
  public.duell_suche, public.duell_wertung from anon, authenticated;
grant all on public.duell_fragen, public.duelle, public.duell_runden, public.duell_antworten, public.duell_gesehen,
  public.duell_suche, public.duell_wertung to service_role;

-- ───────────────────────── pomoćne (samo interno) ─────────────────────────
-- prijavljeni igrač ili greška
create or replace function public.duell_uid()
returns uuid
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
begin
  if v_uid is null or not public.ist_angemeldet(v_uid) then
    raise exception 'Duelle gibt es mit einem Konto (E-Mail) – melde dich unter Fahrgast an.' using errcode = 'P0001';
  end if;
  return v_uid;
end;
$$;
revoke all on function public.duell_uid() from public, anon, authenticated;

create or replace function public.duell_gegner(d public.duelle, p_uid uuid)
returns uuid
language sql immutable
as $$ select case when d.spieler_a = p_uid then d.spieler_b else d.spieler_a end; $$;
revoke all on function public.duell_gegner(public.duelle, uuid) from public, anon, authenticated;

create or replace function public.duell_eroeffner(d public.duelle, p_nr integer)
returns uuid
language sql immutable
as $$ select case when p_nr % 2 = 1 then d.spieler_a else d.spieler_b end; $$;
revoke all on function public.duell_eroeffner(public.duelle, integer) from public, anon, authenticated;

create or replace function public.duell_blockiert(p_a uuid, p_b uuid)
returns boolean
language sql stable security definer set search_path = public
as $$
  select exists (select 1 from public.blockiert b
                  where (b.user_id = p_a and b.blockiert = p_b) or (b.user_id = p_b and b.blockiert = p_a));
$$;
revoke all on function public.duell_blockiert(uuid, uuid) from public, anon, authenticated;

-- broj odgovorenih pitanja igrača u rundi (odgovor ili isteklo vrijeme)
create or replace function public.duell_anzahl(p_duell uuid, p_nr integer, p_user uuid)
returns integer
language sql stable security definer set search_path = public
as $$
  select count(*)::integer from public.duell_antworten
   where duell_id = p_duell and runde = p_nr and user_id = p_user and beantwortet_um is not null;
$$;
revoke all on function public.duell_anzahl(uuid, integer, uuid) from public, anon, authenticated;

create or replace function public.duell_aktive(p_user uuid)
returns integer
language sql stable security definer set search_path = public
as $$
  select count(*)::integer from public.duelle
   where (spieler_a = p_user or spieler_b = p_user) and status in ('angefragt', 'angebot', 'offen', 'laeuft');
$$;
revoke all on function public.duell_aktive(uuid) from public, anon, authenticated;

create or replace function public.duell_grenzen(p_user uuid)
returns jsonb
language sql stable security definer set search_path = public
as $$
  select jsonb_build_object(
    'gleichzeitig', case when public.recht(p_user, 'premium')
                         then (public.duell_konst()->>'gleichzeitig_premium')::int
                         else (public.duell_konst()->>'gleichzeitig')::int end,
    'aktiv', public.duell_aktive(p_user),
    'premium', public.recht(p_user, 'premium'));
$$;
revoke all on function public.duell_grenzen(uuid) from public, anon, authenticated;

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
    raise exception 'Du hast schon % laufende Duelle – spiele zuerst eines zu Ende.', v_n using errcode = 'P0001';
  end if;
end;
$$;
revoke all on function public.duell_grenze_pruefen(uuid, uuid) from public, anon, authenticated;

-- koliko pitanja područja je slobodno za par (stufe 1 = sva pravila; 2 = bez pravila 60 dana; 3 = i bez pravila para)
create or replace function public.duell_frei(p_duell uuid, p_bereich text, p_stufe integer)
returns setof text
language sql stable security definer set search_path = public
as $$
  with d as (select * from public.duelle where id = p_duell),
       k as (select public.duell_konst() as c),
       schon as (select unnest(r.fragen) as id from public.duell_runden r where r.duell_id = p_duell and r.fragen is not null)
  select f.id
    from public.duell_fragen f, d, k
   where f.aktiv and f.bereich = p_bereich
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

-- ponuda za rundu: 3 područja (najprije ona s dovoljno neviđenih pitanja), spremljena u duell_runden
create or replace function public.duell_runde_vorbereiten(p_duell uuid, p_nr integer)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  v_angebot text[] := '{}';
  v_b text;
  v_stufe integer;
begin
  if p_nr > 5 or exists (select 1 from public.duell_runden where duell_id = p_duell and nr = p_nr) then return; end if;
  for v_stufe in 1..3 loop
    for v_b in
      select b from jsonb_array_elements_text(public.duell_konst()->'bereiche') b
       where not b = any (v_angebot)
       order by random()
    loop
      exit when cardinality(v_angebot) >= 3;
      if (select count(*) from public.duell_frei(p_duell, v_b, v_stufe)) >= 3 then
        v_angebot := v_angebot || v_b;
      end if;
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

-- sljedeći korak igrača: annehmen | bestaetigen | waehlen | frage | warten | fertig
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
  if v_r.duell_id is null or v_r.bereich is null then
    return jsonb_build_object('schritt', 'waehlen', 'runde', v_nr, 'angebot', to_jsonb(coalesce(v_r.angebot, '{}'::text[])));
  end if;
  return jsonb_build_object('schritt', 'frage', 'runde', v_nr, 'pos', public.duell_anzahl(d.id, v_nr, p_uid) + 1,
                            'bereich', v_r.bereich);
end;
$$;
revoke all on function public.duell_schritt(public.duelle, uuid) from public, anon, authenticated;

-- Elo i kraj duela
create or replace function public.duell_abschliessen(p_duell uuid)
returns void
language plpgsql security definer set search_path = public
as $$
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
$$;
revoke all on function public.duell_abschliessen(uuid) from public, anon, authenticated;

-- upis odgovora (i isteklog vremena) + napredovanje duela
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
  v_spaet := v_ms > ((k->>'sekunden')::int + (k->>'toleranz_s')::int) * 1000;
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

  -- runda gotova za mene?
  if public.duell_anzahl(p_duell, p_nr, p_uid) = 3 then
    v_gegner := public.duell_gegner(d, p_uid);
    if v_gegner is not null and public.duell_anzahl(p_duell, p_nr, v_gegner) = 3 then
      -- bio sam drugi u rundi
      if p_nr >= 5 then
        perform public.duell_abschliessen(p_duell);
      else
        update public.duelle set runde = p_nr + 1 where id = p_duell;   -- ja otvaram sljedeću rundu, potez ostaje moj
        perform public.duell_runde_vorbereiten(p_duell, p_nr + 1);
      end if;
    elsif v_gegner is null then
      -- otvoreni duel: 1. runda odigrana, čeka se tko će ga preuzeti
      update public.duelle set am_zug = null where id = p_duell;
    else
      -- otvorio sam rundu: potez prelazi na protivnika (rok 24 h)
      update public.duelle set am_zug = v_gegner, frist = now() + make_interval(hours => (k->>'frist_h')::int)
       where id = p_duell;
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

-- ───────────────────────── rokovi (cron i usput) ─────────────────────────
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
  update public.duell_suche s set angebot = null
   where angebot is not null and not exists (select 1 from public.duelle d where d.id = s.angebot and d.status in ('angebot', 'laeuft'));
  delete from public.duell_suche where zuletzt_da < now() - interval '2 minutes';
  return n + m;
end;
$$;
revoke all on function public.duell_ablauf() from public, anon, authenticated;
grant execute on function public.duell_ablauf() to service_role;

-- ───────────────────────── izazov člana Freundeslige ─────────────────────────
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
  if not public.ist_angemeldet(p_user) then
    raise exception 'Dieser Mitspieler hat noch kein Konto – Duelle gibt es nur mit Konto.' using errcode = 'P0001';
  end if;
  if exists (select 1 from public.duelle
              where status in ('angefragt', 'angebot', 'laeuft')
                and least(spieler_a, spieler_b) = least(v_uid, p_user) and greatest(spieler_a, spieler_b) = greatest(v_uid, p_user)) then
    raise exception 'Mit diesem Mitspieler läuft schon ein Duell.' using errcode = 'P0001';
  end if;
  perform public.duell_grenze_pruefen(v_uid);
  insert into public.duelle (art, liga_id, spieler_a, spieler_b, status, am_zug, frist)
  values ('liga', v_liga, v_uid, p_user, 'angefragt', p_user,
          now() + make_interval(hours => (public.duell_konst()->>'frist_h')::int))
  returning id into v_id;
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
  update public.duelle set status = 'laeuft', am_zug = spieler_a,
         frist = now() + make_interval(hours => (public.duell_konst()->>'frist_h')::int)
   where id = p_duell;
  perform public.duell_runde_vorbereiten(p_duell, 1);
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
  update public.duelle set status = case when spieler_b = v_uid then 'abgelehnt' else 'zurueckgezogen' end,
         am_zug = null, beendet = now()
   where id = p_duell and status = 'angefragt' and (spieler_a = v_uid or spieler_b = v_uid);
  if not found then
    raise exception 'Diese Herausforderung gibt es nicht mehr.' using errcode = 'P0001';
  end if;
end;
$$;
revoke all on function public.duell_ablehnen(uuid) from public, anon;
grant execute on function public.duell_ablehnen(uuid) to authenticated;

-- ───────────────────────── nasumični protivnik ─────────────────────────
-- ekran „Zufälliger Gegner“ zove ovo svakih ~5 s (znak „online“). Vraća status:
--   warten (sekunden, offen_moeglich) | gefunden (duell, gegner – čeka potvrdu obojice) | start (duell kreće)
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
    insert into public.duelle (art, spieler_a, spieler_b, status, angebot_bis)
    values ('zufall', v_partner, v_uid, 'angebot', now() + make_interval(secs => (k->>'bestaetigen_s')::int))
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
    update public.duelle set status = 'laeuft', am_zug = spieler_a, angebot_bis = null,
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

create or replace function public.duell_suche_beenden()
returns void
language plpgsql security definer set search_path = public
as $$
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
$$;
revoke all on function public.duell_suche_beenden() from public, anon;
grant execute on function public.duell_suche_beenden() to authenticated;

-- nitko online: otvoreni duel (igrač odigra 1. rundu, preuzme ga prvi sljedeći tražitelj; rok 24 h)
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
    raise exception 'Du hast schon ein offenes Duell – warte, bis jemand einsteigt.' using errcode = 'P0001';
  end if;
  perform public.duell_grenze_pruefen(v_uid);
  insert into public.duelle (art, spieler_a, status, am_zug, frist)
  values ('offen', v_uid, 'offen', v_uid, now() + make_interval(hours => (public.duell_konst()->>'frist_h')::int))
  returning id into v_id;
  perform public.duell_runde_vorbereiten(v_id, 1);
  return v_id;
end;
$$;
revoke all on function public.duell_offen_erstellen() from public, anon;
grant execute on function public.duell_offen_erstellen() to authenticated;

-- ───────────────────────── igra: runda, pitanje, odgovor ─────────────────────────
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
    raise exception 'Dieses Duell gibt es nicht.' using errcode = 'P0001';
  end if;
  v_s := public.duell_schritt(d, v_uid);
  if v_s->>'schritt' <> 'waehlen' then
    raise exception 'Gerade ist kein Gebiet zu wählen.' using errcode = 'P0001';
  end if;
  v_nr := (v_s->>'runde')::int;
  perform public.duell_runde_vorbereiten(p_duell, v_nr);
  if not exists (select 1 from public.duell_runden where duell_id = p_duell and nr = v_nr and p_bereich = any (angebot)) then
    raise exception 'Dieses Gebiet steht nicht zur Wahl.' using errcode = 'P0001';
  end if;
  for v_stufe in 1..3 loop
    select array_agg(x.fid) into v_fragen from (select fid from public.duell_frei(p_duell, p_bereich, v_stufe) fid order by random() limit 3) x;
    exit when cardinality(v_fragen) = 3;
  end loop;
  if coalesce(cardinality(v_fragen), 0) < 3 then
    raise exception 'In diesem Gebiet gibt es gerade zu wenige Fragen – wähle ein anderes.' using errcode = 'P0001';
  end if;
  update public.duell_runden set
    bereich = p_bereich, gewaehlt_von = v_uid, fragen = v_fragen, gewaehlt = now(),
    mischung = (select jsonb_agg((select jsonb_agg(i order by random()) from generate_series(0, 3) i)) from generate_series(1, 3))
   where duell_id = p_duell and nr = v_nr;
  update public.duelle set runde = v_nr where id = p_duell;
  return public.duell_frage(p_duell);
end;
$$;
revoke all on function public.duell_runde_waehlen(uuid, text) from public, anon;
grant execute on function public.duell_runde_waehlen(uuid, text) to authenticated;

-- sljedeće pitanje (bez rješenja). Ponovni poziv ne resetira vrijeme: isto pitanje s preostalim sekundama.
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
    v_rest := (k->>'sekunden')::int;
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
    'sekunden', greatest(0, round(v_rest, 1)));
end;
$$;
revoke all on function public.duell_frage(uuid) from public, anon;
grant execute on function public.duell_frage(uuid) to authenticated;

-- odgovor: p_antwort = indeks prikazanog odgovora (0–3), null = vrijeme isteklo. Vraća rješenje i 4 objašnjenja.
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
    raise exception 'Dieses Duell läuft nicht.' using errcode = 'P0001';
  end if;
  v_erg := public.duell_antwort_intern(p_duell, v_uid, p_runde, p_pos, p_antwort);
  select * into d from public.duelle where id = p_duell;
  return v_erg || jsonb_build_object('schritt', public.duell_schritt(d, v_uid),
    'punkte_ich', case when d.spieler_a = v_uid then d.punkte_a else d.punkte_b end);
end;
$$;
revoke all on function public.duell_antworten(uuid, integer, integer, integer) from public, anon;
grant execute on function public.duell_antworten(uuid, integer, integer, integer) to authenticated;

-- ───────────────────────── prikaz ─────────────────────────
-- jedan duel: zaglavlje, sljedeći korak, runde. Pitanja i odgovori protivnika vide se tek za runde koje sam i ja odigrao.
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
    -- protivnikovi bodovi samo iz rundi koje sam i ja završio
    'punkte_gegner', (select count(*) from public.duell_antworten x
                       where x.duell_id = d.id and x.user_id = v_gegner and x.richtig
                         and public.duell_anzahl(d.id, x.runde, v_uid) = 3),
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
        'gegner', case when public.duell_anzahl(d.id, r.nr, v_uid) = 3 or d.status <> 'laeuft' and d.status <> 'offen'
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
                                 and x.beantwortet_um is not null)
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

-- popis mojih duela (aktivni + završeni u zadnjih 30 dana), rang, granice; „dran“ = broj duela gdje sam na potezu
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
        'punkte_gegner', (select count(*) from public.duell_antworten x
                           where x.duell_id = d.id and x.user_id = public.duell_gegner(d, v_uid) and x.richtig
                             and (d.status = 'beendet' or public.duell_anzahl(d.id, x.runde, v_uid) = 3)),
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

-- lagani upit za oznaku „Du bist dran“ (👥 Freunde / Heute); gost (bez računa) dobiva 0 bez greške
create or replace function public.duell_dran()
returns integer
language sql stable security definer set search_path = public
as $$
  select case when not public.ist_angemeldet((select auth.uid())) then 0 else (
    select count(*)::integer from public.duelle d
     where (d.spieler_a = (select auth.uid()) or d.spieler_b = (select auth.uid()))
       and d.status in ('angefragt', 'laeuft', 'offen') and d.am_zug = (select auth.uid())
       and (d.frist is null or d.frist > now())) end;
$$;
revoke all on function public.duell_dran() from public, anon;
grant execute on function public.duell_dran() to authenticated;

-- završeni dueli za Fahrtenbuch (kalendar: dan završetka po Europe/Berlin)
create or replace function public.duell_fahrtenbuch(p_von date, p_bis date)
returns jsonb
language sql stable security definer set search_path = public
as $$
  select coalesce(jsonb_agg(jsonb_build_object(
           'id', d.id, 'tag', (d.beendet at time zone 'Europe/Berlin')::date,
           'gegner', public.anzeige_name(case when d.spieler_a = (select auth.uid()) then d.spieler_b else d.spieler_a end),
           'punkte_ich', case when d.spieler_a = (select auth.uid()) then d.punkte_a else d.punkte_b end,
           'punkte_gegner', case when d.spieler_a = (select auth.uid()) then d.punkte_b else d.punkte_a end,
           'ergebnis', case when d.ergebnis = 'remis' then 'remis'
                            when (d.ergebnis = 'a') = (d.spieler_a = (select auth.uid())) then 'sieg' else 'niederlage' end
         ) order by d.beendet), '[]'::jsonb)
    from public.duelle d
   where (d.spieler_a = (select auth.uid()) or d.spieler_b = (select auth.uid()))
     and d.status = 'beendet'
     and (d.beendet at time zone 'Europe/Berlin')::date between p_von and p_bis;
$$;
revoke all on function public.duell_fahrtenbuch(date, date) from public, anon;
grant execute on function public.duell_fahrtenbuch(date, date) to authenticated;

-- ───────────────────────── punjenje pitanja (npm run supabase:duell, tajni ključ) ─────────────────────────
-- p_fragen: [{id, liga, paket, typ, frage, bereich, schwierigkeit, antworten:[{text,richtig,erklaerung}×4], quelle, test}]
-- p_alle = true: pitanja kojih više nema u popisu postaju neaktivna (ne brišu se – možda su u odigranim duelima)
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
    insert into public.duell_fragen (id, liga, paket, typ, frage, bereich, schwierigkeit, antworten, quelle, test, aktiv, geladen)
    values (q->>'id', q->>'liga', q->>'paket', q->>'typ', q->>'frage', q->>'bereich', nullif(q->>'schwierigkeit', ''),
            q->'antworten', q->>'quelle', coalesce((q->>'test')::boolean, false), true, now())
    on conflict (id) do update set
      liga = excluded.liga, paket = excluded.paket, typ = excluded.typ, frage = excluded.frage, bereich = excluded.bereich,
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
    'aktiv_pro_bereich', (select jsonb_object_agg(bereich, n) from (
       select bereich, count(*) n from public.duell_fragen where aktiv group by bereich) x));
end;
$$;
revoke all on function public.duell_fragen_laden(jsonb, boolean) from public, anon, authenticated;
grant execute on function public.duell_fragen_laden(jsonb, boolean) to service_role;

-- ───────────────────────── DSGVO izvoz: + dueli ─────────────────────────
create or replace function public.daten_export()
returns jsonb
language sql stable security definer set search_path = public
as $$
  select jsonb_build_object(
    'antworten', coalesce((
      select jsonb_agg(to_jsonb(a) order by a.journey_id, a.direction, a.position)
      from public.journey_answers a join public.journeys j on j.id = a.journey_id
      where j.owner_id = (select auth.uid())
    ), '[]'::jsonb),
    'ereignisse', coalesce((
      select jsonb_agg(to_jsonb(e) order by e.created_at)
      from public.journey_events e where e.owner_id = (select auth.uid())
    ), '[]'::jsonb),
    'rechte', coalesce((
      select jsonb_agg(to_jsonb(r) order by r.created_at)
      from public.entitlements r where r.user_id = (select auth.uid())
    ), '[]'::jsonb),
    'freundesligen', coalesce((
      select jsonb_agg(jsonb_build_object('liga', l.name, 'rolle', m.rolle, 'beigetreten', m.beigetreten_at) order by m.beigetreten_at)
      from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id
      where m.user_id = (select auth.uid())
    ), '[]'::jsonb),
    'blockiert', coalesce((
      select jsonb_agg(jsonb_build_object('name', public.anzeige_name(b.blockiert), 'seit', b.erstellt) order by b.erstellt)
      from public.blockiert b where b.user_id = (select auth.uid())
    ), '[]'::jsonb),
    'duelle', coalesce((
      select jsonb_agg(jsonb_build_object(
               'gegner', public.anzeige_name(case when d.spieler_a = (select auth.uid()) then d.spieler_b else d.spieler_a end),
               'art', d.art, 'status', d.status, 'erstellt', d.erstellt, 'beendet', d.beendet,
               'punkte_ich', case when d.spieler_a = (select auth.uid()) then d.punkte_a else d.punkte_b end,
               'punkte_gegner', case when d.spieler_a = (select auth.uid()) then d.punkte_b else d.punkte_a end,
               'antworten', (select coalesce(jsonb_agg(jsonb_build_object('runde', x.runde, 'pos', x.pos, 'frage', x.frage_id,
                                     'richtig', x.richtig, 'zeit_ms', x.zeit_ms) order by x.runde, x.pos), '[]'::jsonb)
                               from public.duell_antworten x where x.duell_id = d.id and x.user_id = (select auth.uid()))
             ) order by d.erstellt)
      from public.duelle d where d.spieler_a = (select auth.uid()) or d.spieler_b = (select auth.uid())
    ), '[]'::jsonb),
    'duell_wertung', (select to_jsonb(w) - 'user_id' from public.duell_wertung w where w.user_id = (select auth.uid()))
  );
$$;
revoke all on function public.daten_export() from public, anon;
grant execute on function public.daten_export() to authenticated;

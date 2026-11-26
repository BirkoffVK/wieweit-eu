-- Wie weit? – Sprint 37-06: Erfolge s razinama, Stufe + broj, Guthaben i zamjena za karte, Bahnpunkte za grupni izazov,
-- admin za Erfolge. Odluke Kresimira 26. 11. 2026 – A_Doku/AC_Sprint/37-06_Sprint_Erfolge_Bahnpunkte.md.
--   - Erfolg = obitelj s 1–8 razina (Holz … Diamant); boja skupine, ikona i rub (materijal) – ikone iz Blendera
--   - Erfolgi su zajednički za sve lige; samo Karte (Erobert, Bahnhöfe, Landesmeister) po ligi
--   - razina igrača = „Stufe“ + broj (prag n = stufe_basis · (n − 1)^stufe_exponent), vozila su samo za odgovore
--   - Bahnpunkte gesamt (razina) i Guthaben (troši se): 200 = 1 Fahrschein, 500 = 1 Gruppenfahrschein (vrijede kao besplatne)
--   - grupni izazov: odigran +10, 1. mjesto +20 (od 3 gotova igrača), najviše 3 dnevno
--   - sve brojke i tekstovi Erfolga u bazi, podešavanje u adminu („Erfolge“); content/erfolge.yaml je samo početno punjenje
-- Pokretanje: SQL Editor → cijela datoteka → Run (nakon 37-05). Idempotentno. Zatim admin → Erfolge → „Neu berechnen“
-- (ili npm run supabase:erfolge) – preračuna sve igrače po novom katalogu.

-- ───────────────────────── tablice ─────────────────────────
create table if not exists public.erfolg_familien (
  id text primary key,
  gruppe text not null check (gruppe in ('fahren', 'wissen', 'karte', 'duell', 'gemeinsam', 'zuege', 'geheim')),
  reihenfolge integer not null default 0,
  name text not null,
  text text not null,                    -- {n} = prag razine
  hinweis text,                          -- nagovještaj za tajne
  metrik text not null,
  scope text not null default 'global' check (scope in ('global', 'liga')),
  stufen numeric[] not null,             -- pragovi razina (1–8, rastuće)
  punkte integer[] not null,             -- Bahnpunkte po razini
  ikona text,                            -- prazno = id
  geheim boolean not null default false,
  aktiv boolean not null default true,
  geaendert timestamptz,
  check (cardinality(stufen) between 1 and 8 and cardinality(punkte) = cardinality(stufen))
);

create table if not exists public.erfolg_stufen_erreicht (
  user_id uuid not null references public.profiles (id) on delete cascade,
  familie text not null references public.erfolg_familien (id) on delete cascade,
  spiel text not null,                   -- 'global' ili liga (Karte)
  stufe smallint not null check (stufe between 1 and 8),
  am timestamptz not null default now(),
  primary key (user_id, familie, spiel, stufe)
);
create index if not exists erfolg_stufen_erreicht_fam on public.erfolg_stufen_erreicht (familie, spiel, stufe);

create table if not exists public.bahnpunkte_tausch (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references public.profiles (id) on delete cascade,
  art text not null check (art in ('fahrschein', 'gruppe')),
  anzahl integer not null check (anzahl > 0),
  punkte integer not null check (punkte > 0),
  fahrschein_id uuid references public.fahrscheine (id) on delete set null,
  am timestamptz not null default now()
);
create index if not exists bahnpunkte_tausch_user on public.bahnpunkte_tausch (user_id, am);

alter table public.erfolg_familien enable row level security;
alter table public.erfolg_stufen_erreicht enable row level security;
alter table public.bahnpunkte_tausch enable row level security;
revoke all on public.erfolg_familien, public.erfolg_stufen_erreicht, public.bahnpunkte_tausch from anon, authenticated;
grant all on public.erfolg_familien, public.erfolg_stufen_erreicht, public.bahnpunkte_tausch to service_role;

-- novi izvori: grupni izazov (Bahnpunkte), zamjena (karte)
alter table public.punkte_buchungen drop constraint if exists punkte_buchungen_quelle_check;
alter table public.punkte_buchungen add constraint punkte_buchungen_quelle_check
  check (quelle in ('fahrt', 'ziel', 'serie', 'rakete', 'antwort', 'duell', 'liga', 'gruppe', 'erfolg'));
alter table public.fahrscheine drop constraint if exists fahrscheine_grund_check;
alter table public.fahrscheine add constraint fahrscheine_grund_check
  check (grund in ('start', 'fahrten', 'duell', 'fenster', 'abo', 'paket', 'rueck', 'admin', 'tausch'));

-- stari popis (Sprint 20) više se ne koristi – ostaje u bazi, neaktivan
update public.erfolge set aktiv = false where aktiv;

-- ───────────────────────── katalog i brojke (početno punjenje iz content/erfolge.yaml) ─────────────────────────
insert into public.erfolg_familien (id, gruppe, reihenfolge, name, text, hinweis, metrik, scope, stufen, punkte, ikona, geheim, aktiv) values
  ('fahrten', 'fahren', 1, 'Fahrten', '{n} offizielle Fahrten.', null, 'fahrten', 'global', '{1,7,30,100,250,500,1000}'::numeric[], '{5,10,20,30,50,75,100}'::integer[], null, false, true),
  ('serie', 'fahren', 2, 'Serie', '{n} Tage am Stück gefahren.', null, 'serie_max', 'global', '{3,7,14,30,60,100,200,365}'::numeric[], '{5,10,20,30,50,75,100,150}'::integer[], null, false, true),
  ('ziel', 'fahren', 3, 'Ziel erreicht', '{n}-mal das Ziel erreicht.', null, 'ziele', 'global', '{1,5,25,50,100,250}'::numeric[], '{5,10,20,30,50,75}'::integer[], null, false, true),
  ('kilometer', 'fahren', 4, 'Kilometer', 'Insgesamt {n} km gefahren.', null, 'km', 'global', '{1000,5000,10000,25000,50000,100000,250000,500000}'::numeric[], '{5,10,20,30,50,75,100,150}'::integer[], null, false, true),
  ('grosser_tag', 'fahren', 5, 'Großer Tag', 'An {n} Tagen alle Ligen gefahren.', null, 'grosser_tag', 'global', '{1,5,25,100}'::numeric[], '{5,10,20,30}'::integer[], null, false, true),
  ('regio_reisender', 'fahren', 6, 'Regio-Reisender', 'In {n} Regio-Ligen gefahren.', null, 'regio_ligen', 'global', '{1,3,5}'::numeric[], '{5,10,20}'::integer[], null, false, true),
  ('raketen', 'wissen', 7, 'Raketen', '{n} Raketen gezündet.', null, 'raketen', 'global', '{1,5,10,25,50,100,200}'::numeric[], '{5,10,20,30,50,75,100}'::integer[], null, false, true),
  ('volltreffer', 'wissen', 8, 'Volltreffer', '{n}-mal jede Frage einer Fahrt getroffen.', null, 'perfekt', 'global', '{1,5,25,100}'::numeric[], '{5,10,20,30}'::integer[], null, false, true),
  ('raritaet', 'wissen', 9, 'Rarität', '{n}-mal die seltenste Antwort des Tages.', null, 'seltenste', 'global', '{1,5,25,100}'::numeric[], '{5,10,20,30}'::integer[], null, false, true),
  ('tagesbester', 'wissen', 10, 'Tagesbester', '{n}-mal am weitesten gefahren.', null, 'tagesbester', 'global', '{1,5,25,100}'::numeric[], '{5,10,20,30}'::integer[], null, false, true),
  ('mitautor', 'wissen', 11, 'Mitautor', '{n} eingereichte Antworten aufgenommen.', null, 'antworten_anerkannt', 'global', '{1,5,25}'::numeric[], '{5,10,20}'::integer[], null, false, true),
  ('erobert', 'karte', 12, 'Erobert', '{n} % der Karte erobert.', null, 'flaeche_proz', 'liga', '{10,25,50,75,90,100}'::numeric[], '{5,10,20,30,50,75}'::integer[], null, false, true),
  ('bahnhoefe', 'karte', 13, 'Bahnhöfe', '{n} % der Bahnhöfe befahren.', null, 'bahnhoefe_proz', 'liga', '{10,25,50,75,100}'::numeric[], '{5,10,20,30,50}'::integer[], null, false, true),
  ('landesmeister', 'karte', 14, 'Landesmeister', '{n} Bundesländer ganz erobert.', null, 'laender_ganz', 'liga', '{1,3,999}'::numeric[], '{5,10,20}'::integer[], null, false, true),
  ('duelle_gespielt', 'duell', 15, 'Duelle', '{n} Duelle gespielt.', null, 'duelle', 'global', '{1,10,50,100,250,500,1000}'::numeric[], '{5,10,20,30,50,75,100}'::integer[], null, false, true),
  ('duelle_gewonnen', 'duell', 16, 'Duellsiege', '{n} Duelle gewonnen.', null, 'duell_siege', 'global', '{1,10,25,50,100,250,500}'::numeric[], '{5,10,20,30,50,75,100}'::integer[], null, false, true),
  ('siegesserie', 'duell', 17, 'Siegesserie', '{n} Duelle in Folge gewonnen.', null, 'duell_serie_max', 'global', '{3,5,10,20}'::numeric[], '{5,10,20,30}'::integer[], null, false, true),
  ('perfektes_duell', 'duell', 18, 'Perfektes Duell', '{n}-mal alle 15 Fragen richtig.', null, 'duell_perfekt', 'global', '{1,5,25}'::numeric[], '{5,10,20}'::integer[], null, false, true),
  ('duell_rang', 'duell', 19, 'Duell-Rang', 'Elo {n} erreicht.', null, 'duell_elo_max', 'global', '{1100,1200,1300,1400,1500,1600}'::numeric[], '{5,10,20,30,50,75}'::integer[], null, false, true),
  ('gruppe_gestartet', 'gemeinsam', 20, 'Herausforderer', '{n} Gruppen-Herausforderungen gestartet.', null, 'gruppen_gestartet', 'global', '{1,10,50}'::numeric[], '{5,10,20}'::integer[], null, false, true),
  ('gruppensieg', 'gemeinsam', 21, 'Gruppensieg', '{n}-mal eine Gruppe gewonnen (ab 3 Spielern).', null, 'gruppensiege', 'global', '{1,10,50,100}'::numeric[], '{5,10,20,30}'::integer[], null, false, true),
  ('volle_zehn', 'gemeinsam', 22, 'Volle Zehn', '{n}-mal alle Fragen einer Gruppe richtig.', null, 'volle_zehn', 'global', '{1,10}'::numeric[], '{5,10}'::integer[], null, false, true),
  ('freundesligen', 'gemeinsam', 23, 'Freundesligen', 'In {n} Freundesligen dabei.', null, 'ligen', 'global', '{1,3,5}'::numeric[], '{5,10,20}'::integer[], null, false, true),
  ('gruender', 'gemeinsam', 24, 'Gründer', 'Eine Freundesliga gegründet.', null, 'ligen_gegruendet', 'global', '{1}'::numeric[], '{10}'::integer[], 'freundesligen', false, true),
  ('mitspieler', 'gemeinsam', 25, 'Mitspieler', '{n} Mitspieler in deinen Freundesligen.', null, 'mitspieler', 'global', '{5,10,25,50,100}'::numeric[], '{5,10,20,30,50}'::integer[], null, false, true),
  ('liga_tagessieger', 'gemeinsam', 26, 'Liga-Tagessieger', '{n}-mal Tagessieger in einer Freundesliga.', null, 'liga_tagessiege', 'global', '{1,10,50,100}'::numeric[], '{5,10,20,30}'::integer[], null, false, true),
  ('werber', 'gemeinsam', 27, 'Werber', '{n} eingeladene Freunde spielen mit.', null, 'werber', 'global', '{1,5,25}'::numeric[], '{5,10,20}'::integer[], null, false, false),
  ('fruehzug', 'zuege', 28, 'Frühzug', '{n}-mal alle Fahrten im Frühzug.', null, 'fruehzug', 'global', '{1,5,25,100}'::numeric[], '{5,10,20,30}'::integer[], null, false, true),
  ('pendlerzug', 'zuege', 29, 'Pendlerzug', '{n}-mal alle Fahrten im Pendlerzug.', null, 'pendlerzug', 'global', '{1,10,50,200}'::numeric[], '{5,10,20,30}'::integer[], null, false, true),
  ('tageszug', 'zuege', 30, 'Mittags- & Feierabendzug', '{n}-mal ein Duell im Mittags- oder Feierabendzug beendet.', null, 'duell_fenster', 'global', '{10,50,200}'::numeric[], '{5,10,20}'::integer[], 'feierabendzug', false, true),
  ('mitternacht', 'geheim', 31, 'Fahrt um Mitternacht', 'Eine Fahrt zwischen 23:55 und 0:05 Uhr gestartet.', 'Fahr, wenn der Tag wechselt.', 'mitternacht', 'global', '{1}'::numeric[], '{5}'::integer[], null, true, true),
  ('fruehaufsteher', 'geheim', 32, 'Frühaufsteher', 'Eine offizielle Fahrt zwischen 4 und 6 Uhr morgens.', 'Wer früh aufsteht …', 'fruehaufsteher', 'global', '{1}'::numeric[], '{5}'::integer[], null, true, true),
  ('geblitzt', 'geheim', 33, 'Geblitzt', 'Zu schnell unterwegs – vom Radar erwischt.', 'Nicht zu schnell!', 'geblitzt', 'global', '{1}'::numeric[], '{0}'::integer[], null, true, true),
  ('punktlandung', 'geheim', 34, 'Punktlandung', 'Das Ziel genau getroffen – kaum ein Kilometer zu viel.', 'Genau ans Ziel.', 'punktlandung', 'global', '{1}'::numeric[], '{10}'::integer[], null, true, true),
  ('knapp_daneben', 'geheim', 35, 'Knapp daneben', 'Fast am Ziel – über 95 % geschafft, aber nicht angekommen.', 'So nah – und doch nicht.', 'knapp_daneben', 'global', '{1}'::numeric[], '{5}'::integer[], null, true, true),
  ('doppelrakete', 'geheim', 36, 'Doppelrakete', 'Zwei Raketen in einer Fahrt.', 'Einmal reicht nicht.', 'doppelrakete', 'global', '{1}'::numeric[], '{10}'::integer[], null, true, true),
  ('einsamer_wolf', 'geheim', 37, 'Einsamer Wolf', 'Als Einzige(r) des Tages eine anerkannte Antwort gegeben.', 'Allein mit deiner Antwort.', 'einsamer_wolf', 'global', '{1}'::numeric[], '{10}'::integer[], null, true, true),
  ('heimspiel', 'geheim', 38, 'Heimspiel', 'Von deinem Heimatbahnhof losgefahren.', 'Zu Hause ist es am schönsten.', 'heimspiel', 'global', '{1}'::numeric[], '{5}'::integer[], null, true, true),
  ('feiertag', 'geheim', 39, 'Feiertagsfahrer', 'An Weihnachten oder Neujahr gefahren.', 'Auch an Feiertagen unterwegs.', 'feiertag', 'global', '{1}'::numeric[], '{5}'::integer[], null, true, true),
  ('gleichstand', 'geheim', 40, 'Gleichstand', 'Ein Duell unentschieden beendet.', 'Keiner gewinnt.', 'duell_remis', 'global', '{1}'::numeric[], '{5}'::integer[], null, true, true),
  ('aufholjagd', 'geheim', 41, 'Aufholjagd', 'Ein Duell gewonnen, obwohl du nach 3 Runden hinten lagst.', 'Gib nie auf.', 'aufholjagd', 'global', '{1}'::numeric[], '{10}'::integer[], null, true, true)
on conflict (id) do nothing;

-- izvori Bahnpunkte, razina, zamjena (odluke 26. 11. vrijede i za postojeće ključeve)
update public.fortschritt_konfig set punkte = punkte || '{"fahrt_km_teiler": 20, "ziel": 10, "serie_7": 25, "rakete": 5, "antwort_anerkannt": 10, "duell_sieg": 15, "duell_remis": 8, "duell_niederlage": 3, "liga_tagessieg": 5, "gruppe_gespielt": 10, "gruppe_sieg": 20, "gruppe_min_fertig": 3, "gruppe_max_tag": 3, "min_fahrten_tag": 10, "stufe_basis": 50, "stufe_exponent": 1.6, "tausch_fahrschein": 200, "tausch_gruppe": 500}'::jsonb, geladen = now() where id = 1;

-- značke uz ime: stari oblik ('erfolg_id@liga') više ne postoji → isprazniti
update public.profiles set abzeichen = '{}'
 where cardinality(abzeichen) > 0
   and exists (select 1 from unnest(abzeichen) x where split_part(x, '@', 1) not in (select id from public.erfolg_familien));

-- ───────────────────────── razina igrača: Stufe + broj ─────────────────────────
create or replace function public.fs_stufe_ab(p_nr integer)
returns integer
language sql stable security definer set search_path = public
as $$
  select case when p_nr <= 1 then 0
              else round(coalesce(nullif((punkte->>'stufe_basis')::numeric, 0), 50)
                         * power(p_nr - 1, coalesce(nullif((punkte->>'stufe_exponent')::numeric, 0), 1.6)))::int end
    from public.fortschritt_konfig where id = 1;
$$;
revoke all on function public.fs_stufe_ab(integer) from public, anon, authenticated;

-- {nr, ab, naechste: {nr, ab} | null}
create or replace function public.fs_stufe(p_summe integer)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  pk jsonb := (select punkte from public.fortschritt_konfig where id = 1);
  b numeric := coalesce(nullif((pk->>'stufe_basis')::numeric, 0), 50);
  e numeric := coalesce(nullif((pk->>'stufe_exponent')::numeric, 0), 1.6);
  s integer := greatest(coalesce(p_summe, 0), 0);
  n integer;
begin
  n := least(greatest(floor(1 + power(s / b, 1 / e))::int, 1), 999);
  while n > 1 and public.fs_stufe_ab(n) > s loop n := n - 1; end loop;
  while n < 999 and public.fs_stufe_ab(n + 1) <= s loop n := n + 1; end loop;
  return jsonb_build_object('nr', n, 'ab', public.fs_stufe_ab(n),
                            'naechste', case when n < 999 then jsonb_build_object('nr', n + 1, 'ab', public.fs_stufe_ab(n + 1)) end);
end;
$$;
revoke all on function public.fs_stufe(integer) from public, anon, authenticated;

-- Guthaben = sve zarađene Bahnpunkte − zamijenjene
create or replace function public.fs_getauscht(p_user uuid)
returns integer
language sql stable security definer set search_path = public
as $$ select coalesce(sum(punkte), 0)::int from public.bahnpunkte_tausch where user_id = p_user; $$;
revoke all on function public.fs_getauscht(uuid) from public, anon, authenticated;

create or replace function public.fs_guthaben(p_user uuid)
returns integer
language sql stable security definer set search_path = public
as $$ select greatest(public.fs_summe(p_user) - public.fs_getauscht(p_user), 0); $$;
revoke all on function public.fs_guthaben(uuid) from public, anon, authenticated;

-- ───────────────────────── glavni izračun (idempotentno) ─────────────────────────
create or replace function public.fortschritt_berechnen(p_user uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  pk jsonb := (select punkte from public.fortschritt_konfig where id = 1);
  v_heute date := public.game_today();
  v_heimat text;
  r record;
  w jsonb;
  v_min integer;
  v_ligen integer;
  v_gmin integer;
  v_gmax integer;
begin
  if p_user is null or not exists (select 1 from public.profiles where id = p_user) then return; end if;
  if pk is null then return; end if;
  v_min := coalesce((pk->>'min_fahrten_tag')::int, 10);
  v_gmin := coalesce((pk->>'gruppe_min_fertig')::int, 3);
  v_gmax := coalesce((pk->>'gruppe_max_tag')::int, 3);
  v_ligen := greatest((select count(*) from public.spiele where aktiv)::int, 2);
  select heimat_station into v_heimat from public.profiles where id = p_user;

  -- 1) službene vožnje igrača (sve lige)
  create temp table if not exists _fs_j (
    id uuid, spiel text, offer bigint, datum date, origin text, destination text, stations text[], radar boolean,
    km numeric, proz numeric, roh numeric, station text, ids jsonb, start_ts timestamptz, ende_ts timestamptz,
    raketen integer, perfekt boolean) on commit drop;
  truncate _fs_j;
  insert into _fs_j
  select j.id, o.country, o.id, o.game_date, j.origin, j.destination, o.stations,
         coalesce((j.hin_result->>'radar')::boolean, false),
         coalesce((j.hin_result->>'km')::numeric, 0), coalesce((j.hin_result->>'proz')::numeric, 0),
         coalesce((j.hin_result->>'roh')::numeric, 0), j.hin_result->>'station',
         case when jsonb_typeof(j.hin_result->'ids') = 'array' then j.hin_result->'ids' else '[]'::jsonb end,
         coalesce(j.hin_started_at, j.hin_completed_at), j.hin_completed_at,
         (select count(*) from public.journey_answers a where a.journey_id = j.id and a.direction = 'hin' and a.vehicle = 'rakete')::int,
         (select count(*) >= 6 and count(*) = count(a.answer_index) from public.journey_answers a
           where a.journey_id = j.id and a.direction = 'hin')
    from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
   where j.owner_id = p_user and j.superseded_at is null;

  -- priznati predloženi odgovori
  create temp table if not exists _fs_aa (journey uuid, spiel text, pos integer, am timestamptz) on commit drop;
  truncate _fs_aa;
  insert into _fs_aa
  select j.id, j.spiel, a.position, j.ende_ts
    from _fs_j j join public.journey_answers a on a.journey_id = j.id
   where a.candidate_no is not null and not a.candidate_auto
     and exists (select 1 from public.answer_entries e join public.answer_reviews rv on rv.id = e.review_id
                  where e.journey_id = a.journey_id and e.direction = a.direction and e.position = a.position
                    and e.attempt_no = a.candidate_no and rv.status in ('heute', 'dauerhaft', 'alias'));

  -- 2) duel, grupni izazov, dnevne pobjede u Freundeslizi
  create temp table if not exists _fs_d (id uuid, beendet timestamptz, sieg boolean, remis boolean, ich integer, gegner integer, elo integer) on commit drop;
  truncate _fs_d;
  insert into _fs_d
  select d.id, d.beendet,
         (d.ergebnis = 'a' and d.spieler_a = p_user) or (d.ergebnis = 'b' and d.spieler_b = p_user),
         d.ergebnis = 'remis',
         case when d.spieler_a = p_user then d.punkte_a else d.punkte_b end,
         case when d.spieler_a = p_user then d.punkte_b else d.punkte_a end,
         case when d.spieler_a = p_user then d.elo_a_nachher else d.elo_b_nachher end
    from public.duelle d
   where d.status = 'beendet' and (d.spieler_a = p_user or d.spieler_b = p_user);

  create temp table if not exists _fs_g (id uuid, fertig timestamptz, gespielt boolean, sieg boolean, fertig_n integer, voll boolean, herausf boolean) on commit drop;
  truncate _fs_g;
  insert into _fs_g
  select g.id, t.fertig_um, t.status = 'fertig',
         t.status = 'fertig' and g.status in ('beendet', 'abgelaufen')
           and not exists (select 1 from public.gruppen_teilnehmer o
                            where o.gruppe_id = g.id and o.user_id <> p_user and o.status = 'fertig'
                              and (o.punkte > t.punkte or (o.punkte = t.punkte and o.zeit_ms < t.zeit_ms))),
         (select count(*) from public.gruppen_teilnehmer o where o.gruppe_id = g.id and o.status = 'fertig')::int,
         t.status = 'fertig'
           and (select count(*) from public.gruppen_antworten a where a.gruppe_id = g.id and a.user_id = p_user and a.richtig) >= cardinality(g.fragen),
         t.rolle = 'herausforderer'
    from public.gruppen_duelle g join public.gruppen_teilnehmer t on t.gruppe_id = g.id and t.user_id = p_user;

  create temp table if not exists _fs_ts (liga_id uuid, datum date) on commit drop;
  truncate _fs_ts;
  insert into _fs_ts
  with meine as (select m.liga_id from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id and l.archiviert_at is null
                  where m.user_id = p_user),
       f as (select ml.liga_id, j.daily_offer_id as offer, o.game_date as datum, j.owner_id,
                    coalesce((j.hin_result->>'radar')::boolean, false) as radar, coalesce((j.hin_result->>'proz')::numeric, 0) as proz
               from meine ml
               join public.liga_mitglieder m on m.liga_id = ml.liga_id
               join public.journeys j on j.owner_id = m.user_id and j.superseded_at is null
               join public.daily_offers o on o.id = j.daily_offer_id and o.country = 'de' and o.game_date < v_heute),
       t as (select liga_id, offer, count(*) as n, max(proz) filter (where not radar) as mx from f group by 1, 2)
  select f.liga_id, f.datum from f join t on t.liga_id = f.liga_id and t.offer = f.offer
   where f.owner_id = p_user and not f.radar and t.n >= 3 and f.proz = t.mx and f.proz > 0;

  -- 3) metrike – zajedno za sve lige ('global')
  w := (select jsonb_build_object(
          'fahrten', count(*) filter (where not radar),
          'ziele', count(*) filter (where not radar and station = destination),
          'km', round(coalesce(sum(km) filter (where not radar), 0)),
          'raketen', coalesce(sum(raketen) filter (where not radar), 0),
          'perfekt', count(*) filter (where not radar and perfekt),
          'geblitzt', count(*) filter (where radar),
          'mitternacht', count(*) filter (where (start_ts at time zone 'Europe/Berlin')::time >= time '23:55'
                                             or (start_ts at time zone 'Europe/Berlin')::time < time '00:05'),
          'fruehaufsteher', count(*) filter (where not radar and (ende_ts at time zone 'Europe/Berlin')::time >= time '04:00'
                                                and (ende_ts at time zone 'Europe/Berlin')::time < time '06:00'),
          'punktlandung', count(*) filter (where not radar and station = destination and roh > 0 and roh <= km * 1.005),
          'knapp_daneben', count(*) filter (where not radar and station is distinct from destination and proz >= 95),
          'doppelrakete', count(*) filter (where not radar and raketen >= 2),
          'heimspiel', count(*) filter (where v_heimat is not null and origin = v_heimat),
          'feiertag', count(*) filter (where to_char(datum, 'MM-DD') in ('12-24', '12-25', '12-26', '01-01')),
          'antworten_anerkannt', (select count(*) from _fs_aa),
          'serie_max', (select coalesce(max(n), 0) from (
                          select count(*) n from (
                            select datum - (row_number() over (order by datum))::int as g
                              from (select distinct datum from _fs_j x where not x.radar) d) y
                           group by g) z),
          'grosser_tag', (select count(*) from (select datum from _fs_j x where not x.radar group by datum
                                                  having count(distinct spiel) >= v_ligen) z),
          'regio_ligen', (select count(distinct x.spiel) from _fs_j x join public.spiele s on s.id = x.spiel and s.art = 'regio'
                           where not x.radar))
        from _fs_j);

  -- zatvoreni dani s dovoljno vožnji: Rarität, Einsamer Wolf, Tagesbester
  w := w || (
    with tage as (select x.offer, x.id, x.proz from _fs_j x
                   where x.datum < v_heute and not x.radar
                     and (select count(*) from public.journeys q where q.daily_offer_id = x.offer and q.superseded_at is null) >= v_min),
         cnt as (select q.daily_offer_id as offer, a.question_id, a.answer_index, count(distinct q.owner_id) as n
                   from public.journey_answers a join public.journeys q on q.id = a.journey_id
                  where q.daily_offer_id in (select offer from tage) and q.superseded_at is null
                    and a.direction = 'hin' and a.answer_index is not null
                  group by 1, 2, 3),
         mine as (select t.offer, a.question_id, a.answer_index from tage t
                    join public.journey_answers a on a.journey_id = t.id and a.direction = 'hin' and a.answer_index is not null),
         m as (select mine.offer, c.n, (select min(c2.n) from cnt c2 where c2.offer = mine.offer) as mn
                 from mine join cnt c on c.offer = mine.offer and c.question_id = mine.question_id and c.answer_index = mine.answer_index)
    select jsonb_build_object(
      'einsamer_wolf', count(distinct m.offer) filter (where m.n = 1),
      'seltenste', count(distinct m.offer) filter (where m.n = m.mn),
      'tagesbester', (select count(*) from tage t
                       where t.proz > 0
                         and t.proz >= (select max(coalesce((q.hin_result->>'proz')::numeric, 0)) from public.journeys q
                                         where q.daily_offer_id = t.offer and q.superseded_at is null
                                           and not coalesce((q.hin_result->>'radar')::boolean, false))))
      from m);

  w := w || jsonb_build_object(
    'duelle', (select count(*) from _fs_d),
    'duell_siege', (select count(*) from _fs_d where sieg),
    'duell_remis', (select count(*) from _fs_d where remis),
    'duell_perfekt', (select count(*) from _fs_d where ich >= 15),
    'duell_serie_max', (select coalesce(max(n), 0) from (
                          select count(*) n from (
                            select sieg, sum(case when sieg then 0 else 1 end) over (order by beendet, id) as g from _fs_d) x
                           where sieg group by g) y),
    'duell_elo_max', (select coalesce(max(elo), 0) from _fs_d),
    'aufholjagd', (select count(*) from _fs_d d where d.sieg
                     and (select count(*) from public.duell_antworten a where a.duell_id = d.id and a.user_id = p_user and a.runde <= 3 and a.richtig)
                       < (select count(*) from public.duell_antworten a where a.duell_id = d.id and a.user_id <> p_user and a.runde <= 3 and a.richtig)),
    'gruppen_gestartet', (select count(*) from _fs_g where herausf),
    'gruppensiege', (select count(*) from _fs_g where sieg and fertig_n >= v_gmin),
    'volle_zehn', (select count(*) from _fs_g where voll),
    'ligen', (select count(*) from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id and l.archiviert_at is null where m.user_id = p_user),
    'ligen_gegruendet', (select count(*) from public.ligen l where l.besitzer = p_user and l.archiviert_at is null),
    'mitspieler', (select count(distinct m2.user_id) from public.liga_mitglieder m1
                     join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id and m2.user_id <> p_user
                     join public.ligen l on l.id = m1.liga_id and l.archiviert_at is null
                    where m1.user_id = p_user),
    'liga_tagessiege', (select count(*) from _fs_ts),
    'werber', 0,
    'fruehzug', (select count(*) from public.fahrscheine where user_id = p_user and grund = 'fahrten' and fenster = 'fruehzug'),
    'pendlerzug', (select count(*) from public.fahrscheine where user_id = p_user and grund = 'fahrten' and fenster = 'pendlerzug'),
    'duell_fenster', (select count(*) from public.fahrscheine where user_id = p_user and grund = 'fenster'));
  insert into public.fortschritt_stand (user_id, spiel, werte, aktualisiert) values (p_user, 'global', w, now())
    on conflict (user_id, spiel) do update set werte = excluded.werte, aktualisiert = now();

  -- 4) karta po ligi: osvojena polja, kolodvori, cijele savezne zemlje
  for r in select distinct spiel from _fs_j loop
    w := (
      with ids as (select distinct jsonb_array_elements_text(x.ids) as id from _fs_j x where x.spiel = r.spiel and not x.radar),
           f as (select * from public.spiel_felder sf where sf.spiel = r.spiel),
           b as (select f.bl, bool_and(f.id in (select id from ids)) as alle from f where f.bl is not null group by f.bl)
      select jsonb_build_object(
        'flaeche_proz', case when (select sum(km2) from f) > 0
                             then round(100.0 * coalesce((select sum(km2) from f where f.id in (select id from ids)), 0) / (select sum(km2) from f), 1)
                             else 0 end,
        'bahnhoefe_proz', case when (select count(*) from f) > 0
                               then round(100.0 * (select count(*) from f where f.id in (select id from ids)) / (select count(*) from f), 1)
                               else 0 end,
        'laender_ganz', case when (select count(*) from b) > 0 and (select bool_and(alle) from b) then 999
                             else (select count(*) from b where alle) end));
    insert into public.fortschritt_stand (user_id, spiel, werte, aktualisiert) values (p_user, r.spiel, w, now())
      on conflict (user_id, spiel) do update set werte = excluded.werte, aktualisiert = now();
  end loop;

  -- 5) dosegnute razine (nikad se ne brišu)
  insert into public.erfolg_stufen_erreicht (user_id, familie, spiel, stufe)
  select p_user, f.id, st.spiel, k.k
    from public.erfolg_familien f
    join public.fortschritt_stand st on st.user_id = p_user
                                    and ((f.scope = 'global' and st.spiel = 'global') or (f.scope = 'liga' and st.spiel <> 'global'))
    cross join lateral generate_subscripts(f.stufen, 1) k(k)
   where f.aktiv and coalesce((st.werte->>f.metrik)::numeric, 0) >= f.stufen[k.k]
  on conflict do nothing;

  -- 6) Bahnpunkte: željeno stanje → punkte_buchungen (ispravci i brisanja, npr. nakon preračuna)
  create temp table if not exists _fs_soll (spiel text, quelle text, ref text, punkte integer, am timestamptz) on commit drop;
  truncate _fs_soll;
  insert into _fs_soll
  select spiel, 'fahrt', id::text, round(km / greatest(coalesce((pk->>'fahrt_km_teiler')::numeric, 20), 1))::int, ende_ts
    from _fs_j where not radar and km > 0;
  insert into _fs_soll
  select spiel, 'ziel', id::text, coalesce((pk->>'ziel')::int, 0), ende_ts from _fs_j where not radar and station = destination;
  insert into _fs_soll
  select spiel, 'rakete', id::text, raketen * coalesce((pk->>'rakete')::int, 0), ende_ts from _fs_j where not radar and raketen > 0;
  insert into _fs_soll
  select spiel, 'serie', spiel || ':' || datum, coalesce((pk->>'serie_7')::int, 0), (datum + time '12:00') at time zone 'Europe/Berlin'
    from (select spiel, datum, row_number() over (partition by spiel, g order by datum) as n
            from (select spiel, datum, datum - (row_number() over (partition by spiel order by datum))::int as g
                    from (select distinct spiel, datum from _fs_j where not radar) d) x) y
   where n % 7 = 0;
  insert into _fs_soll
  select spiel, 'antwort', journey || ':' || pos, coalesce((pk->>'antwort_anerkannt')::int, 0), am from _fs_aa;
  insert into _fs_soll
  select 'global', 'duell', id::text,
         case when sieg then coalesce((pk->>'duell_sieg')::int, 0) when remis then coalesce((pk->>'duell_remis')::int, 0)
              else coalesce((pk->>'duell_niederlage')::int, 0) end,
         beendet
    from _fs_d;
  insert into _fs_soll
  select 'de', 'liga', liga_id || ':' || datum, coalesce((pk->>'liga_tagessieg')::int, 0), (datum + time '23:00') at time zone 'Europe/Berlin'
    from _fs_ts;
  -- grupni izazov: odigran + 1. mjesto (od v_gmin gotovih), najviše v_gmax izazova dnevno
  insert into _fs_soll
  select 'global', 'gruppe', id::text, coalesce((pk->>'gruppe_gespielt')::int, 0), fertig
    from (select g.*, row_number() over (partition by (g.fertig at time zone 'Europe/Berlin')::date order by g.fertig, g.id) as n
            from _fs_g g where g.gespielt and g.fertig is not null) x
   where n <= v_gmax;
  insert into _fs_soll
  select 'global', 'gruppe', id || ':sieg', coalesce((pk->>'gruppe_sieg')::int, 0), fertig
    from (select g.*, row_number() over (partition by (g.fertig at time zone 'Europe/Berlin')::date order by g.fertig, g.id) as n
            from _fs_g g where g.gespielt and g.fertig is not null) x
   where n <= v_gmax and sieg and fertig_n >= v_gmin;
  -- razine Erfolga
  insert into _fs_soll
  select es.spiel, 'erfolg', es.familie || ':' || es.stufe, coalesce(f.punkte[es.stufe], 0), es.am
    from public.erfolg_stufen_erreicht es join public.erfolg_familien f on f.id = es.familie
   where es.user_id = p_user and coalesce(f.punkte[es.stufe], 0) > 0;
  delete from _fs_soll where punkte <= 0;

  delete from public.punkte_buchungen b
   where b.user_id = p_user
     and not exists (select 1 from _fs_soll s where s.spiel = b.spiel and s.quelle = b.quelle and s.ref = b.ref);
  insert into public.punkte_buchungen (user_id, spiel, quelle, ref, punkte, am)
  select p_user, spiel, quelle, ref, max(punkte), min(am) from _fs_soll group by spiel, quelle, ref
  on conflict (user_id, spiel, quelle, ref) do update set punkte = excluded.punkte, am = excluded.am
   where public.punkte_buchungen.punkte is distinct from excluded.punkte or public.punkte_buchungen.am is distinct from excluded.am;
end;
$$;
revoke all on function public.fortschritt_berechnen(uuid) from public, anon, authenticated;
grant execute on function public.fortschritt_berechnen(uuid) to service_role;

-- novi okidači: grupni izazov (Bahnpunkte, Erfolge) i karte iz prozora (Frühzug, Pendlerzug, Mittags-/Feierabendzug)
create or replace function public.fs_trg_gruppe()
returns trigger
language plpgsql security definer set search_path = public
as $$
declare u uuid;
begin
  if tg_table_name = 'gruppen_teilnehmer' then
    if new.status = 'fertig' and old.status is distinct from 'fertig' then perform public.fortschritt_sicher(new.user_id); end if;
  elsif new.status is distinct from old.status and new.status in ('beendet', 'abgelaufen') then
    for u in select user_id from public.gruppen_teilnehmer where gruppe_id = new.id and status = 'fertig' loop
      perform public.fortschritt_sicher(u);
    end loop;
  end if;
  return null;
end;
$$;
drop trigger if exists fs_gruppe_t on public.gruppen_teilnehmer;
create trigger fs_gruppe_t after update of status on public.gruppen_teilnehmer for each row execute function public.fs_trg_gruppe();
drop trigger if exists fs_gruppe_d on public.gruppen_duelle;
create trigger fs_gruppe_d after update of status on public.gruppen_duelle for each row execute function public.fs_trg_gruppe();

create or replace function public.fs_trg_fenster()
returns trigger
language plpgsql security definer set search_path = public
as $$
begin
  if new.fenster is not null then perform public.fortschritt_sicher(new.user_id); end if;
  return null;
end;
$$;
drop trigger if exists fs_fenster on public.fahrscheine;
create trigger fs_fenster after insert on public.fahrscheine for each row execute function public.fs_trg_fenster();

-- ───────────────────────── za igru (RPC) ─────────────────────────
-- moj napredak: gesamt, Guthaben, Stufe, ovaj mjesec, po ligi, zadnje stavke, povijest 30 dana, obitelji Erfolga, značke, zamjena
create or replace function public.mein_fortschritt()
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_summe integer;
  v_monat date := date_trunc('month', public.game_today())::date;
  pk jsonb := (select punkte from public.fortschritt_konfig where id = 1);
  v_spieler integer;
begin
  if v_uid is null then return null; end if;
  v_summe := public.fs_summe(v_uid);
  v_spieler := greatest((select count(*) from public.fortschritt_stand
                          where spiel = 'global' and coalesce((werte->>'fahrten')::int, 0) + coalesce((werte->>'duelle')::int, 0) > 0)::int, 1);
  return jsonb_build_object(
    'summe', v_summe,
    'guthaben', public.fs_guthaben(v_uid),
    'getauscht', public.fs_getauscht(v_uid),
    'stufe', public.fs_stufe(v_summe),
    'monat', (select coalesce(sum(punkte), 0) from public.punkte_buchungen
               where user_id = v_uid and (am at time zone 'Europe/Berlin')::date >= v_monat),
    'pro_spiel', coalesce((select jsonb_object_agg(spiel, s) from (
                   select spiel, sum(punkte)::int s from public.punkte_buchungen where user_id = v_uid group by spiel) x), '{}'::jsonb),
    'letzte', coalesce((select jsonb_agg(jsonb_build_object('spiel', spiel, 'quelle', quelle, 'punkte', punkte, 'am', am,
                                                            'erfolg', case when quelle = 'erfolg' then split_part(ref, ':', 1) end,
                                                            'stufe', case when quelle = 'erfolg' then nullif(split_part(ref, ':', 2), '')::int end)
                                         order by am desc)
                          from (select * from public.punkte_buchungen where user_id = v_uid order by am desc limit 15) b), '[]'::jsonb),
    'verlauf', coalesce((select jsonb_agg(jsonb_build_object('tag', tag, 'quelle', quelle, 'punkte', p) order by tag desc, p desc)
                           from (select (am at time zone 'Europe/Berlin')::date as tag, quelle, sum(punkte)::int as p
                                   from public.punkte_buchungen where user_id = v_uid and am > now() - interval '30 days'
                                  group by 1, 2) x), '[]'::jsonb),
    'tausch_liste', coalesce((select jsonb_agg(jsonb_build_object('art', art, 'anzahl', anzahl, 'punkte', punkte, 'am', am) order by am desc)
                                from (select * from public.bahnpunkte_tausch where user_id = v_uid order by am desc limit 10) t), '[]'::jsonb),
    'familien', coalesce((
      select jsonb_agg(jsonb_build_object(
               'id', f.id, 'gruppe', f.gruppe, 'ikona', coalesce(nullif(f.ikona, ''), f.id), 'scope', f.scope, 'spiel', sp.spiel,
               'geheim', f.geheim,
               'verdeckt', f.geheim and er.max is null,
               'name', case when f.geheim and er.max is null then null else f.name end,
               'text', case when f.geheim and er.max is null then null else f.text end,
               'hinweis', case when f.geheim and er.max is null then f.hinweis end,
               'stufen', case when f.geheim and er.max is null then null else to_jsonb(f.stufen) end,
               'punkte', case when f.geheim and er.max is null then null else to_jsonb(f.punkte) end,
               'wert', case when f.geheim and er.max is null then null else coalesce((st.werte->>f.metrik)::numeric, 0) end,
               'stufe', coalesce(er.max, 0),
               'erreicht', coalesce(er.liste, '[]'::jsonb),
               'selten', (select jsonb_object_agg(s.stufe, round(100.0 * s.n / v_spieler, 1))
                            from (select x.stufe, count(*) as n from public.erfolg_stufen_erreicht x
                                   where x.familie = f.id and x.spiel = sp.spiel group by x.stufe) s))
             order by f.reihenfolge, sp.spiel <> 'de', sp.spiel)
        from public.erfolg_familien f
        cross join lateral (select 'global'::text as spiel where f.scope = 'global'
                            union all
                            select s.spiel from (select distinct x.spiel from public.fortschritt_stand x where x.user_id = v_uid and x.spiel <> 'global'
                                                 union select 'de') s
                             where f.scope = 'liga') sp
        left join public.fortschritt_stand st on st.user_id = v_uid and st.spiel = sp.spiel
        left join lateral (select max(x.stufe)::int as max, jsonb_agg(jsonb_build_object('stufe', x.stufe, 'am', x.am) order by x.stufe) as liste
                             from public.erfolg_stufen_erreicht x
                            where x.user_id = v_uid and x.familie = f.id and x.spiel = sp.spiel) er on true
       where f.aktiv), '[]'::jsonb),
    'spieler', v_spieler,
    'abzeichen', (select abzeichen from public.profiles where id = v_uid),
    'tausch', jsonb_build_object(
      'fahrschein', coalesce((pk->>'tausch_fahrschein')::int, 200),
      'gruppe', coalesce((pk->>'tausch_gruppe')::int, 500),
      'platz', greatest(public.fs_wert('frei_max') - public.fs_frei_bestand(v_uid, false), 0),
      'platz_gruppe', greatest(public.fs_wert('gruppe_max') - public.fs_frei_bestand(v_uid, true), 0),
      'tage', public.fs_wert('frei_tage'),
      'konto', public.ist_angemeldet(v_uid)));
end;
$$;
revoke all on function public.mein_fortschritt() from public, anon;
grant execute on function public.mein_fortschritt() to authenticated;

-- značke igrača (do 3): [{ikona, gruppe, stufe, name}]
create or replace function public.abzeichen_info(p_user uuid)
returns jsonb
language sql stable security definer set search_path = public
as $$
  select coalesce(jsonb_agg(jsonb_build_object(
           'ikona', coalesce(nullif(f.ikona, ''), f.id), 'gruppe', f.gruppe, 'name', f.name,
           'stufe', (select max(x.stufe) from public.erfolg_stufen_erreicht x
                      where x.user_id = p_user and x.familie = f.id and x.spiel = split_part(t.x, '@', 2))) order by t.o), '[]'::jsonb)
    from public.profiles p
    cross join lateral unnest(p.abzeichen) with ordinality t(x, o)
    join public.erfolg_familien f on f.id = split_part(t.x, '@', 1)
   where p.id = p_user;
$$;
revoke all on function public.abzeichen_info(uuid) from public, anon, authenticated;

-- do 3 značke uz ime: 'familie@spiel', samo dosegnute (barem 1. razina)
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
                  where ee.user_id = v_uid and ee.familie = split_part(x, '@', 1) and ee.spiel = split_part(x, '@', 2));
  if cardinality(v) > 3 then raise exception 'Höchstens 3 Abzeichen.' using errcode = 'P0001'; end if;
  update public.profiles set abzeichen = v where id = v_uid;
  return v;
end;
$$;
revoke all on function public.abzeichen_setzen(text[]) from public, anon;
grant execute on function public.abzeichen_setzen(text[]) to authenticated;

-- razina i značke drugih igrača (samo igrači s kojima dijelim ligu ili duel)
create or replace function public.spieler_info(p_users uuid[])
returns jsonb
language sql stable security definer set search_path = public
as $$
  with ich as (select (select auth.uid()) as id),
       erlaubt as (
         select u from unnest(coalesce(p_users, '{}')) u, ich
          where u = ich.id
             or exists (select 1 from public.liga_mitglieder m1 join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id
                         where m1.user_id = ich.id and m2.user_id = u)
             or exists (select 1 from public.duelle d
                         where (d.spieler_a = ich.id and d.spieler_b = u) or (d.spieler_b = ich.id and d.spieler_a = u)))
  select coalesce(jsonb_object_agg(e.u, jsonb_build_object(
           'summe', public.fs_summe(e.u),
           'stufe', public.fs_stufe(public.fs_summe(e.u)) - 'naechste',
           'abzeichen', public.abzeichen_info(e.u))), '{}'::jsonb)
    from erlaubt e;
$$;
revoke all on function public.spieler_info(uuid[]) from public, anon;
grant execute on function public.spieler_info(uuid[]) to authenticated;

-- Tagesbilanz: Bahnpunkte za moju vožnju dana i nove razine Erfolga
create or replace function public.fahrt_punkte(p_spiel text, p_datum date)
returns jsonb
language sql stable security definer set search_path = public
as $$
  with ich as (select (select auth.uid()) as id),
       j as (select j.id, j.hin_completed_at from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id, ich
              where j.owner_id = ich.id and j.superseded_at is null and o.country = p_spiel and o.game_date = p_datum)
  select jsonb_build_object(
    'punkte', coalesce((select sum(b.punkte) from public.punkte_buchungen b, ich, j
                         where b.user_id = ich.id and b.spiel = p_spiel
                           and (b.ref = j.id::text or b.ref like j.id::text || ':%' or b.ref = p_spiel || ':' || p_datum)), 0),
    'posten', coalesce((select jsonb_agg(jsonb_build_object('quelle', b.quelle, 'punkte', b.punkte))
                          from public.punkte_buchungen b, ich, j
                         where b.user_id = ich.id and b.spiel = p_spiel
                           and (b.ref = j.id::text or b.ref like j.id::text || ':%' or b.ref = p_spiel || ':' || p_datum)), '[]'::jsonb),
    'neue_erfolge', coalesce((select jsonb_agg(jsonb_build_object('id', f.id, 'ikona', coalesce(nullif(f.ikona, ''), f.id), 'gruppe', f.gruppe,
                                                                  'name', f.name, 'stufe', x.stufe, 'punkte', coalesce(f.punkte[x.stufe], 0))
                                               order by f.reihenfolge, x.stufe)
                                from public.erfolg_stufen_erreicht x join public.erfolg_familien f on f.id = x.familie, ich, j
                               where x.user_id = ich.id and x.spiel in (p_spiel, 'global')
                                 and x.am >= j.hin_completed_at - interval '2 minutes'
                                 and x.am <= j.hin_completed_at + interval '10 minutes'), '[]'::jsonb),
    'summe', public.fs_summe((select id from ich)),
    'stufe', public.fs_stufe(public.fs_summe((select id from ich))));
$$;
revoke all on function public.fahrt_punkte(text, date) from public, anon;
grant execute on function public.fahrt_punkte(text, date) to authenticated;

-- zamjena Guthabena za karte: 200 = 1 Fahrschein, 500 = 1 Gruppenfahrschein; vrijede kao besplatne (rok i zaliha kao besplatne)
create or replace function public.bahnpunkte_tauschen(p_art text, p_anzahl integer)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  pk jsonb := (select punkte from public.fortschritt_konfig where id = 1);
  v_n integer := coalesce(p_anzahl, 0);
  v_gruppe boolean := p_art = 'gruppe';
  v_preis integer;
  v_kosten integer;
  v_platz integer;
  v_fs uuid;
begin
  if v_uid is null or not public.ist_angemeldet(v_uid) then raise exception 'bp:konto' using errcode = 'P0001'; end if;
  if p_art is null or p_art not in ('fahrschein', 'gruppe') or v_n < 1 or v_n > 50 then raise exception 'bp:anzahl' using errcode = 'P0001'; end if;
  v_preis := greatest(coalesce((pk->>case when v_gruppe then 'tausch_gruppe' else 'tausch_fahrschein' end)::int, 0), 1);
  v_kosten := v_preis * v_n;
  perform pg_advisory_xact_lock(hashtext('bp_tausch:' || v_uid::text));
  if public.fs_guthaben(v_uid) < v_kosten then raise exception 'bp:guthaben' using errcode = 'P0001'; end if;
  perform public.fahrscheine_auffuellen(v_uid);
  v_platz := greatest(public.fs_wert(case when v_gruppe then 'gruppe_max' else 'frei_max' end) - public.fs_frei_bestand(v_uid, v_gruppe), 0);
  if v_n > v_platz then raise exception 'bp:zaliha' using errcode = 'P0001'; end if;
  insert into public.fahrscheine (user_id, art, grund, gruppe, menge, rest, gueltig_bis)
  values (v_uid, 'frei', 'tausch', v_gruppe, v_n, v_n, now() + make_interval(days => public.fs_wert('frei_tage')))
  returning id into v_fs;
  insert into public.bahnpunkte_tausch (user_id, art, anzahl, punkte, fahrschein_id) values (v_uid, p_art, v_n, v_kosten, v_fs);
  return jsonb_build_object('guthaben', public.fs_guthaben(v_uid), 'anzahl', v_n, 'punkte', v_kosten);
end;
$$;
revoke all on function public.bahnpunkte_tauschen(text, integer) from public, anon;
grant execute on function public.bahnpunkte_tauschen(text, integer) to authenticated;

-- DSGVO izvoz: + razine Erfolga i zamjene
create or replace function public.daten_export_fortschritt()
returns jsonb
language sql stable security definer set search_path = public
as $$
  select jsonb_build_object(
    'bahnpunkte', coalesce((select jsonb_agg(jsonb_build_object('spiel', spiel, 'quelle', quelle, 'punkte', punkte, 'am', am) order by am)
                              from public.punkte_buchungen where user_id = (select auth.uid())), '[]'::jsonb),
    'erfolge', coalesce((select jsonb_agg(jsonb_build_object('erfolg', familie, 'spiel', spiel, 'stufe', stufe, 'am', am) order by am)
                           from public.erfolg_stufen_erreicht where user_id = (select auth.uid())), '[]'::jsonb),
    'erfolge_alt', coalesce((select jsonb_agg(jsonb_build_object('erfolg', erfolg_id, 'spiel', spiel, 'am', am) order by am)
                               from public.erfolge_erreicht where user_id = (select auth.uid())), '[]'::jsonb),
    'tausch', coalesce((select jsonb_agg(jsonb_build_object('art', art, 'anzahl', anzahl, 'punkte', punkte, 'am', am) order by am)
                          from public.bahnpunkte_tausch where user_id = (select auth.uid())), '[]'::jsonb),
    'abzeichen', (select abzeichen from public.profiles where id = (select auth.uid())));
$$;
revoke all on function public.daten_export_fortschritt() from public, anon;
grant execute on function public.daten_export_fortschritt() to authenticated;

-- kartica igrača (37-03): značke u novom obliku – ostalo nepromijenjeno
create or replace function public.spieler_karte(p_user uuid)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  k jsonb := public.duell_konst();
  pr public.profiles;
  v_abo boolean;
  v_stufe text;
  v_liga boolean;
  v_nah boolean;
  v_privat boolean;
  v_ich boolean;
begin
  if v_uid is null then raise exception 'spieler_karte_ohne_sitzung' using errcode = 'P0001'; end if;
  select * into pr from public.profiles where id = p_user;
  if pr.id is null then raise exception 'spieler_karte_unbekannt' using errcode = 'P0001'; end if;
  v_ich := p_user = v_uid;
  v_abo := public.recht(v_uid, 'premium');
  v_stufe := case when v_abo then 'abo' when public.ist_angemeldet(v_uid) then 'konto' else 'gast' end;
  v_liga := v_ich or exists (select 1 from public.liga_mitglieder m1
                               join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id
                               join public.ligen l on l.id = m1.liga_id and l.archiviert_at is null
                              where m1.user_id = v_uid and m2.user_id = p_user);
  v_nah := v_liga or exists (select 1 from public.duelle d
                              where (d.spieler_a = v_uid and d.spieler_b = p_user) or (d.spieler_a = p_user and d.spieler_b = v_uid));
  v_privat := coalesce(pr.statistik_privat, false) and not v_ich;
  return jsonb_build_object(
    'user', p_user,
    'name', public.anzeige_name(p_user),
    'ich', v_ich,
    'gast', not public.ist_angemeldet(p_user),
    'sicht', v_stufe,
    'stufe', public.fs_stufe(public.fs_summe(p_user)) - 'naechste',
    'abzeichen', public.abzeichen_info(p_user),
    'duell', coalesce((select jsonb_build_object('rating', w.rating, 'duelle', w.duelle, 'siege', w.siege, 'remis', w.remis, 'niederlagen', w.niederlagen)
                         from public.duell_wertung w where w.user_id = p_user),
                      jsonb_build_object('rating', (k->>'elo_start')::int, 'duelle', 0, 'siege', 0, 'remis', 0, 'niederlagen', 0)),
    'ligen', case when v_liga and not v_ich then coalesce((
               select jsonb_agg(jsonb_build_object('id', l.id, 'name', l.name) order by l.name)
                 from public.ligen l
                 join public.liga_mitglieder m1 on m1.liga_id = l.id and m1.user_id = v_uid
                 join public.liga_mitglieder m2 on m2.liga_id = l.id and m2.user_id = p_user
                where l.archiviert_at is null), '[]'::jsonb) else '[]'::jsonb end,
    'blockiert', exists (select 1 from public.blockiert b where b.user_id = v_uid and b.blockiert = p_user),
    'duell_offen', (select d.id from public.duelle d
                     where d.status in ('angefragt', 'angebot', 'laeuft')
                       and least(d.spieler_a, d.spieler_b) = least(v_uid, p_user) and greatest(d.spieler_a, d.spieler_b) = greatest(v_uid, p_user)
                     limit 1),
    -- Konto i Abo
    'bahnpunkte', case when v_stufe <> 'gast' then public.fs_summe(p_user) end,
    'heimat', case when v_stufe <> 'gast' and v_nah then coalesce(nullif(pr.heimat_ort, ''), pr.heimat_station) end,
    'heimat_station', case when v_stufe <> 'gast' and v_nah and coalesce(pr.heimat_ort, '') = '' then pr.heimat_station end,
    'h2h', case when v_stufe <> 'gast' and not v_ich then
             (select jsonb_build_object('s', count(*) filter (where b.erg = 's'), 'r', count(*) filter (where b.erg = 'r'),
                                        'n', count(*) filter (where b.erg = 'n'))
                from public.duell_beendete(v_uid) b where b.gegner = p_user) end,
    'heute', case when v_stufe <> 'gast' and v_liga then
               (select jsonb_build_object('von', j.origin, 'nach', j.destination, 'station', j.hin_result->>'station',
                                          'km', (j.hin_result->>'km')::numeric, 'radar', coalesce((j.hin_result->>'radar')::boolean, false),
                                          'proz', case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else (j.hin_result->>'proz')::numeric end)
                  from public.daily_offers o
                  join public.journeys j on j.daily_offer_id = o.id and j.owner_id = p_user and j.superseded_at is null
                 where o.country = 'de' and o.game_date = public.game_today() limit 1) end,
    -- samo Abo, osim ako je igrač sakrio detaljnu statistiku
    'privat', v_privat and v_stufe = 'abo',
    'details', case when v_stufe = 'abo' and not v_privat then jsonb_build_object(
                 'fahrten', (select count(*) from public.journeys j where j.owner_id = p_user and j.superseded_at is null and j.hin_result is not null),
                 'schnitt', (select round(avg(case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else (j.hin_result->>'proz')::numeric end), 1)
                               from public.journeys j where j.owner_id = p_user and j.superseded_at is null and j.hin_result is not null),
                 'beste', (select max((j.hin_result->>'proz')::numeric) from public.journeys j
                            where j.owner_id = p_user and j.superseded_at is null and not coalesce((j.hin_result->>'radar')::boolean, false)),
                 'treffer', (select case when count(*) > 0 then round((count(*) filter (where a.richtig))::numeric / count(*), 3) end
                               from public.duell_antworten a where a.user_id = p_user and a.richtig is not null),
                 'thema', (select jsonb_build_object('bereich', t.bereich, 'n', t.n, 'r', t.r) from public.duell_themen_stat(p_user) t
                            where t.n >= 6 order by t.r::numeric / t.n desc, t.n desc limit 1)) end
  );
end;
$$;
revoke all on function public.spieler_karte(uuid) from public, anon;
grant execute on function public.spieler_karte(uuid) to authenticated;

-- ───────────────────────── admin: Erfolge, izvori Bahnpunkte, razine, zamjena ─────────────────────────
create or replace function public.admin_erfolge()
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'familien', coalesce((select jsonb_agg(jsonb_build_object(
                  'id', f.id, 'gruppe', f.gruppe, 'reihenfolge', f.reihenfolge, 'name', f.name, 'text', f.text, 'hinweis', f.hinweis,
                  'metrik', f.metrik, 'scope', f.scope, 'stufen', to_jsonb(f.stufen), 'punkte', to_jsonb(f.punkte),
                  'ikona', coalesce(nullif(f.ikona, ''), f.id), 'geheim', f.geheim, 'aktiv', f.aktiv, 'geaendert', f.geaendert,
                  'erreicht', (select jsonb_object_agg(s.stufe, s.n) from (select stufe, count(distinct user_id) as n
                                 from public.erfolg_stufen_erreicht x where x.familie = f.id group by stufe) s))
                  order by f.reihenfolge) from public.erfolg_familien f), '[]'::jsonb),
    'konfig', (select punkte from public.fortschritt_konfig where id = 1),
    'stufen_beispiel', (select jsonb_agg(jsonb_build_object('nr', n, 'ab', public.fs_stufe_ab(n)) order by n)
                          from unnest(array[2, 5, 10, 20, 30, 50, 75, 99]) n),
    'spieler', (select count(*) from public.fortschritt_stand where spiel = 'global'));
end;
$$;
revoke all on function public.admin_erfolge() from public, anon;
grant execute on function public.admin_erfolge() to authenticated;

-- jedna obitelj: name, text, hinweis, stufen [..], punkte [..], geheim, aktiv, reihenfolge
create or replace function public.admin_erfolg_setzen(p jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_id text := p->>'id';
  v_stufen numeric[];
  v_punkte integer[];
  i integer;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.erfolg_familien where id = v_id) then raise exception 'erfolg_unbekannt' using errcode = 'P0001'; end if;
  if p ? 'name' and length(btrim(coalesce(p->>'name', ''))) not between 1 and 60 then raise exception 'erfolg_name' using errcode = 'P0001'; end if;
  if p ? 'text' and length(btrim(coalesce(p->>'text', ''))) not between 1 and 200 then raise exception 'erfolg_text' using errcode = 'P0001'; end if;
  if p ? 'stufen' then
    begin
      select array_agg(x::numeric order by o) into v_stufen from jsonb_array_elements_text(p->'stufen') with ordinality t(x, o);
    exception when others then raise exception 'erfolg_stufen' using errcode = 'P0001';
    end;
    if v_stufen is null or cardinality(v_stufen) not between 1 and 8 then raise exception 'erfolg_stufen' using errcode = 'P0001'; end if;
    for i in 1 .. cardinality(v_stufen) loop
      if v_stufen[i] <= 0 or (i > 1 and v_stufen[i] <= v_stufen[i - 1]) then raise exception 'erfolg_stufen' using errcode = 'P0001'; end if;
    end loop;
  else
    select stufen into v_stufen from public.erfolg_familien where id = v_id;
  end if;
  if p ? 'punkte' then
    begin
      select array_agg(x::int order by o) into v_punkte from jsonb_array_elements_text(p->'punkte') with ordinality t(x, o);
    exception when others then raise exception 'erfolg_punkte' using errcode = 'P0001';
    end;
  else
    select punkte into v_punkte from public.erfolg_familien where id = v_id;
  end if;
  if v_punkte is null or cardinality(v_punkte) <> cardinality(v_stufen) or exists (select 1 from unnest(v_punkte) x where x < 0 or x > 10000) then
    raise exception 'erfolg_punkte' using errcode = 'P0001';
  end if;
  update public.erfolg_familien set
    name = coalesce(nullif(btrim(p->>'name'), ''), name),
    text = coalesce(nullif(btrim(p->>'text'), ''), text),
    hinweis = case when p ? 'hinweis' then nullif(btrim(p->>'hinweis'), '') else hinweis end,
    stufen = v_stufen, punkte = v_punkte,
    geheim = coalesce((p->>'geheim')::boolean, geheim),
    aktiv = coalesce((p->>'aktiv')::boolean, aktiv),
    reihenfolge = coalesce((p->>'reihenfolge')::int, reihenfolge),
    geaendert = now()
   where id = v_id;
  return public.admin_erfolge();
end;
$$;
revoke all on function public.admin_erfolg_setzen(jsonb) from public, anon;
grant execute on function public.admin_erfolg_setzen(jsonb) to authenticated;

-- izvor Bahnpunkte / razina / zamjena (samo postojeći ključevi)
create or replace function public.admin_bp_setzen(p_schluessel text, p_wert numeric)
returns jsonb
language plpgsql security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.fortschritt_konfig where id = 1 and punkte ? p_schluessel) then
    raise exception 'bp_unbekannt' using errcode = 'P0001';
  end if;
  if p_wert is null or p_wert < 0 or p_wert > 1000000
     or (p_schluessel = 'stufe_exponent' and (p_wert < 1 or p_wert > 3))
     or (p_schluessel in ('stufe_basis', 'fahrt_km_teiler', 'tausch_fahrschein', 'tausch_gruppe') and p_wert < 1)
     or (p_schluessel <> 'stufe_exponent' and p_wert <> round(p_wert)) then
    raise exception 'bp_wert' using errcode = 'P0001';
  end if;
  update public.fortschritt_konfig
     set punkte = punkte || jsonb_build_object(p_schluessel, case when p_schluessel = 'stufe_exponent' then to_jsonb(p_wert) else to_jsonb(p_wert::int) end),
         geladen = now()
   where id = 1;
  return public.admin_erfolge();
end;
$$;
revoke all on function public.admin_bp_setzen(text, numeric) from public, anon;
grant execute on function public.admin_bp_setzen(text, numeric) to authenticated;

-- nakon promjene: sve igrače ponovno izračunati
create or replace function public.admin_fortschritt_neu()
returns integer
language plpgsql security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return public.fortschritt_alle();
end;
$$;
revoke all on function public.admin_fortschritt_neu() from public, anon;
grant execute on function public.admin_fortschritt_neu() to authenticated;

-- ───────────────────────── punjenje (npm run supabase:erfolge) ─────────────────────────
-- p: {punkte:{…}, familien:[{id, gruppe, metrik, name, text, hinweis, scope, stufen[], punkte[], ikona, geheim, aktiv}],
--     felder:[{spiel, id, km2, bl}], ueberschreiben: bool}
-- bez „ueberschreiben“: dodaje samo nove obitelji i nove ključeve – ono što je podešeno u adminu ostaje
create or replace function public.erfolge_laden(p jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_ueber boolean := coalesce((p->>'ueberschreiben')::boolean, false);
  n_neu integer := 0;
  n_f integer := 0;
  x jsonb;
  i integer := 0;
  v_neu boolean;
begin
  if p ? 'punkte' then
    update public.fortschritt_konfig
       set punkte = case when v_ueber then punkte || (p->'punkte') else (p->'punkte') || punkte end, geladen = now()
     where id = 1;
  end if;
  for x in select * from jsonb_array_elements(coalesce(p->'familien', '[]'::jsonb)) loop
    i := i + 1;
    v_neu := not exists (select 1 from public.erfolg_familien where id = x->>'id');
    insert into public.erfolg_familien (id, gruppe, reihenfolge, name, text, hinweis, metrik, scope, stufen, punkte, ikona, geheim, aktiv)
    values (x->>'id', x->>'gruppe', i, x->>'name', x->>'text', x->>'hinweis', x->>'metrik', coalesce(x->>'scope', 'global'),
            (select array_agg(v::numeric order by o) from jsonb_array_elements_text(x->'stufen') with ordinality t(v, o)),
            (select array_agg(v::int order by o) from jsonb_array_elements_text(x->'punkte') with ordinality t(v, o)),
            nullif(x->>'ikona', ''), coalesce((x->>'geheim')::boolean, false), coalesce((x->>'aktiv')::boolean, true))
    on conflict (id) do update set gruppe = excluded.gruppe, reihenfolge = excluded.reihenfolge, name = excluded.name, text = excluded.text,
      hinweis = excluded.hinweis, metrik = excluded.metrik, scope = excluded.scope, stufen = excluded.stufen, punkte = excluded.punkte,
      ikona = excluded.ikona, geheim = excluded.geheim, aktiv = excluded.aktiv, geaendert = now()
     where v_ueber;
    if v_neu then n_neu := n_neu + 1; end if;
  end loop;
  if p ? 'felder' then
    delete from public.spiel_felder where spiel in (select distinct f->>'spiel' from jsonb_array_elements(p->'felder') f);
    insert into public.spiel_felder (spiel, id, km2, bl)
    select f->>'spiel', f->>'id', (f->>'km2')::numeric, f->>'bl' from jsonb_array_elements(p->'felder') f
     where exists (select 1 from public.spiele s where s.id = f->>'spiel');
    get diagnostics n_f = row_count;
  end if;
  return jsonb_build_object('familien', i, 'neu', n_neu, 'ueberschrieben', v_ueber, 'felder', n_f);
end;
$$;
revoke all on function public.erfolge_laden(jsonb) from public, anon, authenticated;
grant execute on function public.erfolge_laden(jsonb) to service_role;

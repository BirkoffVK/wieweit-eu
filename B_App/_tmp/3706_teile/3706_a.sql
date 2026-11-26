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
-- @@SEED@@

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

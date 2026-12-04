-- Sprint 52 / 55 (odluke Kresimira 2. 12. 2026): sadržaj modula „Lernen“ u bazi – paket po ŠIFRI pojma (šifra = poveznica među jezicima).
-- Pravilo „Master 0“: njemački je izvor, hr/en (i kasnije ostali) su prijevodi; distraktori su šifre pojmova (isti u svim jezicima).
-- Opseg zaključan: 5.814 pojmova (begriffe.tsv) – više ih neće biti.
--
-- Tablice (samo sadržaj; napredak igrača dolazi kasnije – P3e):
--   lern_begriffe     – pojam (šifra, vrsta, linija, zona, opis za prevoditelje)
--   lern_woerter      – riječ pojma po jeziku (prikaz, lema, rod/vid, razina, krivi zapisi za pravopis, napomena)
--   lern_saetze       – rečenice s prazninom po jeziku (šifra rečenice <pojam>-S1/-S2, distraktori kao šifre + oblik)
--   lern_fragen       – pitanje s opisom pojma (šifra pitanja, ciljni pojam, 3 distraktora = šifre, njemački master)
--   lern_fragen_text  – tekst pitanja (opis pojma) po jeziku; distraktori samo ako se u tom jeziku razlikuju (kolizija)
--   lern_stationen    – stanice Lernstrecke (linija, zona, redni broj, šifre riječi, grad po zemlji ciljnog jezika)
-- Verzije i povlačenje (dokument 02): svaki redak ima version, aktiv (false = povučeno, igra ga ne nudi) i qa (status provjere).
-- Čitanje: svi (sadržaj je isti za sve; Abo se provjerava u igri); pisanje samo service_role (skripta npm run supabase:lernen).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create table if not exists public.lern_begriffe (
  kod         text primary key,               -- W-PP-NNNN
  vrsta       text not null,                  -- imenica, glagol, pridjev …
  podrucje    text not null,                  -- linija (tema) 01–10
  zone        text,                           -- A1 | A2 | B1 | B2
  meaning     text,                           -- opis za prevoditelje (en)
  znacenje_hr text,                           -- objašnjenje (hr)
  napomena    text,
  version     int  not null default 1,
  aktiv       boolean not null default true,
  geaendert   timestamptz not null default now()
);

create table if not exists public.lern_woerter (
  kod       text not null references public.lern_begriffe(kod) on delete cascade,
  sprache   text not null,                    -- de | hr | en (kasnije ostali)
  lema      text not null,
  anzeige   text,                             -- prikaz („der Stuhl“)
  oblik     text,                             -- rod / vid
  razina    text,
  cestoca   int,
  falsch    text[] not null default '{}',     -- 3 kriva zapisa (pravopis)
  napomena  text,                             -- napomena za prevoditelje na jeziku riječi
  version   int  not null default 1,
  qa        text not null default 'neu',
  aktiv     boolean not null default true,
  geaendert timestamptz not null default now(),
  primary key (kod, sprache)
);

create table if not exists public.lern_saetze (
  satz_id   text not null,                    -- <kod>-S1 | <kod>-S2 (isti u svim jezicima)
  sprache   text not null,
  kod       text not null references public.lern_begriffe(kod) on delete cascade,
  satz      text not null,                    -- rečenica s prazninom u {…}
  loesung   text not null,                    -- oblik u praznini
  ablenker  jsonb not null default '[]',      -- [{ "kod": "W-…", "form": "…" }] × 3
  version   int  not null default 1,
  qa        text not null default 'neu',
  aktiv     boolean not null default true,
  geaendert timestamptz not null default now(),
  primary key (satz_id, sprache)
);

create table if not exists public.lern_fragen (
  frage_id  text primary key,                 -- F-<kod>-1
  kod       text not null references public.lern_begriffe(kod) on delete cascade,
  ablenker  text[] not null,                  -- 3 šifre pojmova (njemački master)
  version   int  not null default 1,
  aktiv     boolean not null default true,
  geaendert timestamptz not null default now()
);

create table if not exists public.lern_fragen_text (
  frage_id  text not null references public.lern_fragen(frage_id) on delete cascade,
  sprache   text not null,
  text      text not null,                    -- opis pojma
  ablenker  text[],                           -- samo kad se u ovom jeziku razlikuju od lern_fragen.ablenker
  version   int  not null default 1,
  qa        text not null default 'neu',
  aktiv     boolean not null default true,
  geaendert timestamptz not null default now(),
  primary key (frage_id, sprache)
);

create table if not exists public.lern_stationen (
  id        text primary key,                 -- <linija>-<zona>-<n>
  linie     text not null,
  zone      text not null,
  nr        int  not null,                    -- redni broj na liniji
  kods      text[] not null,                  -- šifre riječi (20)
  orte      jsonb not null default '{}',      -- grad po zemlji ciljnog jezika: { "de": "muenchen" }
  geaendert timestamptz not null default now()
);

create index if not exists lern_woerter_sprache on public.lern_woerter (sprache);
create index if not exists lern_saetze_kod on public.lern_saetze (kod, sprache);
create index if not exists lern_fragen_kod on public.lern_fragen (kod);

do $$
declare t text;
begin
  foreach t in array array['lern_begriffe', 'lern_woerter', 'lern_saetze', 'lern_fragen', 'lern_fragen_text', 'lern_stationen'] loop
    execute format('alter table public.%I enable row level security', t);
    execute format('drop policy if exists %I on public.%I', t || '_lesen', t);
    execute format('create policy %I on public.%I for select to anon, authenticated using (true)', t || '_lesen', t);
    execute format('revoke insert, update, delete on public.%I from anon, authenticated', t);
    execute format('grant select on public.%I to anon, authenticated', t);
    -- ispravak 2. 12. 2026 (greška 403 pri npm run supabase:lernen): nove tablice nemaju prava za service_role bez izričitog granta
    execute format('grant select, insert, update, delete on public.%I to service_role', t);
  end loop;
end $$;

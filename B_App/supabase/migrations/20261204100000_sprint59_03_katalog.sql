-- Sprint 59-03 (odluke Kresimira 1., 3. i 4. 12. 2026): Katalog pitanja u bazi – njemački master (ed_01 + ed_02).
-- Šifra je ključ (prijevodi i oznake kasnije su tablice uz šifru); svi tekstovi po jeziku u *_text tablicama (danas samo 'de').
-- Posjećenost (pv_*) ide uz jezik: izmjerena je na Wikipediji tog jezika (pv_quelle: wiki / claude = procjena / keine = nema članka → 1).
--
-- Tablice:
--   katalog_editionen       – izdanja (e01, e02 …)
--   katalog_gruppen         – grupe i podgrupe po izdanju (naziv, područje = bereich)
--   katalog_fragen          – pitanje: izdanje + šifra, grupa, status, freigabe, lakoća, pripadnost (Sprint 54), nastanak
--   katalog_fragen_text     – tekst pitanja po jeziku (frage, grenzen, frage_quelle)
--   katalog_antworten       – odgovor: izdanje + šifra, pitanje, status (Aktivno / Neaktivno), jackpot
--   katalog_antworten_text  – naziv, aliasi, članak i posjećenost po jeziku
--   katalog_objave          – kada je pitanje bilo u igri (zamjenjuje veroeffentlicht u YAML-u)
-- Svaki redak: version, aktiv (false = povučeno), qa (status provjere), geaendert.
-- Pristup: **igrači ne čitaju** (popisi odgovora nikad ne idu u preglednik prije zatvaranja dana); čita server (service_role) i admin (is_admin());
-- piše samo skripta (npm run supabase:katalog, service_role).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create table if not exists public.katalog_editionen (
  edition    text primary key,                -- '01', '02' …
  name       text,
  status     text not null default 'aktiv',   -- aktiv | archiv
  angelegt   timestamptz not null default now()
);

create table if not exists public.katalog_gruppen (
  edition    text not null references public.katalog_editionen(edition) on delete cascade,
  kod        text not null,                   -- '01' (grupa) ili '01.01' (podgrupa)
  ober       text,                            -- podgrupa → njezina grupa; grupa → null
  name       text not null,
  bereich    text,                            -- geografie | natur | essen | sport | kultur | wissenschaft | alltag | offen
  geaendert  timestamptz not null default now(),
  primary key (edition, kod)
);

create table if not exists public.katalog_fragen (
  edition        text not null references public.katalog_editionen(edition) on delete cascade,
  code           text not null,               -- GG.PP.QQ
  kat_id         text generated always as ('kat_e' || edition || '_' || replace(code, '.', '_')) stored,  -- id u igri (statistika, moderacija)
  gruppe         text not null,
  untergruppe    text not null,
  bereich        text,                        -- vlastito područje pitanja; null = područje grupe
  typ            text,
  komplett       boolean,
  kurzliste      boolean not null default false,
  modus          text,
  status         text not null,               -- entwurf | pruefen | bereit | verlaengern | inaktiv
  freigabe       boolean not null default false,
  status_katalog text,
  leichtigkeit   int,                         -- 1–10
  geltung        text,                        -- Sprint 54: welt | kontinent:EU | region:DACH | land:DE | laender:…
  antworten_art  text,                        -- universal | lokal
  vorlage        text,
  quelle         text,
  stand          date,
  entstanden     jsonb,                       -- { aus, prolaz, edition_aus }
  meta           jsonb not null default '{}', -- ostalo iz YAML-a (entfernt, umbenannt)
  version        int  not null default 1,
  qa             text not null default 'neu',
  aktiv          boolean not null default true,
  geaendert      timestamptz not null default now(),
  primary key (edition, code)
);

create table if not exists public.katalog_fragen_text (
  edition       text not null,
  code          text not null,
  sprache       text not null,                -- de (master); kasnije prijevodi
  frage         text not null,
  grenzen       text,
  frage_quelle  text,
  version       int  not null default 1,
  qa            text not null default 'neu',
  geaendert     timestamptz not null default now(),
  primary key (edition, code, sprache),
  foreign key (edition, code) references public.katalog_fragen(edition, code) on delete cascade
);

create table if not exists public.katalog_antworten (
  edition     text not null,
  code        text not null,                  -- GG.PP.QQ_NNN
  frage_code  text not null,
  status      text not null default 'Aktivno',-- Aktivno | Neaktivno
  jackpot     boolean not null default false,
  neu         text,                           -- oznaka prolaza koji je dodao odgovor (p1, s54 …)
  version     int  not null default 1,
  qa          text not null default 'neu',
  aktiv       boolean not null default true,
  geaendert   timestamptz not null default now(),
  primary key (edition, code),
  foreign key (edition, frage_code) references public.katalog_fragen(edition, code) on delete cascade
);

create table if not exists public.katalog_antworten_text (
  edition      text not null,
  code         text not null,
  sprache      text not null,
  name         text not null,
  aliase       text[] not null default '{}',
  artikel      text,                          -- članak na Wikipediji jezika (ako se razlikuje od naziva)
  pv_monat     int,                           -- medijan dnevnih pregleda × 30
  pv_quelle    text,                          -- wiki | claude | keine
  pv_hinweis   text,                          -- fehlt | mehrdeutig | alias
  pv_zeitraum  text,
  pv_excel     int,                           -- stara procjena iz Excela (samo zapis)
  version      int  not null default 1,
  qa           text not null default 'neu',
  geaendert    timestamptz not null default now(),
  primary key (edition, code, sprache),
  foreign key (edition, code) references public.katalog_antworten(edition, code) on delete cascade
);

create table if not exists public.katalog_objave (
  edition   text not null,
  code      text not null,
  spiel     text not null,                    -- igra (de …)
  tag       int  not null,                    -- dan igre
  datum     date not null,
  primary key (edition, code, spiel, tag),
  foreign key (edition, code) references public.katalog_fragen(edition, code) on delete cascade
);

create index if not exists katalog_fragen_status   on public.katalog_fragen (status, freigabe);
create index if not exists katalog_fragen_bereich  on public.katalog_fragen (bereich);
create index if not exists katalog_fragen_kat_id   on public.katalog_fragen (kat_id);
create index if not exists katalog_antworten_frage on public.katalog_antworten (edition, frage_code);
create index if not exists katalog_atext_sprache   on public.katalog_antworten_text (sprache);

-- pristup: RLS uključen; igrači (anon / authenticated) bez prava; admin samo čita; service_role (skripta, server) sve
do $$
declare t text;
begin
  foreach t in array array['katalog_editionen','katalog_gruppen','katalog_fragen','katalog_fragen_text',
                           'katalog_antworten','katalog_antworten_text','katalog_objave'] loop
    execute format('alter table public.%I enable row level security', t);
    execute format('drop policy if exists %I on public.%I', t || '_admin_lesen', t);
    execute format('create policy %I on public.%I for select to authenticated using (public.is_admin())', t || '_admin_lesen', t);
    execute format('revoke all on public.%I from anon', t);
    execute format('revoke insert, update, delete on public.%I from authenticated', t);
    execute format('grant select on public.%I to authenticated', t);
    execute format('grant select, insert, update, delete on public.%I to service_role', t);
  end loop;
end $$;

-- provjera nakon pokretanja (očekivano: 7 tablica, rls = true):
-- select tablename, rowsecurity from pg_tables where schemaname = 'public' and tablename like 'katalog_%' order by 1;

-- Sprint 63-01 (odluke Kresimira 4. 12. 2026): Duel u jedinstvenom šifarskom sustavu – isto pitanje i isti odgovor imaju istu šifru
-- u svakom jeziku; tekst je po jeziku u zasebnoj tablici (kao Lernen i Katalog).
--   duell_fragen   pitanje: id = D-GG-PP-QQ-NNN (prije duell_de_GG_PP_QQ_NNN), katalog_code (GG.PP.QQ), sprache = IZVORNI jezik,
--                  edition, pruefung (pregled iz mastera); tema, težina, vrsta, aktivno, brojači
--   duell_optionen odgovor: code = <pitanje>-1 … -4, richtig (redni broj miješan po šifri – iz broja se ne vidi točan odgovor)
--   duell_texte    tekst po jeziku: (code, sprache) → text (+ erklaerung kod odgovora); code = pitanje ili odgovor
-- Stari stupci frage / antworten ostaju DO 63-02 (funkcije duela još ih čitaju), zatim otpadaju. master_id (62-01) otpada – prijevod je redak u duell_texte.
-- !!! Prije promjene šifri brišu se SVI dueli (odluka 3: testni podaci se brišu i iznova stvaraju iz admina): dueli, runde, odgovori,
--     „već viđeno“, traženje, grupni izazovi, rang u duelu. I stara neaktivna pitanja (YAML paketi, testna). Nepovratno. !!!
-- 4. 12.: prva verzija (prijenos 400.000 redaka u SQL-u) zapela je na vremenskom ograničenju SQL Editora → sada: ovaj SQL samo briše
-- i postavlja strukturu (brzo, i ako je prva verzija djelomično prošla), a pitanja upisuje skripta u obrocima: npm run supabase:duell.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run; zatim iz B_App/web: npm run supabase:duell.

begin;

-- 4. 12. (2. ispravak): master_id (62-01) pokazuje na istu tablicu bez indeksa – s njim brisanje ~90.000 pitanja za svako pitanje
-- pretražuje cijelu tablicu (vremensko ograničenje). Stupac otpada ionako – zato PRIJE brisanja.
alter table public.duell_fragen drop column if exists master_id;
set local statement_timeout = '10min';

-- ───────── 1. dueli (testni) van ─────────
delete from public.gruppen_antworten;
delete from public.gruppen_teilnehmer;
delete from public.gruppen_duelle;
delete from public.duell_antworten;
delete from public.duell_runden;
delete from public.duell_gesehen;
delete from public.duell_suche;
delete from public.duelle;
delete from public.duell_wertung;

-- ───────── 2. sva duel-pitanja van – skripta ih upisuje iznova s novim šiframa (stari YAML paketi i testna ne vraćaju se) ─────────
do $$ begin
  if to_regclass('public.duell_texte') is not null then delete from public.duell_texte; end if;
  if to_regclass('public.duell_optionen') is not null then delete from public.duell_optionen; end if;
end $$;
delete from public.duell_fragen;

-- ───────── 3. pitanje: nova šifra i polja ─────────
alter table public.duell_fragen add column if not exists katalog_code text;
alter table public.duell_fragen add column if not exists edition text;
alter table public.duell_fragen add column if not exists pruefung jsonb not null default '{}'::jsonb;
comment on column public.duell_fragen.sprache is 'Sprint 63-01: IZVORNI jezik pitanja (master); tekstovi po jeziku su u duell_texte';
comment on column public.duell_fragen.katalog_code is 'Sprint 63-01: Katalog-pitanje uz koje duel-pitanje pripada (GG.PP.QQ)';

-- ───────── 4. odgovori i tekstovi ─────────
create table if not exists public.duell_optionen (
  code     text primary key,                                   -- D-GG-PP-QQ-NNN-1 … -4
  frage_id text not null references public.duell_fragen (id) on delete cascade on update cascade,
  nr       smallint not null check (nr between 1 and 4),
  richtig  boolean not null,
  unique (frage_id, nr)
);
create index if not exists duell_optionen_frage_idx on public.duell_optionen (frage_id);

create table if not exists public.duell_texte (
  code       text not null,                                    -- šifra pitanja ili odgovora
  sprache    text not null,                                    -- de | hr | en …
  text       text not null,
  erklaerung text,                                             -- samo kod odgovora
  version    int  not null default 1,
  qa         text not null default 'neu',
  geaendert  timestamptz not null default now(),
  primary key (code, sprache)
);
create index if not exists duell_texte_sprache_idx on public.duell_texte (sprache);
comment on table public.duell_optionen is 'Sprint 63-01: 4 odgovora duel-pitanja sa šifrom (ista u svakom jeziku)';
comment on table public.duell_texte is 'Sprint 63-01: tekst pitanja / odgovora po jeziku (ključ šifra + jezik)';

alter table public.duell_optionen enable row level security;
alter table public.duell_texte enable row level security;
revoke all on public.duell_optionen, public.duell_texte from anon, authenticated;
grant select, insert, update, delete on public.duell_optionen, public.duell_texte to service_role;

commit;

-- ───────── 5. upis iz Duell-mastera (npm run supabase:duell) u novom obliku ─────────
-- p_fragen: [{ id: D-…, katalog_code, sprache, edition, pruefung, typ, thema, bereich, schwierigkeit, liga, frage,
--              optionen: [{ text, erklaerung, richtig } × 4] }]  – redoslijed u ulazu: točan prvi; redni broj se miješa po šifri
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
    insert into public.duell_fragen as d (id, liga, paket, typ, frage, bereich, thema, schwierigkeit, antworten, quelle, test, aktiv, geladen,
                                          sprache, katalog_code, edition, pruefung)
    select q ->> 'id', coalesce(q ->> 'liga', 'de'), 'master_' || (q ->> 'thema'), q ->> 'typ', q ->> 'frage', q ->> 'bereich', q ->> 'thema',
           nullif(q ->> 'schwierigkeit', ''), q -> 'optionen', 'duell-master', false, true, now(),
           coalesce(q ->> 'sprache', 'de'), q ->> 'katalog_code', q ->> 'edition', coalesce(q -> 'pruefung', '{}'::jsonb)
      from jsonb_array_elements(p_fragen) q
    on conflict (id) do update set
      typ = excluded.typ, frage = excluded.frage, bereich = excluded.bereich, thema = excluded.thema, schwierigkeit = excluded.schwierigkeit,
      antworten = excluded.antworten, aktiv = true, geladen = now(), sprache = excluded.sprache, katalog_code = excluded.katalog_code,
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
revoke all on function public.duell_master_laden(jsonb) from public, anon, authenticated;
grant execute on function public.duell_master_laden(jsonb) to service_role;

-- ───────── 6. admin: duel po jeziku iz duell_texte (zamjenjuje dio iz 62-01) ─────────
create or replace function public.admin_inhalt_sprachen()
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object('sprache', s.sprache, 'duell', s.duell, 'katalog', s.katalog, 'lernen', s.lernen)
                     order by (s.sprache = 'de') desc, s.sprache)
      from (select x.sprache,
                   (select count(*) from public.duell_texte t join public.duell_fragen d on d.id = t.code
                     where t.sprache = x.sprache and d.aktiv and not d.test) as duell,
                   (select count(*) from public.katalog_fragen_text k where k.sprache = x.sprache) as katalog,
                   (select count(*) from public.lern_woerter w where w.sprache = x.sprache and w.aktiv) as lernen
              from (select sprache from public.duell_texte
                    union select sprache from public.katalog_fragen_text
                    union select sprache from public.lern_woerter) x) s), '[]'::jsonb);
end;
$$;

-- pregled po grupama za jedan jezik (63-01: duel iz duell_texte; inače kao 62-01)
create or replace function public.admin_fragen_uebersicht(p_sprache text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'sprache', p_sprache,
    -- duel-pitanja po temi (grupa Kataloga); za prijevode: koliko njemačkih mastera ima prijevod
    'duell', coalesce((
      select jsonb_agg(jsonb_build_object(
               'gruppe', g.kod, 'name', g.name, 'bereich', g.bereich,
               'aktiv', coalesce(d.aktiv, 0), 'nie', coalesce(d.nie, 0), 'leicht', coalesce(d.leicht, 0), 'mittel', coalesce(d.mittel, 0),
               'schwer', coalesce(d.schwer, 0), 'master', coalesce(m.n, 0)) order by g.kod)
        from public.katalog_gruppen g
        -- 63-01: pitanje ima tekst na jeziku = redak u duell_texte; master = sva aktivna pitanja teme
        left join (select f.thema,
                          count(*) filter (where f.aktiv) as aktiv,
                          count(*) filter (where f.aktiv and f.gespielt = 0) as nie,
                          count(*) filter (where f.aktiv and f.schwierigkeit = 'leicht') as leicht,
                          count(*) filter (where f.aktiv and f.schwierigkeit = 'mittel') as mittel,
                          count(*) filter (where f.aktiv and f.schwierigkeit = 'schwer') as schwer
                     from public.duell_fragen f
                     join public.duell_texte t on t.code = f.id and t.sprache = p_sprache
                    where not f.test
                    group by f.thema) d on d.thema = g.kod
        left join (select f.thema, count(*) as n from public.duell_fragen f
                    where f.aktiv and not f.test group by f.thema) m on m.thema = g.kod
       where g.edition = '01' and g.ober is null), '[]'::jsonb),
    -- Katalog po grupi: pitanja, spremna (bereit), s tekstom na ovom jeziku
    'katalog', coalesce((
      select jsonb_agg(jsonb_build_object(
               'gruppe', g.kod, 'name', g.name, 'bereich', g.bereich,
               'fragen', coalesce(k.fragen, 0), 'bereit', coalesce(k.bereit, 0), 'text', coalesce(k.text, 0)) order by g.kod)
        from public.katalog_gruppen g
        left join (select f.gruppe,
                          count(*) as fragen,
                          count(*) filter (where f.status = 'bereit' and f.freigabe and f.aktiv) as bereit,
                          count(*) filter (where exists (select 1 from public.katalog_fragen_text t
                                                          where t.edition = f.edition and t.code = f.code and t.sprache = p_sprache)) as text
                     from public.katalog_fragen f
                    group by f.gruppe) k on k.gruppe = g.kod
       where g.edition = '01' and g.ober is null), '[]'::jsonb),
    -- Lernen po liniji: pojmovi (master), riječi, rečenice i opisi na ovom jeziku
    'lernen', coalesce((
      select jsonb_agg(jsonb_build_object(
               'linie', b.podrucje, 'begriffe', b.n,
               'woerter', (select count(*) from public.lern_woerter w join public.lern_begriffe x on x.kod = w.kod
                            where x.podrucje = b.podrucje and x.aktiv and w.aktiv and w.sprache = p_sprache),
               'saetze', (select count(*) from public.lern_saetze s join public.lern_begriffe x on x.kod = s.kod
                           where x.podrucje = b.podrucje and x.aktiv and s.aktiv and s.sprache = p_sprache),
               'beschreibungen', (select count(*) from public.lern_fragen_text ft join public.lern_fragen f on f.frage_id = ft.frage_id
                                   join public.lern_begriffe x on x.kod = f.kod
                                   where x.podrucje = b.podrucje and x.aktiv and ft.aktiv and ft.sprache = p_sprache)) order by b.podrucje)
        from (select podrucje, count(*) as n from public.lern_begriffe where aktiv group by podrucje) b), '[]'::jsonb));
end;
$$;

notify pgrst, 'reload schema';

-- provjera: select count(*) from public.duell_fragen; select count(*) from public.duell_optionen; select sprache, count(*) from public.duell_texte group by 1;

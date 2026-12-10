-- Sprint 77-04 (10. 12. 2026, A_Doku/AC_Sprint/Sprint-77/77-04_Maticni_podaci.md): matični podaci karta · jezik · igra.
-- Pravilo (Kresimir 10. 12.): VELIKA slova = karta (DE, HR, GB, AT, CH), mala = jezik (de, hr, en, at, ch, sr, bs).
-- Igra = karta + jezik pitanja, šifra IG001-K-HR-L-hr; igrač je bira u Fahrgastu, sve ostalo čita njezine postavke.
-- Mreža (netz_orte, netz_kanten, netz_texte) i polja kolodvora (spiel_felder) prelaze s igre (de/hr/gb) na kartu (DE/HR/GB).
-- Stare tablice spiele / zielgruppen / spiel_zielgruppen ostaju dok ih funkcije čitaju (brišu se u 77-06).
begin;

-- ---------- karte ----------
create table public.karte (
  kod          text primary key check (kod ~ '^[A-Z]{2}$'),
  naziv        text not null,
  zeitzone     text not null default 'Europe/Berlin',
  trasse       jsonb not null default '{"min_km": 700, "max_km": 1000, "min_luft": 450}'::jsonb,  -- pravila rute na karti
  aktiv        boolean not null default false,
  reihenfolge  int not null default 0,
  angelegt     timestamptz not null default now()
);
comment on table public.karte is 'Sprint 77-04: karta (VELIKA slova) – kolodvori i veze (netz_*), zona i pravila rute';

-- ---------- jezici ----------
create table public.jezici (
  kod          text primary key check (kod ~ '^[a-z]{2}$'),
  naziv        text not null,
  ui_sprache   text references public.ui_sprachen (code) on update cascade,  -- jezik sučelja koji odgovara (at → de-AT)
  geraet       text[] not null default '{}',                                  -- oznake uređaja koje vode na ovaj jezik (de-AT → at)
  reihenfolge  int not null default 0,
  angelegt     timestamptz not null default now()
);
comment on table public.jezici is 'Sprint 77-04: jezik pitanja (mala slova); varijante su vlastiti jezik (at, ch)';

-- ---------- igre ----------
create table public.igre (
  kod          text primary key,
  nr           int not null unique check (nr between 1 and 999),
  karta        text not null references public.karte (kod) on update cascade,
  jezik        text not null references public.jezici (kod) on update cascade,
  naziv        text not null,
  kurz         text not null,
  aktiv        boolean not null default false,
  prvi_dan_nr  int not null default 2595 check (prvi_dan_nr between 1000 and 9999),  -- O6: redni broj prvog dana (ne 1)
  quellen      jsonb not null default '[]'::jsonb,   -- O5: [{ quelle: 'de-DE', izdanje: '02' }] – izvori pitanja iz kataloga
  einstieg     text,
  domain       text not null default 'wieweit.com',
  reihenfolge  int not null default 0,
  angelegt     timestamptz not null default now(),
  constraint igre_kod_slozen check (kod = 'IG' || lpad(nr::text, 3, '0') || '-K-' || karta || '-L-' || jezik),
  constraint igre_karta_jezik unique (karta, jezik)
);
comment on table public.igre is 'Sprint 77-04: igra = karta + jezik pitanja (IG001-K-DE-L-de); matični podatak koji igrač bira u Fahrgastu';

alter table public.karte enable row level security;
alter table public.jezici enable row level security;
alter table public.igre enable row level security;
create policy karte_lesen on public.karte for select using (true);
create policy jezici_lesen on public.jezici for select using (true);
create policy igre_lesen on public.igre for select using (true);
grant select on public.karte, public.jezici, public.igre to anon, authenticated;
grant select, insert, update, delete on public.karte, public.jezici, public.igre to service_role;

-- ---------- početni podaci (iz spiele i zielgruppen) ----------
insert into public.karte (kod, naziv, zeitzone, trasse, aktiv, reihenfolge)
select upper(s.id), case s.id when 'de' then 'Deutschland' when 'hr' then 'Hrvatska' when 'gb' then 'United Kingdom' else s.kurz end,
       s.zeitzone, s.trasse, true, s.reihenfolge
  from public.spiele s where s.id in ('de', 'hr', 'gb');

insert into public.jezici (kod, naziv, ui_sprache, geraet, reihenfolge) values
  ('de', 'Deutsch',                 'de-DE', '{de-DE,de}',             1),
  ('at', 'Deutsch (Österreich)',    'de-AT', '{de-AT}',                2),
  ('ch', 'Deutsch (Schweiz)',       'de-CH', '{de-CH,de-LI}',          3),
  ('hr', 'Hrvatski',                'hr-HR', '{hr-HR,hr}',             4),
  ('sr', 'Srpski',                  'sr-RS', '{sr-RS,sr,sr-Latn,sr-ME}', 5),
  ('bs', 'Bosanski',                'bs-BA', '{bs-BA,bs}',             6),
  ('en', 'English',                 'en-GB', '{en-GB,en,en-US,en-IE,en-AU,en-CA}', 7);

insert into public.igre (kod, nr, karta, jezik, naziv, kurz, aktiv, prvi_dan_nr, quellen, einstieg, reihenfolge) values
  ('IG001-K-DE-L-de', 1, 'DE', 'de', 'WieWeit?',               'WieWeit?',    true,  2595, '[{"quelle": "de-DE", "izdanje": "02"}]', 'wieweit', 1),
  ('IG002-K-HR-L-hr', 2, 'HR', 'hr', 'WieWeit? · Hrvatska',    'Hrvatska',    true,  2595, '[{"quelle": "hr-HR", "izdanje": "02"}]', null,      2),
  ('IG003-K-GB-L-en', 3, 'GB', 'en', 'WieWeit? · UK',          'UK',          true,  2595, '[{"quelle": "en-GB", "izdanje": "02"}]', null,      3),
  ('IG004-K-DE-L-hr', 4, 'DE', 'hr', 'WieWeit? · Njemačka (hr)', 'Njemačka',  false, 2595, '[{"quelle": "de-DE", "izdanje": "02"}]', null,      4);

-- ---------- mreža i polja: spiel (de/hr/gb) → karta (DE/HR/GB) ----------
alter table public.netz_texte  drop constraint if exists netz_texte_spiel_ort_fkey;
alter table public.netz_kanten drop constraint if exists netz_kanten_spiel_a_fkey;
alter table public.netz_kanten drop constraint if exists netz_kanten_spiel_b_fkey;
alter table public.netz_kanten drop constraint if exists netz_kanten_spiel_fkey;
alter table public.netz_orte   drop constraint if exists netz_orte_spiel_fkey;
alter table public.spiel_felder drop constraint if exists spiel_felder_spiel_fkey;

update public.netz_orte   set spiel = upper(spiel);
update public.netz_kanten set spiel = upper(spiel);
update public.netz_texte  set spiel = upper(spiel);
update public.spiel_felder set spiel = upper(spiel);

alter table public.netz_orte    rename column spiel to karta;
alter table public.netz_kanten  rename column spiel to karta;
alter table public.netz_texte   rename column spiel to karta;
alter table public.spiel_felder rename column spiel to karta;

alter table public.netz_orte    add constraint netz_orte_karta_fkey foreign key (karta) references public.karte (kod) on update cascade on delete cascade;
alter table public.netz_kanten  add constraint netz_kanten_karta_a_fkey foreign key (karta, a) references public.netz_orte (karta, id) on update cascade on delete cascade;
alter table public.netz_kanten  add constraint netz_kanten_karta_b_fkey foreign key (karta, b) references public.netz_orte (karta, id) on update cascade on delete cascade;
alter table public.netz_texte   add constraint netz_texte_karta_ort_fkey foreign key (karta, ort) references public.netz_orte (karta, id) on update cascade on delete cascade;
alter table public.spiel_felder add constraint spiel_felder_karta_fkey foreign key (karta) references public.karte (kod) on update cascade on delete cascade;

-- ---------- čitanje ----------
-- igra sa svim postavkama (karta, zona, pravila rute, jezik sučelja koji odgovara jeziku)
create or replace function public.igra_laden(p_igra text)
returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object(
           'kod', i.kod, 'nr', i.nr, 'naziv', i.naziv, 'kurz', i.kurz, 'aktiv', i.aktiv, 'prvi_dan_nr', i.prvi_dan_nr,
           'quellen', i.quellen, 'einstieg', i.einstieg, 'domain', i.domain,
           'karta', jsonb_build_object('kod', k.kod, 'naziv', k.naziv, 'zeitzone', k.zeitzone, 'trasse', k.trasse, 'pfad', '/' || lower(k.kod) || '/'),
           'jezik', jsonb_build_object('kod', j.kod, 'naziv', j.naziv, 'ui_sprache', j.ui_sprache))
    from public.igre i
    join public.karte k on k.kod = i.karta
    join public.jezici j on j.kod = i.jezik
   where i.kod = p_igra;
$$;

-- aktivne igre za izbornik u Fahrgastu
create or replace function public.igre_aktivne()
returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_agg(public.igra_laden(i.kod) order by i.reihenfolge, i.nr), '[]'::jsonb)
    from public.igre i join public.karte k on k.kod = i.karta
   where i.aktiv and k.aktiv;
$$;

-- prvi dolazak: jezici uređaja redom (de-AT → at, hr-DE → hr …) → aktivna igra s tim jezikom;
-- više igara istog jezika → ona čija je karta država uređaja; jezik koji ne nudimo → engleska igra
create or replace function public.igra_fuer_geraet(p_geraet text[])
returns text
language plpgsql stable security definer set search_path = '' as $$
declare
  v text;
  v_norm text;
  v_land text;
  v_jezik text;
  v_igra text;
begin
  foreach v in array coalesce(p_geraet, '{}') loop
    v_norm := replace(coalesce(v, ''), '_', '-');
    v_land := upper(split_part(v_norm, '-', 2));
    select j.kod into v_jezik from public.jezici j
     where lower(v_norm) = any (select lower(g) from unnest(j.geraet) g)
     order by j.reihenfolge limit 1;
    if v_jezik is null then
      select j.kod into v_jezik from public.jezici j
       where lower(split_part(v_norm, '-', 1)) = any (select lower(g) from unnest(j.geraet) g)
       order by j.reihenfolge limit 1;
    end if;
    continue when v_jezik is null;
    select i.kod into v_igra from public.igre i join public.karte k on k.kod = i.karta
     where i.aktiv and k.aktiv and i.jezik = v_jezik
     order by (i.karta = v_land) desc, i.reihenfolge, i.nr limit 1;
    if v_igra is not null then return v_igra; end if;
  end loop;
  select i.kod into v_igra from public.igre i join public.karte k on k.kod = i.karta
   where i.aktiv and k.aktiv and i.jezik = 'en' order by i.reihenfolge, i.nr limit 1;
  return coalesce(v_igra, (select kod from public.igre where aktiv order by reihenfolge, nr limit 1));
end;
$$;

grant execute on function public.igra_laden(text), public.igre_aktivne(), public.igra_fuer_geraet(text[]) to anon, authenticated;

-- ---------- admin ----------
-- nova igra: sljedeći broj, šifra se slaže sama
create or replace function public.admin_igra_neu(p_karta text, p_jezik text, p_naziv text default null)
returns text
language plpgsql security definer set search_path = '' as $$
declare
  v_nr int;
  v_kod text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select coalesce(max(nr), 0) + 1 into v_nr from public.igre;
  v_kod := 'IG' || lpad(v_nr::text, 3, '0') || '-K-' || upper(p_karta) || '-L-' || lower(p_jezik);
  insert into public.igre (kod, nr, karta, jezik, naziv, kurz)
  values (v_kod, v_nr, upper(p_karta), lower(p_jezik), coalesce(nullif(btrim(p_naziv), ''), v_kod), coalesce(nullif(btrim(p_naziv), ''), v_kod));
  return v_kod;
end;
$$;

-- postavke igre (karta i jezik se ne mijenjaju – to je druga igra)
create or replace function public.admin_igra_speichern(p_igra text, p jsonb)
returns jsonb
language plpgsql security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  update public.igre set
    naziv       = coalesce(nullif(btrim(p ->> 'naziv'), ''), naziv),
    kurz        = coalesce(nullif(btrim(p ->> 'kurz'), ''), kurz),
    aktiv       = coalesce((p ->> 'aktiv')::boolean, aktiv),
    prvi_dan_nr = coalesce((p ->> 'prvi_dan_nr')::int, prvi_dan_nr),
    quellen     = coalesce(p -> 'quellen', quellen),
    einstieg    = case when p ? 'einstieg' then nullif(btrim(p ->> 'einstieg'), '') else einstieg end,
    reihenfolge = coalesce((p ->> 'reihenfolge')::int, reihenfolge)
  where kod = p_igra;
  if not found then raise exception 'igra:nicht_gefunden'; end if;
  return public.igra_laden(p_igra);
end;
$$;

-- karta: naziv, zona, pravila rute, aktivna; nova karta ako ne postoji
create or replace function public.admin_karta_speichern(p_karta text, p jsonb)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v text := upper(btrim(p_karta));
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  insert into public.karte (kod, naziv) values (v, coalesce(nullif(btrim(p ->> 'naziv'), ''), v)) on conflict (kod) do nothing;
  update public.karte set
    naziv       = coalesce(nullif(btrim(p ->> 'naziv'), ''), naziv),
    zeitzone    = coalesce(nullif(btrim(p ->> 'zeitzone'), ''), zeitzone),
    trasse      = coalesce(p -> 'trasse', trasse),
    aktiv       = coalesce((p ->> 'aktiv')::boolean, aktiv),
    reihenfolge = coalesce((p ->> 'reihenfolge')::int, reihenfolge)
  where kod = v;
  return (select to_jsonb(k) from public.karte k where k.kod = v);
end;
$$;

-- jezik pitanja: naziv, jezik sučelja, oznake uređaja; novi jezik ako ne postoji
create or replace function public.admin_jezik_speichern(p_jezik text, p jsonb)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v text := lower(btrim(p_jezik));
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  insert into public.jezici (kod, naziv) values (v, coalesce(nullif(btrim(p ->> 'naziv'), ''), v)) on conflict (kod) do nothing;
  update public.jezici set
    naziv       = coalesce(nullif(btrim(p ->> 'naziv'), ''), naziv),
    ui_sprache  = case when p ? 'ui_sprache' then nullif(btrim(p ->> 'ui_sprache'), '') else ui_sprache end,
    geraet      = coalesce((select array_agg(x) from jsonb_array_elements_text(p -> 'geraet') x), geraet),
    reihenfolge = coalesce((p ->> 'reihenfolge')::int, reihenfolge)
  where kod = v;
  return (select to_jsonb(j) from public.jezici j where j.kod = v);
end;
$$;

revoke all on function public.admin_igra_neu(text, text, text), public.admin_igra_speichern(text, jsonb),
                       public.admin_karta_speichern(text, jsonb), public.admin_jezik_speichern(text, jsonb) from public, anon;
grant execute on function public.admin_igra_neu(text, text, text), public.admin_igra_speichern(text, jsonb),
                          public.admin_karta_speichern(text, jsonb), public.admin_jezik_speichern(text, jsonb) to authenticated;

commit;

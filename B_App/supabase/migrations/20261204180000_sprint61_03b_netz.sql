-- Sprint 61-03b (odluke Kresimira 4. 12. 2026): mreža pruga u bazi – generator trasa radi iz admina (Edge Function fahrt, radnja „trassen“).
-- Cilj: sve se pokreće iz admina, svi podaci u bazi (nove karte, zemlje i jezici dolaze istim putem).
--   netz_orte    – kolodvori igre (koordinate, vrsta; endpunkt = smije biti Von / cilj)
--   netz_kanten  – veze između kolodvora (km kroz mrežu)
--   spiele.start – Tag 1 igre; spiele.trasse – pravila trase dana { min_km, max_km, min_luft }
-- Prvo punjenje: npm run supabase:netz (iz content/routen – isti izvor kao karta igre). Karta u igri (polja, crtež) zasad ostaje iz builda (Sprint 57).
-- Pristup: admin čita (is_admin()); piše skripta / server (service_role).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

alter table public.spiele add column if not exists start date;
alter table public.spiele add column if not exists trasse jsonb not null default '{"min_km": 700, "max_km": 1000, "min_luft": 450}'::jsonb;
update public.spiele set start = date '2026-11-01' where id = 'de' and start is null;
comment on column public.spiele.start is 'Sprint 61-03b: Tag 1 igre (tag_trassen.tag broji od njega)';
comment on column public.spiele.trasse is 'Sprint 61-03b: pravila trase dana – min_km, max_km (kroz mrežu), min_luft (Von–cilj zračno)';

create table if not exists public.netz_orte (
  spiel    text not null references public.spiele (id) on delete cascade,
  id       text not null,
  name     text not null,
  typ      text not null,                 -- metropole | grossstadt | stadt | natur
  lat      double precision not null,
  lon      double precision not null,
  endpunkt boolean not null default true,  -- smije biti Von / cilj (natur samo iznimno: Sylt, Rügen, Zugspitze …)
  aktiv    boolean not null default true,
  geaendert timestamptz not null default now(),
  primary key (spiel, id)
);
comment on table public.netz_orte is 'Sprint 61-03b: kolodvori mreže po igri (generator trasa)';

create table if not exists public.netz_kanten (
  spiel text not null references public.spiele (id) on delete cascade,
  a     text not null,
  b     text not null,
  km    numeric not null check (km > 0),
  primary key (spiel, a, b),
  foreign key (spiel, a) references public.netz_orte (spiel, id) on delete cascade,
  foreign key (spiel, b) references public.netz_orte (spiel, id) on delete cascade
);
comment on table public.netz_kanten is 'Sprint 61-03b: veze mreže po igri (km kroz mrežu)';

alter table public.netz_orte enable row level security;
alter table public.netz_kanten enable row level security;
drop policy if exists netz_orte_admin on public.netz_orte;
drop policy if exists netz_kanten_admin on public.netz_kanten;
create policy netz_orte_admin on public.netz_orte for select to authenticated using (public.is_admin());
create policy netz_kanten_admin on public.netz_kanten for select to authenticated using (public.is_admin());
revoke all on public.netz_orte, public.netz_kanten from anon;
grant select, insert, update, delete on public.netz_orte, public.netz_kanten to service_role;

-- stanje generatora: + broj kolodvora i veza u bazi (zamjenjuje verziju iz 61-03)
create or replace function public.admin_generator_stand(p_spiel text default null)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object(
             'id', s.id,
             'trassen_bis', (select max(t.datum) from public.tag_trassen t where t.spiel = s.id),
             'trassen_tage', (select count(*) from public.tag_trassen t where t.spiel = s.id),
             'pakete', (select count(*) from public.tag_pakete p where p.spiel = s.id),
             'runden', (select count(distinct p.runde) from public.tag_pakete p where p.spiel = s.id),
             'letzter_tag', (select max(o.day_no) from public.daily_offers o where o.country = s.id),
             'plan_bis', (select max(o.game_date) from public.daily_offers o where o.country = s.id and o.status <> 'draft'),
             'fragen_bereit', (select count(*) from public.katalog_fragen_spiel),
             'netz_orte', (select count(*) from public.netz_orte n where n.spiel = s.id and n.aktiv),
             'netz_kanten', (select count(*) from public.netz_kanten k where k.spiel = s.id),
             'trasse', s.trasse)
           order by s.reihenfolge, s.id)
      from public.spiele s
     where s.art = 'haupt' and public.admin_spiel_erlaubt(s.id) and (p_spiel is null or p_spiel = '' or s.id = p_spiel)), '[]'::jsonb);
end;
$$;

-- provjera nakon npm run supabase:netz:
-- select (select count(*) from public.netz_orte where spiel = 'de') as orte, (select count(*) from public.netz_kanten where spiel = 'de') as kanten;

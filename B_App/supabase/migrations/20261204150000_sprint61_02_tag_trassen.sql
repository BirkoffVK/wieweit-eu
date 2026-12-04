-- Sprint 61-02 (odluke Kresimira 4. 12. 2026): trase dana – jedna vožnja Von → cilj po danu (jedan smjer, 700–1000 km).
-- Trase generira skripta na računalu (karta je još u datotekama, Sprint 57): web/scripts/trassen.mjs → npm run trassen.
-- Dan u bazi (61-03) spaja trasu dana i sljedeći paket pitanja (tag_pakete, 61-01).
-- Pristup: igrači ne čitaju (cilj dana je skriven do kraja vožnje); admin čita (is_admin()); piše skripta (service_role).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create table if not exists public.tag_trassen (
  spiel    text not null references public.spiele (id) on delete cascade,
  datum    date not null,
  tag      int  not null,                  -- dan igre (Tag 1 = 1. 11. 2026)
  von      text not null,
  ziel     text not null check (ziel <> von),
  trasse   jsonb not null,                 -- { ueber: [...], km, ids: [von, …, ziel] }
  angelegt timestamptz not null default now(),
  primary key (spiel, datum)
);
comment on table public.tag_trassen is 'Sprint 61-02: trasa dana (Von → cilj) – iz npm run trassen; dan u bazi (61-03) dodaje paket pitanja';

alter table public.tag_trassen enable row level security;
drop policy if exists tag_trassen_admin on public.tag_trassen;
create policy tag_trassen_admin on public.tag_trassen for select to authenticated using (public.is_admin());

revoke all on public.tag_trassen from anon;
grant select, insert, update, delete on public.tag_trassen to service_role;

-- provjera nakon npm run trassen:
-- select count(*), min(datum), max(datum), min((trasse->>'km')::int), max((trasse->>'km')::int) from public.tag_trassen;

-- Sprint 44-03b (odluka Kresimira 28. 11. 2026): dueli dobivaju dimenziju igre – SAMO stupci, bez promjene ponašanja.
-- Funkcije duela postaju svjesne igre u Sprintu 47 (Weiche + zajednički početak oba duela), kad se ionako prepisuju:
--   duelle.spiel       – igra duela (protivnik i pitanja iz iste igre; duell_fragen.liga već jest po igri)
--   duell_suche.spiel  – nasumični protivnik samo iz iste igre
--   duell_wertung.spiel – Elo posebno za svaku igru (O6); ključ (user_id, spiel) se uvodi u 47 zajedno s funkcijama
--                         (danas funkcije pišu „on conflict (user_id)“ – ključ se zato ovdje još ne mijenja)
-- Postojeći retci i novi retci dok funkcije ne znaju igru: zadana igra (public.standard_spiel(), migracija 44-03a).

alter table public.duelle
  add column if not exists spiel text not null default public.standard_spiel() references public.spiele (id);
alter table public.duell_suche
  add column if not exists spiel text not null default public.standard_spiel() references public.spiele (id);
alter table public.duell_wertung
  add column if not exists spiel text not null default public.standard_spiel() references public.spiele (id);

comment on column public.duelle.spiel is '44-03b: igra duela (funkcije po igri: Sprint 47)';
comment on column public.duell_suche.spiel is '44-03b: igra u kojoj igrač traži protivnika (Sprint 47)';
comment on column public.duell_wertung.spiel is '44-03b: Elo po igri (O6); ključ (user_id, spiel) u Sprintu 47';

create index if not exists duelle_spiel_idx on public.duelle (spiel);

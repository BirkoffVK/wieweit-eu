-- Sprint 45-K3a (odluka Kresimira 29. 11. 2026: brojači): Bahnpunkte igrača kao brojači – ukupno i po mjesecu.
-- Nalaz pregleda (K3): tablica Freundeslige po danu (liga_tabelle) i „moje lige danas“ traže vožnju po igraču i danu preko jedinstvenog
-- indeksa (owner_id, daily_offer_id) – ne ovise o veličini baze. Povijest čitaju Bahnpunkte:
--   - fs_summe(igrač) zbraja SVE njegove stavke punkte_buchungen – zovu je spieler_info (kartica igrača, 2× po igraču), liga_monat (po članu),
--     mein_fortschritt, javni profil;
--   - mjesečni zbroj (liga_monat, meine_ligen_heute) po članu lige čita sve njegove stavke (uvjet po datumu ne koristi indeks).
--   Liga od 100 članova nakon godinu dana = stotine tisuća redaka po otvaranju.
-- Ovaj korak (samo dodaje, čitanje se NE mijenja): tablice punkte_stand (ukupno po igraču) i punkte_monat (po igraču i mjesecu) + okidač na
-- punkte_buchungen koji ih pomiče za razliku pri svakom upisu, izmjeni i brisanju stavke (jedno mjesto za sve izvore Bahnpunkte).
-- Mjesec = mjesec stavke u zoni njezine igre (spiel_zone(spiel)); do sada u zoni lige – razlika postoji tek s igrom izvan srednjoeuropske zone.
-- Greška u brojaču nikad ne zaustavlja upis Bahnpunkte (vlastiti blok exception → fortschritt_fehler).
-- K3b: fs_summe, liga_monat i meine_ligen_heute čitaju brojače.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create table if not exists public.punkte_stand (
  user_id uuid primary key references public.profiles (id) on delete cascade,
  summe integer not null default 0       -- zbroj svih stavki punkte_buchungen igrača
);
create table if not exists public.punkte_monat (
  user_id uuid not null references public.profiles (id) on delete cascade,
  monat date not null,                   -- prvi dan mjeseca (zona igre stavke)
  punkte integer not null default 0,
  primary key (user_id, monat)
);
alter table public.punkte_stand enable row level security;
alter table public.punkte_monat enable row level security;
revoke all on table public.punkte_stand, public.punkte_monat from public, anon, authenticated;
comment on table public.punkte_stand is '45-K3a: Bahnpunkte ukupno po igraču (brojač; izvor punkte_buchungen)';
comment on table public.punkte_monat is '45-K3a: Bahnpunkte po igraču i mjesecu (brojač; izvor punkte_buchungen)';

-- jedna stavka unutra (p_delta > 0) ili van (p_delta < 0)
create or replace function public.punkte_zaehler_aendern(p_user uuid, p_spiel text, p_am timestamptz, p_delta integer)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  v_monat date;
begin
  if p_user is null or p_am is null or coalesce(p_delta, 0) = 0 then return; end if;
  v_monat := date_trunc('month', p_am at time zone public.spiel_zone(p_spiel))::date;
  if p_delta > 0 then
    insert into public.punkte_stand as ps (user_id, summe) values (p_user, p_delta)
    on conflict (user_id) do update set summe = ps.summe + excluded.summe;
    insert into public.punkte_monat as pm (user_id, monat, punkte) values (p_user, v_monat, p_delta)
    on conflict (user_id, monat) do update set punkte = pm.punkte + excluded.punkte;
  else
    -- oduzimanje nikad ne stvara redak (npr. brisanje igrača: stavke nestaju zajedno s brojačima)
    update public.punkte_stand ps set summe = ps.summe + p_delta where ps.user_id = p_user;
    update public.punkte_monat pm set punkte = pm.punkte + p_delta where pm.user_id = p_user and pm.monat = v_monat;
  end if;
end;
$$;

create or replace function public.punkte_trg_zaehler()
returns trigger
language plpgsql security definer set search_path = public
as $$
begin
  if tg_op = 'INSERT' then
    begin
      perform public.punkte_zaehler_aendern(new.user_id, new.spiel, new.am, new.punkte);
    exception when others then
      perform public.fs_fehler(new.user_id, 'punkte zaehler', sqlerrm);
    end;
  elsif tg_op = 'DELETE' then
    begin
      perform public.punkte_zaehler_aendern(old.user_id, old.spiel, old.am, -old.punkte);
    exception when others then
      perform public.fs_fehler(null, 'punkte zaehler', sqlerrm);
    end;
  else
    begin
      perform public.punkte_zaehler_aendern(old.user_id, old.spiel, old.am, -old.punkte);
      perform public.punkte_zaehler_aendern(new.user_id, new.spiel, new.am, new.punkte);
    exception when others then
      perform public.fs_fehler(new.user_id, 'punkte zaehler', sqlerrm);
    end;
  end if;
  return null;
end;
$$;

revoke all on function public.punkte_zaehler_aendern(uuid, text, timestamptz, integer), public.punkte_trg_zaehler() from public, anon, authenticated;

drop trigger if exists punkte_zaehler on public.punkte_buchungen;
create trigger punkte_zaehler
  after insert or delete or update of user_id, spiel, punkte, am on public.punkte_buchungen
  for each row execute function public.punkte_trg_zaehler();

-- ---------- prijelaz (jednom): brojači iz svih dosadašnjih stavki ----------
insert into public.punkte_stand as ps (user_id, summe)
select b.user_id, sum(b.punkte)::integer
  from public.punkte_buchungen b
 group by b.user_id
on conflict (user_id) do update set summe = excluded.summe;

insert into public.punkte_monat as pm (user_id, monat, punkte)
select b.user_id, date_trunc('month', b.am at time zone public.spiel_zone(b.spiel))::date, sum(b.punkte)::integer
  from public.punkte_buchungen b
 group by 1, 2
on conflict (user_id, monat) do update set punkte = excluded.punkte;

-- provjera (odmah nakon migracije i ponovno nakon nove vožnje ili duela; oba upita moraju dati 0 redaka):
-- 1. ukupno po igraču
--   select coalesce(ps.user_id, x.user_id) as igrac, ps.summe, x.soll
--     from public.punkte_stand ps
--     full join (select b.user_id, sum(b.punkte)::int as soll from public.punkte_buchungen b group by 1) x on x.user_id = ps.user_id
--    where coalesce(ps.summe, 0) is distinct from coalesce(x.soll, 0);
-- 2. po igraču i mjesecu
--   select coalesce(pm.user_id, x.user_id) as igrac, coalesce(pm.monat, x.monat) as monat, pm.punkte, x.soll
--     from public.punkte_monat pm
--     full join (select b.user_id, date_trunc('month', b.am at time zone public.spiel_zone(b.spiel))::date as monat, sum(b.punkte)::int as soll
--                  from public.punkte_buchungen b group by 1, 2) x on x.user_id = pm.user_id and x.monat = pm.monat
--    where coalesce(pm.punkte, 0) is distinct from coalesce(x.soll, 0);
-- greške brojanja:  select * from public.fortschritt_fehler order by id desc limit 5;

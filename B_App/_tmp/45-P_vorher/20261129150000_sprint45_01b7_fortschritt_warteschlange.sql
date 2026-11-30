-- Sprint 45-01b7 (Kresimir 29. 11. 2026, test KI-Prüfunga): „Anwenden“ s 20 redaka → „canceling statement due to statement timeout“.
-- Uzrok: okidač fs_review (Sprint 20) na svaku odluku moderacije ODMAH računa fortschritt_berechnen za svakog igrača koji je upisao taj odgovor
-- (≈ 0,2 s po igraču) – 20 odluka s više igrača prelazi 8 s ograničenja za prijavljene.
-- Rješenje: odluka igrače samo upiše u red čekanja (fortschritt_warteschlange); pg_cron svake minute preračuna red (najviše 40 s po krugu).
-- Erfolgi igrača osvježe se najviše ~1 minutu kasnije (vožnje ionako preračunava preracun, koji preko fs_journeys računa napredak).
-- Izvor fs_trg_review: 20261123160000_sprint20_bahnpunkte_erfolge.sql – zamijenjena je samo petlja s fortschritt_sicher upisom u red.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

-- ---------- red čekanja ----------
create table if not exists public.fortschritt_warteschlange (
  user_id uuid primary key,
  seit timestamptz not null default now()
);
comment on table public.fortschritt_warteschlange is '45-01b7: igrači čiji se napredak (Erfolge) preračunava u pozadini (pg_cron svake minute)';
alter table public.fortschritt_warteschlange enable row level security; -- bez pravila: samo funkcije (security definer)
revoke all on table public.fortschritt_warteschlange from public, anon, authenticated;

-- ---------- odluka moderacije: vlasnici vožnji s tim odgovorom → u red (umjesto izračuna odmah) ----------
create or replace function public.fs_trg_review()
returns trigger
language plpgsql security definer set search_path = public
as $$
begin
  if new.status is distinct from old.status then
    insert into public.fortschritt_warteschlange (user_id)
    select distinct j.owner_id from public.answer_entries e join public.journeys j on j.id = e.journey_id
     where e.review_id = new.id and j.owner_id is not null
    on conflict (user_id) do nothing;
  end if;
  return null;
end;
$$;

-- ---------- obrada reda (pg_cron) ----------
-- Igrač se iz reda uzima PRIJE izračuna: ako ga nova odluka u međuvremenu ponovno upiše, računa se još jednom u sljedećem krugu.
create or replace function public.fortschritt_warteschlange_abarbeiten(p_sekunden integer default 40)
returns integer
language plpgsql security definer set search_path = public
as $$
declare
  u uuid;
  n integer := 0;
  v_t0 timestamptz := clock_timestamp();
begin
  loop
    delete from public.fortschritt_warteschlange
     where user_id = (select user_id from public.fortschritt_warteschlange order by seit limit 1 for update skip locked)
    returning user_id into u;
    exit when u is null;
    perform public.fortschritt_sicher(u);
    n := n + 1;
    exit when clock_timestamp() - v_t0 > make_interval(secs => greatest(coalesce(p_sekunden, 40), 1));
  end loop;
  return n;
end;
$$;
revoke all on function public.fortschritt_warteschlange_abarbeiten(integer) from public, anon, authenticated;
grant execute on function public.fortschritt_warteschlange_abarbeiten(integer) to service_role;

-- svake minute (ponovno pokretanje zamjenjuje raspored istog imena)
select cron.schedule('wieweit-fortschritt-warteschlange', '* * * * *', $job$ select public.fortschritt_warteschlange_abarbeiten(40); $job$);

-- provjera:
--   select jobname, schedule, active from cron.job;
--   select count(*) from public.fortschritt_warteschlange;   -- nakon „Anwenden“ > 0, minutu kasnije 0

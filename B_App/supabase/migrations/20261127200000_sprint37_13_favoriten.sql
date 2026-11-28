-- Wie weit? – Sprint 37-13 (odluka Kresimira 27. 11. 2026, 12:35): favoriti dana u Fahrtenbuchu.
--   Igrač zvjezdicom označi dan (po ligi) i nađe ga bez traženja. Samo vlastiti podaci, pristup samo kroz funkcije.
-- Dokument: A_Doku/AC_Sprint/37-13_Sprint_Ponovna_voznja_Favoriti.md. Pokretanje: SQL Editor → Run. Idempotentno.

create table if not exists public.fahrt_favoriten (
  user_id uuid not null references auth.users (id) on delete cascade,
  spiel text not null,
  d date not null,
  created_at timestamptz not null default now(),
  primary key (user_id, spiel, d)
);
alter table public.fahrt_favoriten enable row level security;
-- bez politika: čitanje i pisanje samo kroz security definer funkcije niže

create or replace function public.meine_favoriten()
returns jsonb
language sql stable security definer set search_path = public
as $$
  select coalesce(jsonb_agg(jsonb_build_object('spiel', f.spiel, 'd', f.d) order by f.d desc), '[]'::jsonb)
    from public.fahrt_favoriten f
   where f.user_id = (select auth.uid()) and (select auth.uid()) is not null;
$$;

-- p_an = true: dodaj, false: ukloni; vraća novo stanje (najviše 500 favorita po igraču)
create or replace function public.favorit_setzen(p_spiel text, p_d date, p_an boolean)
returns boolean
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
begin
  if v_uid is null then
    raise exception 'nicht angemeldet';
  end if;
  if p_spiel is null or p_spiel !~ '^[a-z0-9-]{2,40}$' or p_d is null or p_d > public.game_today() then
    raise exception 'ungültiger Tag';
  end if;
  if p_an then
    if (select count(*) from public.fahrt_favoriten where user_id = v_uid) >= 500 then
      raise exception 'zu viele Favoriten';
    end if;
    insert into public.fahrt_favoriten (user_id, spiel, d) values (v_uid, p_spiel, p_d) on conflict do nothing;
  else
    delete from public.fahrt_favoriten where user_id = v_uid and spiel = p_spiel and d = p_d;
  end if;
  return p_an;
end;
$$;

revoke all on table public.fahrt_favoriten from public, anon, authenticated;
revoke all on function public.meine_favoriten() from public, anon;
revoke all on function public.favorit_setzen(text, date, boolean) from public, anon;
grant execute on function public.meine_favoriten() to authenticated;
grant execute on function public.favorit_setzen(text, date, boolean) to authenticated;

-- Wie weit? – Sprint 37-06b (26. 11. 2026): preračun u obrocima i vidljive greške.
-- Test Kresimira 26. 11.: nakon 37-06 stranica Erfolge prazna, Bahnpunkte stari (6.256) → preračun nije prošao.
-- Uzroci koje ovo rješava: (1) „Alle neu berechnen“ za sve igrače u jednom zahtjevu prelazi vremensko ograničenje
-- (8 s za prijavljene) pa se sve poništi; (2) greška u izračunu za igrača bila je samo upozorenje u logu – nevidljiva.
-- Sada: obroci ograničeni vremenom (najviše ~4 s po zahtjevu, barem 1 igrač; admin i skripta ponavljaju do kraja),
-- greške se spremaju u fortschritt_fehler i prikazuju u adminu. (Test 26. 11., 17:42: i 20 igrača po zahtjevu = timeout.)
-- Pokretanje: SQL Editor → Run (nakon 37-06). Idempotentno.

create table if not exists public.fortschritt_fehler (
  id bigserial primary key,
  user_id uuid,
  fehler text not null,
  am timestamptz not null default now()
);
alter table public.fortschritt_fehler enable row level security;
revoke all on public.fortschritt_fehler from anon, authenticated;
grant all on public.fortschritt_fehler to service_role;

-- greška se zapiše (tablica + log), igra ide dalje
create or replace function public.fortschritt_sicher(p_user uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  v_fehler text;
begin
  perform public.fortschritt_berechnen(p_user);
exception when others then
  get stacked diagnostics v_fehler = pg_exception_context;
  raise warning 'fortschritt_berechnen(%) – %', p_user, sqlerrm;
  begin
    insert into public.fortschritt_fehler (user_id, fehler) values (p_user, left(sqlerrm || ' | ' || coalesce(v_fehler, ''), 1000));
  exception when others then null;
  end;
end;
$$;
revoke all on function public.fortschritt_sicher(uuid) from public, anon, authenticated;

-- jedan obrok igrača (po id-u); vraća koliko je gotovo i greške tog obroka
create or replace function public.fortschritt_teil(p_ab integer, p_anzahl integer)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  u uuid;
  n integer := 0;
  v_start bigint := coalesce((select max(id) from public.fortschritt_fehler), 0);
  v_gesamt integer := (select count(*) from public.profiles);
  v_t0 timestamptz := clock_timestamp();
begin
  for u in select id from public.profiles order by id offset greatest(coalesce(p_ab, 0), 0) limit least(greatest(coalesce(p_anzahl, 20), 1), 200) loop
    perform public.fortschritt_sicher(u);
    n := n + 1;
    exit when clock_timestamp() - v_t0 > interval '4 seconds';   -- ispod 8 s ograničenja za prijavljene
  end loop;
  return jsonb_build_object(
    'ab', p_ab, 'anzahl', n, 'gesamt', v_gesamt, 'weiter', greatest(coalesce(p_ab, 0), 0) + n < v_gesamt,
    'fehler', (select count(*) from public.fortschritt_fehler where id > v_start),
    'letzter_fehler', (select fehler from public.fortschritt_fehler where id > v_start order by id desc limit 1));
end;
$$;
revoke all on function public.fortschritt_teil(integer, integer) from public, anon, authenticated;
grant execute on function public.fortschritt_teil(integer, integer) to service_role;

drop function if exists public.admin_fortschritt_neu();
create or replace function public.admin_fortschritt_neu(p_ab integer, p_anzahl integer)
returns jsonb
language plpgsql security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return public.fortschritt_teil(p_ab, p_anzahl);
end;
$$;
revoke all on function public.admin_fortschritt_neu(integer, integer) from public, anon;
grant execute on function public.admin_fortschritt_neu(integer, integer) to authenticated;

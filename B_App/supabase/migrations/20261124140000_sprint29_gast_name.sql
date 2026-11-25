-- Sprint 29 (E4 / J8 / L1, odluka Kresimira 24. 11. 2026): zadano javno ime kraće – „Gast-“ + zadnjih 6 znamenki broja putnika
-- (npr. Gast-716593). U bazi ostaje puni 8-znamenkasti fahrgast_nr; novi brojevi imaju jedinstvenih zadnjih 6 znamenki.

create or replace function public.anzeige_name(p_user uuid)
returns text
language sql stable security definer set search_path = public
as $$
  select coalesce(p.spitzname, 'Gast-' || right(p.fahrgast_nr, 6)) from public.profiles p where p.id = p_user;
$$;
revoke all on function public.anzeige_name(uuid) from public, anon, authenticated;
grant execute on function public.anzeige_name(uuid) to service_role;

-- novi broj: jedinstven i u zadnjih 6 znamenki (prikazni dio)
create or replace function public.neue_fahrgast_nr()
returns text
language plpgsql
volatile
set search_path = ''
as $$
declare
  n text;
begin
  loop
    n := lpad(floor(random() * 100000000)::bigint::text, 8, '0');
    exit when not exists (select 1 from public.profiles where fahrgast_nr = n or right(fahrgast_nr, 6) = right(n, 6));
  end loop;
  return n;
end;
$$;
revoke all on function public.neue_fahrgast_nr() from public, anon, authenticated;

-- Spitzname ne smije izgledati kao zadano ime („Gast-123456“)
alter table public.profiles drop constraint if exists profiles_spitzname_check;
alter table public.profiles add constraint profiles_spitzname_check
  check (spitzname is null or (char_length(spitzname) between 3 and 20 and spitzname !~* '^fahrgast' and spitzname !~* '^gast[ ._-]*[0-9]'));

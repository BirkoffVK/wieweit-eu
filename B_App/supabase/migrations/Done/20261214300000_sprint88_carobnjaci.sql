-- Sprint 88-07 (Kresimir 14. 12. 2026): sustav čarobnjaka u igri – više vodiča, svaki pri prvom ulasku u svoju funkciju.
-- Admin samo uključuje / isključuje cijeli čarobnjak (koraci i tekstovi su u kodu i ui_texte); igrač pamti viđene u profilu.
begin;

create table if not exists public.carobnjaci (
  id text primary key,
  redoslijed int not null,
  aktiv boolean not null default true,
  geaendert timestamptz
);
alter table public.carobnjaci enable row level security;
drop policy if exists carobnjaci_lesen on public.carobnjaci;
create policy carobnjaci_lesen on public.carobnjaci for select to anon, authenticated using (true);
grant select on public.carobnjaci to anon, authenticated;

insert into public.carobnjaci (id, redoslijed) values
  ('willkommen', 1), ('igra', 2), ('duel', 3), ('weiche', 4), ('lernen', 5), ('freunde', 6),
  ('napredak', 7), ('statistika', 8), ('igre', 9), ('odgovor', 10), ('racun', 11)
on conflict (id) do nothing;

-- ---------- igrač: viđeni čarobnjaci ----------
alter table public.profiles add column if not exists carobnjaci text[] not null default '{}';

create or replace function public.carobnjaci_vidjeni()
returns text[]
language sql stable security definer set search_path = '' as $$
  select coalesce((select p.carobnjaci from public.profiles p where p.id = (select auth.uid())), '{}'::text[]);
$$;
revoke all on function public.carobnjaci_vidjeni() from public, anon;
grant execute on function public.carobnjaci_vidjeni() to authenticated;

-- p_vidjen = true: dodaj; false: makni (ponovno pokretanje iz ❓)
create or replace function public.carobnjak_setzen(p_id text, p_vidjen boolean default true)
returns text[]
language plpgsql security definer set search_path = '' as $$
declare
  r text[];
begin
  if (select auth.uid()) is null then raise exception 'profil:nicht_angemeldet'; end if;
  if not exists (select 1 from public.carobnjaci where id = p_id) then return public.carobnjaci_vidjeni(); end if;
  update public.profiles
     set carobnjaci = case when p_vidjen then (select array_agg(distinct x) from unnest(carobnjaci || p_id) x)
                           else array_remove(carobnjaci, p_id) end
   where id = (select auth.uid())
  returning carobnjaci into r;
  return coalesce(r, '{}'::text[]);
end;
$$;
revoke all on function public.carobnjak_setzen(text, boolean) from public, anon;
grant execute on function public.carobnjak_setzen(text, boolean) to authenticated;

-- ---------- admin: popis i uključi / isključi ----------
create or replace function public.admin_carobnjaci()
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((select jsonb_agg(jsonb_build_object('id', c.id, 'aktiv', c.aktiv, 'geaendert', c.geaendert,
           'vidjelo', (select count(*) from public.profiles p where c.id = any (p.carobnjaci))) order by c.redoslijed)
         from public.carobnjaci c), '[]'::jsonb);
end;
$$;
revoke all on function public.admin_carobnjaci() from public, anon;
grant execute on function public.admin_carobnjaci() to authenticated;

create or replace function public.admin_carobnjak_aktiv(p_id text, p_aktiv boolean)
returns jsonb
language plpgsql security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  update public.carobnjaci set aktiv = p_aktiv, geaendert = now() where id = p_id and aktiv is distinct from p_aktiv;
  if found then
    perform public.admin_protokoll_schreiben('carobnjaci', p_id, p_id, jsonb_build_object('aktiv', p_aktiv));
  end if;
  return public.admin_carobnjaci();
end;
$$;
revoke all on function public.admin_carobnjak_aktiv(text, boolean) from public, anon;
grant execute on function public.admin_carobnjak_aktiv(text, boolean) to authenticated;

commit;

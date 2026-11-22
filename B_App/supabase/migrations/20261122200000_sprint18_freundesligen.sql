-- Wie weit? – Sprint 18: Freundesligen – dovršetak (prijatelji = privatne lige).
-- Odluke Kresimira 22. 11. 2026 (A_Doku/AC_Sprint/18_Sprint_Freundesligen.md):
--   L1: bez pretplate osnovati 3 / član u 10 liga (s pretplatom 20 / 50), liga do 100 članova
--   L2: „Deine Mitspieler“ – svi članovi mojih Freundesliga bez duplikata, sa zajedničkim ligama
--   L3: blokiranje igrača (jednosmjerno; blokirani i dalje vidljiv u tablici zajedničke lige; duel – Sprint 19)
--   L4: oznaka „online“ samo ako je igrač uključi (profiles.online_zeigen, zadano isključeno)
--   L5: član vidi ime, Heimat (ako je upisan), zajedničke lige; nikad e-poštu
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (nakon Sprinta 13). Idempotentno.

-- ───────────────────────── L1: granice ─────────────────────────
create or replace function public.liga_grenzen(p_user uuid)
returns jsonb
language sql stable security definer set search_path = public
as $$
  select case when public.recht(p_user, 'premium')
    then jsonb_build_object('erstellen', 20, 'mitglied', 50, 'mitglieder_pro_liga', 100, 'premium', true)
    else jsonb_build_object('erstellen', 3, 'mitglied', 10, 'mitglieder_pro_liga', 100, 'premium', false)
  end;
$$;
revoke all on function public.liga_grenzen(uuid) from public, anon, authenticated;
grant execute on function public.liga_grenzen(uuid) to service_role;

-- ───────────────────────── L4: online (samo uz dozvolu) ─────────────────────────
alter table public.profiles add column if not exists online_zeigen boolean not null default false;
alter table public.profiles add column if not exists zuletzt_online timestamptz;

create or replace function public.online_einstellen(p_an boolean)
returns boolean
language sql security definer set search_path = public
as $$
  update public.profiles
     set online_zeigen = coalesce(p_an, false),
         zuletzt_online = case when coalesce(p_an, false) then now() end
   where id = (select auth.uid())
  returning online_zeigen;
$$;
revoke all on function public.online_einstellen(boolean) from public, anon;
grant execute on function public.online_einstellen(boolean) to authenticated;

-- igra javlja „tu sam“ (pri otvaranju i svakih nekoliko minuta) – bilježi se samo ako je igrač to uključio
create or replace function public.online_melden()
returns void
language sql security definer set search_path = public
as $$
  update public.profiles set zuletzt_online = now()
   where id = (select auth.uid()) and online_zeigen;
$$;
revoke all on function public.online_melden() from public, anon;
grant execute on function public.online_melden() to authenticated;

-- ───────────────────────── L3: blokiranje ─────────────────────────
create table if not exists public.blockiert (
  user_id uuid not null references public.profiles (id) on delete cascade,
  blockiert uuid not null references public.profiles (id) on delete cascade,
  erstellt timestamptz not null default now(),
  primary key (user_id, blockiert),
  check (user_id <> blockiert)
);
create index if not exists blockiert_ziel_idx on public.blockiert (blockiert);
alter table public.blockiert enable row level security;
revoke all on public.blockiert from anon, authenticated;
grant all on public.blockiert to service_role;

create or replace function public.spieler_blockieren(p_user uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
begin
  if p_user is null or p_user = v_uid then
    raise exception 'Dich selbst kannst du nicht blockieren.' using errcode = 'P0001';
  end if;
  if not exists (select 1 from public.profiles where id = p_user) then
    raise exception 'Diesen Fahrgast gibt es nicht.' using errcode = 'P0001';
  end if;
  insert into public.blockiert (user_id, blockiert) values (v_uid, p_user) on conflict do nothing;
end;
$$;
revoke all on function public.spieler_blockieren(uuid) from public, anon;
grant execute on function public.spieler_blockieren(uuid) to authenticated;

create or replace function public.spieler_entblocken(p_user uuid)
returns void
language sql security definer set search_path = public
as $$
  delete from public.blockiert where user_id = (select auth.uid()) and blockiert = p_user;
$$;
revoke all on function public.spieler_entblocken(uuid) from public, anon;
grant execute on function public.spieler_entblocken(uuid) to authenticated;

-- ───────────────────────── L2 + L5: „Deine Mitspieler“ ─────────────────────────
-- članovi mojih (aktivnih) Freundesliga bez duplikata + zajedničke lige; plus igrači koje sam blokirao, a više nisu u
-- mojim ligama (da ih mogu odblokirati). Nikad e-pošta; online samo ako je igrač to uključio (zadnjih 5 minuta).
create or replace function public.meine_mitspieler()
returns jsonb
language sql stable security definer set search_path = public
as $$
  with u as (select (select auth.uid()) as id),
  meine as (
    select m.liga_id from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id, u
     where m.user_id = u.id and l.archiviert_at is null
  ),
  mit as (
    select m.user_id,
           jsonb_agg(jsonb_build_object('id', l.id, 'name', l.name) order by l.name) as ligen
      from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id, u
     where m.liga_id in (select liga_id from meine) and m.user_id <> u.id
     group by m.user_id
  ),
  alle as (
    select user_id, ligen from mit
    union all
    select b.blockiert, '[]'::jsonb from public.blockiert b, u
     where b.user_id = u.id and b.blockiert not in (select user_id from mit)
  )
  select jsonb_build_object(
    'online_zeigen', (select p.online_zeigen from public.profiles p, u where p.id = u.id),
    'mitspieler', coalesce((
      select jsonb_agg(jsonb_build_object(
               'user', a.user_id,
               'name', public.anzeige_name(a.user_id),
               'gast', not public.ist_angemeldet(a.user_id),
               'heimat_station', p.heimat_station,
               'heimat_ort', p.heimat_ort,
               'ligen', a.ligen,
               'blockiert', exists (select 1 from public.blockiert b, u where b.user_id = u.id and b.blockiert = a.user_id),
               'online', p.online_zeigen and p.zuletzt_online > now() - interval '5 minutes'
             ) order by lower(public.anzeige_name(a.user_id)))
        from alle a join public.profiles p on p.id = a.user_id
    ), '[]'::jsonb)
  );
$$;
revoke all on function public.meine_mitspieler() from public, anon;
grant execute on function public.meine_mitspieler() to authenticated;

-- ───────────────────────── spajanje računa: i blokade (dopuna ligen_merge iz Sprinta 13) ─────────────────────────
create or replace function public.ligen_merge(p_alt uuid, p_neu uuid)
returns integer
language plpgsql security definer set search_path = public
as $$
declare
  n integer;
begin
  update public.ligen set besitzer = p_neu where besitzer = p_alt;
  update public.liga_mitglieder m set user_id = p_neu
  where m.user_id = p_alt
    and not exists (select 1 from public.liga_mitglieder x where x.liga_id = m.liga_id and x.user_id = p_neu);
  get diagnostics n = row_count;
  -- preostala stara članstva (račun je već bio u ligi) otpadaju bez prijenosa vlasništva (okidač gleda samo 'besitzer')
  update public.liga_mitglieder set rolle = 'mitglied' where user_id = p_alt;
  delete from public.liga_mitglieder where user_id = p_alt;
  -- ako je račun već bio član: zadrži višu ulogu
  update public.liga_mitglieder x set rolle = 'besitzer'
  where x.user_id = p_neu and exists (select 1 from public.ligen l where l.id = x.liga_id and l.besitzer = p_neu);
  -- Sprint 18: blokade idu na račun (moje blokade i blokade drugih prema mom starom uređaju)
  insert into public.blockiert (user_id, blockiert, erstellt)
    select p_neu, b.blockiert, b.erstellt from public.blockiert b where b.user_id = p_alt and b.blockiert <> p_neu
    on conflict do nothing;
  insert into public.blockiert (user_id, blockiert, erstellt)
    select b.user_id, p_neu, b.erstellt from public.blockiert b where b.blockiert = p_alt and b.user_id <> p_neu
    on conflict do nothing;
  delete from public.blockiert where user_id = p_alt or blockiert = p_alt;
  return n;
end;
$$;
revoke all on function public.ligen_merge(uuid, uuid) from public, anon, authenticated;
grant execute on function public.ligen_merge(uuid, uuid) to service_role;

-- ───────────────────────── DSGVO izvoz: + Freundesligen i blokade ─────────────────────────
create or replace function public.daten_export()
returns jsonb
language sql stable security definer set search_path = public
as $$
  select jsonb_build_object(
    'antworten', coalesce((
      select jsonb_agg(to_jsonb(a) order by a.journey_id, a.direction, a.position)
      from public.journey_answers a join public.journeys j on j.id = a.journey_id
      where j.owner_id = (select auth.uid())
    ), '[]'::jsonb),
    'ereignisse', coalesce((
      select jsonb_agg(to_jsonb(e) order by e.created_at)
      from public.journey_events e where e.owner_id = (select auth.uid())
    ), '[]'::jsonb),
    'rechte', coalesce((
      select jsonb_agg(to_jsonb(r) order by r.created_at)
      from public.entitlements r where r.user_id = (select auth.uid())
    ), '[]'::jsonb),
    'freundesligen', coalesce((
      select jsonb_agg(jsonb_build_object('liga', l.name, 'rolle', m.rolle, 'beigetreten', m.beigetreten_at) order by m.beigetreten_at)
      from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id
      where m.user_id = (select auth.uid())
    ), '[]'::jsonb),
    'blockiert', coalesce((
      select jsonb_agg(jsonb_build_object('name', public.anzeige_name(b.blockiert), 'seit', b.erstellt) order by b.erstellt)
      from public.blockiert b where b.user_id = (select auth.uid())
    ), '[]'::jsonb)
  );
$$;
revoke all on function public.daten_export() from public, anon;
grant execute on function public.daten_export() to authenticated;

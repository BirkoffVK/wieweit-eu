-- Wie weit? – Sprint 02e: Fahrgast (podaci o putniku)
-- Pokretanje: Supabase → SQL Editor → zalijepiti cijelu datoteku → Run (jednom, nakon 20261117200000_sprint02_konto.sql).
--
-- Odluke Kresimira (18. 11. 2026):
-- - skriveni ID ostaje UUID (profiles.id = auth.users.id) i nikad se ne prikazuje
-- - javno ime: svaki putnik automatski dobiva jedinstveni „Fahrgast-“ + 8 znamenki (fahrgast_nr);
--   može ga zamijeniti vlastitim Spitznameom (jedinstven bez obzira na velika/mala slova); pravo ime ne pitamo nikad
-- - Heimat: zadano „Zuhause“ (sve prazno); po želji Heimatbahnhof (samo naše stanice) i/ili Ort iz popisa
--   GeoNames (sprema se samo mjesto + pokrajina, bez PLZ-a)
-- - mijenja se samo preko Edge Function `fahrt` (akcija `profil`, provjera imena i mjesta); klijent profil samo čita
-- - kod prijave na postojeći račun vrijedi profil računa, prazna polja dopune se s uređaja (merge_accounts)

alter table public.profiles
  add column fahrgast_nr text,
  add column spitzname text,
  add column heimat_station text,           -- id stanice iz mreže (npr. 'goeppingen' ako postoji); provjerava server
  add column heimat_ort text,               -- ime mjesta (GeoNames)
  add column heimat_region text,            -- 'DE|BW', 'AT|04', 'CH|ZH'
  add column updated_at timestamptz not null default now();

-- jedinstveni 8-znamenkasti broj putnika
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
    exit when not exists (select 1 from public.profiles where fahrgast_nr = n);
  end loop;
  return n;
end;
$$;

-- postojeći profili (testeri, anonimni) – jedan po jedan, da svaki vidi prethodne brojeve
do $$
declare
  r record;
begin
  for r in select id from public.profiles where fahrgast_nr is null order by created_at loop
    update public.profiles set fahrgast_nr = public.neue_fahrgast_nr() where id = r.id;
  end loop;
end;
$$;

alter table public.profiles alter column fahrgast_nr set not null;
alter table public.profiles add constraint profiles_fahrgast_nr_key unique (fahrgast_nr);
alter table public.profiles add constraint profiles_fahrgast_nr_format check (fahrgast_nr ~ '^[0-9]{8}$');

-- Spitzname: jedinstven bez obzira na velika/mala slova; detaljna pravila (slova, filtar) provjerava server
create unique index profiles_spitzname_lower on public.profiles (lower(spitzname)) where spitzname is not null;
alter table public.profiles add constraint profiles_spitzname_check
  check (spitzname is null or (char_length(spitzname) between 3 and 20 and spitzname !~* '^fahrgast'));

-- Ort i pokrajina idu zajedno
alter table public.profiles add constraint profiles_heimat_ort_check
  check ((heimat_ort is null) = (heimat_region is null));

-- novi korisnik (i anonimni) odmah dobiva broj putnika
create or replace function public.handle_new_user()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
begin
  insert into public.profiles (id, fahrgast_nr) values (new.id, public.neue_fahrgast_nr()) on conflict (id) do nothing;
  return new;
end;
$$;

-- spajanje računa: dodatno profil (ostalo isto kao u 20261117200000_sprint02_konto.sql)
create or replace function public.merge_accounts(p_alt uuid, p_neu uuid)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  r public.journeys;
  e public.journeys;
  pa public.profiles;
  pn public.profiles;
  n_verschoben integer := 0;
  n_nicht_offiziell integer := 0;
begin
  if p_alt = p_neu then
    return jsonb_build_object('verschoben', 0, 'nicht_offiziell', 0);
  end if;

  for r in select * from public.journeys where owner_id = p_alt order by hin_completed_at for update loop
    if r.superseded_at is not null then
      -- već nadjačana: samo prelazi na račun
      update public.journeys set owner_id = p_neu where id = r.id;
      n_verschoben := n_verschoben + 1;
      continue;
    end if;

    select * into e from public.journeys
     where owner_id = p_neu and daily_offer_id = r.daily_offer_id and superseded_at is null
     for update;

    if not found then
      update public.journeys set owner_id = p_neu where id = r.id;
      n_verschoben := n_verschoben + 1;
    elsif r.hin_completed_at < e.hin_completed_at then
      -- vožnja s ovog uređaja je ranija: ostaje službena, ona s računa postaje „nicht offiziell“
      update public.journeys set superseded_at = now() where id = e.id;
      update public.journeys set owner_id = p_neu where id = r.id;
      insert into public.journey_events (journey_id, owner_id, event, data)
      values (e.id, p_neu, 'superseded', jsonb_build_object('zugunsten_von', r.id));
      n_verschoben := n_verschoben + 1;
      n_nicht_offiziell := n_nicht_offiziell + 1;
    else
      update public.journeys set superseded_at = now(), owner_id = p_neu where id = r.id;
      insert into public.journey_events (journey_id, owner_id, event, data)
      values (r.id, p_neu, 'superseded', jsonb_build_object('zugunsten_von', e.id));
      n_nicht_offiziell := n_nicht_offiziell + 1;
    end if;

    insert into public.journey_events (journey_id, owner_id, event, data)
    values (r.id, p_neu, 'owner_changed', jsonb_build_object('von', p_alt, 'nach', p_neu));
  end loop;

  -- Fahrgast (02e, odluka 18. 11.): vrijedi profil računa; prazna polja dopune se s uređaja
  select * into pa from public.profiles where id = p_alt for update;
  select * into pn from public.profiles where id = p_neu for update;
  if pa.id is not null and pn.id is not null then
    if pn.spitzname is null and pa.spitzname is not null then
      update public.profiles set spitzname = null, updated_at = now() where id = p_alt;  -- jedinstvenost
      update public.profiles set spitzname = pa.spitzname, updated_at = now() where id = p_neu;
    end if;
    if pn.heimat_station is null and pa.heimat_station is not null then
      update public.profiles set heimat_station = pa.heimat_station, updated_at = now() where id = p_neu;
    end if;
    if pn.heimat_ort is null and pa.heimat_ort is not null then
      update public.profiles set heimat_ort = pa.heimat_ort, heimat_region = pa.heimat_region, updated_at = now()
       where id = p_neu;
    end if;
  end if;

  return jsonb_build_object('verschoben', n_verschoben, 'nicht_offiziell', n_nicht_offiziell);
end;
$$;

revoke all on function public.neue_fahrgast_nr() from public, anon, authenticated;
revoke all on function public.merge_accounts(uuid, uuid) from public, anon, authenticated;
grant execute on function public.merge_accounts(uuid, uuid) to service_role;

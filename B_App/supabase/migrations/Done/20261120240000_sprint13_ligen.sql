-- Sprint 13 – pozivnice i privatne lige (osnova). Odluke Kresimira 20. 11. 2026 (A_Doku/AC_Sprint/13_Pozivnice_i_lige.md):
--   - ligu kreira, organizira i poziva svaki PRIJAVLJENI član (e-pošta); gost (anonimni) smije ući preko pozivnice i igrati
--   - liga = tablica nad Bundesligom (basis_spiel 'de'), do 100 članova; bez pretplate tablica samo danas i jučer
--   - ograničenja po članu: liga_grenzen() – bez pretplate 2 kreirane / 5 članstava, s pretplatom 10 / 30
--   - pozivnica: kod od 6 znakova (bez 0/O/1/I), liga ima jednu aktivnu poveznicu, vlasnik je može obnoviti
--   - članovi vide samo nadimke (spitzname ili Fahrgast-broj), nikad e-poštu
-- Sve preko funkcija (security definer); tablice nemaju izravan pristup za igrače.
-- Pokretanje: SQL Editor (nakon 06b). Idempotentno.
-- Tekstovi Freundesliga – Sprint 15 (odluka Kresimira 20. 11. 2026): poruke koje igrač vidi kažu „Freundesliga/Freundesligen“;
-- logika nepromijenjena. Nakon izmjene migraciju pokrenuti ponovno (create or replace).

-- ───────────────────────── tablice ─────────────────────────
create table if not exists public.ligen (
  id uuid primary key default gen_random_uuid(),
  name text not null check (char_length(btrim(name)) between 3 and 40),
  basis_spiel text not null default 'de' references public.spiele (id),
  besitzer uuid references public.profiles (id) on delete set null,
  created_at timestamptz not null default now(),
  archiviert_at timestamptz                      -- zadnji član izašao
);

create table if not exists public.liga_mitglieder (
  liga_id uuid not null references public.ligen (id) on delete cascade,
  user_id uuid not null references public.profiles (id) on delete cascade,
  rolle text not null default 'mitglied' check (rolle in ('besitzer', 'mitglied')),
  beigetreten_at timestamptz not null default now(),
  primary key (liga_id, user_id)
);
create index if not exists liga_mitglieder_user_idx on public.liga_mitglieder (user_id);

-- pozivnice: art 'liga' sada, 'duell' u sprintu dvoboja
create table if not exists public.einladungen (
  code text primary key check (code ~ '^[A-HJ-NP-Z2-9]{6}$'),
  art text not null check (art in ('liga', 'duell')),
  liga_id uuid references public.ligen (id) on delete cascade,
  erstellt_von uuid references public.profiles (id) on delete set null,
  created_at timestamptz not null default now(),
  gueltig_bis timestamptz,                       -- null = bez roka (liga)
  max_nutzungen integer,                         -- null = bez ograničenja (liga: ograničenje je 100 članova)
  genutzt integer not null default 0,
  aktiv boolean not null default true
);
create unique index if not exists einladungen_liga_aktiv on public.einladungen (liga_id) where aktiv and art = 'liga';

-- krivi kodovi (zaštita od pogađanja)
create table if not exists public.einladung_fehlversuche (
  user_id uuid not null,
  zeit timestamptz not null default now()
);
create index if not exists einladung_fehlversuche_idx on public.einladung_fehlversuche (user_id, zeit);

alter table public.ligen enable row level security;
alter table public.liga_mitglieder enable row level security;
alter table public.einladungen enable row level security;
alter table public.einladung_fehlversuche enable row level security;
revoke all on public.ligen, public.liga_mitglieder, public.einladungen, public.einladung_fehlversuche from anon, authenticated;
grant all on public.ligen, public.liga_mitglieder, public.einladungen, public.einladung_fehlversuche to service_role;

-- ───────────────────────── pomoćne ─────────────────────────
-- ograničenja (brojevi na jednom mjestu)
create or replace function public.liga_grenzen(p_user uuid)
returns jsonb
language sql stable security definer set search_path = public
as $$
  select case when public.recht(p_user, 'premium')
    then jsonb_build_object('erstellen', 10, 'mitglied', 30, 'mitglieder_pro_liga', 100, 'premium', true)
    else jsonb_build_object('erstellen', 2, 'mitglied', 5, 'mitglieder_pro_liga', 100, 'premium', false)
  end;
$$;
revoke all on function public.liga_grenzen(uuid) from public, anon, authenticated;
grant execute on function public.liga_grenzen(uuid) to service_role;

create or replace function public.ist_angemeldet(p_user uuid)
returns boolean
language sql stable security definer set search_path = public
as $$
  select coalesce((select not au.is_anonymous and au.email is not null from auth.users au where au.id = p_user), false);
$$;
revoke all on function public.ist_angemeldet(uuid) from public, anon, authenticated;
grant execute on function public.ist_angemeldet(uuid) to service_role;

-- novi kod: 6 znakova iz 32 (bez 0, O, 1, I) iz slučajnog UUID-a
create or replace function public.einladung_code()
returns text
language plpgsql volatile set search_path = public
as $$
declare
  abc constant text := 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  b bytea;
  c text;
begin
  loop
    b := uuid_send(gen_random_uuid());
    c := '';
    for k in 0..5 loop
      c := c || substr(abc, (get_byte(b, k) % 32) + 1, 1);
    end loop;
    exit when not exists (select 1 from public.einladungen where code = c);
  end loop;
  return c;
end;
$$;
revoke all on function public.einladung_code() from public, anon, authenticated;
grant execute on function public.einladung_code() to service_role;

create or replace function public.anzeige_name(p_user uuid)
returns text
language sql stable security definer set search_path = public
as $$
  select coalesce(p.spitzname, 'Fahrgast-' || p.fahrgast_nr) from public.profiles p where p.id = p_user;
$$;
revoke all on function public.anzeige_name(uuid) from public, anon, authenticated;
grant execute on function public.anzeige_name(uuid) to service_role;

-- vlasnik izašao ili obrisan: liga dobiva novog vlasnika (najprije najstariji prijavljeni član, inače najstariji član);
-- bez članova se arhivira
create or replace function public.liga_besitzer_nachfolge()
returns trigger
language plpgsql security definer set search_path = public
as $$
declare
  v_neu uuid;
begin
  if old.rolle <> 'besitzer' then return null; end if;
  if not exists (select 1 from public.ligen where id = old.liga_id) then return null; end if;
  select m.user_id into v_neu from public.liga_mitglieder m
  where m.liga_id = old.liga_id
  order by public.ist_angemeldet(m.user_id) desc, m.beigetreten_at
  limit 1;
  if v_neu is null then
    update public.ligen set besitzer = null, archiviert_at = now() where id = old.liga_id;
    update public.einladungen set aktiv = false where liga_id = old.liga_id;
  else
    update public.liga_mitglieder set rolle = 'besitzer' where liga_id = old.liga_id and user_id = v_neu;
    update public.ligen set besitzer = v_neu where id = old.liga_id;
  end if;
  return null;
end;
$$;
drop trigger if exists liga_besitzer_nachfolge on public.liga_mitglieder;
create trigger liga_besitzer_nachfolge after delete on public.liga_mitglieder
  for each row execute function public.liga_besitzer_nachfolge();

-- ───────────────────────── za igru (authenticated) ─────────────────────────
-- moje lige s brojem članova, ulogom i (za prijavljene) kodom pozivnice
create or replace function public.meine_ligen()
returns jsonb
language sql stable security definer set search_path = public
as $$
  with u as (select (select auth.uid()) as id)
  select jsonb_build_object(
    'angemeldet', public.ist_angemeldet((select id from u)),
    'grenzen', public.liga_grenzen((select id from u)),
    'erstellt', (select count(*) from public.ligen l, u where l.besitzer = u.id and l.archiviert_at is null),
    'ligen', coalesce((
      select jsonb_agg(jsonb_build_object(
        'id', l.id,
        'name', l.name,
        'basis', l.basis_spiel,
        'rolle', m.rolle,
        'mitglieder', (select count(*) from public.liga_mitglieder x where x.liga_id = l.id),
        'besitzer', public.anzeige_name(l.besitzer),
        'code', case when public.ist_angemeldet(u.id)
                  then (select e.code from public.einladungen e where e.liga_id = l.id and e.aktiv and e.art = 'liga') end
      ) order by m.beigetreten_at)
      from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id, u
      where m.user_id = u.id and l.archiviert_at is null
    ), '[]'::jsonb)
  );
$$;
revoke all on function public.meine_ligen() from public, anon;
grant execute on function public.meine_ligen() to authenticated;

create or replace function public.liga_erstellen(p_name text)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_g jsonb;
  v_id uuid;
  v_code text;
  v_name text := btrim(regexp_replace(coalesce(p_name, ''), '\s+', ' ', 'g'));
begin
  if not public.ist_angemeldet(v_uid) then
    raise exception 'Freundesligen gründen kannst du mit einem Konto (E-Mail).' using errcode = 'P0001';
  end if;
  if char_length(v_name) < 3 or char_length(v_name) > 40 then
    raise exception 'Der Name der Liga braucht 3 bis 40 Zeichen.' using errcode = 'P0001';
  end if;
  v_g := public.liga_grenzen(v_uid);
  if (select count(*) from public.ligen where besitzer = v_uid and archiviert_at is null) >= (v_g->>'erstellen')::int then
    raise exception '%', case when (v_g->>'premium')::boolean
      then format('Du hast schon %s eigene Freundesligen – mehr geht nicht.', v_g->>'erstellen')
      else format('Ohne Abo kannst du %s eigene Freundesligen gründen. Mit dem Abo mehr.', v_g->>'erstellen') end
      using errcode = 'P0001';
  end if;
  if (select count(*) from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id
      where m.user_id = v_uid and l.archiviert_at is null) >= (v_g->>'mitglied')::int then
    raise exception 'Du bist schon in % Freundesligen – verlasse zuerst eine.', v_g->>'mitglied' using errcode = 'P0001';
  end if;
  insert into public.ligen (name, besitzer) values (v_name, v_uid) returning id into v_id;
  insert into public.liga_mitglieder (liga_id, user_id, rolle) values (v_id, v_uid, 'besitzer');
  v_code := public.einladung_code();
  insert into public.einladungen (code, art, liga_id, erstellt_von) values (v_code, 'liga', v_id, v_uid);
  return jsonb_build_object('id', v_id, 'code', v_code);
end;
$$;
revoke all on function public.liga_erstellen(text) from public, anon;
grant execute on function public.liga_erstellen(text) to authenticated;

-- pozivnica: što pozvani vidi prije ulaska (bez osobnih podataka osim nadimka vlasnika)
create or replace function public.einladung_info(p_code text)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_code text := upper(btrim(coalesce(p_code, '')));
  e public.einladungen;
  l public.ligen;
begin
  if (select count(*) from public.einladung_fehlversuche where user_id = v_uid and zeit > now() - interval '1 hour') >= 20 then
    return jsonb_build_object('fehler', 'Zu viele falsche Codes – bitte später noch einmal.');
  end if;
  select * into e from public.einladungen where code = v_code;
  if e.code is null or not e.aktiv or (e.gueltig_bis is not null and e.gueltig_bis < now())
     or (e.max_nutzungen is not null and e.genutzt >= e.max_nutzungen) then
    insert into public.einladung_fehlversuche (user_id) values (v_uid);
    return jsonb_build_object('fehler', 'Diesen Einladungscode gibt es nicht (mehr).');
  end if;
  if e.art = 'liga' then
    select * into l from public.ligen where id = e.liga_id;
    if l.id is null or l.archiviert_at is not null then
      return jsonb_build_object('fehler', 'Diese Liga gibt es nicht mehr.');
    end if;
    return jsonb_build_object(
      'art', 'liga', 'code', e.code, 'liga_id', l.id, 'name', l.name,
      'von', public.anzeige_name(coalesce(e.erstellt_von, l.besitzer)),
      'mitglieder', (select count(*) from public.liga_mitglieder where liga_id = l.id),
      'voll', (select count(*) from public.liga_mitglieder where liga_id = l.id) >= (public.liga_grenzen(v_uid)->>'mitglieder_pro_liga')::int,
      'schon_dabei', exists (select 1 from public.liga_mitglieder where liga_id = l.id and user_id = v_uid)
    );
  end if;
  return jsonb_build_object('art', e.art, 'code', e.code);
end;
$$;
revoke all on function public.einladung_info(text) from public, anon;
grant execute on function public.einladung_info(text) to authenticated;

-- ulazak u ligu preko koda (i gost)
create or replace function public.liga_beitreten(p_code text)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_info jsonb := public.einladung_info(p_code);
  v_liga uuid;
  v_g jsonb;
begin
  if v_info ? 'fehler' then raise exception '%', v_info->>'fehler' using errcode = 'P0001'; end if;
  if v_info->>'art' <> 'liga' then raise exception 'Das ist keine Einladung in eine Freundesliga.' using errcode = 'P0001'; end if;
  v_liga := (v_info->>'liga_id')::uuid;
  if (v_info->>'schon_dabei')::boolean then return jsonb_build_object('liga_id', v_liga, 'neu', false); end if;
  v_g := public.liga_grenzen(v_uid);
  -- zaključati ligu dok se broje članovi (dva istodobna ulaska ne smiju prijeći 100)
  perform 1 from public.ligen where id = v_liga for update;
  if (select count(*) from public.liga_mitglieder where liga_id = v_liga) >= (v_g->>'mitglieder_pro_liga')::int then
    raise exception 'Diese Liga ist voll (% Mitglieder).', v_g->>'mitglieder_pro_liga' using errcode = 'P0001';
  end if;
  if (select count(*) from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id
      where m.user_id = v_uid and l.archiviert_at is null) >= (v_g->>'mitglied')::int then
    raise exception '%', case when (v_g->>'premium')::boolean
      then format('Du bist schon in %s Freundesligen – verlasse zuerst eine.', v_g->>'mitglied')
      else format('Ohne Abo kannst du in %s Freundesligen mitspielen – verlasse zuerst eine oder hol dir das Abo.', v_g->>'mitglied') end
      using errcode = 'P0001';
  end if;
  insert into public.liga_mitglieder (liga_id, user_id) values (v_liga, v_uid) on conflict do nothing;
  update public.einladungen set genutzt = genutzt + 1 where code = v_info->>'code';
  return jsonb_build_object('liga_id', v_liga, 'neu', true);
end;
$$;
revoke all on function public.liga_beitreten(text) from public, anon;
grant execute on function public.liga_beitreten(text) to authenticated;

create or replace function public.liga_verlassen(p_liga uuid)
returns void
language sql security definer set search_path = public
as $$
  delete from public.liga_mitglieder where liga_id = p_liga and user_id = (select auth.uid());
$$;
revoke all on function public.liga_verlassen(uuid) from public, anon;
grant execute on function public.liga_verlassen(uuid) to authenticated;

-- radnje vlasnika: preimenovati, obnoviti poveznicu, ukloniti člana
create or replace function public.liga_verwalten(p_liga uuid, p_aktion text, p_wert text default null)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_name text;
  v_code text;
begin
  if not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid and rolle = 'besitzer') then
    raise exception 'Das darf nur der Organisator der Liga.' using errcode = 'P0001';
  end if;
  if p_aktion = 'umbenennen' then
    v_name := btrim(regexp_replace(coalesce(p_wert, ''), '\s+', ' ', 'g'));
    if char_length(v_name) < 3 or char_length(v_name) > 40 then
      raise exception 'Der Name der Liga braucht 3 bis 40 Zeichen.' using errcode = 'P0001';
    end if;
    update public.ligen set name = v_name where id = p_liga;
    return jsonb_build_object('name', v_name);
  elsif p_aktion = 'link_neu' then
    update public.einladungen set aktiv = false where liga_id = p_liga and art = 'liga' and aktiv;
    v_code := public.einladung_code();
    insert into public.einladungen (code, art, liga_id, erstellt_von) values (v_code, 'liga', p_liga, v_uid);
    return jsonb_build_object('code', v_code);
  elsif p_aktion = 'entfernen' then
    if p_wert is null or p_wert::uuid = v_uid then
      raise exception 'Den Organisator kann man nicht entfernen.' using errcode = 'P0001';
    end if;
    delete from public.liga_mitglieder where liga_id = p_liga and user_id = p_wert::uuid;
    return jsonb_build_object('entfernt', p_wert);
  end if;
  raise exception 'Unbekannte Aktion' using errcode = 'P0001';
end;
$$;
revoke all on function public.liga_verwalten(uuid, text, text) from public, anon;
grant execute on function public.liga_verwalten(uuid, text, text) to authenticated;

-- tablica lige za jedan dan igre: službene vožnje članova u igri lige (Bundesliga);
-- bez pretplate samo danas i jučer (game_today, Europe/Berlin)
create or replace function public.liga_tabelle(p_liga uuid, p_datum date default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_heute date := public.game_today();
  v_datum date := coalesce(p_datum, public.game_today());
  l public.ligen;
begin
  select * into l from public.ligen where id = p_liga and archiviert_at is null;
  if l.id is null or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'Diese Liga gibt es nicht oder du bist kein Mitglied.' using errcode = 'P0001';
  end if;
  if v_datum > v_heute then raise exception 'Dieser Tag kommt erst noch.' using errcode = 'P0001'; end if;
  if v_datum < v_heute - 1 and not public.recht(v_uid, 'premium') then
    raise exception 'Ältere Tage der Freundesliga gibt es mit dem Abo.' using errcode = 'P0001';
  end if;
  return jsonb_build_object(
    'liga', jsonb_build_object('id', l.id, 'name', l.name, 'basis', l.basis_spiel),
    'datum', v_datum,
    'heute', v_heute,
    'premium', public.recht(v_uid, 'premium'),
    'ich_besitzer', l.besitzer = v_uid,
    'zeilen', coalesce((
      select jsonb_agg(z order by (z->>'gefahren')::boolean desc, (z->>'radar')::boolean, (z->>'proz')::numeric desc nulls last,
                       (z->>'km2')::numeric desc nulls last, z->>'name')
      from (
        select jsonb_build_object(
          'user', m.user_id,
          'name', public.anzeige_name(m.user_id),
          'ich', m.user_id = v_uid,
          'besitzer', m.rolle = 'besitzer',
          'gast', not public.ist_angemeldet(m.user_id),
          'gefahren', j.id is not null,
          'radar', coalesce((j.hin_result->>'radar')::boolean, false),
          'proz', case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else (j.hin_result->>'proz')::numeric end,
          'km2', (j.hin_result->>'km2')::numeric,
          'km', (j.hin_result->>'km')::numeric,
          'station', j.hin_result->>'station',
          'von', j.origin,
          'nach', j.destination
        ) as z
        from public.liga_mitglieder m
        left join public.daily_offers o on o.country = l.basis_spiel and o.game_date = v_datum
        left join public.journeys j on j.daily_offer_id = o.id and j.owner_id = m.user_id and j.superseded_at is null
        where m.liga_id = p_liga
      ) t
    ), '[]'::jsonb)
  );
end;
$$;
revoke all on function public.liga_tabelle(uuid, date) from public, anon;
grant execute on function public.liga_tabelle(uuid, date) to authenticated;

-- ───────────────────────── spajanje računa (anonimni uređaj → račun) ─────────────────────────
-- članstva idu na račun (ako je račun već u istoj ligi, staro članstvo otpada); vlasništvo također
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
  return n;
end;
$$;
revoke all on function public.ligen_merge(uuid, uuid) from public, anon, authenticated;
grant execute on function public.ligen_merge(uuid, uuid) to service_role;

-- Sprint 45-02c1 (plan 45-02, odluka O2 Kresimira 29. 11. 2026: alati za igrače): dnevnik radnji admina + prve radnje.
--   admin_protokoll              – dnevnik: tko (admin), kada, što, nad kim / čime, s kojim podacima. Samo se dodaje, nikad ne mijenja ni briše.
--   admin_fahrscheine_geben      – dodjela Fahrscheina igraču (obični ili Gruppenfahrscheine), 1–50 komada, rok kao besplatni (frei_tage);
--                                  grund = 'admin' (postoji od 37-04), vidljivo u igri odmah kao besplatne karte.
--   admin_spitzname_entfernen    – neprimjeren Spitzname se uklanja; igrač opet nosi „Gast-…“ dok ne upiše novo ime (staro ime ostaje u dnevniku).
--   admin_liga_umbenennen        – novi naziv Freundeslige (3–40 znakova).
--   admin_namen                  – Namen & Ligen: najnoviji Spitzname i najnovije Freundeslige za pregled.
--   admin_protokoll_liste        – čitanje dnevnika (sve ili za jednog igrača).
-- Svaka radnja upisuje dnevnik u ISTOJ transakciji – bez zapisa nema radnje.
-- Blokada igrača i DSGVO izvoz / brisanje: 45-02c2 (traže odluku o učinku u igri).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create table if not exists public.admin_protokoll (
  id bigint generated always as identity primary key,
  am timestamptz not null default now(),
  admin_id uuid,                         -- tko je radnju napravio (auth.uid())
  admin_email text,
  aktion text not null,                  -- 'fahrscheine' | 'spitzname_entfernt' | 'liga_umbenannt' | …
  ziel_user uuid,                        -- igrač na kojeg se radnja odnosi (bez strane veze: zapis ostaje i kad igrača više nema)
  ziel text,                             -- čitljiv cilj u trenutku radnje (ime igrača, naziv lige)
  daten jsonb not null default '{}'
);
create index if not exists admin_protokoll_user_idx on public.admin_protokoll (ziel_user, id desc) where ziel_user is not null;
alter table public.admin_protokoll enable row level security;
revoke all on table public.admin_protokoll from public, anon, authenticated;
comment on table public.admin_protokoll is '45-02c: dnevnik radnji admina nad igračima i ligama – samo dodavanje';

-- pregled najnovijih imena bez prolaska kroz sve igrače / lige
create index if not exists profiles_spitzname_neu on public.profiles (created_at desc) where spitzname is not null;
create index if not exists ligen_neu on public.ligen (created_at desc) where archiviert_at is null;

-- zapis u dnevnik (poziva se samo iz funkcija niže)
create or replace function public.admin_protokoll_schreiben(p_aktion text, p_user uuid, p_ziel text, p_daten jsonb)
returns void
language sql security definer set search_path = ''
as $$
  insert into public.admin_protokoll (admin_id, admin_email, aktion, ziel_user, ziel, daten)
  values ((select auth.uid()), (select u.email from auth.users u where u.id = (select auth.uid())), p_aktion, p_user, p_ziel, coalesce(p_daten, '{}'::jsonb));
$$;
revoke all on function public.admin_protokoll_schreiben(text, uuid, text, jsonb) from public, anon, authenticated;

create or replace function public.admin_fahrscheine_geben(p_user uuid, p_menge integer, p_gruppe boolean, p_notiz text)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  v_bis timestamptz := now() + make_interval(days => public.fs_wert('frei_tage')::integer);
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_menge is null or p_menge < 1 or p_menge > 50 then raise exception 'admin:menge'; end if;
  if not exists (select 1 from public.profiles p where p.id = p_user) then raise exception 'admin:unbekannt'; end if;

  insert into public.fahrscheine (user_id, art, grund, gruppe, menge, rest, gueltig_bis)
  values (p_user, 'frei', 'admin', coalesce(p_gruppe, false), p_menge, p_menge, v_bis);

  perform public.admin_protokoll_schreiben('fahrscheine', p_user, public.anzeige_name(p_user),
    jsonb_build_object('menge', p_menge, 'gruppe', coalesce(p_gruppe, false), 'gueltig_bis', v_bis, 'notiz', nullif(btrim(coalesce(p_notiz, '')), '')));
  return jsonb_build_object('menge', p_menge, 'gruppe', coalesce(p_gruppe, false), 'gueltig_bis', v_bis);
end;
$$;

create or replace function public.admin_spitzname_entfernen(p_user uuid, p_notiz text)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  v_alt text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select p.spitzname into v_alt from public.profiles p where p.id = p_user for update;
  if not found then raise exception 'admin:unbekannt'; end if;
  if v_alt is null then raise exception 'admin:kein_name'; end if;

  update public.profiles set spitzname = null where id = p_user;
  perform public.admin_protokoll_schreiben('spitzname_entfernt', p_user, v_alt,
    jsonb_build_object('alt', v_alt, 'neu', public.anzeige_name(p_user), 'notiz', nullif(btrim(coalesce(p_notiz, '')), '')));
  return jsonb_build_object('alt', v_alt, 'neu', public.anzeige_name(p_user));
end;
$$;

create or replace function public.admin_liga_umbenennen(p_liga uuid, p_name text, p_notiz text)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  v_alt text;
  v_neu text := btrim(coalesce(p_name, ''));
  v_besitzer uuid;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if char_length(v_neu) < 3 or char_length(v_neu) > 40 then raise exception 'admin:name'; end if;
  select l.name, l.besitzer into v_alt, v_besitzer from public.ligen l where l.id = p_liga for update;
  if not found then raise exception 'admin:unbekannt'; end if;

  update public.ligen set name = v_neu where id = p_liga;
  perform public.admin_protokoll_schreiben('liga_umbenannt', v_besitzer, v_alt,
    jsonb_build_object('liga', p_liga, 'alt', v_alt, 'neu', v_neu, 'notiz', nullif(btrim(coalesce(p_notiz, '')), '')));
  return jsonb_build_object('alt', v_alt, 'neu', v_neu);
end;
$$;

-- Namen & Ligen: najnovija imena igrača (po datumu nastanka računa) i najnovije Freundeslige
create or replace function public.admin_namen(p_limit integer default 100)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  v_n integer := least(greatest(coalesce(p_limit, 100), 1), 300);
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'spitznamen', (select coalesce(jsonb_agg(jsonb_build_object('id', x.id, 'name', x.spitzname, 'seit', x.created_at) order by x.created_at desc), '[]'::jsonb)
                     from (select p.id, p.spitzname, p.created_at from public.profiles p
                            where p.spitzname is not null order by p.created_at desc limit v_n) x),
    'ligen', (select coalesce(jsonb_agg(jsonb_build_object('id', x.id, 'name', x.name, 'spiel', x.basis_spiel, 'seit', x.created_at,
                                                           'besitzer', x.besitzer, 'besitzer_name', public.anzeige_name(x.besitzer),
                                                           'mitglieder', (select count(*) from public.liga_mitglieder m where m.liga_id = x.id))
                                        order by x.created_at desc), '[]'::jsonb)
                from (select l.id, l.name, l.basis_spiel, l.created_at, l.besitzer from public.ligen l
                       where l.archiviert_at is null order by l.created_at desc limit v_n) x));
end;
$$;

create or replace function public.admin_protokoll_liste(p_user uuid default null, p_limit integer default 50)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  v_n integer := least(greatest(coalesce(p_limit, 50), 1), 200);
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (select coalesce(jsonb_agg(jsonb_build_object('id', x.id, 'am', x.am, 'admin', x.admin_email, 'aktion', x.aktion,
                                                      'user', x.ziel_user, 'ziel', x.ziel, 'daten', x.daten) order by x.id desc), '[]'::jsonb)
            from (select a.* from public.admin_protokoll a
                   where p_user is null or a.ziel_user = p_user
                   order by a.id desc limit v_n) x);
end;
$$;

revoke all on function public.admin_fahrscheine_geben(uuid, integer, boolean, text), public.admin_spitzname_entfernen(uuid, text),
  public.admin_liga_umbenennen(uuid, text, text), public.admin_namen(integer), public.admin_protokoll_liste(uuid, integer) from public, anon;
grant execute on function public.admin_fahrscheine_geben(uuid, integer, boolean, text), public.admin_spitzname_entfernen(uuid, text),
  public.admin_liga_umbenennen(uuid, text, text), public.admin_namen(integer), public.admin_protokoll_liste(uuid, integer) to authenticated, service_role;

-- provjera (nakon radnji u adminu):  select am, admin_email, aktion, ziel, daten from public.admin_protokoll order by id desc limit 10;

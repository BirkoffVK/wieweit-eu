-- Wie weit? – Sprint 19c: nakon duela – Revanche, poziv u Freundesligu (u igri), dijeljenje rezultata (u pregledniku).
-- Odluka Kresimira 23. 11. 2026 (ponuđene opcije „Revanche“, „U Freundesligu pozvati“, „Rezultat podijeliti“).
--   - duell_revanche(duell): novi duel s istim protivnikom (i bez zajedničke lige – npr. nasumični protivnik); tko klikne,
--     igra prvi, protivnik dobiva izazov kad on završi (isti tok kao izazov)
--   - poziv u Freundesligu iz duela: protivnik ga vidi u igri (👥 Freunde) i prihvaća/odbija – nema drugog kontakta
--     s nasumičnim protivnikom; poziva igrač s računom (kao pozivnice u Sprintu 13), ulazak preko liga_beitreten (granice)
-- Pokretanje: SQL Editor → Run (nakon …130000_sprint19c_duell_zeitlimit.sql). Idempotentno.

-- ───────────────────────── Revanche ─────────────────────────
create or replace function public.duell_revanche(p_duell uuid)
returns uuid
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  d public.duelle;
  v_gegner uuid;
  v_id uuid;
begin
  perform public.duell_ablauf();
  select * into d from public.duelle where id = p_duell;
  if d.id is null or v_uid not in (d.spieler_a, coalesce(d.spieler_b, d.spieler_a))
     or d.status not in ('beendet', 'abgelaufen', 'abgelehnt', 'zurueckgezogen') then
    raise exception 'Revanche gibt es nach dem Duell.' using errcode = 'P0001';
  end if;
  v_gegner := public.duell_gegner(d, v_uid);
  if v_gegner is null then
    raise exception 'Diesen Gegner gibt es nicht mehr.' using errcode = 'P0001';
  end if;
  if public.duell_blockiert(v_uid, v_gegner) then
    raise exception 'Mit diesem Fahrgast ist kein Duell möglich.' using errcode = 'P0001';
  end if;
  if not coalesce((public.duell_konst()->>'gaeste')::boolean, false) and not public.ist_angemeldet(v_gegner) then
    raise exception 'Dieser Gegner hat kein Konto – Duelle gibt es nur mit Konto.' using errcode = 'P0001';
  end if;
  if exists (select 1 from public.duelle
              where status in ('angefragt', 'angebot', 'laeuft')
                and least(spieler_a, spieler_b) = least(v_uid, v_gegner) and greatest(spieler_a, spieler_b) = greatest(v_uid, v_gegner)) then
    raise exception 'Mit diesem Gegner läuft schon ein Duell.' using errcode = 'P0001';
  end if;
  perform public.duell_grenze_pruefen(v_uid);
  -- art 'liga' = izazov (prihvati/odbij), i kad nema zajedničke lige
  insert into public.duelle (art, liga_id, spieler_a, spieler_b, status, am_zug, frist)
  values ('liga', d.liga_id, v_uid, v_gegner, 'laeuft', v_uid,
          now() + make_interval(hours => (public.duell_konst()->>'frist_h')::int))
  returning id into v_id;
  perform public.duell_runde_vorbereiten(v_id, 1);
  return v_id;
end;
$$;
revoke all on function public.duell_revanche(uuid) from public, anon;
grant execute on function public.duell_revanche(uuid) to authenticated;

-- ───────────────────────── poziv u Freundesligu iz duela ─────────────────────────
create table if not exists public.liga_direkt_einladungen (
  id uuid primary key default gen_random_uuid(),
  liga_id uuid not null references public.ligen (id) on delete cascade,
  von uuid references public.profiles (id) on delete set null,
  an uuid not null references public.profiles (id) on delete cascade,
  duell_id uuid references public.duelle (id) on delete set null,
  status text not null default 'offen' check (status in ('offen', 'angenommen', 'abgelehnt')),
  erstellt timestamptz not null default now(),
  beantwortet timestamptz
);
create unique index if not exists liga_direkt_einladungen_offen on public.liga_direkt_einladungen (liga_id, an) where status = 'offen';
create index if not exists liga_direkt_einladungen_an on public.liga_direkt_einladungen (an) where status = 'offen';
alter table public.liga_direkt_einladungen enable row level security;
revoke all on public.liga_direkt_einladungen from anon, authenticated;
grant all on public.liga_direkt_einladungen to service_role;

-- moje lige u koje mogu pozvati protivnika iz ovog duela (član, liga aktivna, protivnik još nije član)
create or replace function public.duell_einladbare_ligen(p_duell uuid)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  d public.duelle;
  v_gegner uuid;
begin
  select * into d from public.duelle where id = p_duell;
  if d.id is null or v_uid not in (d.spieler_a, coalesce(d.spieler_b, d.spieler_a)) then
    raise exception 'Dieses Duell gibt es nicht.' using errcode = 'P0001';
  end if;
  v_gegner := public.duell_gegner(d, v_uid);
  return jsonb_build_object(
    'angemeldet', public.ist_angemeldet(v_uid),
    'gemeinsam', v_gegner is not null and exists (
       select 1 from public.liga_mitglieder m1 join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id and m2.user_id = v_gegner
         join public.ligen l on l.id = m1.liga_id and l.archiviert_at is null
        where m1.user_id = v_uid),
    'ligen', coalesce((
      select jsonb_agg(jsonb_build_object('id', l.id, 'name', l.name,
               'eingeladen', exists (select 1 from public.liga_direkt_einladungen e where e.liga_id = l.id and e.an = v_gegner and e.status = 'offen'))
             order by l.name)
        from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id and l.archiviert_at is null
       where m.user_id = v_uid and v_gegner is not null
         and not exists (select 1 from public.liga_mitglieder x where x.liga_id = l.id and x.user_id = v_gegner)
    ), '[]'::jsonb));
end;
$$;
revoke all on function public.duell_einladbare_ligen(uuid) from public, anon;
grant execute on function public.duell_einladbare_ligen(uuid) to authenticated;

create or replace function public.duell_liga_einladen(p_duell uuid, p_liga uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  d public.duelle;
  v_gegner uuid;
begin
  select * into d from public.duelle where id = p_duell;
  if d.id is null or v_uid not in (d.spieler_a, coalesce(d.spieler_b, d.spieler_a)) then
    raise exception 'Dieses Duell gibt es nicht.' using errcode = 'P0001';
  end if;
  if not public.ist_angemeldet(v_uid) then
    raise exception 'Einladen kannst du mit einem Konto (E-Mail).' using errcode = 'P0001';
  end if;
  v_gegner := public.duell_gegner(d, v_uid);
  if v_gegner is null then raise exception 'Diesen Gegner gibt es nicht mehr.' using errcode = 'P0001'; end if;
  if public.duell_blockiert(v_uid, v_gegner) then
    raise exception 'Diesen Fahrgast kannst du nicht einladen.' using errcode = 'P0001';
  end if;
  if not exists (select 1 from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id and l.archiviert_at is null
                  where m.liga_id = p_liga and m.user_id = v_uid) then
    raise exception 'In diese Freundesliga kannst du nicht einladen.' using errcode = 'P0001';
  end if;
  if exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_gegner) then
    raise exception 'Dein Gegner ist schon in dieser Freundesliga.' using errcode = 'P0001';
  end if;
  insert into public.liga_direkt_einladungen (liga_id, von, an, duell_id) values (p_liga, v_uid, v_gegner, p_duell)
    on conflict do nothing;
end;
$$;
revoke all on function public.duell_liga_einladen(uuid, uuid) from public, anon;
grant execute on function public.duell_liga_einladen(uuid, uuid) to authenticated;

-- moje otvorene pozivnice (prikaz na vrhu 👥 Freunde); gost i bez pozivnica: []
create or replace function public.meine_liga_einladungen()
returns jsonb
language sql stable security definer set search_path = public
as $$
  select coalesce(jsonb_agg(jsonb_build_object(
           'id', e.id, 'liga', l.name, 'von', coalesce(public.anzeige_name(e.von), 'Ein Fahrgast'),
           'mitglieder', (select count(*) from public.liga_mitglieder m where m.liga_id = l.id), 'aus_duell', e.duell_id is not null
         ) order by e.erstellt desc), '[]'::jsonb)
    from public.liga_direkt_einladungen e join public.ligen l on l.id = e.liga_id and l.archiviert_at is null
   where e.an = (select auth.uid()) and e.status = 'offen';
$$;
revoke all on function public.meine_liga_einladungen() from public, anon;
grant execute on function public.meine_liga_einladungen() to authenticated;

create or replace function public.liga_einladung_antworten(p_id uuid, p_ja boolean)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  e public.liga_direkt_einladungen;
  v_code text;
begin
  select * into e from public.liga_direkt_einladungen where id = p_id and an = v_uid and status = 'offen' for update;
  if e.id is null then
    raise exception 'Diese Einladung gibt es nicht mehr.' using errcode = 'P0001';
  end if;
  if not coalesce(p_ja, false) then
    update public.liga_direkt_einladungen set status = 'abgelehnt', beantwortet = now() where id = p_id;
    return jsonb_build_object('liga_id', null);
  end if;
  -- ulazak kao preko poveznice (granice članstva, puna liga …): aktivni kod lige
  select code into v_code from public.einladungen where liga_id = e.liga_id and art = 'liga' and aktiv limit 1;
  if v_code is null then
    raise exception 'Diese Freundesliga nimmt gerade niemanden auf.' using errcode = 'P0001';
  end if;
  perform public.liga_beitreten(v_code);
  update public.liga_direkt_einladungen set status = 'angenommen', beantwortet = now() where id = p_id;
  return jsonb_build_object('liga_id', e.liga_id);
end;
$$;
revoke all on function public.liga_einladung_antworten(uuid, boolean) from public, anon;
grant execute on function public.liga_einladung_antworten(uuid, boolean) to authenticated;

-- spajanje računa: i izravne pozivnice (dopuna duell_merge)
create or replace function public.duell_merge(p_alt uuid, p_neu uuid)
returns integer
language plpgsql security definer set search_path = public
as $$
declare
  n integer;
begin
  if p_alt is null or p_neu is null or p_alt = p_neu then return 0; end if;
  -- duel između starog i novog identiteta (isti igrač) nema smisla → prekinut
  update public.duelle set status = 'abgebrochen', am_zug = null, beendet = now()
   where status in ('angefragt', 'angebot', 'offen', 'laeuft')
     and ((spieler_a = p_alt and spieler_b = p_neu) or (spieler_a = p_neu and spieler_b = p_alt));
  -- isti protivnik aktivan na oba identiteta (u paru smije biti samo jedan aktivan duel) → stari se prekida
  update public.duelle d set status = 'abgebrochen', am_zug = null, beendet = now()
   where d.status in ('angefragt', 'angebot', 'laeuft') and (d.spieler_a = p_alt or d.spieler_b = p_alt)
     and exists (select 1 from public.duelle x
                  where x.status in ('angefragt', 'angebot', 'laeuft') and (x.spieler_a = p_neu or x.spieler_b = p_neu)
                    and public.duell_gegner(x, p_neu) = public.duell_gegner(d, p_alt));
  update public.duelle set spieler_a = p_neu where spieler_a = p_alt;
  get diagnostics n = row_count;
  update public.duelle set spieler_b = p_neu where spieler_b = p_alt;
  update public.duelle set am_zug = p_neu where am_zug = p_alt;
  update public.duell_runden set gewaehlt_von = p_neu where gewaehlt_von = p_alt;
  update public.duell_antworten set user_id = p_neu where user_id = p_alt;
  insert into public.duell_gesehen (user_id, frage_id, am)
    select p_neu, frage_id, am from public.duell_gesehen where user_id = p_alt
    on conflict (user_id, frage_id) do update set am = greatest(public.duell_gesehen.am, excluded.am);
  delete from public.duell_gesehen where user_id = p_alt;
  -- rang: ako račun još nema rang, preuzima rang gosta; inače ostaje rang računa
  if not exists (select 1 from public.duell_wertung where user_id = p_neu) then
    update public.duell_wertung set user_id = p_neu where user_id = p_alt;
  else
    delete from public.duell_wertung where user_id = p_alt;
  end if;
  delete from public.duell_suche where user_id = p_alt;
  -- Sprint 19c (nakon duela): izravne pozivnice u Freundesligu idu na račun
  update public.liga_direkt_einladungen set an = p_neu
   where an = p_alt and not exists (select 1 from public.liga_direkt_einladungen x where x.liga_id = liga_direkt_einladungen.liga_id and x.an = p_neu and x.status = 'offen');
  update public.liga_direkt_einladungen set von = p_neu where von = p_alt;
  delete from public.liga_direkt_einladungen where an = p_alt;
  return n;
end;
$$;
revoke all on function public.duell_merge(uuid, uuid) from public, anon, authenticated;
grant execute on function public.duell_merge(uuid, uuid) to service_role;

-- Sprint 37-04 (odluke Kresimira 24. i 25. 11. 2026): Fahrscheine – izazovi na duel.
-- Dokument: A_Doku/AC_Sprint/37-04_Sprint_Fahrscheine.md
-- Pokretanje: SQL Editor → cijela datoteka → Run (nakon svih migracija 37-01 … 37-03). Idempotentno.
--
-- Pravila: slati izazove smije samo prijavljeni (Konto); igrati primljeni izazov je besplatno (i gost).
--   besplatni: 5 na početku, +1 kad su odvežene sve dostupne vožnje dana, +1 kad je odigrano barem jedno pitanje duela;
--              vrijede 7 dana, najviše 10 na zalihi
--   Abo:       mjesečno (postavka, početno 300), vrijede mjesec dana
--   paket:     2000 (postavka), bez roka, kupuje samo pretplatnik (Paddle, jednokratno)
--   trošenje:  prvo besplatni (najraniji rok), zatim Abo, paket na kraju; odbijen/istekao duel bez igre vraća Fahrschein
--   „Duell starten“: Fahrschein se rezervira pri ulasku u traženje (odluka Kresimira 25. 11., 20:30); nastane li duel, rezervacija
--              postaje njegova naplata, izađe li igrač bez duela (ili traženje istekne), vraća se
-- Svi brojevi: tablica fahrschein_einstellungen (mijenja se u SQL Editoru, bez deploya).

-- ───────────────────────── postavke ─────────────────────────
create table if not exists public.fahrschein_einstellungen (
  schluessel text primary key,
  wert text not null,
  hinweis text
);
alter table public.fahrschein_einstellungen enable row level security;   -- bez politika: samo preko funkcija
revoke all on public.fahrschein_einstellungen from anon, authenticated;

insert into public.fahrschein_einstellungen (schluessel, wert, hinweis) values
  ('start', '5', 'besplatni pri prvom korištenju (prijavljen)'),
  ('tag_fahrten', '1', 'kad su odvežene sve dostupne vožnje dana (Bundesliga + otvorene Regio lige)'),
  ('tag_duell', '1', 'kad je toga dana odigrano barem jedno pitanje duela'),
  ('frei_tage', '7', 'rok besplatnih (dana)'),
  ('frei_max', '10', 'najviše besplatnih na zalihi'),
  ('abo_monat', '300', 'mjesečno uz Abo (odluka 25. 11.: 300, možda 400 – nakon puštanja u rad)'),
  ('paket', '2000', 'Fahrscheine u paketu (bez roka)'),
  ('paket_ab_abo_unter', '10', 'poveznica na paket: nema besplatnih i manje od ovoliko iz Aboa'),
  ('paddle_paket_preis', '', 'Paddle price ID paketa (pri_…); prazno = paket se ne prodaje')
on conflict (schluessel) do nothing;

create or replace function public.fs_wert(p_schluessel text)
returns integer
language sql stable security definer set search_path = public
as $$
  select coalesce((select nullif(wert, '')::integer from public.fahrschein_einstellungen where schluessel = p_schluessel), 0);
$$;
revoke all on function public.fs_wert(text) from public, anon, authenticated;

-- ───────────────────────── zalihe i knjiženja ─────────────────────────
create table if not exists public.fahrscheine (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references public.profiles (id) on delete cascade,
  art text not null check (art in ('frei', 'abo', 'paket')),
  grund text not null check (grund in ('start', 'fahrten', 'duell', 'abo', 'paket', 'rueck', 'admin')),
  datum date not null default public.game_today(),
  menge integer not null check (menge >= 0),
  rest integer not null check (rest >= 0),
  gueltig_bis timestamptz,                       -- null = bez roka (paket)
  bezug text,                                    -- npr. Paddle transaction id
  erstellt timestamptz not null default now()
);
create index if not exists fahrscheine_user_idx on public.fahrscheine (user_id) where rest > 0;
create unique index if not exists fahrscheine_start_uidx on public.fahrscheine (user_id) where grund = 'start';
create unique index if not exists fahrscheine_tag_uidx on public.fahrscheine (user_id, grund, datum) where grund in ('fahrten', 'duell', 'abo');
create unique index if not exists fahrscheine_bezug_uidx on public.fahrscheine (bezug) where bezug is not null;
alter table public.fahrscheine enable row level security;
revoke all on public.fahrscheine from anon, authenticated;

create table if not exists public.fahrschein_buchungen (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references public.profiles (id) on delete cascade,
  posten_id uuid references public.fahrscheine (id) on delete set null,
  duell_id uuid references public.duelle (id) on delete set null,
  delta integer not null,                        -- -1 trošenje, +1 povrat
  rueck_von uuid references public.fahrschein_buchungen (id) on delete set null,
  am timestamptz not null default now()
);
create index if not exists fahrschein_buchungen_duell_idx on public.fahrschein_buchungen (duell_id);
create unique index if not exists fahrschein_buchungen_rueck_uidx on public.fahrschein_buchungen (rueck_von) where rueck_von is not null;
alter table public.fahrschein_buchungen enable row level security;
revoke all on public.fahrschein_buchungen from anon, authenticated;

-- ───────────────────────── pomoćne ─────────────────────────
-- pretplatnik (samo pravi Abo, ne proba)
create or replace function public.fs_abo(p_user uuid)
returns boolean
language sql stable security definer set search_path = public
as $$
  select exists (select 1 from public.rechte_aktiv(p_user) r where r.entitlement_key = 'abo');
$$;
revoke all on function public.fs_abo(uuid) from public, anon, authenticated;

-- jesu li danas odvežene sve dostupne vožnje (Bundesliga + Regio lige otvorene danas, bez obzira na rezultat)
create or replace function public.fs_alle_fahrten(p_user uuid, p_datum date)
returns boolean
language sql stable security definer set search_path = public
as $$
  with noetig as (
    select o.id from public.daily_offers o
     where o.game_date = p_datum and o.status <> 'draft'
       and (o.country = 'de' or o.country = any (public.regio_offen(p_datum))))
  select exists (select 1 from noetig)
     and not exists (select 1 from noetig n
                      where not exists (select 1 from public.journeys j
                                         where j.daily_offer_id = n.id and j.owner_id = p_user and j.superseded_at is null));
$$;
revoke all on function public.fs_alle_fahrten(uuid, date) from public, anon, authenticated;

create or replace function public.fs_duell_heute(p_user uuid, p_datum date)
returns boolean
language sql stable security definer set search_path = public
as $$
  select exists (select 1 from public.duell_antworten a
                  where a.user_id = p_user and a.beantwortet_um is not null
                    and (a.beantwortet_um at time zone 'Europe/Berlin')::date = p_datum);
$$;
revoke all on function public.fs_duell_heute(uuid, date) from public, anon, authenticated;

create or replace function public.fs_frei_bestand(p_user uuid)
returns integer
language sql stable security definer set search_path = public
as $$
  select coalesce(sum(rest), 0)::integer from public.fahrscheine
   where user_id = p_user and art = 'frei' and rest > 0 and gueltig_bis > now();
$$;
revoke all on function public.fs_frei_bestand(uuid) from public, anon, authenticated;

create or replace function public.fahrscheine_anzahl(p_user uuid)
returns integer
language sql stable security definer set search_path = public
as $$
  select coalesce(sum(rest), 0)::integer from public.fahrscheine
   where user_id = p_user and rest > 0 and (gueltig_bis is null or gueltig_bis > now());
$$;
revoke all on function public.fahrscheine_anzahl(uuid) from public, anon, authenticated;

-- ───────────────────────── dodjela (lijeno: pri pogledu, prije trošenja, nakon vožnje/odgovora) ─────────────────────────
create or replace function public.fahrscheine_auffuellen(p_user uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  v_heute date := public.game_today();
  v_frei_bis timestamptz := now() + make_interval(days => public.fs_wert('frei_tage'));
  v_platz integer;
  v_n integer;
begin
  if p_user is null or not public.ist_angemeldet(p_user) then return; end if;

  -- početak (jednom)
  insert into public.fahrscheine (user_id, art, grund, menge, rest, gueltig_bis)
  values (p_user, 'frei', 'start', public.fs_wert('start'), public.fs_wert('start'), v_frei_bis)
  on conflict do nothing;

  -- dnevno: vožnje
  if not exists (select 1 from public.fahrscheine where user_id = p_user and grund = 'fahrten' and datum = v_heute)
     and public.fs_alle_fahrten(p_user, v_heute) then
    v_platz := greatest(public.fs_wert('frei_max') - public.fs_frei_bestand(p_user), 0);
    v_n := least(public.fs_wert('tag_fahrten'), v_platz);     -- 0 = zarađeno, ali zaliha je puna
    insert into public.fahrscheine (user_id, art, grund, datum, menge, rest, gueltig_bis)
    values (p_user, 'frei', 'fahrten', v_heute, v_n, v_n, v_frei_bis)
    on conflict do nothing;
  end if;

  -- dnevno: duel
  if not exists (select 1 from public.fahrscheine where user_id = p_user and grund = 'duell' and datum = v_heute)
     and public.fs_duell_heute(p_user, v_heute) then
    v_platz := greatest(public.fs_wert('frei_max') - public.fs_frei_bestand(p_user), 0);
    v_n := least(public.fs_wert('tag_duell'), v_platz);
    insert into public.fahrscheine (user_id, art, grund, datum, menge, rest, gueltig_bis)
    values (p_user, 'frei', 'duell', v_heute, v_n, v_n, v_frei_bis)
    on conflict do nothing;
  end if;

  -- Abo: mjesečni paket kad nema važećeg mjesečnog
  if public.fs_abo(p_user)
     and not exists (select 1 from public.fahrscheine where user_id = p_user and art = 'abo' and gueltig_bis > now()) then
    insert into public.fahrscheine (user_id, art, grund, datum, menge, rest, gueltig_bis)
    values (p_user, 'abo', 'abo', v_heute, public.fs_wert('abo_monat'), public.fs_wert('abo_monat'), now() + interval '1 month')
    on conflict do nothing;
  end if;
end;
$$;
revoke all on function public.fahrscheine_auffuellen(uuid) from public, anon, authenticated;

-- ───────────────────────── trošenje i povrat ─────────────────────────
-- p_streng: true = bez Fahrscheina (ili bez Konta) greška; false = bez naplate (samo pričuva za traženja započeta prije
-- ove migracije – nova traženja uvijek imaju rezervaciju). Vraća id knjiženja (null = nije naplaćeno).
create or replace function public.fahrschein_abbuchen(p_user uuid, p_duell uuid, p_streng boolean)
returns uuid
language plpgsql security definer set search_path = public
as $$
declare
  v_posten uuid;
  v_id uuid;
begin
  if p_user is null then return null; end if;
  if not public.ist_angemeldet(p_user) then
    if p_streng then raise exception 'fs:konto' using errcode = 'P0001'; end if;
    return null;
  end if;
  perform public.fahrscheine_auffuellen(p_user);
  select id into v_posten from public.fahrscheine
   where user_id = p_user and rest > 0 and (gueltig_bis is null or gueltig_bis > now())
   order by case art when 'frei' then 0 when 'abo' then 1 else 2 end, gueltig_bis nulls last, erstellt
   limit 1 for update;
  if v_posten is null then
    if p_streng then raise exception 'fs:keine' using errcode = 'P0001'; end if;
    return null;
  end if;
  update public.fahrscheine set rest = rest - 1 where id = v_posten;
  insert into public.fahrschein_buchungen (user_id, posten_id, duell_id, delta) values (p_user, v_posten, p_duell, -1)
  returning id into v_id;
  return v_id;
end;
$$;
revoke all on function public.fahrschein_abbuchen(uuid, uuid, boolean) from public, anon, authenticated;

-- povrat jednog knjiženja: na istu stavku ako još vrijedi, inače novi besplatni s punim rokom (jednom po knjiženju)
create or replace function public.fahrschein_buchung_rueck(p_buchung uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  b public.fahrschein_buchungen;
  v_posten uuid;
begin
  select * into b from public.fahrschein_buchungen x
   where x.id = p_buchung and x.delta < 0
     and not exists (select 1 from public.fahrschein_buchungen r where r.rueck_von = x.id)
   for update;
  if b.id is null then return; end if;
  update public.fahrscheine set rest = rest + 1
   where id = b.posten_id and (gueltig_bis is null or gueltig_bis > now())
  returning id into v_posten;
  if v_posten is null then
    insert into public.fahrscheine (user_id, art, grund, menge, rest, gueltig_bis)
    values (b.user_id, 'frei', 'rueck', 1, 1, now() + make_interval(days => public.fs_wert('frei_tage')))
    returning id into v_posten;
  end if;
  insert into public.fahrschein_buchungen (user_id, posten_id, duell_id, delta, rueck_von)
  values (b.user_id, v_posten, b.duell_id, 1, b.id);
end;
$$;
revoke all on function public.fahrschein_buchung_rueck(uuid) from public, anon, authenticated;

-- povrat svega plaćenog za duel; tko i dalje traži protivnika (npr. drugi igrač odbio ponudu), zadržava ga kao rezervaciju
create or replace function public.fahrschein_rueck(p_duell uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  b record;
begin
  for b in select x.* from public.fahrschein_buchungen x
            where x.duell_id = p_duell and x.delta < 0
              and not exists (select 1 from public.fahrschein_buchungen r where r.rueck_von = x.id)
  loop
    update public.duell_suche set fahrschein_buchung = b.id
     where user_id = b.user_id and fahrschein_buchung is null;
    if found then
      update public.fahrschein_buchungen set duell_id = null where id = b.id;
    else
      perform public.fahrschein_buchung_rueck(b.id);
    end if;
  end loop;
end;
$$;
revoke all on function public.fahrschein_rueck(uuid) from public, anon, authenticated;

-- ───────────────────────── rezervacija pri traženju („Duell starten“) ─────────────────────────
alter table public.duell_suche add column if not exists fahrschein_buchung uuid references public.fahrschein_buchungen (id) on delete set null;

-- rezervacija tražitelja postaje naplata duela (true = imao je rezervaciju)
create or replace function public.fs_reservierung_nutzen(p_user uuid, p_duell uuid)
returns boolean
language plpgsql security definer set search_path = public
as $$
declare
  v_b uuid;
begin
  select fahrschein_buchung into v_b from public.duell_suche where user_id = p_user for update;
  if v_b is null then return false; end if;
  update public.duell_suche set fahrschein_buchung = null where user_id = p_user;
  update public.fahrschein_buchungen set duell_id = p_duell where id = v_b;
  return true;
end;
$$;
revoke all on function public.fs_reservierung_nutzen(uuid, uuid) from public, anon, authenticated;

-- ───────────────────────── okidači na duelima ─────────────────────────
-- nastanak: izazov (liga, Revanche, kartica igrača), otvoreni duel, poveznica → izazivač (strogo, uvijek provjera zalihe);
--           slučajni par (zufall) → rezervacije oba tražitelja
create or replace function public.fs_duell_neu()
returns trigger
language plpgsql security definer set search_path = public
as $$
begin
  if new.art = 'zufall' then
    if not public.fs_reservierung_nutzen(new.spieler_a, new.id) then
      perform public.fahrschein_abbuchen(new.spieler_a, new.id, false);
    end if;
    if not public.fs_reservierung_nutzen(new.spieler_b, new.id) then
      perform public.fahrschein_abbuchen(new.spieler_b, new.id, false);
    end if;
  else
    perform public.fahrschein_abbuchen(new.spieler_a, new.id, true);
  end if;
  return null;
end;
$$;
drop trigger if exists fs_duell_neu on public.duelle;
create trigger fs_duell_neu after insert on public.duelle
  for each row execute function public.fs_duell_neu();

-- ulazak u otvoreni duel iz traženja → rezervacija onoga koji ulazi (poveznica prijatelja je besplatna);
-- kraj bez igre (odbijen, istekao, povučen, prekinut, a protivnik nije odgovorio) → povrat
create or replace function public.fs_duell_aenderung()
returns trigger
language plpgsql security definer set search_path = public
as $$
begin
  if old.spieler_b is null and new.spieler_b is not null and new.art = 'offen' and new.link_code is null
     and not public.fs_reservierung_nutzen(new.spieler_b, new.id) then
    perform public.fahrschein_abbuchen(new.spieler_b, new.id, false);
  end if;
  if new.status in ('abgelaufen', 'abgelehnt', 'zurueckgezogen', 'abgebrochen')
     and old.status not in ('abgelaufen', 'abgelehnt', 'zurueckgezogen', 'abgebrochen', 'beendet')
     and not (new.spieler_b is not null
              and exists (select 1 from public.duell_antworten a
                           where a.duell_id = new.id and a.user_id = new.spieler_a and a.beantwortet_um is not null)
              and exists (select 1 from public.duell_antworten a
                           where a.duell_id = new.id and a.user_id = new.spieler_b and a.beantwortet_um is not null)) then
    perform public.fahrschein_rueck(new.id);
  end if;
  return null;
end;
$$;
drop trigger if exists fs_duell_aenderung on public.duelle;
create trigger fs_duell_aenderung after update of spieler_b, status on public.duelle
  for each row execute function public.fs_duell_aenderung();

-- ulazak u traženje („Duell starten“): Konto i slobodan Fahrschein, koji se odmah rezervira (ponovni upit istog tražitelja prolazi)
create or replace function public.fs_suche_neu()
returns trigger
language plpgsql security definer set search_path = public
as $$
begin
  if exists (select 1 from public.duell_suche where user_id = new.user_id) then return new; end if;
  new.fahrschein_buchung := public.fahrschein_abbuchen(new.user_id, null, true);   -- bez Konta / Fahrscheina: greška
  return new;
end;
$$;
drop trigger if exists fs_suche_neu on public.duell_suche;
create trigger fs_suche_neu before insert on public.duell_suche
  for each row execute function public.fs_suche_neu();

-- kraj traženja bez duela (Abbrechen, odbijena ponuda, istek nakon 2 min bez javljanja) → rezervacija natrag
create or replace function public.fs_suche_ende()
returns trigger
language plpgsql security definer set search_path = public
as $$
begin
  if old.fahrschein_buchung is not null then
    perform public.fahrschein_buchung_rueck(old.fahrschein_buchung);
  end if;
  return null;
end;
$$;
drop trigger if exists fs_suche_ende on public.duell_suche;
create trigger fs_suche_ende after delete on public.duell_suche
  for each row execute function public.fs_suche_ende();

-- dnevni +1 odmah nakon vožnje / odgovora u duelu (nikad ne smije srušiti igru)
create or replace function public.fs_nach_fahrt()
returns trigger
language plpgsql security definer set search_path = public
as $$
begin
  begin
    perform public.fahrscheine_auffuellen(new.owner_id);
  exception when others then null;
  end;
  return null;
end;
$$;
drop trigger if exists fs_nach_fahrt on public.journeys;
create trigger fs_nach_fahrt after insert on public.journeys
  for each row execute function public.fs_nach_fahrt();

create or replace function public.fs_nach_antwort()
returns trigger
language plpgsql security definer set search_path = public
as $$
begin
  if old.beantwortet_um is null and new.beantwortet_um is not null then
    begin
      perform public.fahrscheine_auffuellen(new.user_id);
    exception when others then null;
    end;
  end if;
  return null;
end;
$$;
drop trigger if exists fs_nach_antwort on public.duell_antworten;
create trigger fs_nach_antwort after update of beantwortet_um on public.duell_antworten
  for each row execute function public.fs_nach_antwort();

-- ───────────────────────── za igru: stanje ─────────────────────────
create or replace function public.fahrscheine_stand()
returns jsonb
language plpgsql volatile security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_heute date := public.game_today();
  v_frei integer;
  v_abo_n integer;
  v_paket integer;
  v_ist_abo boolean;
begin
  if v_uid is null or not public.ist_angemeldet(v_uid) then
    return jsonb_build_object('angemeldet', false);
  end if;
  perform public.fahrscheine_auffuellen(v_uid);
  select coalesce(sum(rest) filter (where art = 'frei'), 0)::int,
         coalesce(sum(rest) filter (where art = 'abo'), 0)::int,
         coalesce(sum(rest) filter (where art = 'paket'), 0)::int
    into v_frei, v_abo_n, v_paket
    from public.fahrscheine
   where user_id = v_uid and rest > 0 and (gueltig_bis is null or gueltig_bis > now());
  v_ist_abo := public.fs_abo(v_uid);
  return jsonb_build_object(
    'angemeldet', true,
    'gesamt', v_frei + v_abo_n + v_paket,
    'frei', v_frei,
    'abo', v_abo_n,
    'paket', v_paket,
    'frei_max', public.fs_wert('frei_max'),
    'start', public.fs_wert('start'),
    'frei_tage', public.fs_wert('frei_tage'),
    'ist_abo', v_ist_abo,
    -- po vrsti i danu isteka (najraniji prvi; paket zadnji)
    'posten', coalesce((
      select jsonb_agg(jsonb_build_object('art', t.art, 'anzahl', t.anzahl, 'bis', t.bis)
                       order by case t.art when 'frei' then 0 when 'abo' then 1 else 2 end, t.bis nulls last)
        from (select art, sum(rest)::int as anzahl, max(gueltig_bis) as bis
                from public.fahrscheine
               where user_id = v_uid and rest > 0 and (gueltig_bis is null or gueltig_bis > now())
               group by art, (gueltig_bis at time zone 'Europe/Berlin')::date) t), '[]'::jsonb),
    'heute', jsonb_build_object(
      'fahrten', exists (select 1 from public.fahrscheine where user_id = v_uid and grund = 'fahrten' and datum = v_heute),
      'duell', exists (select 1 from public.fahrscheine where user_id = v_uid and grund = 'duell' and datum = v_heute),
      'plus', public.fs_wert('tag_fahrten')),
    'paket_menge', public.fs_wert('paket'),
    -- poveznica na paket: samo pretplatnik, bez besplatnih i s malo mjesečnih (podrška, ne guranje prodaje)
    'paket_kaufbar', v_ist_abo and v_frei = 0 and v_abo_n < public.fs_wert('paket_ab_abo_unter')
                     and coalesce((select wert from public.fahrschein_einstellungen where schluessel = 'paddle_paket_preis'), '') <> ''
  );
end;
$$;
revoke all on function public.fahrscheine_stand() from public, anon;
grant execute on function public.fahrscheine_stand() to authenticated;

-- ───────────────────────── Paddle: kupnja paketa (transaction.completed) ─────────────────────────
-- Isto kao u 20261120220000_sprint06b_abo.sql; nova je samo grana za jednokratnu kupnju paketa.
create or replace function public.paddle_ereignis(p jsonb)
returns text
language plpgsql security definer set search_path = public
as $$
declare
  v_typ text := p->>'event_type';
  v_zeit timestamptz := (p->>'occurred_at')::timestamptz;
  d jsonb := p->'data';
  v_sub text := d->>'id';
  v_uid uuid;
  v_roh text := d->'custom_data'->>'user_id';
  v_alt public.entitlements;
  v_status text;
  v_bis timestamptz;
  v_cancel timestamptz;
  v_plan text;
  v_erg text;
  v_preis text;
  v_stueck integer;
begin
  insert into public.paddle_events (event_id, event_type, occurred_at, subscription_id, payload)
  values (p->>'event_id', v_typ, v_zeit, case when v_typ like 'subscription.%' then v_sub end, p)
  on conflict (event_id) do nothing;
  if not found then return 'doppelt'; end if;

  if v_typ = 'transaction.completed' then
    -- Sprint 37-04: jednokratna kupnja paketa Fahrscheina (cijena iz fahrschein_einstellungen.paddle_paket_preis)
    v_preis := coalesce((select wert from public.fahrschein_einstellungen where schluessel = 'paddle_paket_preis'), '');
    select coalesce(sum(coalesce((i->>'quantity')::int, 1)), 0)::int into v_stueck
      from jsonb_array_elements(coalesce(d->'items', '[]'::jsonb)) i
     where v_preis <> '' and coalesce(i->'price'->>'id', i->>'price_id') = v_preis;
    if v_stueck = 0 then
      v_erg := 'ignoriert';
    else
      if v_roh ~* '^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$' then v_uid := v_roh::uuid; end if;
      if v_uid is null or not exists (select 1 from public.profiles where id = v_uid) then
        v_erg := 'ohne_nutzer';                    -- ručno provjeriti (paddle_events)
      else
        insert into public.fahrscheine (user_id, art, grund, menge, rest, gueltig_bis, bezug)
        values (v_uid, 'paket', 'paket', public.fs_wert('paket') * v_stueck, public.fs_wert('paket') * v_stueck, null, d->>'id')
        on conflict do nothing;
        v_erg := 'paket';
      end if;
    end if;
  elsif v_typ not like 'subscription.%' then
    v_erg := 'ignoriert';
  else
    select * into v_alt from public.entitlements where external_subscription_id = v_sub;
    if v_roh ~* '^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$' then v_uid := v_roh::uuid; end if;
    v_uid := coalesce(v_alt.user_id, v_uid);
    if v_uid is null or not exists (select 1 from public.profiles where id = v_uid) then
      v_erg := 'ohne_nutzer';                      -- ručno provjeriti (paddle_events)
    elsif v_alt.id is not null and v_alt.last_webhook_at is not null and v_alt.last_webhook_at > v_zeit then
      v_erg := 'veraltet';                         -- noviji događaj već primijenjen (isto vrijeme se primjenjuje)
    else
      v_status := case d->>'status'
        when 'active' then 'active' when 'trialing' then 'active'
        when 'past_due' then 'grace'               -- Paddle još pokušava naplatu: pristup ostaje
        else 'expired' end;                        -- paused, canceled
      -- 3 dana zaštite nakon kraja razdoblja, da kasni webhook obnove ne zaključa igrača
      v_bis := case when v_status in ('active', 'grace')
        then coalesce((d->'current_billing_period'->>'ends_at')::timestamptz, v_zeit) + interval '3 days'
        else coalesce((d->>'canceled_at')::timestamptz, v_zeit) end;
      v_cancel := case when d->'scheduled_change'->>'action' = 'cancel'
        then (d->'scheduled_change'->>'effective_at')::timestamptz end;
      v_plan := case d->'billing_cycle'->>'interval' when 'year' then 'jahr' when 'month' then 'monat' end;
      if v_alt.id is null then
        insert into public.entitlements (user_id, entitlement_key, status, starts_at, ends_at, source,
          external_customer_id, external_subscription_id, last_webhook_at, plan, cancel_at, note)
        values (v_uid, 'abo', v_status,
          coalesce((d->>'started_at')::timestamptz, (d->'current_billing_period'->>'starts_at')::timestamptz, v_zeit),
          v_bis, 'abo', d->>'customer_id', v_sub, v_zeit, v_plan, v_cancel, 'Paddle');
      else
        update public.entitlements set status = v_status, ends_at = v_bis, cancel_at = v_cancel,
          plan = coalesce(v_plan, plan), external_customer_id = coalesce(d->>'customer_id', external_customer_id),
          last_webhook_at = v_zeit, updated_at = now()
        where id = v_alt.id;
      end if;
      -- kupnja usred probe: proba završava (odluka 20. 11. 2026)
      if v_status = 'active' then
        update public.entitlements set status = 'expired', ends_at = least(ends_at, now()), updated_at = now()
        where user_id = v_uid and entitlement_key = 'probe' and status = 'active' and ends_at > now();
      end if;
      v_erg := 'ok';
    end if;
  end if;
  update public.paddle_events set ergebnis = v_erg where event_id = p->>'event_id';
  return v_erg;
end;
$$;
revoke all on function public.paddle_ereignis(jsonb) from public, anon, authenticated;
grant execute on function public.paddle_ereignis(jsonb) to service_role;

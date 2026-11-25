-- Sprint 37-04b (odluke Kresimira 25. 11. 2026, 20:30–20:42): dopuna Fahrscheina
--   1. „Duell starten“: Fahrschein se rezervira pri ulasku u traženje (provjera slobodnih, i na dva uređaja s istim Kontom)
--   2. duel se plaća SAMO JEDNOM – plaća onaj tko ga pokreće:
--        izazov / poveznica / Revanche → izazivač; otvoreni duel → onaj tko ga je otvorio, tko uđe ne plaća;
--        slučajni par → onaj koji je PRVI počeo tražiti (spieler_a); drugome se rezervacija vraća kad izađe iz traženja
--   3. povrat: duel bez rezultata u kojem nisu oba igrala → povrat; oba su počela pa je istekao → povrat samo ako nije kriv
--      platiša (kriv = onaj na potezu kad je istekao; kod odbijanja/povlačenja onaj tko je to napravio)
-- Radi nakon bilo koje verzije 20261125230000_sprint37_04_fahrscheine.sql (s rezervacijom ili bez nje). Idempotentno.
-- Pokretanje: SQL Editor → cijela datoteka → Run.

-- ───────────────────────── rezervacija: stupac ─────────────────────────
alter table public.duell_suche add column if not exists fahrschein_buchung uuid references public.fahrschein_buchungen (id) on delete set null;

-- ───────────────────────── trošenje (vraća id knjiženja) ─────────────────────────
drop function if exists public.fahrschein_abbuchen(uuid, uuid, boolean);
create function public.fahrschein_abbuchen(p_user uuid, p_duell uuid, p_streng boolean)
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

-- ───────────────────────── povrat ─────────────────────────
-- jedno knjiženje: na istu stavku ako još vrijedi, inače novi besplatni s punim rokom (jednom po knjiženju)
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

-- povrat plaćenog za duel (osim igraču p_ausser = krivac); tko i dalje traži protivnika, zadržava ga kao rezervaciju
drop function if exists public.fahrschein_rueck(uuid);
create or replace function public.fahrschein_rueck(p_duell uuid, p_ausser uuid default null)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  b record;
begin
  for b in select x.* from public.fahrschein_buchungen x
            where x.duell_id = p_duell and x.delta < 0
              and x.user_id is distinct from p_ausser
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
revoke all on function public.fahrschein_rueck(uuid, uuid) from public, anon, authenticated;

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
-- nastanak: slučajni par → plaća samo onaj koji je prvi počeo tražiti (spieler_a); drugi zadržava rezervaciju dok traži,
--           a kad izađe iz traženja, vraća mu se (fs_suche_ende)
--           sve ostalo (izazov, poveznica, Revanche, otvoreni duel) → izazivač, strogo
create or replace function public.fs_duell_neu()
returns trigger
language plpgsql security definer set search_path = public
as $$
begin
  if new.art = 'zufall' then
    if not public.fs_reservierung_nutzen(new.spieler_a, new.id) then
      perform public.fahrschein_abbuchen(new.spieler_a, new.id, false);   -- samo traženja starija od ove dopune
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

-- ulazak u otvoreni duel: ne plaća (platio je onaj tko ga je otvorio)
-- kraj bez rezultata: nisu oba igrala → povrat svima; oba su igrala → povrat svima osim krivcu
create or replace function public.fs_duell_aenderung()
returns trigger
language plpgsql security definer set search_path = public
as $$
declare
  v_beide boolean;
  v_schuld uuid;
begin
  if new.status in ('abgelaufen', 'abgelehnt', 'zurueckgezogen', 'abgebrochen')
     and old.status not in ('abgelaufen', 'abgelehnt', 'zurueckgezogen', 'abgebrochen', 'beendet') then
    v_beide := new.spieler_b is not null
      and exists (select 1 from public.duell_antworten a
                   where a.duell_id = new.id and a.user_id = new.spieler_a and a.beantwortet_um is not null)
      and exists (select 1 from public.duell_antworten a
                   where a.duell_id = new.id and a.user_id = new.spieler_b and a.beantwortet_um is not null);
    if not v_beide then
      perform public.fahrschein_rueck(new.id, null);
    else
      -- istek: kriv je onaj na potezu; odbijanje/povlačenje: onaj tko je to napravio
      v_schuld := case when new.status in ('abgelehnt', 'zurueckgezogen') then coalesce((select auth.uid()), old.am_zug)
                       else old.am_zug end;
      if v_schuld is not null then
        perform public.fahrschein_rueck(new.id, v_schuld);
      end if;
    end if;
  end if;
  return null;
end;
$$;
drop trigger if exists fs_duell_aenderung on public.duelle;
create trigger fs_duell_aenderung after update of spieler_b, status on public.duelle
  for each row execute function public.fs_duell_aenderung();

-- ───────────────────────── traženje: rezervacija pri ulasku, povrat pri izlasku ─────────────────────────
create or replace function public.fs_suche_neu()
returns trigger
language plpgsql security definer set search_path = public
as $$
begin
  if exists (select 1 from public.duell_suche where user_id = new.user_id) then return new; end if;
  new.fahrschein_buchung := public.fahrschein_abbuchen(new.user_id, null, true);   -- bez Konta / slobodnog Fahrscheina: greška
  return new;
end;
$$;
drop trigger if exists fs_suche_neu on public.duell_suche;
create trigger fs_suche_neu before insert on public.duell_suche
  for each row execute function public.fs_suche_neu();

-- izlazak iz traženja (Abbrechen, priključio se tuđem duelu, odbio ponudu, istek nakon 2 min) → rezervacija natrag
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

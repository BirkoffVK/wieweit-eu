-- Wie weit? – Sprint 19c: dueli i za goste (odluka Kresimira 23. 11. 2026 – „otvoriti duele i za gast, moramo to istestirati“).
-- Mijenja odluku od 22. 11. („duel samo za prijavljene“). Prekidač: duell_konst()->'gaeste' (true = i gosti bez računa;
-- false = opet samo s računom) – prije objave odlučiti.
-- Gost = anonimni igrač na uređaju. Kad se kasnije prijavi (spajanje računa, Edge funkcija fahrt → ligen_merge), njegovi
-- dueli, odgovori, viđena pitanja i rang prelaze na račun (duell_merge) – fahrt se ne mijenja.
-- Pokretanje: SQL Editor → cijela datoteka → Run (nakon 20261123100000_sprint19b_duell.sql). Idempotentno.

create or replace function public.duell_konst()
returns jsonb
language sql immutable
as $$
  select jsonb_build_object(
    'runden', 5, 'fragen_pro_runde', 3,
    'sekunden', 20, 'toleranz_s', 3,
    'frist_h', 24,
    'online_s', 15, 'bestaetigen_s', 30, 'warten_s', 60,
    'wiederholung_tage', 60,
    'gleichzeitig', 5, 'gleichzeitig_premium', 5,        -- pretplata: odluka u fazi pretplate
    'offen_max', 1,
    'gaeste', true,                                       -- odluka Kresimira 23. 11. 2026: dueli i za goste (prekidač)
    'elo_start', 1000, 'k_neu', 32, 'k', 16, 'k_grenze', 20,
    'stat_min', 50, 'stat_zu_leicht', 0.97, 'stat_zu_schwer', 0.05,
    'bereiche', jsonb_build_array('geografie', 'natur', 'essen', 'sport', 'kultur', 'wissenschaft', 'alltag', 'offen', 'regional')
  );
$$;
revoke all on function public.duell_konst() from public, anon;
grant execute on function public.duell_konst() to authenticated, service_role;

-- igrač u duelu: s računom, a uz prekidač 'gaeste' i gost (anonimna sesija)
create or replace function public.duell_uid()
returns uuid
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
begin
  if v_uid is null
     or (not coalesce((public.duell_konst()->>'gaeste')::boolean, false) and not public.ist_angemeldet(v_uid)) then
    raise exception 'Duelle gibt es mit einem Konto (E-Mail) – melde dich unter Fahrgast an.' using errcode = 'P0001';
  end if;
  return v_uid;
end;
$$;
revoke all on function public.duell_uid() from public, anon, authenticated;

create or replace function public.duell_herausfordern(p_user uuid)
returns uuid
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  v_liga uuid;
  v_id uuid;
begin
  perform public.duell_ablauf();
  if p_user is null or p_user = v_uid then
    raise exception 'Gegen dich selbst kannst du nicht spielen.' using errcode = 'P0001';
  end if;
  select m1.liga_id into v_liga
    from public.liga_mitglieder m1
    join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id and m2.user_id = p_user
    join public.ligen l on l.id = m1.liga_id and l.archiviert_at is null
   where m1.user_id = v_uid
   order by l.name limit 1;
  if v_liga is null then
    raise exception 'Herausfordern kannst du nur Mitspieler aus deinen Freundesligen.' using errcode = 'P0001';
  end if;
  if public.duell_blockiert(v_uid, p_user) then
    raise exception 'Mit diesem Fahrgast ist kein Duell möglich.' using errcode = 'P0001';
  end if;
  if not coalesce((public.duell_konst()->>'gaeste')::boolean, false) and not public.ist_angemeldet(p_user) then
    raise exception 'Dieser Mitspieler hat noch kein Konto – Duelle gibt es nur mit Konto.' using errcode = 'P0001';
  end if;
  if exists (select 1 from public.duelle
              where status in ('angefragt', 'angebot', 'laeuft')
                and least(spieler_a, spieler_b) = least(v_uid, p_user) and greatest(spieler_a, spieler_b) = greatest(v_uid, p_user)) then
    raise exception 'Mit diesem Mitspieler läuft schon ein Duell.' using errcode = 'P0001';
  end if;
  perform public.duell_grenze_pruefen(v_uid);
  insert into public.duelle (art, liga_id, spieler_a, spieler_b, status, am_zug, frist)
  values ('liga', v_liga, v_uid, p_user, 'angefragt', p_user,
          now() + make_interval(hours => (public.duell_konst()->>'frist_h')::int))
  returning id into v_id;
  return v_id;
end;
$$;
revoke all on function public.duell_herausfordern(uuid) from public, anon;
grant execute on function public.duell_herausfordern(uuid) to authenticated;

create or replace function public.duell_dran()
returns integer
language sql stable security definer set search_path = public
as $$
  select case when (select auth.uid()) is null
                 or (not coalesce((public.duell_konst()->>'gaeste')::boolean, false) and not public.ist_angemeldet((select auth.uid())))
              then 0 else (
    select count(*)::integer from public.duelle d
     where (d.spieler_a = (select auth.uid()) or d.spieler_b = (select auth.uid()))
       and d.status in ('angefragt', 'laeuft', 'offen') and d.am_zug = (select auth.uid())
       and (d.frist is null or d.frist > now())) end;
$$;
revoke all on function public.duell_dran() from public, anon;
grant execute on function public.duell_dran() to authenticated;

-- ───────────────────────── spajanje računa (gost → račun): dueli idu na račun ─────────────────────────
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
  return n;
end;
$$;
revoke all on function public.duell_merge(uuid, uuid) from public, anon, authenticated;
grant execute on function public.duell_merge(uuid, uuid) to service_role;

-- ligen_merge (Sprint 13/18) – poziva ga Edge funkcija fahrt pri spajanju računa; dopuna: duell_merge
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
  -- Sprint 19c: dueli gosta idu na račun
  perform public.duell_merge(p_alt, p_neu);
  return n;
end;
$$;
revoke all on function public.ligen_merge(uuid, uuid) from public, anon, authenticated;
grant execute on function public.ligen_merge(uuid, uuid) to service_role;

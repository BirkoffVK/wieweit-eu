-- Plan izdanja C5b (26. 12. 2026): spajanje dvaju pravih računa.
-- Povod: prijava s Appleom uz skrivenu adresu, a kasnije kodom ili Googleom na pravu adresu = dva računa istog igrača.
-- p_weg odlazi, p_bleibt ostaje. Zove samo Edge funkcija fahrt („konten_verbinden“), nakon što je provjerila OBJE sesije
-- (igrač je prijavom dokazao oba računa). Nakon ove funkcije fahrt briše račun p_weg i, ako treba, upisuje adresu (email).
-- Gost → račun ide i dalje starim putem (zusammenfuehren: entitlements_merge, ligen_merge, merge_accounts).
--
-- Pravila:
-- - oba računa s pretplatom ili u obitelji (Family) → odbija se (konto:zwei_abos); inače pretplata i obitelj prelaze na račun koji ostaje
-- - vožnje, lige, dueli, Učenje, uvjeti, favoriti: iste funkcije kao kod gosta (isti dan: ranija vožnja ostaje službena)
-- - profil: vrijedi profil računa koji ostaje, prazna polja dopune se s drugog (merge_accounts); rang duela isto
-- - kupljene i zamijenjene vozne karte prelaze; dnevne i početne ne (po jedna na račun)
-- - osvojene razine Erfolga ostaju osvojene; Bahnpunkte i stanje Erfolga fahrt računa iznova (fortschritt_sicher)
-- - zabrana (spieler_sperre) prelazi na račun koji ostaje
-- - načini prijave Google / Apple prelaze na račun koji ostaje (auth.identities); adresa: vidi dolje

create or replace function public.konto_merge(p_weg uuid, p_bleibt uuid)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  uw auth.users;
  ub auth.users;
  v_bw boolean;
  v_bb boolean;
  v_iw boolean;
  v_ib boolean;
  v_email text;
  r jsonb;
  c_relay constant text := '@privaterelay\.appleid\.com$';
begin
  if p_weg is null or p_bleibt is null or p_weg = p_bleibt then
    raise exception 'konto:gleich' using errcode = 'P0001';
  end if;
  -- dva istodobna spajanja istih računa ne idu jedno preko drugog
  perform pg_advisory_xact_lock(hashtext('konto_merge'), hashtext(least(p_weg, p_bleibt)::text));

  select * into uw from auth.users where id = p_weg;
  select * into ub from auth.users where id = p_bleibt;
  if uw.id is null or ub.id is null then
    raise exception 'konto:fehlt' using errcode = 'P0001';
  end if;
  if coalesce(uw.is_anonymous, false) or coalesce(ub.is_anonymous, false) then
    raise exception 'konto:nur_konten' using errcode = 'P0001';
  end if;
  if exists (select 1 from public.admins a where a.user_id in (p_weg, p_bleibt)) then
    raise exception 'konto:admin' using errcode = 'P0001';
  end if;

  -- pretplata ili obitelj na oba računa: ne spajamo sami (dvije naplate, dvije obitelji)
  v_bw := exists (select 1 from public.entitlements e
                   where e.user_id = p_weg and e.entitlement_key = 'abo' and e.status in ('active', 'grace')
                     and (e.ends_at is null or e.ends_at > now()))
       or exists (select 1 from public.familie_clanovi c where c.user_id = p_weg);
  v_bb := exists (select 1 from public.entitlements e
                   where e.user_id = p_bleibt and e.entitlement_key = 'abo' and e.status in ('active', 'grace')
                     and (e.ends_at is null or e.ends_at > now()))
       or exists (select 1 from public.familie_clanovi c where c.user_id = p_bleibt);
  if v_bw and v_bb then
    raise exception 'konto:zwei_abos' using errcode = 'P0001';
  end if;

  -- prava pristupa (pretplata, proba) i obitelj; Paddle kod sljedeće obavijesti nalazi igrača po retku pretplate
  perform public.entitlements_merge(p_weg, p_bleibt);
  if not v_bb then
    update public.familien set platitelj = p_bleibt where platitelj = p_weg;
    update public.familie_clanovi set user_id = p_bleibt where user_id = p_weg;
  end if;

  -- lige, blokiranja, uklonjeni članovi, Učenje, uvjeti, favoriti, dueli, grupni dueli
  perform public.ligen_merge(p_weg, p_bleibt);
  -- vožnje i prazna polja profila
  r := public.merge_accounts(p_weg, p_bleibt);

  -- vozne karte: kupljene, iz pretplate, vraćene, od admina i zamijenjene za Bahnpunkte (s knjiženjima)
  with f as (
    update public.fahrscheine set user_id = p_bleibt
     where user_id = p_weg and grund not in ('start', 'fahrten', 'duell', 'fenster')
    returning id)
  update public.fahrschein_buchungen b set user_id = p_bleibt
    from f where b.posten_id = f.id and b.user_id = p_weg;
  update public.bahnpunkte_tausch set user_id = p_bleibt where user_id = p_weg;

  -- osvojeno ostaje osvojeno
  insert into public.erfolg_stufen_erreicht (user_id, familie, spiel, stufe, am)
    select p_bleibt, x.familie, x.spiel, x.stufe, x.am from public.erfolg_stufen_erreicht x where x.user_id = p_weg
    on conflict do nothing;
  insert into public.erfolge_erreicht (user_id, erfolg_id, spiel, am)
    select p_bleibt, x.erfolg_id, x.spiel, x.am from public.erfolge_erreicht x where x.user_id = p_weg
    on conflict do nothing;

  -- dani igranja i statistika partnera
  insert into public.aktiv_tag (user_id, datum, spiel)
    select p_bleibt, x.datum, x.spiel from public.aktiv_tag x where x.user_id = p_weg
    on conflict do nothing;
  insert into public.aktiv_erst as n (user_id, spiel, datum)
    select p_bleibt, x.spiel, x.datum from public.aktiv_erst x where x.user_id = p_weg
    on conflict (user_id, spiel) do update set datum = least(n.datum, excluded.datum);
  insert into public.partner_spieler (buchung_id, user_id, erst)
    select x.buchung_id, p_bleibt, x.erst from public.partner_spieler x where x.user_id = p_weg
    on conflict do nothing;
  insert into public.partner_start (datum, spiel, user_id, geraet, stunde)
    select x.datum, x.spiel, p_bleibt, x.geraet, x.stunde from public.partner_start x where x.user_id = p_weg
    on conflict do nothing;
  update public.spieler_wissen w set user_id = p_bleibt
   where w.user_id = p_weg
     and not exists (select 1 from public.spieler_wissen x where x.user_id = p_bleibt and x.spiel = w.spiel);

  -- zabrana ne nestaje spajanjem
  insert into public.spieler_sperre (user_id, stufe, grund, notiz, seit, bis, admin_id)
    select p_bleibt, x.stufe, x.grund, x.notiz, x.seit, x.bis, x.admin_id from public.spieler_sperre x where x.user_id = p_weg
    on conflict (user_id) do nothing;

  -- pozivnice i adminov dnevnik o igraču ostaju uz igrača
  update public.einladungen set erstellt_von = p_bleibt where erstellt_von = p_weg;
  update public.admin_protokoll set ziel_user = p_bleibt where ziel_user = p_weg;

  -- načini prijave: Google / Apple računa koji odlazi od sada vode na račun koji ostaje
  v_iw := exists (select 1 from auth.identities i where i.user_id = p_weg and i.provider = 'email');
  v_ib := exists (select 1 from auth.identities i where i.user_id = p_bleibt and i.provider = 'email');
  update auth.identities set user_id = p_bleibt, updated_at = now()
   where user_id = p_weg and provider <> 'email';

  -- adresa računa koji ostaje mijenja se samo kad je to igraču u korist:
  -- njegova je skrivena Appleova (ili je nema), a druga je prava; ili se kodom prijavljivao samo na drugu
  v_email := case
    when uw.email is null or uw.email ~* c_relay then null
    when ub.email is null or ub.email ~* c_relay then uw.email
    when v_iw and not v_ib then uw.email
    else null end;

  return r || jsonb_build_object('email', v_email);
end;
$$;

revoke all on function public.konto_merge(uuid, uuid) from public, anon, authenticated;
grant execute on function public.konto_merge(uuid, uuid) to service_role;

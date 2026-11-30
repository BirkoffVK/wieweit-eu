-- Sprint 45-P2 (odluke Kresimira 29. 11. 2026): Erfolgi i Bahnpunkte „samo dodaj“ – bez preračunavanja.
--   • Osvojeno ostaje: razine (erfolg_stufen_erreicht) i stavke Bahnpunkte (punkte_buchungen) se upisuju jednom i više se ne diraju.
--   • Novi događaj samo dodaje svoje brojke (kraj vožnje, kraj duela, grupni izazov, karta iz prozora, ulazak u ligu) – bez čitanja povijesti
--     igrača i bez tuđih vožnji. Moderacija i preračun vožnje ne pokreću ništa (45-P1).
--   • Brojke koje ovise o drugim igračima (Einsamer Wolf, Rarität, Tagesbester, pobjeda dana u Freundesligi) i priznati predloženi odgovori:
--     jedan noćni prolaz samo za upravo zatvoren dan (fortschritt_nacht; isti pg_cron posao „wieweit-fortschritt-nacht“).
--   • Puni izračun (fortschritt_berechnen) ostaje netaknut kao ručni alat: admin „Alle neu berechnen“ i spajanje računa (jednom, Edge `fahrt`).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run, odmah nakon 45-P1 (ponovno pokretanje je bezopasno).
-- Svaki poziv iz okidača ide preko fs_sicher_* / bloka exception: greška u Erfolgima nikad ne smije zaustaviti vožnju, duel ni kartu.

-- ---------- stanje ----------
-- zustand: tekuće stanje koje brojanje treba (niz dana, niz pobjeda) – ne ide igraču; felder: osvojena polja lige (za kartu)
alter table public.fortschritt_stand
  add column if not exists zustand jsonb not null default '{}'::jsonb,
  add column if not exists felder text[] not null default '{}';
comment on column public.fortschritt_stand.zustand is '45-P2: tekuće stanje brojanja (serie_tag, serie_akt, duell_serie_akt)';
comment on column public.fortschritt_stand.felder is '45-P2: osvojena polja lige (id-evi) – karta se računa iz ovoga, ne iz povijesti vožnji';

-- zatvoreni dani koje je noćni prolaz obradio (da se nijedan ne broji dvaput)
create table if not exists public.fortschritt_tag_fertig (
  daily_offer_id bigint primary key references public.daily_offers (id) on delete cascade,
  am timestamptz not null default now()
);
-- pojedinačni događaji koji se smiju brojati samo jednom, a nemaju svoj okidač (priznat predloženi odgovor)
create table if not exists public.fortschritt_gezaehlt (
  user_id uuid not null references public.profiles (id) on delete cascade,
  art text not null,
  ref text not null,
  am timestamptz not null default now(),
  primary key (user_id, art, ref)
);
alter table public.fortschritt_tag_fertig enable row level security;
alter table public.fortschritt_gezaehlt enable row level security;
revoke all on table public.fortschritt_tag_fertig, public.fortschritt_gezaehlt from public, anon, authenticated;

-- ---------- pomoćne funkcije ----------
-- brojke += delta (ključ koji ne postoji kreće od 0); red nastaje ako ga nema
create or replace function public.fs_plus(p_user uuid, p_spiel text, p_delta jsonb)
returns void
language sql security definer set search_path = public
as $$
  insert into public.fortschritt_stand as st (user_id, spiel, werte, aktualisiert)
  values (p_user, p_spiel, coalesce(jsonb_strip_nulls(p_delta), '{}'::jsonb), now())
  on conflict (user_id, spiel) do update set
    werte = st.werte || coalesce((select jsonb_object_agg(d.key, to_jsonb(coalesce((st.werte ->> d.key)::numeric, 0) + d.value::numeric))
                                    from jsonb_each_text(coalesce(jsonb_strip_nulls(p_delta), '{}'::jsonb)) d), '{}'::jsonb),
    aktualisiert = now();
$$;

-- greška u Erfolgima: samo zapis (kao fortschritt_sicher)
create or replace function public.fs_fehler(p_user uuid, p_wo text, p_text text)
returns void
language plpgsql security definer set search_path = public
as $$
begin
  raise warning 'Erfolge (%) – %', p_wo, p_text;
  insert into public.fortschritt_fehler (user_id, fehler) values (p_user, left(p_wo || ': ' || coalesce(p_text, ''), 1000));
exception when others then null;
end;
$$;

-- nove razine iz trenutnih brojki + Bahnpunkte za njih. Izvor: korak 5 iz fortschritt_berechnen (44-03a) – doslovno;
-- bodovi razina: samo dodavanje (on conflict do nothing), ništa se ne briše.
create or replace function public.fs_stufen(p_user uuid)
returns void
language plpgsql security definer set search_path = public
as $$
begin
  insert into public.erfolg_stufen_erreicht (user_id, familie, spiel, stufe)
  select p_user, f.id, st.spiel, k.k
    from public.erfolg_familien f
    join public.fortschritt_stand st on st.user_id = p_user
                                    and ((f.scope = 'global' and st.spiel = 'global') or (f.scope = 'liga' and st.spiel <> 'global'))
    cross join lateral generate_subscripts(f.stufen, 1) k(k)
   where f.aktiv and coalesce((st.werte->>f.metrik)::numeric, 0) >= f.stufen[k.k]
  on conflict do nothing;
  update public.fortschritt_stand g
     set werte = g.werte || coalesce((select jsonb_object_agg(z.id, (select coalesce(sum(public.andenken_anzahl(t.stufen[1], (g.werte->>t.metrik)::numeric,
                                                                                exists (select 1 from public.erfolg_stufen_erreicht x
                                                                                         where x.user_id = p_user and x.familie = t.id))), 0)
                                                                     from public.erfolg_familien t
                                                                    where t.aktiv and t.sammlung = z.id))
                                        from public.erfolg_familien z
                                       where z.aktiv and exists (select 1 from public.erfolg_familien t where t.sammlung = z.id)), '{}'::jsonb)
   where g.user_id = p_user and g.spiel = 'global';
  insert into public.erfolg_stufen_erreicht (user_id, familie, spiel, stufe)
  select p_user, f.id, 'global', k.k
    from public.erfolg_familien f
    join public.fortschritt_stand st on st.user_id = p_user and st.spiel = 'global'
    cross join lateral generate_subscripts(f.stufen, 1) k(k)
   where f.aktiv and f.sammlung is null and exists (select 1 from public.erfolg_familien t where t.sammlung = f.id)
     and coalesce((st.werte->>f.metrik)::numeric, 0) >= f.stufen[k.k]
  on conflict do nothing;

  insert into public.punkte_buchungen (user_id, spiel, quelle, ref, punkte, am)
  select p_user, es.spiel, 'erfolg', es.familie || ':' || es.stufe, f.punkte[es.stufe], es.am
    from public.erfolg_stufen_erreicht es join public.erfolg_familien f on f.id = es.familie
   where es.user_id = p_user and coalesce(f.punkte[es.stufe], 0) > 0
  on conflict (user_id, spiel, quelle, ref) do nothing;
end;
$$;

-- lige igrača (trenutno stanje, samo njegove lige): broj liga, osnovanih liga i suigrača
create or replace function public.fs_liga_werte(p_user uuid)
returns void
language sql security definer set search_path = public
as $$
  insert into public.fortschritt_stand as st (user_id, spiel, werte, aktualisiert)
  values (p_user, 'global', jsonb_build_object(
    'ligen', (select count(*) from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id and l.archiviert_at is null where m.user_id = p_user),
    'ligen_gegruendet', (select count(*) from public.ligen l where l.besitzer = p_user and l.archiviert_at is null),
    'mitspieler', (select count(distinct m2.user_id) from public.liga_mitglieder m1
                     join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id and m2.user_id <> p_user
                     join public.ligen l on l.id = m1.liga_id and l.archiviert_at is null
                    where m1.user_id = p_user)), now())
  on conflict (user_id, spiel) do update set werte = st.werte || excluded.werte, aktualisiert = now();
$$;

-- ---------- kraj vožnje ----------
-- Brojke i Bahnpunkte JEDNE vožnje (poziva se jednom, kad su upisani njezini odgovori). Mjerila kao u fortschritt_berechnen (44-03a).
create or replace function public.fortschritt_fahrt(p_journey uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  pk jsonb := (select punkte from public.fortschritt_konfig where id = 1);
  j public.journeys;
  o public.daily_offers;
  u uuid;
  v_zone text;
  v_radar boolean; v_km numeric; v_proz numeric; v_roh numeric; v_station text;
  v_ids text[]; v_felder text[];
  v_start timestamptz; v_ende timestamptz;
  v_raketen integer; v_perfekt boolean;
  v_heimat text;
  v_ligen integer; v_n integer;
  z jsonb; v_tag date; v_akt integer;
  w jsonb;
begin
  if pk is null then return; end if;
  select * into j from public.journeys where id = p_journey;
  if not found or j.superseded_at is not null or j.hin_result is null then return; end if;
  u := j.owner_id;
  select heimat_station into v_heimat from public.profiles where id = u;
  if not found then return; end if;
  select * into o from public.daily_offers where id = j.daily_offer_id;
  v_zone := public.spiel_zone(o.country);

  v_radar := coalesce((j.hin_result->>'radar')::boolean, false);
  v_km := coalesce((j.hin_result->>'km')::numeric, 0);
  v_proz := coalesce((j.hin_result->>'proz')::numeric, 0);
  v_roh := coalesce((j.hin_result->>'roh')::numeric, 0);
  v_station := j.hin_result->>'station';
  v_ids := case when jsonb_typeof(j.hin_result->'ids') = 'array'
                then array(select jsonb_array_elements_text(j.hin_result->'ids')) else '{}'::text[] end;
  v_ende := coalesce(j.hin_completed_at, now());
  v_start := coalesce(j.hin_started_at, v_ende);
  select count(*) filter (where a.vehicle = 'rakete')::int, count(*) >= 6 and count(*) = count(a.answer_index)
    into v_raketen, v_perfekt
    from public.journey_answers a where a.journey_id = j.id and a.direction = 'hin';

  -- „großer Tag“: ovom vožnjom igrač je taj dan vozio u svim ligama (čita samo vožnje tog jednog dana)
  v_ligen := greatest((select count(*) from public.spiele where aktiv)::int, 2);
  select count(distinct o2.country) into v_n
    from public.daily_offers o2
    join public.journeys q on q.daily_offer_id = o2.id and q.owner_id = u and q.superseded_at is null
   where o2.game_date = o.game_date and not coalesce((q.hin_result->>'radar')::boolean, false);

  -- 1) brojke za sve lige zajedno ('global')
  perform public.fs_plus(u, 'global', jsonb_build_object(
    'fahrten', case when not v_radar then 1 end,
    'ziele', case when not v_radar and v_station = j.destination then 1 end,
    'km', case when not v_radar and v_km > 0 then round(v_km) end,
    'raketen', case when not v_radar and v_raketen > 0 then v_raketen end,
    'perfekt', case when not v_radar and v_perfekt then 1 end,
    'geblitzt', case when v_radar then 1 end,
    'mitternacht', case when (v_start at time zone v_zone)::time >= time '23:55' or (v_start at time zone v_zone)::time < time '00:05' then 1 end,
    'fruehaufsteher', case when not v_radar and (v_ende at time zone v_zone)::time >= time '04:00' and (v_ende at time zone v_zone)::time < time '06:00' then 1 end,
    'punktlandung', case when not v_radar and v_station = j.destination and v_roh > 0 and v_roh <= v_km * 1.005 then 1 end,
    'knapp_daneben', case when not v_radar and v_station is distinct from j.destination and v_proz >= 95 then 1 end,
    'doppelrakete', case when not v_radar and v_raketen >= 2 then 1 end,
    'heimspiel', case when v_heimat is not null and j.origin = v_heimat then 1 end,
    'feiertag', case when to_char(o.game_date, 'MM-DD') in ('12-24', '12-25', '12-26', '01-01') then 1 end,
    'grosser_tag', case when not v_radar and v_n = v_ligen then 1 end));

  if not v_radar then
    -- niz dana (sve lige): novi dan nastavlja niz ili počinje novi; isti dan (druga liga) ne mijenja ništa
    select zustand into z from public.fortschritt_stand where user_id = u and spiel = 'global';
    v_tag := (z->>'serie_tag')::date;
    v_akt := coalesce((z->>'serie_akt')::int, 0);
    if v_tag is null or o.game_date > v_tag then
      v_akt := case when v_tag = o.game_date - 1 then v_akt + 1 else 1 end;
      update public.fortschritt_stand st
         set zustand = st.zustand || jsonb_build_object('serie_tag', o.game_date, 'serie_akt', v_akt),
             werte = st.werte || jsonb_build_object('serie_max', greatest(coalesce((st.werte->>'serie_max')::int, 0), v_akt))
       where st.user_id = u and st.spiel = 'global';
    end if;

    -- 2) karta lige: nova polja se dodaju spremljenima; postoci iz spiel_felder (bez povijesti vožnji)
    insert into public.fortschritt_stand as st (user_id, spiel, werte, felder, aktualisiert)
    values (u, o.country, '{}'::jsonb, v_ids, now())
    on conflict (user_id, spiel) do update set
      felder = array(select distinct x.id from unnest(st.felder || excluded.felder) as x(id)), aktualisiert = now()
    returning st.felder, st.zustand into v_felder, z;
    w := (
      with f as (select * from public.spiel_felder sf where sf.spiel = o.country),
           b as (select f.bl, bool_and(f.id = any (v_felder)) as alle from f where f.bl is not null group by f.bl)
      select jsonb_build_object(
        'flaeche_proz', case when (select sum(km2) from f) > 0
                             then round(100.0 * coalesce((select sum(km2) from f where f.id = any (v_felder)), 0) / (select sum(km2) from f), 1)
                             else 0 end,
        'bahnhoefe_proz', case when (select count(*) from f) > 0
                               then round(100.0 * (select count(*) from f where f.id = any (v_felder)) / (select count(*) from f), 1)
                               else 0 end,
        'laender_ganz', case when (select count(*) from b) > 0 and (select bool_and(alle) from b) then 999
                             else (select count(*) from b where alle) end,
        'bahnhoefe_n', (select count(*) from f where f.id = any (v_felder))));
    -- niz dana u ovoj ligi → svaki 7. dan niza Bahnpunkte „serie“
    v_tag := (z->>'serie_tag')::date;
    v_akt := coalesce((z->>'serie_akt')::int, 0);
    if v_tag is null or o.game_date > v_tag then
      v_akt := case when v_tag = o.game_date - 1 then v_akt + 1 else 1 end;
      z := jsonb_build_object('serie_tag', o.game_date, 'serie_akt', v_akt);
      if v_akt % 7 = 0 and coalesce((pk->>'serie_7')::int, 0) > 0 then
        insert into public.punkte_buchungen (user_id, spiel, quelle, ref, punkte, am)
        values (u, o.country, 'serie', o.country || ':' || o.game_date, (pk->>'serie_7')::int, (o.game_date + time '12:00') at time zone v_zone)
        on conflict (user_id, spiel, quelle, ref) do nothing;
      end if;
    else
      z := '{}'::jsonb;
    end if;
    update public.fortschritt_stand st set werte = st.werte || w, zustand = st.zustand || z
     where st.user_id = u and st.spiel = o.country;

    -- zajedno iz liga: kolodvori u svim ligama, cijela savezna zemlja, cijela karta, broj Regio liga (najviše nekoliko redaka igrača)
    update public.fortschritt_stand g
       set werte = g.werte || (select jsonb_build_object(
                     'bahnhoefe_alle', coalesce(sum((s.werte->>'bahnhoefe_n')::int), 0),
                     'laender_ganz_max', coalesce(max(case when (s.werte->>'laender_ganz')::int > 0 then 1 else 0 end), 0),
                     'karte_komplett', count(*) filter (where (s.werte->>'flaeche_proz')::numeric >= 99.95),
                     'regio_ligen', count(*) filter (where cardinality(s.felder) > 0 and sp.art = 'regio'))
                     from public.fortschritt_stand s
                     left join public.spiele sp on sp.id = s.spiel
                    where s.user_id = u and s.spiel <> 'global')
     where g.user_id = u and g.spiel = 'global';
  end if;

  -- 3) lige igrača (trenutno stanje) – tu se osvježi i broj suigrača koji su ušli u njegove lige
  perform public.fs_liga_werte(u);

  -- 4) Bahnpunkte ove vožnje (jednom; kasniji preračun vožnje ih ne mijenja)
  if not v_radar then
    insert into public.punkte_buchungen (user_id, spiel, quelle, ref, punkte, am)
    select u, o.country, x.quelle, j.id::text, x.punkte, v_ende
      from (values ('fahrt', case when v_km > 0 then round(v_km / greatest(coalesce((pk->>'fahrt_km_teiler')::numeric, 20), 1))::int else 0 end),
                   ('ziel', case when v_station = j.destination then coalesce((pk->>'ziel')::int, 0) else 0 end),
                   ('rakete', v_raketen * coalesce((pk->>'rakete')::int, 0))) as x(quelle, punkte)
     where x.punkte > 0
    on conflict (user_id, spiel, quelle, ref) do nothing;
  end if;

  perform public.fs_stufen(u);
end;
$$;

-- okidač: odgovori vožnje su upisani (complete_hin: jedna naredba po vožnji) → vožnja se broji jednom
-- Izvor: 20261123160000_sprint20_bahnpunkte_erfolge.sql (fs_trg_answers) – umjesto punog izračuna po igraču, brojanje te vožnje.
create or replace function public.fs_trg_answers()
returns trigger
language plpgsql security definer set search_path = public
as $$
declare
  v_j uuid;
begin
  for v_j in select distinct n.journey_id from neu n where n.direction = 'hin' loop
    begin
      perform public.fortschritt_fahrt(v_j);
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'fahrt ' || v_j, sqlerrm);
    end;
  end loop;
  return null;
end;
$$;
drop trigger if exists fs_answers_upd on public.journey_answers;
drop trigger if exists fs_journeys on public.journeys; -- spajanje računa: Edge `fahrt` zove fortschritt_sicher jednom

-- ---------- kraj duela ----------
create or replace function public.fortschritt_duell(p_duell uuid, p_user uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  pk jsonb := (select punkte from public.fortschritt_konfig where id = 1);
  d public.duelle;
  v_a boolean; v_sieg boolean; v_remis boolean; v_ich integer; v_elo integer; v_auf boolean; v_p integer;
begin
  if pk is null or p_user is null or not exists (select 1 from public.profiles where id = p_user) then return; end if;
  select * into d from public.duelle where id = p_duell;
  if not found or d.status <> 'beendet' then return; end if;
  v_a := d.spieler_a = p_user;
  v_sieg := (d.ergebnis = 'a' and v_a) or (d.ergebnis = 'b' and not v_a);
  v_remis := d.ergebnis = 'remis';
  v_ich := case when v_a then d.punkte_a else d.punkte_b end;
  v_elo := case when v_a then d.elo_a_nachher else d.elo_b_nachher end;
  v_auf := v_sieg
    and (select count(*) from public.duell_antworten a where a.duell_id = d.id and a.user_id = p_user and a.runde <= 3 and a.richtig)
      < (select count(*) from public.duell_antworten a where a.duell_id = d.id and a.user_id <> p_user and a.runde <= 3 and a.richtig);

  perform public.fs_plus(p_user, 'global', jsonb_build_object(
    'duelle', 1,
    'duell_siege', case when v_sieg then 1 end,
    'duell_remis', case when v_remis then 1 end,
    'duell_perfekt', case when v_ich >= 15 then 1 end,
    'aufholjagd', case when v_auf then 1 end));
  -- niz pobjeda i najviši Elo
  update public.fortschritt_stand st
     set zustand = st.zustand || jsonb_build_object('duell_serie_akt', case when v_sieg then coalesce((st.zustand->>'duell_serie_akt')::int, 0) + 1 else 0 end),
         werte = st.werte || jsonb_build_object(
           'duell_serie_max', greatest(coalesce((st.werte->>'duell_serie_max')::int, 0),
                                       case when v_sieg then coalesce((st.zustand->>'duell_serie_akt')::int, 0) + 1 else 0 end),
           'duell_elo_max', greatest(coalesce((st.werte->>'duell_elo_max')::int, 0), coalesce(v_elo, 0)))
   where st.user_id = p_user and st.spiel = 'global';

  v_p := case when v_sieg then coalesce((pk->>'duell_sieg')::int, 0) when v_remis then coalesce((pk->>'duell_remis')::int, 0)
              else coalesce((pk->>'duell_niederlage')::int, 0) end;
  if v_p > 0 then
    insert into public.punkte_buchungen (user_id, spiel, quelle, ref, punkte, am)
    values (p_user, 'global', 'duell', d.id::text, v_p, coalesce(d.beendet, now()))
    on conflict (user_id, spiel, quelle, ref) do nothing;
  end if;
  perform public.fs_stufen(p_user);
end;
$$;

-- Izvor: 20261123160000_sprint20_bahnpunkte_erfolge.sql (fs_trg_duelle) – samo prijelaz u „beendet“, po igraču brojanje tog duela.
create or replace function public.fs_trg_duelle()
returns trigger
language plpgsql security definer set search_path = public
as $$
declare
  u uuid;
begin
  if new.status = 'beendet' and old.status is distinct from 'beendet' then
    foreach u in array array[new.spieler_a, new.spieler_b] loop
      continue when u is null;
      begin
        perform public.fortschritt_duell(new.id, u);
      exception when others then
        perform public.fs_fehler(u, 'duell ' || new.id, sqlerrm);
      end;
    end loop;
  end if;
  return null;
end;
$$;
drop trigger if exists fs_duelle on public.duelle;
create trigger fs_duelle after update of status on public.duelle
  for each row execute function public.fs_trg_duelle();

-- ---------- grupni izazov ----------
-- igrač je završio svoj dio: „gestartet“ (izazivač), „volle Zehn“, Bahnpunkte za odigrano (najviše gruppe_max_tag dnevno)
create or replace function public.fortschritt_gruppe_spieler(p_gruppe uuid, p_user uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  pk jsonb := (select punkte from public.fortschritt_konfig where id = 1);
  g public.gruppen_duelle;
  t public.gruppen_teilnehmer;
  v_gmax integer; v_tz text; v_am timestamptz; v_n integer; v_voll boolean;
begin
  if pk is null or not exists (select 1 from public.profiles where id = p_user) then return; end if;
  select * into g from public.gruppen_duelle where id = p_gruppe;
  select * into t from public.gruppen_teilnehmer where gruppe_id = p_gruppe and user_id = p_user;
  if g.id is null or t.user_id is null or t.status <> 'fertig' then return; end if;
  v_gmax := coalesce((pk->>'gruppe_max_tag')::int, 3);
  v_tz := public.fs_zone(p_user);
  v_am := coalesce(t.fertig_um, now());
  v_voll := (select count(*) from public.gruppen_antworten a where a.gruppe_id = g.id and a.user_id = p_user and a.richtig) >= cardinality(g.fragen);

  perform public.fs_plus(p_user, 'global', jsonb_build_object(
    'gruppen_gestartet', case when t.rolle = 'herausforderer' then 1 end,
    'volle_zehn', case when v_voll then 1 end));

  select count(*) into v_n from public.punkte_buchungen b
   where b.user_id = p_user and b.quelle = 'gruppe' and b.ref not like '%:sieg'
     and (b.am at time zone v_tz)::date = (v_am at time zone v_tz)::date;
  if v_n < v_gmax and coalesce((pk->>'gruppe_gespielt')::int, 0) > 0 then
    insert into public.punkte_buchungen (user_id, spiel, quelle, ref, punkte, am)
    values (p_user, 'global', 'gruppe', g.id::text, (pk->>'gruppe_gespielt')::int, v_am)
    on conflict (user_id, spiel, quelle, ref) do nothing;
  end if;
  perform public.fs_stufen(p_user);
end;
$$;

-- izazov je završen: pobjednik (od gruppe_min_fertig gotovih) dobiva „Gruppensieg“ i Bahnpunkte (ako mu se taj izazov brojio u dnevnu granicu)
create or replace function public.fortschritt_gruppe_ende(p_gruppe uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  pk jsonb := (select punkte from public.fortschritt_konfig where id = 1);
  v_gmin integer;
  r record;
begin
  if pk is null then return; end if;
  v_gmin := coalesce((pk->>'gruppe_min_fertig')::int, 3);
  if (select count(*) from public.gruppen_teilnehmer o where o.gruppe_id = p_gruppe and o.status = 'fertig') < v_gmin then return; end if;
  for r in
    select t.user_id, coalesce(t.fertig_um, now()) as am
      from public.gruppen_teilnehmer t
     where t.gruppe_id = p_gruppe and t.status = 'fertig'
       and not exists (select 1 from public.gruppen_teilnehmer o
                        where o.gruppe_id = t.gruppe_id and o.user_id <> t.user_id and o.status = 'fertig'
                          and (o.punkte > t.punkte or (o.punkte = t.punkte and o.zeit_ms < t.zeit_ms)))
  loop
    begin
      perform public.fs_plus(r.user_id, 'global', jsonb_build_object('gruppensiege', 1));
      if coalesce((pk->>'gruppe_sieg')::int, 0) > 0
         and exists (select 1 from public.punkte_buchungen b
                      where b.user_id = r.user_id and b.spiel = 'global' and b.quelle = 'gruppe' and b.ref = p_gruppe::text) then
        insert into public.punkte_buchungen (user_id, spiel, quelle, ref, punkte, am)
        values (r.user_id, 'global', 'gruppe', p_gruppe || ':sieg', (pk->>'gruppe_sieg')::int, r.am)
        on conflict (user_id, spiel, quelle, ref) do nothing;
      end if;
      perform public.fs_stufen(r.user_id);
    exception when others then
      perform public.fs_fehler(r.user_id, 'gruppe ' || p_gruppe, sqlerrm);
    end;
  end loop;
end;
$$;

-- Izvor: 20261127100000_sprint37_06_erfolge.sql (fs_trg_gruppe) – umjesto punog izračuna brojanje tog izazova.
create or replace function public.fs_trg_gruppe()
returns trigger
language plpgsql security definer set search_path = public
as $$
begin
  if tg_table_name = 'gruppen_teilnehmer' then
    if new.status = 'fertig' and old.status is distinct from 'fertig' then
      begin
        perform public.fortschritt_gruppe_spieler(new.gruppe_id, new.user_id);
      exception when others then
        perform public.fs_fehler(new.user_id, 'gruppe ' || new.gruppe_id, sqlerrm);
      end;
    end if;
  elsif new.status in ('beendet', 'abgelaufen') and old.status not in ('beendet', 'abgelaufen') then
    perform public.fortschritt_gruppe_ende(new.id);
  end if;
  return null;
end;
$$;

-- ---------- karta iz prozora (Frühzug, Pendlerzug, Mittags-/Feierabendzug) ----------
-- Izvor: 20261127100000_sprint37_06_erfolge.sql (fs_trg_fenster) – +1 za tu kartu umjesto punog izračuna.
create or replace function public.fs_trg_fenster()
returns trigger
language plpgsql security definer set search_path = public
as $$
declare
  d jsonb;
begin
  if new.fenster is null then return null; end if;
  d := case when new.grund = 'fahrten' and new.fenster = 'fruehzug' then jsonb_build_object('fruehzug', 1, 'fenster', 1)
            when new.grund = 'fahrten' and new.fenster = 'pendlerzug' then jsonb_build_object('pendlerzug', 1, 'fenster', 1)
            when new.grund = 'fenster' then jsonb_build_object('duell_fenster', 1, 'fenster', 1) end;
  if d is null then return null; end if;
  begin
    perform public.fs_plus(new.user_id, 'global', d);
    perform public.fs_stufen(new.user_id);
  exception when others then
    perform public.fs_fehler(new.user_id, 'fenster', sqlerrm);
  end;
  return null;
end;
$$;

-- ---------- liga: samo igrač koji je ušao (izlazak ne mijenja osvojeno) ----------
create or replace function public.fs_trg_liga()
returns trigger
language plpgsql security definer set search_path = public
as $$
begin
  begin
    perform public.fs_liga_werte(new.user_id);
    perform public.fs_stufen(new.user_id);
  exception when others then
    perform public.fs_fehler(new.user_id, 'liga', sqlerrm);
  end;
  return null;
end;
$$;
drop trigger if exists fs_liga on public.liga_mitglieder;
create trigger fs_liga after insert on public.liga_mitglieder
  for each row execute function public.fs_trg_liga();

-- ---------- noćni prolaz: samo zatvoreni dani koji još nisu obrađeni (u pravilu jučerašnji) ----------
-- Einsamer Wolf, Rarität (seltenste), Tagesbester – dani s barem min_fahrten_tag vožnji; pobjeda dana u Freundesligi (+ Bahnpunkte „liga“);
-- priznati predloženi odgovori zadnja dva dana (+ Bahnpunkte „antwort“). Mjerila kao u fortschritt_berechnen (44-03a), ali po DANU, ne po igraču.
create or replace function public.fortschritt_nacht()
returns integer
language plpgsql security definer set search_path = public
as $$
declare
  pk jsonb := (select punkte from public.fortschritt_konfig where id = 1);
  v_heute date := public.game_today();
  v_min integer;
  o record;
  u uuid;
  v_anz integer := 0;
begin
  if pk is null then return 0; end if;
  v_min := coalesce((pk->>'min_fahrten_tag')::int, 10);
  create temp table if not exists _fn (user_id uuid, wolf integer, selten integer, bester integer) on commit drop;
  create temp table if not exists _fl (liga_id uuid, user_id uuid) on commit drop;
  create temp table if not exists _fa (user_id uuid, spiel text, ref text, am timestamptz) on commit drop;

  for o in
    select d.id, d.country, d.game_date from public.daily_offers d
     where d.game_date < v_heute and d.game_date >= v_heute - 3
       and not exists (select 1 from public.fortschritt_tag_fertig f where f.daily_offer_id = d.id)
     order by d.game_date, d.country
  loop
    truncate _fn;
    truncate _fl;
    if (select count(*) from public.journeys q where q.daily_offer_id = o.id and q.superseded_at is null) >= v_min then
      insert into _fn (user_id, wolf, selten, bester)
      with fahrten as (select q.id, q.owner_id, coalesce((q.hin_result->>'proz')::numeric, 0) as proz,
                              coalesce((q.hin_result->>'radar')::boolean, false) as radar
                         from public.journeys q where q.daily_offer_id = o.id and q.superseded_at is null),
           cnt as (select a.question_id, a.answer_index, count(distinct f.owner_id) as n
                     from public.journey_answers a join fahrten f on f.id = a.journey_id
                    where a.direction = 'hin' and a.answer_index is not null
                    group by 1, 2),
           mine as (select f.owner_id, c.n
                      from fahrten f
                      join public.journey_answers a on a.journey_id = f.id and a.direction = 'hin' and a.answer_index is not null
                      join cnt c on c.question_id = a.question_id and c.answer_index = a.answer_index
                     where not f.radar)
      select f.owner_id,
             (exists (select 1 from mine m where m.owner_id = f.owner_id and m.n = 1))::int,
             (exists (select 1 from mine m where m.owner_id = f.owner_id and m.n = (select min(c2.n) from cnt c2)))::int,
             (f.proz > 0 and f.proz >= (select max(f2.proz) from fahrten f2 where not f2.radar))::int
        from fahrten f
       where not f.radar;
    end if;

    -- pobjeda dana u Freundesligi: barem 3 člana su vozila, najbolji postotak (bez radara)
    insert into _fl (liga_id, user_id)
    with f as (select m.liga_id, q.owner_id,
                      coalesce((q.hin_result->>'radar')::boolean, false) as radar, coalesce((q.hin_result->>'proz')::numeric, 0) as proz
                 from public.ligen l
                 join public.liga_mitglieder m on m.liga_id = l.id
                 join public.journeys q on q.owner_id = m.user_id and q.daily_offer_id = o.id and q.superseded_at is null
                where l.archiviert_at is null and public.liga_spiel(l.id) = o.country),
         t as (select liga_id, count(*) as n, max(proz) filter (where not radar) as mx from f group by 1)
    select f.liga_id, f.owner_id from f join t on t.liga_id = f.liga_id
     where not f.radar and t.n >= 3 and f.proz = t.mx and f.proz > 0;

    update public.fortschritt_stand st
       set werte = st.werte || jsonb_build_object(
             'einsamer_wolf', coalesce((st.werte->>'einsamer_wolf')::int, 0) + x.wolf,
             'seltenste', coalesce((st.werte->>'seltenste')::int, 0) + x.selten,
             'tagesbester', coalesce((st.werte->>'tagesbester')::int, 0) + x.bester),
           aktualisiert = now()
      from (select user_id, sum(wolf)::int as wolf, sum(selten)::int as selten, sum(bester)::int as bester from _fn group by 1) x
     where st.user_id = x.user_id and st.spiel = 'global' and x.wolf + x.selten + x.bester > 0;
    update public.fortschritt_stand st
       set werte = st.werte || jsonb_build_object('liga_tagessiege', coalesce((st.werte->>'liga_tagessiege')::int, 0) + x.n), aktualisiert = now()
      from (select user_id, count(*)::int as n from _fl group by 1) x
     where st.user_id = x.user_id and st.spiel = 'global';
    if coalesce((pk->>'liga_tagessieg')::int, 0) > 0 then
      insert into public.punkte_buchungen (user_id, spiel, quelle, ref, punkte, am)
      select fl.user_id, o.country, 'liga', fl.liga_id || ':' || o.game_date, (pk->>'liga_tagessieg')::int,
             (o.game_date + time '23:00') at time zone public.spiel_zone(o.country)
        from _fl fl
      on conflict (user_id, spiel, quelle, ref) do nothing;
    end if;

    for u in select user_id from _fn where wolf + selten + bester > 0 union select user_id from _fl loop
      begin
        perform public.fs_stufen(u);
      exception when others then
        perform public.fs_fehler(u, 'nacht ' || o.id, sqlerrm);
      end;
      v_anz := v_anz + 1;
    end loop;
    insert into public.fortschritt_tag_fertig (daily_offer_id) values (o.id) on conflict do nothing;
  end loop;

  -- priznati predloženi odgovori (kandidat igrača koji je admin / KI prihvatio) – dani v_heute − 2 i − 1, svaki samo jednom
  truncate _fa;
  insert into _fa (user_id, spiel, ref, am)
  select j.owner_id, d.country, j.id || ':' || a.position, coalesce(j.hin_completed_at, now())
    from public.daily_offers d
    join public.journeys j on j.daily_offer_id = d.id and j.superseded_at is null
    join public.journey_answers a on a.journey_id = j.id
   where d.game_date >= v_heute - 2 and d.game_date < v_heute
     and a.candidate_no is not null and not a.candidate_auto
     and exists (select 1 from public.answer_entries e join public.answer_reviews rv on rv.id = e.review_id
                  where e.journey_id = a.journey_id and e.direction = a.direction and e.position = a.position
                    and e.attempt_no = a.candidate_no and rv.status in ('heute', 'dauerhaft', 'alias'))
     and not exists (select 1 from public.fortschritt_gezaehlt g
                      where g.user_id = j.owner_id and g.art = 'antwort' and g.ref = j.id || ':' || a.position);
  insert into public.fortschritt_gezaehlt (user_id, art, ref)
  select user_id, 'antwort', ref from _fa on conflict do nothing;
  update public.fortschritt_stand st
     set werte = st.werte || jsonb_build_object('antworten_anerkannt', coalesce((st.werte->>'antworten_anerkannt')::int, 0) + x.n), aktualisiert = now()
    from (select user_id, count(*)::int as n from _fa group by 1) x
   where st.user_id = x.user_id and st.spiel = 'global';
  if coalesce((pk->>'antwort_anerkannt')::int, 0) > 0 then
    insert into public.punkte_buchungen (user_id, spiel, quelle, ref, punkte, am)
    select user_id, spiel, 'antwort', ref, (pk->>'antwort_anerkannt')::int, am from _fa
    on conflict (user_id, spiel, quelle, ref) do nothing;
  end if;
  for u in select distinct user_id from _fa loop
    begin
      perform public.fs_stufen(u);
    exception when others then
      perform public.fs_fehler(u, 'nacht antwort', sqlerrm);
    end;
    v_anz := v_anz + 1;
  end loop;

  return v_anz;
end;
$$;

-- ---------- ručni alat: puni izračun jednog igrača + stanje brojanja iz povijesti ----------
-- Jedino mjesto koje čita povijest: admin „Alle neu berechnen“ (fortschritt_teil) i spajanje računa (Edge `fahrt`, jednom).
create or replace function public.fortschritt_zustand_neu(p_user uuid)
returns void
language plpgsql security definer set search_path = public
as $$
begin
  -- polja i niz dana po ligi
  update public.fortschritt_stand st set
    felder = coalesce((
      select array_agg(distinct x.id)
        from public.journeys j
        join public.daily_offers o on o.id = j.daily_offer_id and o.country = st.spiel
        cross join lateral jsonb_array_elements_text(case when jsonb_typeof(j.hin_result->'ids') = 'array' then j.hin_result->'ids' else '[]'::jsonb end) as x(id)
       where j.owner_id = p_user and j.superseded_at is null and not coalesce((j.hin_result->>'radar')::boolean, false)), '{}'::text[]),
    zustand = st.zustand || (
      with tage as (select distinct o.game_date as datum
                      from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id and o.country = st.spiel
                     where j.owner_id = p_user and j.superseded_at is null and not coalesce((j.hin_result->>'radar')::boolean, false)),
           r as (select datum, datum - (row_number() over (order by datum))::int as g from tage)
      select jsonb_build_object('serie_tag', max(datum), 'serie_akt', count(*))
        from r where g = (select g from r order by datum desc limit 1))
   where st.user_id = p_user and st.spiel <> 'global';

  -- niz dana (sve lige) i niz pobjeda u duelu
  update public.fortschritt_stand st set
    zustand = st.zustand || (
      with tage as (select distinct o.game_date as datum
                      from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
                     where j.owner_id = p_user and j.superseded_at is null and not coalesce((j.hin_result->>'radar')::boolean, false)),
           r as (select datum, datum - (row_number() over (order by datum))::int as g from tage)
      select jsonb_build_object('serie_tag', max(datum), 'serie_akt', count(*))
        from r where g = (select g from r order by datum desc limit 1))
      || (
      with dd as (select (d.ergebnis = 'a' and d.spieler_a = p_user) or (d.ergebnis = 'b' and d.spieler_b = p_user) as sieg,
                         row_number() over (order by d.beendet desc, d.id desc) as rn
                    from public.duelle d
                   where d.status = 'beendet' and (d.spieler_a = p_user or d.spieler_b = p_user))
      select jsonb_build_object('duell_serie_akt', coalesce(min(rn) filter (where not sieg), count(*) + 1) - 1) from dd)
   where st.user_id = p_user and st.spiel = 'global';

  -- priznati predloženi odgovori zadnjih dana su u punom izračunu već ubrojeni → noćni prolaz ih ne smije brojati još jednom
  insert into public.fortschritt_gezaehlt (user_id, art, ref)
  select j.owner_id, 'antwort', j.id || ':' || a.position
    from public.daily_offers d
    join public.journeys j on j.daily_offer_id = d.id and j.superseded_at is null and j.owner_id = p_user
    join public.journey_answers a on a.journey_id = j.id
   where d.game_date >= public.game_today() - 2
     and a.candidate_no is not null and not a.candidate_auto
     and exists (select 1 from public.answer_entries e join public.answer_reviews rv on rv.id = e.review_id
                  where e.journey_id = a.journey_id and e.direction = a.direction and e.position = a.position
                    and e.attempt_no = a.candidate_no and rv.status in ('heute', 'dauerhaft', 'alias'))
  on conflict do nothing;
end;
$$;

-- Izvor: 20261127110000_sprint37_06b_neu_berechnen.sql (fortschritt_sicher) – dodan red fortschritt_zustand_neu.
create or replace function public.fortschritt_sicher(p_user uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  v_fehler text;
begin
  perform public.fortschritt_berechnen(p_user);
  perform public.fortschritt_zustand_neu(p_user); -- 45-P2: stanje brojanja mora odgovarati punom izračunu
exception when others then
  get stacked diagnostics v_fehler = pg_exception_context;
  raise warning 'fortschritt_berechnen(%) – %', p_user, sqlerrm;
  begin
    insert into public.fortschritt_fehler (user_id, fehler) values (p_user, left(sqlerrm || ' | ' || coalesce(v_fehler, ''), 1000));
  exception when others then null;
  end;
end;
$$;

-- ---------- prava ----------
revoke all on function public.fs_plus(uuid, text, jsonb), public.fs_fehler(uuid, text, text), public.fs_stufen(uuid), public.fs_liga_werte(uuid),
  public.fortschritt_fahrt(uuid), public.fortschritt_duell(uuid, uuid), public.fortschritt_gruppe_spieler(uuid, uuid),
  public.fortschritt_gruppe_ende(uuid), public.fortschritt_zustand_neu(uuid), public.fortschritt_sicher(uuid), public.fortschritt_nacht()
  from public, anon, authenticated;
grant execute on function public.fortschritt_sicher(uuid), public.fortschritt_nacht() to service_role;

-- ---------- prijelaz (jednom) ----------
-- 1. stanje brojanja za sve igrače koji već imaju napredak (jedino čitanje povijesti – samo sada, pri prijelazu)
do $$
declare u uuid;
begin
  for u in select distinct user_id from public.fortschritt_stand loop
    perform public.fortschritt_zustand_neu(u);
  end loop;
end $$;
-- 2. zatvoreni dani su u dosadašnjim brojkama već ubrojeni (stari noćni posao) → noćni prolaz kreće od današnjeg dana
insert into public.fortschritt_tag_fertig (daily_offer_id)
select d.id from public.daily_offers d where d.game_date < public.game_today()
on conflict do nothing;

-- provjera:
--   select tgname, tgrelid::regclass from pg_trigger where tgname like 'fs\_%' and not tgisinternal order by 1;
--   select user_id, spiel, zustand, cardinality(felder) from public.fortschritt_stand order by aktualisiert desc limit 10;
--   select * from public.fortschritt_fehler order by id desc limit 10;   -- nakon vožnje / duela mora ostati bez novih redaka

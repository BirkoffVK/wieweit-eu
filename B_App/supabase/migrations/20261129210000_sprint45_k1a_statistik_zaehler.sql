-- Sprint 45-K1a (odluka Kresimira 29. 11. 2026: „prebacujemo sve što se može na brojače“): statistika – brojači koji se pune kad se nešto dogodi.
-- Ovaj korak samo PUNI brojače; čitanje (admin_statistik, noćno zaključivanje dana) prelazi na njih u K1b – do tada se ništa vidljivo ne mijenja.
--   aktiv_tag   – tko je koji dan bio aktivan (po ligi, 'duell' i 'alle'); jedan redak po igraču, danu i ligi
--   aktiv_erst  – prvi dan igrača (po ligi i 'alle') → „novi igrači“ i povratak nakon 1 / 7 / 30 dana
--   statistik_tag (postojeća: jedan redak po danu i ligi) – današnji redak se povećava uživo:
--     aktive, aktive_gaeste, aktive_angemeldet, neue, fahrten, perfekt, km_schnitt, proz_schnitt (+ km_summe, proz_summe, wertung_n),
--     duell_spieler, duelle_neu, duelle_beendet
-- Mjerila kao u statistik_tag_werte (Sprint 22). Svaki poziv iz okidača ima svoj blok exception – greška u statistici nikad ne zaustavlja igru.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

-- ---------- tablice ----------
create table if not exists public.aktiv_tag (
  user_id uuid not null references public.profiles (id) on delete cascade,
  datum date not null,
  spiel text not null,                 -- de | de-regio-… | duell | alle
  primary key (user_id, datum, spiel)
);
create index if not exists aktiv_tag_datum_idx on public.aktiv_tag (datum, spiel);
create table if not exists public.aktiv_erst (
  user_id uuid not null references public.profiles (id) on delete cascade,
  spiel text not null,                 -- de | de-regio-… | duell | alle
  datum date not null,
  primary key (user_id, spiel)
);
create index if not exists aktiv_erst_datum_idx on public.aktiv_erst (spiel, datum);
alter table public.aktiv_tag enable row level security;
alter table public.aktiv_erst enable row level security;
revoke all on table public.aktiv_tag, public.aktiv_erst from public, anon, authenticated;
comment on table public.aktiv_tag is '45-K1: igrač je taj dan bio aktivan (vožnja u ligi, duel, ili bilo što = alle) – osnova za DAU / WAU / MAU bez čitanja vožnji';
comment on table public.aktiv_erst is '45-K1: prvi aktivni dan igrača po ligi i ukupno – novi igrači i povratak';

-- ---------- brojke dana += delta ----------
create or replace function public.statistik_plus(p_datum date, p_spiel text, p_delta jsonb)
returns void
language sql security definer set search_path = public
as $$
  insert into public.statistik_tag as st (datum, spiel, werte, berechnet)
  values (p_datum, p_spiel, coalesce(jsonb_strip_nulls(p_delta), '{}'::jsonb), now())
  on conflict (datum, spiel) do update set
    werte = st.werte || coalesce((select jsonb_object_agg(d.key, to_jsonb(coalesce((st.werte ->> d.key)::numeric, 0) + d.value::numeric))
                                    from jsonb_each_text(coalesce(jsonb_strip_nulls(p_delta), '{}'::jsonb)) d), '{}'::jsonb),
    berechnet = now();
$$;

-- igrač je aktivan: prvi put taj dan u toj ligi / u duelu / uopće → +1 aktivan; prvi put ikad → +1 novi
create or replace function public.statistik_aktiv_melden(p_user uuid, p_datum date, p_spiel text)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  n integer;
  v_gast boolean;
begin
  if p_user is null or p_datum is null then return; end if;

  insert into public.aktiv_tag (user_id, datum, spiel) values (p_user, p_datum, p_spiel) on conflict do nothing;
  get diagnostics n = row_count;
  if n > 0 then
    if p_spiel = 'duell' then
      perform public.statistik_plus(p_datum, 'alle', jsonb_build_object('duell_spieler', 1));
    else
      perform public.statistik_plus(p_datum, p_spiel, jsonb_build_object('aktive', 1));
    end if;
    insert into public.aktiv_erst (user_id, spiel, datum) values (p_user, p_spiel, p_datum) on conflict do nothing;
    get diagnostics n = row_count;
    if n > 0 and p_spiel <> 'duell' then
      perform public.statistik_plus(p_datum, p_spiel, jsonb_build_object('neue', 1));
    end if;
  end if;

  insert into public.aktiv_tag (user_id, datum, spiel) values (p_user, p_datum, 'alle') on conflict do nothing;
  get diagnostics n = row_count;
  if n > 0 then
    v_gast := coalesce((select u.is_anonymous from auth.users u where u.id = p_user), false);
    perform public.statistik_plus(p_datum, 'alle', jsonb_build_object(
      'aktive', 1,
      'aktive_gaeste', case when v_gast then 1 end,
      'aktive_angemeldet', case when not v_gast then 1 end));
    insert into public.aktiv_erst (user_id, spiel, datum) values (p_user, 'alle', p_datum) on conflict do nothing;
    get diagnostics n = row_count;
    if n > 0 then
      perform public.statistik_plus(p_datum, 'alle', jsonb_build_object('neue', 1));
    end if;
  end if;
end;
$$;

-- kraj vožnje: aktivnost + brojke vožnje u retku lige i u retku 'alle'
create or replace function public.statistik_fahrt(p_journey uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  j public.journeys;
  v_datum date;
  v_spiel text;
  v_radar boolean;
  v_perfekt boolean;
  d jsonb;
  s text;
begin
  select * into j from public.journeys where id = p_journey;
  if not found or j.superseded_at is not null or j.hin_result is null then return; end if;
  select o.game_date, o.country into v_datum, v_spiel from public.daily_offers o where o.id = j.daily_offer_id;
  v_radar := coalesce((j.hin_result->>'radar')::boolean, false);
  select count(*) >= 6 and count(*) = count(a.answer_index) into v_perfekt
    from public.journey_answers a where a.journey_id = j.id and a.direction = 'hin';

  perform public.statistik_aktiv_melden(j.owner_id, v_datum, v_spiel);

  d := jsonb_build_object(
    'fahrten', 1,
    'perfekt', case when not v_radar and v_perfekt then 1 end,
    'km_summe', case when not v_radar then coalesce((j.hin_result->>'km')::numeric, 0) end,
    'proz_summe', case when not v_radar then coalesce((j.hin_result->>'proz')::numeric, 0) end,
    'wertung_n', case when not v_radar then 1 end);
  foreach s in array array[v_spiel, 'alle'] loop
    perform public.statistik_plus(v_datum, s, d);
    if not v_radar then
      update public.statistik_tag st
         set werte = st.werte || jsonb_build_object(
               'km_schnitt', round((st.werte->>'km_summe')::numeric / nullif((st.werte->>'wertung_n')::numeric, 0), 1),
               'proz_schnitt', round((st.werte->>'proz_summe')::numeric / nullif((st.werte->>'wertung_n')::numeric, 0), 1))
       where st.datum = v_datum and st.spiel = s;
    end if;
  end loop;
end;
$$;

-- ---------- okidači ----------
-- kraj vožnje. Izvor: 20261129170000_sprint45_p2_erfolge_nur_dazu.sql (fs_trg_answers) – dodan blok statistike.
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
    begin
      perform public.statistik_fahrt(v_j); -- 45-K1a
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'statistik fahrt ' || v_j, sqlerrm);
    end;
  end loop;
  return null;
end;
$$;

-- duel: pitanje je prikazano igraču (gezeigt_um) → aktivan u duelu taj dan
create or replace function public.st_trg_duell_antwort()
returns trigger
language plpgsql security definer set search_path = public
as $$
begin
  if new.gezeigt_um is not null and (tg_op = 'INSERT' or old.gezeigt_um is null) then
    begin
      perform public.statistik_aktiv_melden(new.user_id, (new.gezeigt_um at time zone public.standard_zone())::date, 'duell');
    exception when others then
      perform public.fs_fehler(new.user_id, 'statistik duell', sqlerrm);
    end;
  end if;
  return null;
end;
$$;
drop trigger if exists st_duell_antwort on public.duell_antworten;
create trigger st_duell_antwort after insert or update of gezeigt_um on public.duell_antworten
  for each row execute function public.st_trg_duell_antwort();

-- duel: novi i završeni
create or replace function public.st_trg_duelle()
returns trigger
language plpgsql security definer set search_path = public
as $$
begin
  begin
    if tg_op = 'INSERT' then
      perform public.statistik_plus((coalesce(new.erstellt, now()) at time zone public.standard_zone())::date, 'alle', jsonb_build_object('duelle_neu', 1));
    elsif new.status = 'beendet' and old.status is distinct from 'beendet' then
      perform public.statistik_plus((coalesce(new.beendet, now()) at time zone public.standard_zone())::date, 'alle', jsonb_build_object('duelle_beendet', 1));
    end if;
  exception when others then
    perform public.fs_fehler(new.spieler_a, 'statistik duelle', sqlerrm);
  end;
  return null;
end;
$$;
drop trigger if exists st_duelle_neu on public.duelle;
create trigger st_duelle_neu after insert on public.duelle
  for each row execute function public.st_trg_duelle();
drop trigger if exists st_duelle_ende on public.duelle;
create trigger st_duelle_ende after update of status on public.duelle
  for each row execute function public.st_trg_duelle();

revoke all on function public.statistik_plus(date, text, jsonb), public.statistik_aktiv_melden(uuid, date, text), public.statistik_fahrt(uuid)
  from public, anon, authenticated;

-- ---------- prijelaz (jednom): tablice aktivnosti iz povijesti, današnji redak iz dosadašnjeg izračuna ----------
insert into public.aktiv_tag (user_id, datum, spiel)
select distinct j.owner_id, o.game_date, o.country
  from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
 where j.superseded_at is null
on conflict do nothing;
insert into public.aktiv_tag (user_id, datum, spiel)
select distinct a.user_id, (a.gezeigt_um at time zone public.standard_zone())::date, 'duell'
  from public.duell_antworten a
 where a.gezeigt_um is not null and a.user_id is not null
on conflict do nothing;
insert into public.aktiv_tag (user_id, datum, spiel)
select distinct t.user_id, t.datum, 'alle' from public.aktiv_tag t where t.spiel <> 'alle'
on conflict do nothing;
insert into public.aktiv_erst (user_id, spiel, datum)
select t.user_id, t.spiel, min(t.datum) from public.aktiv_tag t group by t.user_id, t.spiel
on conflict do nothing;

-- današnji redak svake lige i 'alle': dosadašnji izračun (statistik_tag_werte) + zbrojevi za prosjek; od sada ga povećavaju okidači
insert into public.statistik_tag as st (datum, spiel, werte, berechnet)
select public.game_today(), x.spiel,
       public.statistik_tag_werte(public.game_today(), x.spiel) || coalesce((
         select jsonb_build_object('km_summe', coalesce(sum((j.hin_result->>'km')::numeric), 0),
                                   'proz_summe', coalesce(sum((j.hin_result->>'proz')::numeric), 0),
                                   'wertung_n', count(*))
           from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
          where j.superseded_at is null and o.game_date = public.game_today() and (x.spiel = 'alle' or o.country = x.spiel)
            and not coalesce((j.hin_result->>'radar')::boolean, false)), '{}'::jsonb),
       now()
  from (select 'alle' as spiel union select o.country from public.daily_offers o where o.game_date = public.game_today()) x
on conflict (datum, spiel) do update set werte = excluded.werte, berechnet = now();

-- provjera (usporedba brojača s izračunom iz vožnji; nakon nove vožnje / duela brojke moraju ostati jednake):
--   select spiel, werte->>'aktive' aktive, werte->>'fahrten' fahrten, werte->>'neue' neue, werte->>'duell_spieler' duell
--     from public.statistik_tag where datum = public.game_today() order by spiel;
--   select 'alle', (public.statistik_tag_werte(public.game_today(), 'alle'))->>'aktive', (public.statistik_tag_werte(public.game_today(), 'alle'))->>'fahrten';

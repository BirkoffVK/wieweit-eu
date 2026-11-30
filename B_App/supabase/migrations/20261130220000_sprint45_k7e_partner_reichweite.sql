-- Sprint 45-K7e (dopuna K7, odluka Kresimira 29. 11. 2026: detalji odgovora 15 dana): doseg partnera bez čitanja odgovora razdoblja.
-- partner_bericht je „doseg“ (različiti igrači koji su vozilo zakupa vidjeli u vožnji) brojao iz journey_answers cijelog razdoblja zakupa.
-- Zakup traje tjednima, izvještaj se zaključava 2 dana nakon kraja – detalji prvih tjedana su tada već obrisani (15 dana), doseg bi bio premalen.
-- Sada: partner_spieler – jedan redak po zakupu i igraču, upis pri kraju vožnje (deveti blok okidača; samo za zakupe koji taj dan vrijede za
-- ligu vožnje). Mjerila doslovno iz partner_bericht (37-09): priznat odgovor s vozilom zakupa, bez testnih vožnji, partner_zaehlt(igrač).
-- partner_bericht čita taj popis; prikazi po danu (statistik_fahrzeug_tag) i naslovnica (partner_start) ostaju kako jesu.
-- Svjesno: zakup upisan naknadno (nakon vožnji u njegovu razdoblju) dobiva doseg iz punjenja niže samo za dane čiji detalji još postoje;
-- preračun vožnje (drugo vozilo nakon priznanja) ne mijenja popis.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create table if not exists public.partner_spieler (
  buchung_id text not null references public.sponsor_buchungen (id) on delete cascade,
  user_id uuid not null references public.profiles (id) on delete cascade,
  erst date not null,                    -- prvi dan igre kad je igrač vidio vozilo zakupa
  primary key (buchung_id, user_id)
);
alter table public.partner_spieler enable row level security;
revoke all on table public.partner_spieler from public, anon, authenticated;
comment on table public.partner_spieler is '45-K7e: igrači koji su vozilo zakupa vidjeli u vožnji (doseg partnera) – bez čitanja odgovora razdoblja';

-- kraj vožnje: igrač u doseg svakog zakupa čije je vozilo dobio u ovoj vožnji
create or replace function public.partner_fahrt(p_journey uuid)
returns void
language sql security definer set search_path = ''
as $$
  insert into public.partner_spieler (buchung_id, user_id, erst)
  select sb.id, j.owner_id, o.game_date
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
    join public.sponsor_buchungen sb on sb.spiel = o.country and o.game_date between sb.von and sb.bis and not sb.storniert
   where j.id = p_journey and j.superseded_at is null
     and coalesce((j.hin_result->>'testdaten')::boolean, false) = false and public.partner_zaehlt(j.owner_id)
     and exists (select 1 from public.journey_answers a
                  where a.journey_id = j.id and a.vehicle = sb.fahrzeug and a.answer_index is not null)
  on conflict do nothing;
$$;
revoke all on function public.partner_fahrt(uuid) from public, anon, authenticated;

-- Izvor: 20261130190000_sprint45_k7a_fahrt_merkmale.sql (fs_trg_answers) – doslovna kopija + blok 45-K7e.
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
    begin
      perform public.fahrt_hist_fahrt(v_j); -- 45-K2
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'histogramm fahrt ' || v_j, sqlerrm);
    end;
    begin
      perform public.antwort_zaehler_fahrt(v_j); -- 45-K5a
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'antwort zaehler ' || v_j, sqlerrm);
    end;
    begin
      perform public.summary_fahrt(v_j); -- 45-K5b
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'summary fahrt ' || v_j, sqlerrm);
    end;
    begin
      perform public.wissen_fahrt(v_j); -- 45-K4b
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'wissen fahrt ' || v_j, sqlerrm);
    end;
    begin
      perform public.bahnhof_fahrt(v_j); -- 45-K6b
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'bahnhof fahrt ' || v_j, sqlerrm);
    end;
    begin
      perform public.fahrt_merkmale_setzen(v_j); -- 45-K7a
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'merkmale fahrt ' || v_j, sqlerrm);
    end;
    begin
      perform public.partner_fahrt(v_j); -- 45-K7e
    exception when others then
      perform public.fs_fehler((select owner_id from public.journeys where id = v_j), 'partner fahrt ' || v_j, sqlerrm);
    end;
  end loop;
  return null;
end;
$$;

-- Izvor: 20261127150000_sprint37_09_partner.sql (partner_bericht) – doslovna kopija; „fahrer“ iz partner_spieler.
create or replace function public.partner_bericht(p_id text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  b public.sponsor_buchungen;
  v_heute date := public.game_today();
  v_bis date;
  v_tage jsonb;
  v_fahrt integer; v_start integer; v_klicks integer;
  v_sp_fahrt integer; v_sp_start integer; v_sp_alle integer;
  v_wochen integer;
begin
  select * into b from public.sponsor_buchungen where id = p_id;
  if not found then raise exception 'partner:unbekannt'; end if;
  if b.abschluss is not null then return b.abschluss; end if;
  v_bis := least(b.bis, v_heute);
  v_wochen := ceil((b.bis - b.von + 1) / 7.0)::integer;

  with tage as (
    select g::date as d from generate_series(b.von, greatest(v_bis, b.von), interval '1 day') g where g::date <= v_bis
  ), f as (
    select t.d,
           coalesce(case when t.d < v_heute - 1
                         then (select s.anzeigen from public.statistik_fahrzeug_tag s where s.datum = t.d and s.spiel = b.spiel and s.fahrzeug = b.fahrzeug)
                         else (select w.anzeigen from public.statistik_fahrzeuge_werte(t.d) w where w.spiel = b.spiel and w.fahrzeug = b.fahrzeug) end, 0) as fahrt,
           coalesce(case when t.d < v_heute - 1
                         then (select s.spieler from public.statistik_start_tag s where s.datum = t.d and s.spiel = b.spiel)
                         else (select w.spieler from public.statistik_start_werte(t.d) w where w.spiel = b.spiel) end, 0) as start,
           coalesce((select k.anzahl from public.sponsor_klicks k where k.buchung_id = b.id and k.datum = t.d), 0) as klicks
      from tage t
  )
  select coalesce(jsonb_agg(jsonb_build_object('datum', d, 'fahrt', fahrt, 'start', start, 'klicks', klicks) order by d), '[]'::jsonb),
         coalesce(sum(fahrt), 0), coalesce(sum(start), 0), coalesce(sum(klicks), 0)
    into v_tage, v_fahrt, v_start, v_klicks
    from f;

  -- doseg kroz cijelo razdoblje (različiti igrači)
  -- 45-K7e: igrači koji su vozilo zakupa vidjeli u vožnji = retci partner_spieler (upis pri kraju vožnje) – odgovori razdoblja se ne čitaju
  with fahrer as (
    select ps.user_id as u from public.partner_spieler ps where ps.buchung_id = b.id
  ), starter as (
    select distinct s.user_id as u from public.partner_start s where s.spiel = b.spiel and s.datum between b.von and v_bis
  )
  select (select count(*) from fahrer), (select count(*) from starter),
         (select count(*) from (select u from fahrer union select u from starter) x)
    into v_sp_fahrt, v_sp_start, v_sp_alle;

  return jsonb_build_object(
    'id', b.id, 'name', b.name, 'url', b.url, 'spiel', b.spiel,
    'spiel_name', coalesce((select s.name from public.spiele s where s.id = b.spiel), b.spiel),
    'fahrzeug', b.fahrzeug, 'logo', b.logo, 'logo_url', b.logo_url, 'von', b.von, 'bis', b.bis, 'wochen', v_wochen,
    'storniert', b.storniert, 'test', b.test, 'notiz', b.notiz,
    'stand', v_bis, 'laeuft', b.bis >= v_heute,
    'tage', v_tage,
    'fahrt', v_fahrt, 'start', v_start, 'gesamt', v_fahrt + v_start, 'klicks', v_klicks,
    'spieler_fahrt', v_sp_fahrt, 'spieler_start', v_sp_start, 'spieler', v_sp_alle,
    'preis_woche', b.preis_woche, 'tkp', b.tkp, 'garantie', b.garantie,
    'betrag_fest', case when b.preis_woche is not null then round(b.preis_woche * v_wochen, 2) end,
    'betrag_tkp', case when b.tkp is not null then round(b.tkp * (v_fahrt + v_start) / 1000.0, 2) end,
    'fehlend', case when b.garantie is not null then greatest(b.garantie - (v_fahrt + v_start), 0) end);
end;
$$;

-- ---------- prijelaz (jednom): doseg postojećih zakupa iz odgovora koji još postoje ----------
insert into public.partner_spieler (buchung_id, user_id, erst)
select sb.id, j.owner_id, min(o.game_date)
  from public.sponsor_buchungen sb
  join public.daily_offers o on o.country = sb.spiel and o.game_date between sb.von and sb.bis
  join public.journeys j on j.daily_offer_id = o.id and j.superseded_at is null
 where not sb.storniert
   and coalesce((j.hin_result->>'testdaten')::boolean, false) = false and public.partner_zaehlt(j.owner_id)
   and exists (select 1 from public.journey_answers a
                where a.journey_id = j.id and a.vehicle = sb.fahrzeug and a.answer_index is not null)
 group by sb.id, j.owner_id
on conflict do nothing;

-- provjera:
--   select sb.id, sb.name, sb.von, sb.bis, (select count(*) from public.partner_spieler ps where ps.buchung_id = sb.id) as spieler_fahrt
--     from public.sponsor_buchungen sb order by sb.von desc limit 10;
--   i u adminu: izvještaj jednog zakupa (Partner → Bericht) – „Spieler“ kao prije (za zakupe unutar zadnjih 15 dana).

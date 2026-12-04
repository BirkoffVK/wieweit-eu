-- Sprint 61-03 (odluke Kresimira 4. 12. 2026): dan igre slaže BAZA – trasa dana (tag_trassen, 61-02) + paket pitanja (tag_pakete, 61-01).
-- Cilj: sve se pokreće iz admina, svi podaci u bazi. Zamjenjuje plan.mjs + supabase:tage.
--   tag_erstellen(spiel, datum, ersetzen) – jedan dan → daily_offers / daily_offer_content (preko upsert_day, oblik Sprinta 60) + katalog_objave
--   tage_erzeugen(spiel, ab, bis, ersetzen) – raspon dana (zadano: danas … +30 dana)
--   admin_tage_erzeugen / admin_pakete_erzeugen / admin_generator_stand – za admin (Inhalte › Bestand)
--   noćni posao wieweit-tage-erzeugen (00:10 UTC): svaka aktivna glavna igra 30 dana unaprijed
-- Paket za dan: Tag N uzima N-ti paket (redom krug, broj); kad paketa ponestane, pakete_erzeugen slaže novi krug.
-- Dan sa službenim vožnjama se nikad ne mijenja (upsert_day to odbija; ovdje status 'gesperrt').
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run.
-- PRVI RASPORED OD 1. 11. TEK NAKON 61-04 (igra čita dane iz baze) – prije toga igra još ima stare dane iz builda:
--   select public.tage_erzeugen('de', '2026-11-01', public.game_today() + 30, true);

-- ───────────────────────── jedan dan ─────────────────────────
create or replace function public.tag_erstellen(p_spiel text, p_datum date, p_ersetzen boolean default false)
returns text
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_tr public.tag_trassen;
  v_offer bigint;
  v_paket text[];
  v_fragen jsonb;
  v_oeffentlich jsonb;
  v_full jsonb;
  v_public jsonb;
  v_rules text;
  v_versuch int := 0;
begin
  select * into v_tr from public.tag_trassen where spiel = p_spiel and datum = p_datum;
  if not found then return 'keine_trasse'; end if;

  select id into v_offer from public.daily_offers where country = p_spiel and game_date = p_datum;
  if v_offer is not null then
    if not p_ersetzen then return 'vorhanden'; end if;
    if exists (select 1 from public.journeys j where j.daily_offer_id = v_offer) then return 'gesperrt'; end if;
  end if;

  -- paket: Tag N = N-ti paket; nema ga → novi krug
  loop
    select fragen into v_paket from public.tag_pakete where spiel = p_spiel order by runde, nr offset v_tr.tag - 1 limit 1;
    exit when v_paket is not null;
    v_versuch := v_versuch + 1;
    if v_versuch > 20 then raise exception 'nema paketa za Tag % (%)', v_tr.tag, p_spiel; end if;
    perform public.pakete_erzeugen(p_spiel);
  end loop;

  -- pitanja redom iz paketa; odgovori po rijetkosti (kao build-data: { n, a, s, j })
  select jsonb_agg(
           jsonb_build_object(
             'id', f.kat_id,
             'frage', ft.frage,
             'grenzen', coalesce(ft.grenzen, ''),
             'typ', coalesce(f.typ, 'geschlossen'),
             'bereich', coalesce(f.bereich, g.bereich),
             'schwierigkeit', coalesce(s.stufe, 'mittel'),
             'antworten', coalesce((
               select jsonb_agg(jsonb_strip_nulls(jsonb_build_object('n', a.name, 'a', to_jsonb(a.aliase), 's', a.seltenheit,
                                                                     'j', case when a.jackpot then 1 end))
                                order by a.seltenheit, a.name)
                 from public.katalog_antworten_spiel a
                where a.edition = f.edition and a.frage_code = f.code), '[]'::jsonb))
           order by k.i)
    into v_fragen
    from unnest(v_paket) with ordinality k(kat_id, i)
    join public.katalog_fragen f on f.kat_id = k.kat_id
    join public.katalog_fragen_text ft on ft.edition = f.edition and ft.code = f.code and ft.sprache = 'de'
    left join public.katalog_gruppen g on g.edition = f.edition and g.kod = f.gruppe
    left join public.katalog_fragen_spiel s on s.kat_id = f.kat_id;
  if coalesce(jsonb_array_length(v_fragen), 0) <> 8 then
    raise exception 'Tag % (%): paket ima % pitanja s tekstom umjesto 8', v_tr.tag, p_spiel, coalesce(jsonb_array_length(v_fragen), 0);
  end if;

  -- javni dio: bez popisa odgovora, samo broj odgovora
  select jsonb_agg((x - 'antworten') || jsonb_build_object('anzahl_antworten', jsonb_array_length(x -> 'antworten')) order by i)
    into v_oeffentlich
    from jsonb_array_elements(v_fragen) with ordinality e(x, i);

  -- oblik dana Sprinta 60 (format 3); trassen = premosnica za SQL funkcije koje još čitaju "von>ziel" (do 61-05)
  v_full := jsonb_build_object('tag', v_tr.tag, 'format', 3, 'von', v_tr.von, 'ziel', v_tr.ziel, 'trasse', v_tr.trasse,
                               'trassen', jsonb_build_object(v_tr.von || '>' || v_tr.ziel, v_tr.trasse), 'fragen', v_fragen);
  v_public := jsonb_set(v_full, '{fragen}', v_oeffentlich);

  -- verzija pravila: kao zadnji dan te igre (pravila se ne mijenjaju s danom)
  select o.rules_version into v_rules from public.daily_offers o where o.country = p_spiel order by o.game_date desc limit 1;

  perform public.upsert_day(jsonb_build_object(
    'country', p_spiel,
    'game_date', p_datum,
    'day_no', v_tr.tag,
    'stations', jsonb_build_array(v_tr.von, v_tr.ziel),
    'plan_version', left(md5(v_full::text), 12),
    'rules_version', coalesce(v_rules, 'db'),
    'status', 'published',
    'public_day', v_public,
    'full_day', v_full));

  -- kada je pitanje bilo u igri
  delete from public.katalog_objave where spiel = p_spiel and tag = v_tr.tag;
  insert into public.katalog_objave (edition, code, spiel, tag, datum)
  select f.edition, f.code, p_spiel, v_tr.tag, p_datum
    from unnest(v_paket) k(kat_id) join public.katalog_fragen f on f.kat_id = k.kat_id
  on conflict do nothing;

  return case when v_offer is null then 'neu' else 'ersetzt' end;
end;
$$;

-- ───────────────────────── raspon dana ─────────────────────────
create or replace function public.tage_erzeugen(p_spiel text default 'de', p_ab date default null, p_bis date default null, p_ersetzen boolean default false)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_ab date := coalesce(p_ab, public.game_today());
  v_bis date := coalesce(p_bis, public.game_today() + 30);
  v_d date;
  v_st text;
  v_erg jsonb := '{}'::jsonb;
begin
  if v_bis < v_ab then raise exception 'bis (%) prije ab (%)', v_bis, v_ab; end if;
  if v_bis - v_ab > 800 then raise exception 'najviše 800 dana odjednom'; end if;
  v_d := v_ab;
  while v_d <= v_bis loop
    v_st := public.tag_erstellen(p_spiel, v_d, p_ersetzen);
    v_erg := jsonb_set(v_erg, array[v_st], to_jsonb(coalesce((v_erg ->> v_st)::int, 0) + 1));
    v_d := v_d + 1;
  end loop;
  return v_erg; -- npr. {"neu": 30, "vorhanden": 1, "keine_trasse": 0}
end;
$$;

revoke all on function public.tag_erstellen(text, date, boolean) from public, anon, authenticated;
revoke all on function public.tage_erzeugen(text, date, date, boolean) from public, anon, authenticated;
grant execute on function public.tag_erstellen(text, date, boolean) to service_role;
grant execute on function public.tage_erzeugen(text, date, date, boolean) to service_role;

-- ───────────────────────── admin ─────────────────────────
-- dani od danas do danas + p_tage (postojeći dani ostaju)
create or replace function public.admin_tage_erzeugen(p_spiel text, p_tage int default 30)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'Spiel nicht erlaubt'; end if;
  if p_tage < 1 or p_tage > 400 then raise exception 'p_tage 1–400'; end if;
  return public.tage_erzeugen(p_spiel, public.game_today(), public.game_today() + p_tage, false);
end;
$$;

-- novi krug paketa (npr. nakon što su dodana nova pitanja – novi krug ih uključuje)
create or replace function public.admin_pakete_erzeugen(p_spiel text)
returns int
language plpgsql security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'Spiel nicht erlaubt'; end if;
  return public.pakete_erzeugen(p_spiel);
end;
$$;

-- stanje generatora po igri: dokle sežu trase, koliko paketa ima (i za koliko dana), dokle seže plan
create or replace function public.admin_generator_stand(p_spiel text default null)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object(
             'id', s.id,
             'trassen_bis', (select max(t.datum) from public.tag_trassen t where t.spiel = s.id),
             'trassen_tage', (select count(*) from public.tag_trassen t where t.spiel = s.id),
             'pakete', (select count(*) from public.tag_pakete p where p.spiel = s.id),
             'runden', (select count(distinct p.runde) from public.tag_pakete p where p.spiel = s.id),
             'letzter_tag', (select max(o.day_no) from public.daily_offers o where o.country = s.id),
             'plan_bis', (select max(o.game_date) from public.daily_offers o where o.country = s.id and o.status <> 'draft'),
             'fragen_bereit', (select count(*) from public.katalog_fragen_spiel))
           order by s.reihenfolge, s.id)
      from public.spiele s
     where s.art = 'haupt' and public.admin_spiel_erlaubt(s.id) and (p_spiel is null or p_spiel = '' or s.id = p_spiel)), '[]'::jsonb);
end;
$$;

revoke all on function public.admin_tage_erzeugen(text, int) from public, anon;
revoke all on function public.admin_pakete_erzeugen(text) from public, anon;
revoke all on function public.admin_generator_stand(text) from public, anon;
grant execute on function public.admin_tage_erzeugen(text, int) to authenticated;
grant execute on function public.admin_pakete_erzeugen(text) to authenticated;
grant execute on function public.admin_generator_stand(text) to authenticated;

-- ───────────────────────── noćni posao ─────────────────────────
select cron.unschedule(jobid) from cron.job where jobname = 'wieweit-tage-erzeugen';
select cron.schedule('wieweit-tage-erzeugen', '10 0 * * *',
  $job$ select public.tage_erzeugen(s.id) from public.spiele s where s.art = 'haupt' and s.aktiv; $job$);

-- provjera:
-- select day_no, game_date, stations, jsonb_array_length(public_day->'fragen') from public.daily_offers where country = 'de' order by game_date limit 5;
-- select public.admin_generator_stand('de');  -- (kao admin; u SQL Editoru javi 'nur für Admin' – to je u redu)

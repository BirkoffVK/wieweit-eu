-- Sprint 61-03d (4. 12. 2026): ispravak – „Fehlende Tage erzeugen“ u adminu javio je „statement timeout“.
-- Uzrok: tag_erstellen je za svako pitanje iznova računao view-ove preko cijelog Kataloga (težina: top-5 posjećenosti svih odgovora;
-- rijetkost: zbroj preko svih ~126.000 odgovora). Sada:
--   katalog_stufen                   – težina pitanja izračunata jednom (osvježava se pri novom krugu paketa)
--   tag_erstellen                    – rijetkost samo nad odgovorima tog pitanja (indeks po pitanju), težina iz katalog_stufen
--   admin_pakete_erzeugen            – prije novog kruga osvježi težine
-- Admin osim toga slaže dane u dijelovima (po 10 dana po pozivu).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create index if not exists katalog_antworten_frage_idx on public.katalog_antworten (edition, frage_code);

create table if not exists public.katalog_stufen (
  kat_id text primary key,
  stufe  text not null,
  stand  timestamptz not null default now()
);
comment on table public.katalog_stufen is 'Sprint 61-03d: težina pitanja (percentil lakoće) – snimka view-a katalog_fragen_spiel, osvježava katalog_stufen_aktualisieren()';
alter table public.katalog_stufen enable row level security;
revoke all on public.katalog_stufen from anon, authenticated;
grant select, insert, update, delete on public.katalog_stufen to service_role;

create or replace function public.katalog_stufen_aktualisieren()
returns int
language plpgsql security definer set search_path = ''
as $$
declare
  v_n int;
begin
  delete from public.katalog_stufen;
  insert into public.katalog_stufen (kat_id, stufe) select kat_id, stufe from public.katalog_fragen_spiel;
  get diagnostics v_n = row_count;
  return v_n;
end;
$$;
revoke all on function public.katalog_stufen_aktualisieren() from public, anon, authenticated;
grant execute on function public.katalog_stufen_aktualisieren() to service_role;

select public.katalog_stufen_aktualisieren();

-- ───────────────────────── jedan dan (brža verzija; inače isto kao 61-03) ─────────────────────────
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

  -- paket: Tag N = N-ti paket; nema ga → novi krug (s osvježenim težinama)
  loop
    select fragen into v_paket from public.tag_pakete where spiel = p_spiel order by runde, nr offset v_tr.tag - 1 limit 1;
    exit when v_paket is not null;
    v_versuch := v_versuch + 1;
    if v_versuch > 20 then raise exception 'nema paketa za Tag % (%)', v_tr.tag, p_spiel; end if;
    perform public.katalog_stufen_aktualisieren();
    perform public.pakete_erzeugen(p_spiel);
  end loop;

  -- pitanja redom iz paketa; odgovori po rijetkosti (kao build-data: { n, a, s, j }) – rijetkost samo nad odgovorima toga pitanja
  select jsonb_agg(
           jsonb_build_object(
             'id', f.kat_id,
             'frage', ft.frage,
             'grenzen', coalesce(ft.grenzen, ''),
             'typ', coalesce(f.typ, 'geschlossen'),
             'bereich', coalesce(f.bereich, g.bereich),
             'schwierigkeit', coalesce(st.stufe, 'mittel'),
             'antworten', coalesce((
               select jsonb_agg(jsonb_strip_nulls(jsonb_build_object('n', x.name, 'a', to_jsonb(x.aliase), 's', x.s,
                                                                     'j', case when x.jackpot then 1 end))
                                order by x.s, x.name)
                 from (select t.name, t.aliase, a.jackpot,
                              case when t.pv_monat is null or coalesce(sum(t.pv_monat) over (), 0) <= 0 then 0.95
                                   else round(least(0.95, greatest(0.05, 1 - ln(1 + 100.0 * t.pv_monat / sum(t.pv_monat) over ()) / ln(101)))::numeric, 3)
                              end as s
                         from public.katalog_antworten a
                         join public.katalog_antworten_text t on t.edition = a.edition and t.code = a.code and t.sprache = 'de'
                        where a.edition = f.edition and a.frage_code = f.code and a.status <> 'Neaktivno' and a.aktiv) x), '[]'::jsonb))
           order by k.i)
    into v_fragen
    from unnest(v_paket) with ordinality k(kat_id, i)
    join public.katalog_fragen f on f.kat_id = k.kat_id
    join public.katalog_fragen_text ft on ft.edition = f.edition and ft.code = f.code and ft.sprache = 'de'
    left join public.katalog_gruppen g on g.edition = f.edition and g.kod = f.gruppe
    left join public.katalog_stufen st on st.kat_id = f.kat_id;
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

-- novi krug paketa iz admina: najprije svježe težine
create or replace function public.admin_pakete_erzeugen(p_spiel text)
returns int
language plpgsql security definer set search_path = ''
as $$
declare
  v_n int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  perform public.katalog_stufen_aktualisieren();
  v_n := public.pakete_erzeugen(p_spiel);
  perform public.admin_protokoll_schreiben('pakete_erzeugt', null, p_spiel, jsonb_build_object('n', v_n));
  return v_n;
end;
$$;

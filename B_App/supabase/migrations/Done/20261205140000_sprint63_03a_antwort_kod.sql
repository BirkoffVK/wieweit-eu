-- Sprint 63-03a (odluke Kresimira 4. 12. 2026): Katalog po šifri odgovora – 1. korak: dan i vožnja nose šifru odgovora (GG.PP.QQ_NNN).
-- Ništa se ne briše i ništa se ne mijenja u igri: tekst odgovora (canonical) ostaje; šifra dolazi uz njega.
--   tag_erstellen        – puni dan: uz svaki odgovor šifra 'k' (javni dio i dalje prazan popis odgovora)
--   journey_answers.antwort_kod – šifra priznatog odgovora; puni je OKIDAČ pri svakom upisu / promjeni odgovora (prava vožnja,
--                          preračun, testni podaci): šifra iz dana igre (fragen[].antworten[answer_index].k), za dan bez šifri po nazivu iz Kataloga
--   dopuna: postojeći dani dobivaju šifre u punom danu, postojeće vožnje šifru odgovora
-- Sljedeći koraci: 63-03b statistika i rijetkost po šifri, 63-03c moderacija po šifri, 63-03d prikaz po šifri na jeziku igre.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run. Dopune su na kraju (izvan transakcije) – ako SQL Editor javi
-- vremensko ograničenje na dopuni, struktura je već upisana; dopunu vožnji tada pokreni zasebno (zadnji upit).

begin;

alter table public.journey_answers add column if not exists antwort_kod text;
comment on column public.journey_answers.antwort_kod is 'Sprint 63-03a: šifra priznatog odgovora (Katalog GG.PP.QQ_NNN) – ista u svakom jeziku';

-- šifra odgovora po nazivu (za dane bez šifri): pitanje kat_eEE_GG_PP_QQ, naziv na jeziku teksta
create or replace function public.katalog_antwort_kod(p_question text, p_name text, p_sprache text default 'de')
returns text
language sql stable security definer set search_path = ''
as $$
  select a.code
    from public.katalog_antworten a
    join public.katalog_antworten_text t on t.edition = a.edition and t.code = a.code and t.sprache = p_sprache
   where a.edition = substring(p_question from '^kat_e(\d{2})_')
     and a.frage_code = replace(substring(p_question from '^kat_e\d{2}_(\d{2}_\d{2}_\d{2})$'), '_', '.')
     and (t.name = p_name or p_name = any (t.aliase))
   order by (t.name = p_name) desc
   limit 1;
$$;
revoke all on function public.katalog_antwort_kod(text, text, text) from public, anon, authenticated;
grant execute on function public.katalog_antwort_kod(text, text, text) to service_role;

create or replace function public.journey_answers_kod()
returns trigger
language plpgsql security definer set search_path = ''
as $$
begin
  if new.canonical is null or new.answer_index is null then
    new.antwort_kod := null;
    return new;
  end if;
  select q -> 'antworten' -> new.answer_index ->> 'k' into new.antwort_kod
    from public.journeys j
    join public.daily_offer_content c on c.daily_offer_id = j.daily_offer_id
    cross join lateral jsonb_array_elements(c.full_day -> 'fragen') q
   where j.id = new.journey_id and q ->> 'id' = new.question_id
   limit 1;
  if new.antwort_kod is null and new.question_id like 'kat\_%' then
    new.antwort_kod := public.katalog_antwort_kod(new.question_id, new.canonical);
  end if;
  return new;
end;
$$;
drop trigger if exists journey_answers_kod on public.journey_answers;
create trigger journey_answers_kod before insert or update of canonical, answer_index, question_id on public.journey_answers
  for each row execute function public.journey_answers_kod();

commit;

-- ───────── tag_erstellen: šifra uz svaki odgovor (izvor: 20261205130000_sprint61_03e_public_day_antworten.sql) ─────────
-- (doslovna kopija; promijenjen samo popis odgovora u punom danu: + 'k' = šifra odgovora)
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
               select jsonb_agg(jsonb_strip_nulls(jsonb_build_object('k', x.code, 'n', x.name, 'a', to_jsonb(x.aliase), 's', x.s,
                                                                     'j', case when x.jackpot then 1 end))
                                order by x.s, x.name)
                 from (select a.code, t.name, t.aliase, a.jackpot,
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
  -- 61-03e: prazan popis antworten ostaje (kao dosad u buildu: antworten [] + anzahl_antworten) – ekran pitanja ga očekuje
  select jsonb_agg(x || jsonb_build_object('antworten', '[]'::jsonb, 'anzahl_antworten', jsonb_array_length(x -> 'antworten')) order by i)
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


-- ───────── dopuna 1: postojeći dani – šifra uz svaki odgovor u punom danu (po nazivu iz Kataloga) ─────────
update public.daily_offer_content c
   set full_day = jsonb_set(c.full_day, '{fragen}', (
         select jsonb_agg(
                  case when q ->> 'id' like 'kat\_%' then
                    jsonb_set(q, '{antworten}', coalesce((
                      select jsonb_agg(case when a ? 'k' then a
                                            else a || jsonb_build_object('k', public.katalog_antwort_kod(q ->> 'id', a ->> 'n')) end
                                       order by ai)
                        from jsonb_array_elements(q -> 'antworten') with ordinality x(a, ai)), '[]'::jsonb))
                  else q end
                  order by qi)
           from jsonb_array_elements(c.full_day -> 'fragen') with ordinality y(q, qi)))
 where jsonb_typeof(c.full_day -> 'fragen') = 'array'
   and exists (select 1 from jsonb_array_elements(c.full_day -> 'fragen') q, jsonb_array_elements(q -> 'antworten') a where not a ? 'k');

-- ───────── dopuna 2: postojeće vožnje – šifra odgovora (okidač je izračuna; ponovno pokretanje je bezopasno) ─────────
update public.journey_answers set answer_index = answer_index where antwort_kod is null and canonical is not null;

-- provjera: select count(*) filter (where antwort_kod is not null) as s_kodom, count(*) filter (where canonical is not null) as priznatih from public.journey_answers;

-- Sprint 77-06a (10. 12. 2026, A_Doku/AC_Sprint/Sprint-77/77-06_Raspored_i_voznja.md): raspored (dan igre) i vožnja.
-- daily_offers = RASPORED: igra + datum → ruta + paket (country → igra). Vožnja pamti igru, rutu, paket i jezik (stare vožnje se ne mijenjaju).
-- Pomoćne funkcije (zona, jezik, zadana igra) čitaju igre i karte – parametri se i dalje zovu p_spiel, vrijednost je šifra igre.
-- Funkcije koje su koristile daily_offers.country: mehanički country → igra (generirano iz pg_get_functiondef).
begin;

-- ---------- veze na spiele → igre ----------
alter table public.daily_offers  drop constraint if exists daily_offers_spiel_fk;
alter table public.ligen         drop constraint if exists ligen_basis_spiel_fkey;
alter table public.entitlements  drop constraint if exists entitlements_regio_fkey;   -- Regio (odbačeno, Sprint 60)
alter table public.sponsor_buchungen drop constraint if exists sponsor_buchungen_spiel_fkey;
alter table public.duelle        drop constraint if exists duelle_spiel_fkey;
alter table public.duell_suche   drop constraint if exists duell_suche_spiel_fkey;
alter table public.duell_wertung drop constraint if exists duell_wertung_spiel_fkey;
alter table public.spiel_regeln  drop constraint if exists spiel_regeln_spiel_fkey;

alter table public.ligen alter column basis_spiel drop default;
alter table public.ligen         add constraint ligen_basis_spiel_fkey foreign key (basis_spiel) references public.igre (kod) on update cascade;
alter table public.sponsor_buchungen add constraint sponsor_buchungen_spiel_fkey foreign key (spiel) references public.igre (kod) on update cascade;
alter table public.duelle        add constraint duelle_spiel_fkey foreign key (spiel) references public.igre (kod) on update cascade;
alter table public.duell_suche   add constraint duell_suche_spiel_fkey foreign key (spiel) references public.igre (kod) on update cascade;
alter table public.duell_wertung add constraint duell_wertung_spiel_fkey foreign key (spiel) references public.igre (kod) on update cascade;

-- pravila igre (vozila, bodovi, vrijeme) – po igri; početno isti skup za sve igre (mijenja se u adminu)
update public.spiel_regeln set spiel = 'IG001-K-DE-L-de' where spiel = 'de';
insert into public.spiel_regeln (spiel, regeln, geaendert)
select i.kod, r.regeln, now() from public.igre i cross join public.spiel_regeln r
 where r.spiel = 'IG001-K-DE-L-de' and i.kod <> 'IG001-K-DE-L-de'
on conflict (spiel) do nothing;
alter table public.spiel_regeln  add constraint spiel_regeln_spiel_fkey foreign key (spiel) references public.igre (kod) on update cascade on delete cascade;

-- ---------- raspored: daily_offers ----------
alter table public.daily_offers alter column country drop default;
alter table public.daily_offers rename column country to igra;
alter table public.daily_offers rename constraint daily_offers_country_game_date_key to daily_offers_igra_game_date_key;
alter table public.daily_offers rename constraint daily_offers_country_day_no_key to daily_offers_igra_day_no_key;
alter table public.daily_offers add constraint daily_offers_igra_fkey foreign key (igra) references public.igre (kod) on update cascade;
alter table public.daily_offers add column ruta  text not null references public.rute (kod) on update cascade;
alter table public.daily_offers add column paket text not null references public.pakete (kod) on update cascade;
create index daily_offers_ruta_idx on public.daily_offers (ruta);
create index daily_offers_paket_idx on public.daily_offers (paket);
comment on table public.daily_offers is 'Sprint 77-06: RASPORED – dan igre: igra + datum → ruta + paket; public_day / full_day = objavljeni oblik dana';

-- ---------- vožnja ----------
alter table public.journeys drop column if exists zielgruppe;
alter table public.journeys add column igra  text not null references public.igre (kod) on update cascade;
alter table public.journeys add column ruta  text not null references public.rute (kod) on update cascade;
alter table public.journeys add column paket text not null references public.pakete (kod) on update cascade;
alter table public.journeys add column jezik text not null references public.jezici (kod) on update cascade;
create index journeys_igra_idx on public.journeys (igra);

-- ---------- pomoćne funkcije ----------
create or replace function public.standard_spiel()
returns text
language sql stable set search_path = '' as $$
  select coalesce((select kod from public.igre order by (not aktiv), reihenfolge, nr limit 1), 'IG001-K-DE-L-de')
$$;

create or replace function public.standard_zone()
returns text
language sql stable set search_path = '' as $$
  select coalesce((select k.zeitzone from public.igre i join public.karte k on k.kod = i.karta where i.kod = public.standard_spiel()), 'Europe/Berlin')
$$;

-- zona igre = zona njezine karte
create or replace function public.spiel_zone(p_spiel text)
returns text
language sql stable set search_path = '' as $$
  select coalesce((select k.zeitzone from public.igre i join public.karte k on k.kod = i.karta where i.kod = p_spiel), public.standard_zone())
$$;

-- nema više podigara (Regio) – igra je sama sebi glavna
create or replace function public.spiel_haupt(p_spiel text)
returns text
language sql stable set search_path = '' as $$ select p_spiel $$;

-- jezik pitanja igre
create or replace function public.spiel_sprache(p_spiel text)
returns text
language sql stable security definer set search_path = '' as $$
  select coalesce((select i.jezik from public.igre i where i.kod = coalesce(p_spiel, public.standard_spiel())), 'de');
$$;

-- karta igre
create or replace function public.spiel_karta(p_spiel text)
returns text
language sql stable security definer set search_path = '' as $$
  select i.karta from public.igre i where i.kod = coalesce(p_spiel, public.standard_spiel());
$$;
grant execute on function public.spiel_karta(text) to anon, authenticated;


-- ---------- mehanički: daily_offers.country → igra ----------
CREATE OR REPLACE FUNCTION public.admin_antworten_tag(p_datum date, p_spiel text DEFAULT 'de'::text, p_sprache text DEFAULT NULL::text, p_zielgruppe text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_offer bigint;
  v_fragen jsonb;
  v_l text := nullif(left(lower(p_sprache), 2), '');
  r jsonb;
  v_haupt text := (select s.zielgruppe from public.spiele s where s.id = p_spiel);
  v_zg text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  v_zg := coalesce(nullif(p_zielgruppe, ''), v_haupt);
  select o.id, c.full_day->'fragen' into v_offer, v_fragen
    from public.daily_offers o
    join public.daily_offer_content c on c.daily_offer_id = o.id
   where o.igra = p_spiel and o.game_date = p_datum;
  -- 75-03: pitanja izabrane ciljne skupine (glavna skupina = full_day)
  if v_offer is not null and v_zg is distinct from v_haupt then
    select c.fragen into v_fragen from public.daily_offer_gruppe_content c where c.daily_offer_id = v_offer and c.zielgruppe = v_zg;
    v_fragen := coalesce(v_fragen, '[]'::jsonb);
  end if;
  if v_offer is null then
    return jsonb_build_object('datum', p_datum, 'fahrten', 0, 'zielgruppe', v_zg, 'gruppen', '[]'::jsonb, 'sprachen', '[]'::jsonb, 'fragen', '[]'::jsonb);
  end if;

  with
  j0 as (select id, public.fahrt_sprache(sprache, p_spiel) l from public.journeys
          where daily_offer_id = v_offer and superseded_at is null and hin_completed_at is not null
            and coalesce(zielgruppe, v_haupt) is not distinct from v_zg), -- 75-03: samo vožnje te skupine (null = glavna)
  j as (select id from j0 where v_l is null or l = v_l),
  ja as (select x.journey_id, x.position, x.question_id, x.raw_answer, x.normalized, x.canonical, x.attempts
           from public.journey_answers x join j on j.id = x.journey_id
          where x.direction = 'hin'),
  nt as (select question_id, sum(n_total)::int n_total from public.frage_zaehler_sprache
          where daily_offer_id = v_offer and direction = 'hin' and (v_l is null or sprache = v_l)
          group by question_id),
  st as (select s.question_id, s.canonical, sum(s.n)::int n,
                round(sum(s.n)::numeric / greatest(max(nt.n_total), 1), 5) share
           from public.answer_daily_stats s
           left join nt on nt.question_id = s.question_id
          where s.daily_offer_id = v_offer and s.direction = 'hin' and (v_l is null or s.sprache = v_l)
          group by s.question_id, s.canonical),
  -- nepriznato: konačni upis bez priznanja i krivi pokušaji (bez dvostrukog brojanja u istom polju)
  fu as (select distinct on (ja.journey_id, ja.position, u.norm) ja.question_id, u.norm, u.text
           from ja
           cross join lateral (
             select coalesce(nullif(v->>'norm', ''), lower(btrim(v->>'text'))) norm, v->>'text' text
               from jsonb_array_elements(coalesce(ja.attempts, '[]'::jsonb)) v
              where btrim(coalesce(v->>'text', '')) <> ''
             union all
             select ja.normalized, ja.raw_answer where ja.canonical is null and btrim(ja.raw_answer) <> ''
           ) u),
  fr as (select e.ord::int pos, e.f from jsonb_array_elements(v_fragen) with ordinality e(f, ord))
  select jsonb_build_object(
    'datum', p_datum,
    'sprache', v_l,
    'zielgruppe', v_zg,
    'gruppen', (select coalesce(jsonb_agg(jsonb_build_object('zielgruppe', x.zg, 'fahrten', x.n) order by x.zg is distinct from v_haupt, x.zg), '[]'::jsonb)
                  from (select g.zg, (select count(*) from public.journeys jj where jj.daily_offer_id = v_offer and jj.superseded_at is null
                                        and jj.hin_completed_at is not null and coalesce(jj.zielgruppe, v_haupt) is not distinct from g.zg) n
                          from (select v_haupt zg union select c.zielgruppe from public.daily_offer_gruppe_content c where c.daily_offer_id = v_offer) g) x),
    'fahrten', (select count(*) from j),
    'sprachen', (select coalesce(jsonb_agg(jsonb_build_object('sprache', x.l, 'fahrten', x.n) order by x.n desc), '[]'::jsonb)
                   from (select l, count(*) n from j0 group by l) x),
    'fragen', coalesce(jsonb_agg(jsonb_build_object(
      'pos', fr.pos,
      'id', fr.f->>'id',
      'frage', fr.f->>'frage',
      'bereich', fr.f->>'bereich',
      'n_total', coalesce((select nt.n_total from nt where nt.question_id = fr.f->>'id'), 0),
      'antworten', (
        select coalesce(jsonb_agg(jsonb_build_object(
                 'n', a->>'n', 'k', a->>'k', 's', (a->>'s')::numeric, 'j', a ? 'j',
                 'anzahl', coalesce(st.n, 0), 'anteil', st.share)
               order by coalesce(st.n, 0) desc, (a->>'s')::numeric), '[]'::jsonb)
          from jsonb_array_elements(fr.f->'antworten') a
          left join st on st.question_id = fr.f->>'id' and st.canonical = a->>'n'),
      'extra', (
        select coalesce(jsonb_agg(jsonb_build_object('n', st.canonical, 'anzahl', st.n, 'anteil', st.share)
               order by st.n desc), '[]'::jsonb)
          from st
         where st.question_id = fr.f->>'id' and st.n > 0
           and not exists (select 1 from jsonb_array_elements(fr.f->'antworten') a where a->>'n' = st.canonical)),
      'falsch', (
        select coalesce(jsonb_agg(jsonb_build_object('text', w.text, 'anzahl', w.anzahl)
               order by w.anzahl desc, w.text), '[]'::jsonb)
          from (select min(fu.text) text, count(*) anzahl
                  from fu
                 where fu.question_id = fr.f->>'id'
                 group by fu.norm
                 order by count(*) desc, min(fu.text)
                 limit 100) w),
      'leer', (select count(*) from ja where ja.question_id = fr.f->>'id' and btrim(ja.raw_answer) = '')
    ) order by fr.pos), '[]'::jsonb))
  into r
  from fr;
  return r;
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_bestand(p_spiel text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_heute date := public.game_today();
  v_katalog jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  -- Katalog (jedan za glavnu igru; po igri kad stigne drugi jezik / druga karta)
  select jsonb_build_object(
           'gesamt', count(*) filter (where f.aktiv),
           'bereit', count(*) filter (where f.aktiv and f.status = 'bereit' and f.freigabe),
           'je_stufe', coalesce((select jsonb_object_agg(x.stufe, x.n) from (
                         select coalesce(s.stufe, 'mittel') as stufe, count(*) as n
                           from public.katalog_fragen k left join public.katalog_stufen s on s.kat_id = k.kat_id
                          where k.aktiv and k.status = 'bereit' and k.freigabe group by 1) x), '{}'::jsonb))
    into v_katalog
    from public.katalog_fragen f;

  return jsonb_build_object(
    'heute', v_heute,
    'spiele', coalesce((
      select jsonb_agg(jsonb_build_object(
               'id', s.id, 'name', s.name, 'art', s.art, 'aktiv', s.aktiv,
               'plan_bis', (select max(o.game_date) from public.daily_offers o where o.igra = s.id and o.status <> 'draft'),
               'tage_voraus', (select count(*) from public.daily_offers o where o.igra = s.id and o.status <> 'draft' and o.game_date > v_heute),
               'entwuerfe', (select count(*) from public.daily_offers o where o.igra = s.id and o.status = 'draft' and o.game_date >= v_heute),
               'tage_gesamt', (select count(*) from public.daily_offers o where o.igra = s.id and o.status <> 'draft'),
               'naechste', coalesce((select jsonb_agg(jsonb_build_object('datum', x.game_date, 'tag', x.day_no, 'stationen', to_jsonb(x.stations),
                                                                       'status', x.status::text) order by x.game_date)
                                      from (select o.game_date, o.day_no, o.stations, o.status from public.daily_offers o
                                             where o.igra = s.id and o.game_date >= v_heute
                                             order by o.game_date limit 10) x), '[]'::jsonb),
               'duell', coalesce((select jsonb_agg(jsonb_build_object('bereich', d.bereich, 'aktiv', d.aktiv, 'test', d.test, 'nie', d.nie) order by d.bereich)
                                   from (select f.bereich,
                                                count(*) filter (where f.aktiv and not f.test) as aktiv,
                                                count(*) filter (where f.test) as test,
                                                count(*) filter (where f.aktiv and not f.test and f.gespielt = 0) as nie
                                           from public.duell_fragen f where f.liga = s.id group by f.bereich) d), '[]'::jsonb),
               -- 63-08: rezerva iz baze
               'katalog', v_katalog || jsonb_build_object(
                            'pakete', (select count(*) from public.tag_pakete p where p.spiel = s.id),
                            'pakete_frei', greatest(0, (select count(*) from public.tag_pakete p where p.spiel = s.id)
                                                       - coalesce((select max(o.day_no) from public.daily_offers o
                                                                    where o.igra = s.id and o.status <> 'draft'), 0))))
             order by s.reihenfolge, s.id)
        from public.spiele s
       where public.admin_spiel_erlaubt(s.id)
         and (p_spiel is null or p_spiel = '' or public.spiel_haupt(s.id) = p_spiel)), '[]'::jsonb),
    'regeln', coalesce((select jsonb_object_agg(x.kind, x.n) from (select r.kind::text as kind, count(*) as n from public.answer_rules r group by 1) x), '{}'::jsonb));
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_frage(p_review bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_r public.answer_reviews;
  v_day jsonb;
  v_q jsonb;
  v_z text;      -- 65-04b2: jezik upisa ako nije jezik igre (inače null = izvorni dan)
  v_txt jsonb;   -- 65-04b2: pitanje i granice na jeziku upisa
  v_liste jsonb; -- 65-04b2: [{k, n}] – šifra i naziv na jeziku upisa
  v_gz text;     -- 75-03: skupina čije je pitanje (daily_offer_gruppe_content) – već na njenom jeziku
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_review_erlaubt(p_review) then raise exception 'nur für Admin'; end if; -- 44-06: igra koju admin smije
  select * into v_r from public.answer_reviews where id = p_review;
  if not found then raise exception 'Eintrag % nicht gefunden', p_review; end if;
  select c.full_day into v_day from public.daily_offer_content c where c.daily_offer_id = v_r.daily_offer_id;

  select s.q into v_q
    from (
      select value as q from jsonb_array_elements(coalesce(v_day -> 'fragen', v_day -> 'hin', '[]'::jsonb))
    ) s
   where s.q ->> 'id' = v_r.question_id
   limit 1;
  -- 75-03: pitanje ciljne skupine (kat_hrhr_* …) nije u full_day – traži se u pitanjima skupina toga dana
  if v_q is null then
    select e.q, c.zielgruppe into v_q, v_gz
      from public.daily_offer_gruppe_content c, jsonb_array_elements(c.fragen) e(q)
     where c.daily_offer_id = v_r.daily_offer_id and e.q ->> 'id' = v_r.question_id
     limit 1;
  end if;

  select case when v_r.sprache <> coalesce(left(public.spiel_sprache(o.igra), 2), 'de') then v_r.sprache end into v_z
    from public.daily_offers o where o.id = v_r.daily_offer_id;
  if v_gz is not null then v_z := null; end if; -- 75-03: bez prijevoda
  if v_z is not null then
    v_txt := public.fragen_texte(array[v_r.question_id], v_z) -> v_r.question_id;
  end if;
  select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('k', x.k, 'n', x.n)) order by x.n), '[]'::jsonb) into v_liste
    from (
      select a ->> 'k' as k,
             coalesce(case when v_z is not null then public.katalog_antwort_text(a ->> 'k', v_z) end, a ->> 'n') as n
        from jsonb_array_elements(coalesce(v_q -> 'antworten', '[]'::jsonb)) a
    ) x;

  return jsonb_build_object(
    'id', v_r.question_id,
    'sprache', v_r.sprache,
    'zielgruppe', v_gz,
    'frage', coalesce(v_txt ->> 'frage', v_q ->> 'frage'),
    'grenzen', case when v_txt ? 'frage' then v_txt ->> 'grenzen' else v_q ->> 'grenzen' end,
    'typ', v_q ->> 'typ',
    'antworten', (select coalesce(jsonb_agg(e ->> 'n'), '[]'::jsonb) from jsonb_array_elements(v_liste) e),
    'liste', v_liste,
    'regeln', (select coalesce(jsonb_agg(jsonb_build_object('upis', ru.display, 'art', ru.kind, 'antwort', ru.canonical, 'kod', ru.antwort_kod)
                                         order by ru.created_at), '[]'::jsonb)
                 from public.answer_rules ru where ru.question_id = v_r.question_id and ru.sprache = v_r.sprache)
  );
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_generator_stand(p_spiel text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object(
             'id', s.id,
             'trassen_bis', (select max(t.datum) from public.tag_trassen t where t.spiel = s.id),
             'trassen_tage', (select count(*) from public.tag_trassen t where t.spiel = s.id),
             'pakete', (select count(*) from public.tag_pakete p where p.spiel = s.id),
             'runden', (select count(distinct p.runde) from public.tag_pakete p where p.spiel = s.id),
             'letzter_tag', (select max(o.day_no) from public.daily_offers o where o.igra = s.id),
             'plan_bis', (select max(o.game_date) from public.daily_offers o where o.igra = s.id and o.status <> 'draft'),
             -- 72-08b: broj kao katalog_fragen_spiel, bez skupog pogleda
             'fragen_bereit', (select count(*) from public.katalog_fragen f where f.status = 'bereit' and f.freigabe and f.aktiv),
             'netz_orte', (select count(*) from public.netz_orte n where n.spiel = s.id and n.aktiv),
             'netz_kanten', (select count(*) from public.netz_kanten k where k.spiel = s.id),
             'trasse', s.trasse)
           order by s.reihenfolge, s.id)
      from public.spiele s
     where s.art = 'haupt' and public.admin_spiel_erlaubt(s.id) and (p_spiel is null or p_spiel = '' or s.id = p_spiel)), '[]'::jsonb);
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_gruppen_luecken(p_spiel text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object('zielgruppe', x.id, 'name', x.name, 'tage', x.n, 'ab', x.ab) order by x.sortierung)
      from (select z.id, z.name, z.sortierung, count(*) as n, min(o.game_date) as ab
              from public.zielgruppen z
              join public.daily_offers o on o.igra = p_spiel and o.game_date >= public.game_today()
              join public.spiele s on s.id = p_spiel
             where z.aktiv and z.id is distinct from s.zielgruppe
               and exists (select 1 from public.spiel_zielgruppen sz where sz.spiel = p_spiel and sz.zielgruppe = z.id) -- 57-03
               and not exists (select 1 from public.daily_offer_gruppe g where g.daily_offer_id = o.id and g.zielgruppe = z.id)
             group by z.id, z.name, z.sortierung) x), '[]'::jsonb);
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_heute(p_spiel text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_heute date := public.game_today();
  v_spiel text := coalesce(nullif(p_spiel, ''), public.standard_spiel()); -- plan dana i broj dana: izabrana ili glavna igra
  v_beginn timestamptz := (v_heute::timestamp at time zone public.standard_zone());
  v_cron jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;

  -- noćni poslovi (pg_cron): zadnje izvođenje svakog posla igre; bez pristupa shemi cron → null (ekran radi i bez semafora)
  begin
    execute $q$
      select coalesce(jsonb_agg(jsonb_build_object('job', j.jobname, 'status', d.status, 'start', d.start_time, 'ende', d.end_time)
                                order by j.jobname), '[]'::jsonb)
        from cron.job j
        left join lateral (select r.status, r.start_time, r.end_time from cron.job_run_details r
                            where r.jobid = j.jobid order by r.start_time desc limit 1) d on true
       where j.jobname like 'wieweit-%'
    $q$ into v_cron;
  exception when others then
    v_cron := null;
  end;

  return jsonb_build_object(
    'heute', v_heute,
    'spiel', v_spiel,
    'tag', (select o.day_no from public.daily_offers o where o.igra = v_spiel and o.game_date = v_heute),
    -- odgovori za pregled (samo igre koje admin smije)
    'antworten', (select jsonb_build_object(
                     'offen', count(*),
                     'sicher', count(*) filter (where r.vorschlag_sicher),
                     'aelteste', min(r.first_entered_at))
                    from public.answer_reviews r join public.daily_offers o on o.id = r.daily_offer_id
                   where r.status = 'pending' and public.admin_spiel_erlaubt(o.igra)
                     and (p_spiel is null or public.spiel_haupt(o.igra) = p_spiel)),
    -- plan dana: zadnji objavljeni dan izabrane / glavne igre
    'plan_bis', (select max(o.game_date) from public.daily_offers o where o.igra = v_spiel and o.status <> 'draft'),
    -- zakupi partnera koji završavaju u sljedećih 7 dana
    'partner_enden', coalesce((select jsonb_agg(jsonb_build_object('id', b.id, 'name', b.name, 'spiel', b.spiel, 'fahrzeug', b.fahrzeug, 'bis', b.bis)
                                                order by b.bis, b.name)
                                 from public.sponsor_buchungen b
                                where not b.storniert and not coalesce(b.test, false)
                                  and b.bis between v_heute and v_heute + 7
                                  and public.admin_spiel_erlaubt(b.spiel)
                                  and (p_spiel is null or public.spiel_haupt(b.spiel) = p_spiel)), '[]'::jsonb),
    'cron', v_cron,
    -- brojke dana (uživo)
    'zahlen', jsonb_build_object(
       -- 45-K6d: iz brojača dana – vožnje, odgovori i duel-pitanja dana se ne čitaju.
       -- aktivni: sve igre = živi brojač dana (statistik_tag 'alle'); izabrana igra = različiti igrači iz male tablice aktivnosti dana
       'aktive', case when p_spiel is null
                      then coalesce((select (st.werte ->> 'aktive')::numeric from public.statistik_tag st
                                      where st.datum = v_heute and st.spiel = 'alle'), 0)
                      else (select count(distinct a.user_id) from public.aktiv_tag a
                             where a.datum = v_heute and a.spiel <> 'alle'
                               and (a.spiel = 'duell' or public.spiel_haupt(a.spiel) = p_spiel)) end,
       'fahrten', coalesce((select sum((st.werte ->> 'fahrten')::numeric) from public.statistik_tag st
                             where st.datum = v_heute and st.spiel <> 'alle'
                               and public.admin_spiel_erlaubt(st.spiel)
                               and (p_spiel is null or public.spiel_haupt(st.spiel) = p_spiel)), 0),
       'duelle', coalesce((select (st.werte ->> 'duelle_neu')::numeric from public.statistik_tag st
                            where st.datum = v_heute and st.spiel = 'alle'), 0),
       'antworten', coalesce((select sum(z.n_total) from public.frage_zaehler z join public.daily_offers o on o.id = z.daily_offer_id
                               where o.game_date = v_heute
                                 and public.admin_spiel_erlaubt(o.igra)
                                 and (p_spiel is null or public.spiel_haupt(o.igra) = p_spiel)), 0))
  );
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_ki_paket(p_liga text, p_von integer, p_bis integer, p_limit integer DEFAULT 50, p_sprache text DEFAULT NULL::text)
 RETURNS TABLE(id bigint, daily_offer_id bigint, game_date date, question_id text, sample text, varianten text[], spieler integer, anzahl integer, sprache text)
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not public.is_admin() or not public.admin_spiel_erlaubt(p_liga) then raise exception 'nur für Admin'; end if;
  return query
  select r.id, r.daily_offer_id, o.game_date, r.question_id, r.sample,
         array(select distinct e2.raw_text from public.answer_entries e2 where e2.review_id = r.id limit 5),
         s.spieler, s.anzahl, r.sprache
    from public.answer_reviews r
    join public.daily_offers o on o.id = r.daily_offer_id and o.igra = p_liga
    cross join lateral (
      select e.position as pos
        from public.answer_entries e
       where e.review_id = r.id
       order by e.id
       limit 1
    ) m
    cross join lateral (
      select count(*)::integer as anzahl, count(distinct j.owner_id)::integer as spieler
        from public.answer_entries e
        join public.journeys j on j.id = e.journey_id
       where e.review_id = r.id and j.superseded_at is null
    ) s
   where r.status = 'pending' and r.vorschlag is null
     and m.pos between coalesce(p_von, 1) and coalesce(p_bis, 99)
     and (p_sprache is null or r.sprache = p_sprache) -- 65-04b2
   order by s.spieler desc, s.anzahl desc, r.first_entered_at
   limit greatest(1, least(coalesce(p_limit, 50), 200));
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_ki_pakete(p_spiel text, p_sprache text DEFAULT NULL::text)
 RETURNS TABLE(spiel text, pos smallint, n integer)
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not public.is_admin() or not public.admin_spiel_erlaubt(p_spiel) then raise exception 'nur für Admin'; end if;
  return query
  select o.igra, m.pos, count(*)::integer
    from public.answer_reviews r
    join public.daily_offers o on o.id = r.daily_offer_id
    join public.spiele s on s.id = o.igra and coalesce(s.haupt, s.id) = p_spiel
    cross join lateral (
      select e.position as pos
        from public.answer_entries e
       where e.review_id = r.id
       order by e.id
       limit 1
    ) m
   where r.status = 'pending' and r.vorschlag is null
     and (p_sprache is null or r.sprache = p_sprache) -- 65-04b2
   group by o.igra, m.pos;
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_pending_count(p_spiel text DEFAULT NULL::text)
 RETURNS integer
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_spiele text[];
  v_alle boolean;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select a.spiele, a.spiele is null into v_spiele, v_alle from public.admins a where a.user_id = (select auth.uid());
  if not found then return 0; end if;
  return (select count(*)::integer
            from public.answer_reviews r
            join public.daily_offers o on o.id = r.daily_offer_id
            join public.spiele s on s.id = o.igra
           where r.status = 'pending'
             and (v_alle or coalesce(s.haupt, s.id) = any (v_spiele))
             and (p_spiel is null or coalesce(s.haupt, s.id) = p_spiel));
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_plan_anwenden(p_spiel text, p_zielgruppe text, p_izdanja text[], p_ab date, p_tage integer)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_p jsonb;
  v_ab date;
  v_bis date;
  v_start int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  v_p := public.plan_rechnen(p_spiel, p_zielgruppe, p_izdanja, p_ab, p_tage);
  v_ab := (v_p ->> 'ab')::date;
  v_bis := (v_p ->> 'bis')::date;

  update public.zielgruppen set izdanja = (select array_agg(distinct x order by x) from unnest(p_izdanja) x), aktiv = true
   where id = p_zielgruppe;
  -- 57-03: skupina igra ovu kartu (glavna skupina igre ne treba redak)
  if not (v_p ->> 'haupt')::boolean then
    insert into public.spiel_zielgruppen (spiel, zielgruppe) values (p_spiel, p_zielgruppe) on conflict do nothing;
  end if;

  if (v_p ->> 'haupt')::boolean then
    -- glavna skupina: Tag N = N-ti paket → paketi od prvog dana plana iznova (dane zamjenjuje admin_plan_tage)
    select t.tag into v_start from public.tag_trassen t where t.spiel = p_spiel and t.datum = v_ab;
    if v_start is null then raise exception 'plan:keine_trasse'; end if;
    delete from public.tag_pakete p
     using (select runde, nr, row_number() over (order by runde, nr) as pos
              from public.tag_pakete where spiel = p_spiel and zielgruppe = p_zielgruppe) x
     where p.spiel = p_spiel and p.zielgruppe = p_zielgruppe and p.runde = x.runde and p.nr = x.nr and x.pos >= v_start;
    perform public.katalog_stufen_aktualisieren();
    perform public.pakete_erzeugen(p_spiel, p_zielgruppe);
  else
    delete from public.daily_offer_gruppe g
     using public.daily_offers o
     where o.id = g.daily_offer_id and o.igra = p_spiel and g.zielgruppe = p_zielgruppe and o.game_date between v_ab and v_bis
       and not exists (select 1 from public.journeys j where j.daily_offer_id = o.id and j.zielgruppe = p_zielgruppe);
    delete from public.katalog_objave k where k.spiel = p_spiel and k.zielgruppe = p_zielgruppe and k.datum between v_ab and v_bis
       and not exists (select 1 from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
                        where o.igra = p_spiel and o.game_date = k.datum and g.zielgruppe = p_zielgruppe);
    perform public.pakete_ersetzen(p_spiel, p_zielgruppe);
  end if;

  perform public.admin_protokoll_schreiben('plan_angewendet', null, p_spiel || ' ' || p_zielgruppe,
    jsonb_build_object('izdanja', p_izdanja, 'ab', v_ab, 'bis', v_bis));
  return v_p;
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_plan_pruefen(p_spiel text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_start date;
  v_heute date := public.game_today();
  v_trassen_bis date;
  v_plan_bis date;
  v_bis date;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  select s.start into v_start from public.spiele s where s.id = p_spiel;
  select max(datum) into v_trassen_bis from public.tag_trassen where spiel = p_spiel;
  select max(game_date) into v_plan_bis from public.daily_offers where igra = p_spiel and status <> 'draft';
  v_bis := greatest(coalesce(v_plan_bis, v_heute), v_heute);

  return jsonb_build_object(
    'start', v_start,
    'heute', v_heute,
    'trassen_bis', v_trassen_bis,
    'plan_bis', v_plan_bis,
    -- datumi od Taga 1 do zadnje trase bez trase
    'trassen_luecken', (
      select jsonb_build_object('anzahl', count(*), 'daten', coalesce((array_agg(d::date order by d))[1:12], '{}'))
        from generate_series(v_start, coalesce(v_trassen_bis, v_start - 1), interval '1 day') g(d)
       where not exists (select 1 from public.tag_trassen t where t.spiel = p_spiel and t.datum = g.d::date)),
    -- datumi od Taga 1 do danas / kraja plana bez dana igre
    'tage_luecken', (
      select jsonb_build_object('anzahl', count(*), 'daten', coalesce((array_agg(d::date order by d))[1:12], '{}'),
                                'ohne_trasse', count(*) filter (where not exists (select 1 from public.tag_trassen t where t.spiel = p_spiel and t.datum = g.d::date)))
        from generate_series(v_start, v_bis, interval '1 day') g(d)
       where not exists (select 1 from public.daily_offers o where o.igra = p_spiel and o.game_date = g.d::date)),
    -- dani čiji broj ne odgovara datumu (stari raspored)
    'falsch_nummeriert', (
      select jsonb_build_object('anzahl', count(*), 'ab', min(o.game_date), 'bis', max(o.game_date),
                                'fahrten', coalesce(sum((select count(*) from public.journeys j where j.daily_offer_id = o.id)), 0))
        from public.daily_offers o
       where o.igra = p_spiel and v_start is not null and o.day_no <> (o.game_date - v_start + 1)),
    'pakete_frei', greatest(0, (select count(*) from public.tag_pakete p where p.spiel = p_spiel)
                               - coalesce((select max(o.day_no) from public.daily_offers o where o.igra = p_spiel), 0)));
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_plan_stand(p_spiel text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_heute date := public.game_today();
  v_haupt text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  select zielgruppe into v_haupt from public.spiele where id = p_spiel;
  return jsonb_build_object(
    'heute', v_heute,
    'haupt', v_haupt,
    'trassen_bis', (select max(datum) from public.tag_trassen where spiel = p_spiel),
    'tage_bis', (select max(game_date) from public.daily_offers where igra = p_spiel),
    'gruppen', coalesce((
      select jsonb_agg(jsonb_build_object(
               'id', z.id, 'name', z.name, 'sprache', z.sprache, 'aktiv', z.aktiv, 'haupt', z.id = v_haupt,
               'izdanja', to_jsonb(z.izdanja),
               'fertig', coalesce((
                 select jsonb_agg(jsonb_build_object('edition', s.edition, 'name', e.name,
                          'fragen', (select count(*) from public.katalog_fragen_spiel k
                                      where k.zielgruppe = z.id and k.edition = s.edition and k.stufe in ('leicht', 'mittel', 'schwer')))
                          order by s.edition)
                   from public.katalog_izdanje_status s join public.katalog_editionen e on e.edition = s.edition
                  where s.zielgruppe = z.id and s.status = 'fertig'), '[]'::jsonb),
               'bis', (select max(o.game_date) from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
                        where o.igra = p_spiel and g.zielgruppe = z.id),
               'abschnitte', coalesce((
                 with d as (
                   select k.datum, string_agg(distinct k.edition, '+' order by k.edition) as ed
                     from public.katalog_objave k
                    where k.spiel = p_spiel and k.zielgruppe = z.id and k.datum >= v_heute
                    group by k.datum
                 ), r as (
                   select datum, ed, datum - (row_number() over (partition by ed order by datum))::int as grp from d
                 )
                 select jsonb_agg(jsonb_build_object('von', x.von, 'bis', x.bis, 'izdanja', x.ed, 'tage', x.n) order by x.von)
                   from (select ed, grp, min(datum) as von, max(datum) as bis, count(*) as n from r group by ed, grp) x), '[]'::jsonb))
             order by (z.id = v_haupt) desc, z.sortierung, z.id)
        from public.zielgruppen z
       where z.id = v_haupt
          or exists (select 1 from public.katalog_izdanje_status s where s.zielgruppe = z.id and s.status = 'fertig')), '[]'::jsonb));
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_plan_tage(p_spiel text, p_zielgruppe text, p_von date, p_bis date)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_d date;
  v_st text;
  v_erg jsonb := '{}'::jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  -- 9. 12.: i prošli dani (Kresimir)
  if p_von is null or p_bis is null or p_bis < p_von or p_bis - p_von > 13 then raise exception 'admin:zeitraum'; end if;
  if exists (select 1 from public.spiele where id = p_spiel and zielgruppe = p_zielgruppe) then
    return public.tage_erzeugen(p_spiel, p_von, p_bis, true);
  end if;
  v_d := p_von;
  while v_d <= p_bis loop
    if exists (select 1 from public.daily_offers o where o.igra = p_spiel and o.game_date = v_d) then
      v_st := public.tag_gruppe_erstellen(p_spiel, v_d, p_zielgruppe, false);
    else
      v_st := public.tag_erstellen(p_spiel, v_d, false); -- novi dan igre (trasa + glavna skupina + aktivne skupine)
    end if;
    v_erg := jsonb_set(v_erg, array[v_st], to_jsonb(coalesce((v_erg ->> v_st)::int, 0) + 1));
    v_d := v_d + 1;
  end loop;
  return v_erg;
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_queue(p_status text DEFAULT 'pending'::text, p_from date DEFAULT NULL::date, p_limit integer DEFAULT 200, p_spiel text DEFAULT NULL::text)
 RETURNS TABLE(id bigint, daily_offer_id bigint, spiel text, game_date date, question_id text, richtung direction, "position" smallint, normalized text, sample text, varianten text[], status review_status, canonical text, lustig boolean, auto boolean, decided_via text, vorschlag text, vorschlag_antwort text, vorschlag_sicher boolean, vorschlag_lustig boolean, vorschlag_grund text, anzahl integer, spieler integer, preracun integer, first_entered_at timestamp with time zone, decided_at timestamp with time zone, sprache text)
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return query
  select r.id, r.daily_offer_id, o.igra, o.game_date, r.question_id, m.direction, m.pos,
         r.normalized, r.sample,
         array(select distinct e2.raw_text from public.answer_entries e2 where e2.review_id = r.id limit 5),
         r.status, r.canonical, r.lustig, r.auto, r.decided_via,
         r.vorschlag, r.vorschlag_antwort, r.vorschlag_sicher, r.vorschlag_lustig, r.vorschlag_grund,
         s.anzahl, s.spieler, public.recalc_impact(r.id),
         r.first_entered_at, r.decided_at, r.sprache
    from public.answer_reviews r
    join public.daily_offers o on o.id = r.daily_offer_id
    cross join lateral (
      select e.direction, e.position as pos
        from public.answer_entries e
       where e.review_id = r.id
       order by e.id
       limit 1
    ) m
    cross join lateral (
      select count(*)::integer as anzahl, count(distinct j.owner_id)::integer as spieler
        from public.answer_entries e
        join public.journeys j on j.id = e.journey_id
       where e.review_id = r.id and j.superseded_at is null
    ) s
   where (p_status is null
          or (p_status = 'erledigt' and r.status <> 'pending')
          or (p_status <> 'erledigt' and r.status = p_status::public.review_status))
     -- 45 (30. 11. 2026): prijava koja čeka i već ima prijedlog KI-ja uvijek je na popisu, bez obzira na datum –
     -- KI nije bio siguran pa je čovjek mora riješiti; inače bi starija od „ab Datum“ zauvijek ostala nevidljiva
     and (p_from is null or o.game_date >= p_from or (r.status = 'pending' and r.vorschlag is not null))
    and public.admin_spiel_erlaubt(o.igra)
    and (p_spiel is null or public.spiel_haupt(o.igra) = p_spiel)
   order by s.spieler desc, r.first_entered_at
   limit greatest(1, least(coalesce(p_limit, 200), 2000));
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_review_erlaubt(p_review bigint)
 RETURNS boolean
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select public.admin_spiel_erlaubt((select o.igra from public.answer_reviews r
                                       join public.daily_offers o on o.id = r.daily_offer_id
                                      where r.id = p_review))
$function$;

CREATE OR REPLACE FUNCTION public.admin_spiel_speichern(p_spiel text, p jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  alt public.spiele;
  neu public.spiele;
  v_tr jsonb := p -> 'trasse';
  v_zg text;
  v_land text;
  v_aktiv boolean;
  v_start date;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into alt from public.spiele where id = p_spiel for update;
  if alt.id is null then raise exception 'admin:netz_spiel'; end if;
  if length(btrim(coalesce(p ->> 'name', ''))) not between 1 and 60 or length(btrim(coalesce(p ->> 'kurz', ''))) not between 1 and 30 then
    raise exception 'admin:spiel_name';
  end if;
  if coalesce(p ->> 'sprache', '') !~ '^[a-z]{2}-[A-Z]{2}$' then raise exception 'admin:spiel_sprache'; end if;
  if not exists (select 1 from pg_timezone_names where name = p ->> 'zeitzone') then raise exception 'admin:spiel_zeitzone'; end if;
  if nullif(btrim(coalesce(p ->> 'einstieg', '')), '') !~ '^[a-z0-9-]{2,40}$' then raise exception 'admin:spiel_einstieg'; end if;
  if jsonb_typeof(v_tr -> 'min_km') is distinct from 'number' or jsonb_typeof(v_tr -> 'max_km') is distinct from 'number'
     or jsonb_typeof(v_tr -> 'min_luft') is distinct from 'number'
     or (v_tr ->> 'min_km')::numeric < 50 or (v_tr ->> 'max_km')::numeric > 5000
     or (v_tr ->> 'min_km')::numeric >= (v_tr ->> 'max_km')::numeric
     or (v_tr ->> 'min_luft')::numeric <= 0 or (v_tr ->> 'min_luft')::numeric > (v_tr ->> 'max_km')::numeric then
    raise exception 'admin:spiel_trasse';
  end if;
  v_land := coalesce(nullif(p ->> 'land', ''), alt.land);
  if v_land is not null and v_land !~ '^[A-Z]{2}$' then raise exception 'admin:spiel_land'; end if;
  v_zg := coalesce(nullif(p ->> 'zielgruppe', ''), alt.zielgruppe);
  if v_zg is not null and not exists (select 1 from public.zielgruppen where id = v_zg) then raise exception 'admin:spiel_zielgruppe'; end if;
  v_aktiv := coalesce((p ->> 'aktiv')::boolean, alt.aktiv);
  -- aktivna glavna igra treba mrežu i glavnu skupinu (inače dani ne mogu nastati)
  if v_aktiv and alt.art = 'haupt' and (v_zg is null or not exists (select 1 from public.netz_orte o where o.spiel = p_spiel and o.aktiv)) then
    raise exception 'admin:spiel_nicht_bereit';
  end if;

  -- Kresimir 9. 12. 2026: Dan 1 bira admin (bilo koji datum). Ne kad igra već ima vožnji – broj dana bi se promijenio igračima.
  v_start := coalesce(nullif(p ->> 'start', '')::date, alt.start);
  if v_start is distinct from alt.start then
    if exists (select 1 from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id where o.igra = p_spiel) then
      raise exception 'admin:spiel_start_gesperrt';
    end if;
    delete from public.daily_offers where igra = p_spiel and game_date < v_start;
    delete from public.tag_trassen where spiel = p_spiel and datum < v_start;
    update public.tag_trassen set tag = (datum - v_start) + 1 where spiel = p_spiel;
    update public.daily_offers set day_no = (game_date - v_start) + 1,
           public_day = jsonb_set(public_day, '{tag}', to_jsonb((game_date - v_start) + 1))
     where igra = p_spiel;
    update public.daily_offer_content c set full_day = jsonb_set(c.full_day, '{tag}', to_jsonb((o.game_date - v_start) + 1))
      from public.daily_offers o
     where o.id = c.daily_offer_id and o.igra = p_spiel;
  end if;

  update public.spiele set
    name = btrim(p ->> 'name'), kurz = btrim(p ->> 'kurz'), sprache = p ->> 'sprache', zeitzone = p ->> 'zeitzone',
    einstieg = nullif(btrim(coalesce(p ->> 'einstieg', '')), ''),
    trasse = jsonb_build_object('min_km', (v_tr ->> 'min_km')::numeric, 'max_km', (v_tr ->> 'max_km')::numeric, 'min_luft', (v_tr ->> 'min_luft')::numeric),
    land = v_land, zielgruppe = v_zg, aktiv = v_aktiv, start = v_start
  where id = p_spiel
  returning * into neu;

  if p ? 'gruppen' and jsonb_typeof(p -> 'gruppen') = 'array' then
    delete from public.spiel_zielgruppen sz
     where sz.spiel = p_spiel and not (sz.zielgruppe in (select jsonb_array_elements_text(p -> 'gruppen')));
    insert into public.spiel_zielgruppen (spiel, zielgruppe)
    select p_spiel, g from jsonb_array_elements_text(p -> 'gruppen') g
     where g is distinct from v_zg and exists (select 1 from public.zielgruppen z where z.id = g)
    on conflict do nothing;
  end if;

  perform public.admin_protokoll_schreiben('spiel', null, p_spiel, jsonb_build_object('spiel', p_spiel,
    'alt', jsonb_build_object('name', alt.name, 'kurz', alt.kurz, 'sprache', alt.sprache, 'zeitzone', alt.zeitzone, 'einstieg', alt.einstieg, 'trasse', alt.trasse,
                              'land', alt.land, 'zielgruppe', alt.zielgruppe, 'aktiv', alt.aktiv, 'start', alt.start),
    'neu', jsonb_build_object('name', neu.name, 'kurz', neu.kurz, 'sprache', neu.sprache, 'zeitzone', neu.zeitzone, 'einstieg', neu.einstieg, 'trasse', neu.trasse,
                              'land', neu.land, 'zielgruppe', neu.zielgruppe, 'aktiv', neu.aktiv, 'start', neu.start, 'gruppen', p -> 'gruppen')));
  return public.admin_netz(p_spiel);
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_spieler(p_user uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  p public.profiles;
  v_email text;
  v_anonym boolean;
  v_summe integer;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into p from public.profiles where id = p_user;
  if not found then return null; end if;
  select u.email, u.is_anonymous into v_email, v_anonym from auth.users u where u.id = p_user;
  v_summe := public.fs_summe(p_user);

  return jsonb_build_object(
    'id', p.id,
    'name', public.anzeige_name(p.id),
    'spitzname', p.spitzname,
    'fahrgast_nr', p.fahrgast_nr,
    'email', v_email,
    'angemeldet', coalesce(not v_anonym and v_email is not null, false),
    'tester', public.ist_tester(p.id),
    'seit', p.created_at,
    'zuletzt_aktiv', (select max(a.datum) from public.aktiv_tag a where a.user_id = p.id),
    'aktive_tage', (select count(*) from public.aktiv_tag a where a.user_id = p.id and a.spiel = 'alle'),
    'heimat', jsonb_build_object('station', p.heimat_station, 'ort', p.heimat_ort, 'region', p.heimat_region),
    'ui_sprache', p.ui_sprache,
    'spiele', to_jsonb(p.spiele),
    'zeitzone', p.zeitzone,
    -- Stufe i Bahnpunkte (brojač punkte_stand)
    'bahnpunkte', v_summe,
    'guthaben', public.fs_guthaben(p_user),
    'stufe', public.fs_stufe(v_summe) - 'naechste',
    -- prava: sve što je upisano (Abo iz webhooka, proba, test), najnovije prvo
    'premium', public.recht(p_user, 'premium'),
    'rechte', coalesce((select jsonb_agg(jsonb_build_object('key', e.entitlement_key, 'status', e.status, 'quelle', e.source,
                                                           'von', e.starts_at, 'bis', e.ends_at) order by e.starts_at desc)
                          from public.entitlements e where e.user_id = p_user), '[]'::jsonb),
    -- Fahrscheine koje još vrijede
    'fahrscheine', (select jsonb_build_object(
                      'frei', coalesce(sum(f.rest) filter (where f.art = 'frei' and not f.gruppe), 0),
                      'abo', coalesce(sum(f.rest) filter (where f.art = 'abo' and not f.gruppe), 0),
                      'paket', coalesce(sum(f.rest) filter (where f.art = 'paket' and not f.gruppe), 0),
                      'gruppe', coalesce(sum(f.rest) filter (where f.gruppe), 0))
                      from public.fahrscheine f
                     where f.user_id = p_user and f.rest > 0 and (f.gueltig_bis is null or f.gueltig_bis > now())),
    -- vožnje: zbrojevi iz brojača Erfolga (sve lige zajedno), odgovori iz brojača Statistike
    'fahrten', (select jsonb_build_object('fahrten', st.werte -> 'fahrten', 'km', st.werte -> 'km', 'ziele', st.werte -> 'ziele',
                                          'raketen', st.werte -> 'raketen', 'geblitzt', st.werte -> 'geblitzt')
                  from public.fortschritt_stand st where st.user_id = p_user and st.spiel = 'global'),
    'antworten', (select jsonb_build_object('gesamt', coalesce(sum((w.werte ->> 'gesamt')::numeric), 0),
                                            'richtig', coalesce(sum((w.werte ->> 'richtig')::numeric), 0))
                    from public.spieler_wissen w where w.user_id = p_user),
    'letzte_fahrten', coalesce((select jsonb_agg(jsonb_build_object('datum', z.game_date, 'spiel', z.igra, 'von', z.origin, 'nach', z.destination,
                                                                   'km', z.km, 'proz', z.proz, 'radar', z.radar, 'ende', z.ende) order by z.ende desc nulls last)
                                  from (select o.game_date, o.igra, j.origin, j.destination,
                                               (j.hin_result ->> 'km')::numeric as km, (j.hin_result ->> 'proz')::numeric as proz,
                                               coalesce((j.hin_result ->> 'radar')::boolean, false) as radar, j.hin_completed_at as ende
                                          from public.journeys j
                                          join public.daily_offers o on o.id = j.daily_offer_id
                                         where j.owner_id = p_user and j.superseded_at is null
                                         order by j.hin_completed_at desc nulls last
                                         limit 10) z), '[]'::jsonb),
    'duell', (select jsonb_build_object('rating', dw.rating, 'duelle', dw.duelle, 'siege', dw.siege, 'remis', dw.remis, 'niederlagen', dw.niederlagen)
                from public.duell_wertung dw where dw.user_id = p_user),
    'ligen', coalesce((select jsonb_agg(jsonb_build_object('id', l.id, 'name', l.name, 'spiel', l.basis_spiel, 'besitzer', m.rolle = 'besitzer',
                                                          'mitglieder', (select count(*) from public.liga_mitglieder m2 where m2.liga_id = l.id),
                                                          'seit', m.beigetreten_at) order by l.name)
                         from public.liga_mitglieder m
                         join public.ligen l on l.id = m.liga_id and l.archiviert_at is null
                        where m.user_id = p_user), '[]'::jsonb),
    -- blokade među igračima (jednosmjerno): koliko ih je igrač blokirao i koliko je njih blokiralo njega
    'blockiert', jsonb_build_object(
       'von_ihm', (select count(*) from public.blockiert b where b.user_id = p_user),
       'von_anderen', (select count(*) from public.blockiert b where b.blockiert = p_user)));
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_spieler_export(p_user uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.profiles p where p.id = p_user) then raise exception 'admin:unbekannt'; end if;

  v := jsonb_build_object(
    'erstellt', now(),
    'profil', (select to_jsonb(p) from public.profiles p where p.id = p_user),
    'konto', (select jsonb_build_object('email', u.email, 'angelegt', u.created_at, 'letzte_anmeldung', u.last_sign_in_at, 'anonym', u.is_anonymous)
                from auth.users u where u.id = p_user),
    'fahrten', coalesce((select jsonb_agg(jsonb_build_object('datum', o.game_date, 'spiel', o.igra, 'von', j.origin, 'nach', j.destination,
                                                            'begonnen', j.hin_started_at, 'beendet', j.hin_completed_at, 'ergebnis', j.hin_result)
                                          order by o.game_date, o.igra)
                           from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
                          where j.owner_id = p_user), '[]'::jsonb),
    'antworten', coalesce((select jsonb_agg(to_jsonb(a) order by a.journey_id, a.direction, a.position)
                             from public.journey_answers a join public.journeys j on j.id = a.journey_id
                            where j.owner_id = p_user), '[]'::jsonb),
    'bahnpunkte', coalesce((select jsonb_agg(jsonb_build_object('spiel', b.spiel, 'quelle', b.quelle, 'punkte', b.punkte, 'am', b.am) order by b.am)
                              from public.punkte_buchungen b where b.user_id = p_user), '[]'::jsonb),
    'erfolge', coalesce((select jsonb_agg(to_jsonb(e) - 'user_id' order by e.am)
                           from public.erfolg_stufen_erreicht e where e.user_id = p_user), '[]'::jsonb),
    'statistik', coalesce((select jsonb_agg(jsonb_build_object('spiel', w.spiel, 'werte', w.werte, 'listen', w.listen))
                             from public.spieler_wissen w where w.user_id = p_user), '[]'::jsonb),
    'rechte', coalesce((select jsonb_agg(to_jsonb(r) - 'user_id' order by r.created_at)
                          from public.entitlements r where r.user_id = p_user), '[]'::jsonb),
    'fahrscheine', coalesce((select jsonb_agg(to_jsonb(f) - 'user_id' order by f.erstellt)
                               from public.fahrscheine f where f.user_id = p_user), '[]'::jsonb),
    'freundesligen', coalesce((select jsonb_agg(jsonb_build_object('liga', l.name, 'rolle', m.rolle, 'beigetreten', m.beigetreten_at) order by m.beigetreten_at)
                                 from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id
                                where m.user_id = p_user), '[]'::jsonb),
    'duelle', coalesce((select jsonb_agg(jsonb_build_object('art', d.art, 'status', d.status, 'erstellt', d.erstellt, 'beendet', d.beendet,
                                                           'punkte_ich', case when d.spieler_a = p_user then d.punkte_a else d.punkte_b end,
                                                           'punkte_gegner', case when d.spieler_a = p_user then d.punkte_b else d.punkte_a end)
                                         order by d.erstellt)
                          from public.duelle d where d.spieler_a = p_user or d.spieler_b = p_user), '[]'::jsonb),
    'duell_wertung', (select to_jsonb(dw) - 'user_id' from public.duell_wertung dw where dw.user_id = p_user),
    'sperre', (select to_jsonb(s) - 'user_id' - 'admin_id' from public.spieler_sperre s where s.user_id = p_user));

  perform public.admin_protokoll_schreiben('export', p_user, public.anzeige_name(p_user), '{}'::jsonb);
  return v;
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_statistik_spiele()
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (select coalesce(jsonb_agg(jsonb_build_object('spiel', x.igra, 'name', coalesce(sp.name, x.igra))
                                    order by coalesce(sp.reihenfolge, 999), x.igra), '[]'::jsonb)
            from (select distinct o.igra from public.daily_offers o) x
            left join public.spiele sp on sp.id = x.igra
           where public.admin_spiel_erlaubt(x.igra));
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_tage_loeschen(p_spiel text, p_ab date, p_bis date, p_bestaetigung text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_fahrten int;
  v_tage int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  if p_ab is null or p_bis is null or p_bis < p_ab or p_bis - p_ab > 400 then raise exception 'admin:zeitraum'; end if;
  if btrim(coalesce(p_bestaetigung, '')) <> p_ab::text then raise exception 'admin:bestaetigung_datum'; end if;

  -- vožnje (odgovori, događaji, prijave i oznake idu s njima – on delete cascade), zatim dani (statistike dana idu s njima)
  with weg as (
    delete from public.journeys j using public.daily_offers o
     where j.daily_offer_id = o.id and o.igra = p_spiel and o.game_date between p_ab and p_bis
    returning j.id)
  select count(*) into v_fahrten from weg;
  with weg as (
    delete from public.daily_offers o where o.igra = p_spiel and o.game_date between p_ab and p_bis returning o.id)
  select count(*) into v_tage from weg;

  perform public.admin_protokoll_schreiben('tage_geloescht', null, p_spiel,
    jsonb_build_object('ab', p_ab, 'bis', p_bis, 'tage', v_tage, 'fahrten', v_fahrten));
  return jsonb_build_object('tage', v_tage, 'fahrten', v_fahrten);
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_tage_loeschen_info(p_spiel text, p_ab date, p_bis date)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  if p_ab is null or p_bis is null or p_bis < p_ab or p_bis - p_ab > 400 then raise exception 'admin:zeitraum'; end if;
  return (
    select jsonb_build_object(
             'tage', count(distinct o.id),
             'fahrten', count(j.id),
             'spieler', count(distinct j.owner_id),
             'bestaetigung', p_ab::text)
      from public.daily_offers o
      left join public.journeys j on j.daily_offer_id = o.id
     where o.igra = p_spiel and o.game_date between p_ab and p_bis);
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_trassen_liste(p_spiel text, p_ab date, p_tage integer DEFAULT 30)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  if p_ab is null or p_tage is null or p_tage < 1 or p_tage > 100 then raise exception 'admin:zeitraum'; end if;
  return jsonb_build_object(
    'karta', (select jsonb_build_object('spiel', s.id, 'name', s.name, 'land', s.land,
                                        'orte', (select count(*) from public.netz_orte n where n.spiel = s.id and n.aktiv))
                from public.spiele s where s.id = p_spiel),
    'tage', coalesce((
      select jsonb_agg(jsonb_build_object(
               'tag', t.tag, 'datum', t.datum, 'von', t.von, 'ziel', t.ziel,
               'ids', coalesce(t.trasse -> 'ids', '[]'::jsonb), 'km', (t.trasse ->> 'km')::numeric,
               'tag_da', o.id is not null,
               'fahrten', (select count(*) from public.journeys j where j.daily_offer_id = o.id))
             order by t.datum)
        from public.tag_trassen t
        left join public.daily_offers o on o.igra = t.spiel and o.game_date = t.datum
       where t.spiel = p_spiel and t.datum between p_ab and p_ab + p_tage - 1), '[]'::jsonb));
end;
$function$;

CREATE OR REPLACE FUNCTION public.antwort_zaehler_fahrt(p_journey uuid)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_l text;
begin
  select public.fahrt_sprache(j.sprache, o.igra) into v_l
    from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
   where j.id = p_journey;

  insert into public.frage_zaehler as z (daily_offer_id, direction, question_id, n_total, treffer, pos)
  select j.daily_offer_id, a.direction, a.question_id, count(*)::integer, count(a.canonical)::integer, min(a.position)::smallint
    from public.journey_answers a
    join public.journeys j on j.id = a.journey_id
   where a.journey_id = p_journey and a.direction = 'hin' and j.superseded_at is null
   group by j.daily_offer_id, a.direction, a.question_id
   order by a.question_id
  on conflict (daily_offer_id, direction, question_id) do update set
    n_total = z.n_total + excluded.n_total,
    treffer = z.treffer + excluded.treffer,
    pos = least(z.pos, excluded.pos); -- 45-K6a

  -- 68-01: nazivnik po jeziku
  insert into public.frage_zaehler_sprache as z (daily_offer_id, direction, question_id, sprache, n_total)
  select j.daily_offer_id, a.direction, a.question_id, v_l, count(*)::integer
    from public.journey_answers a
    join public.journeys j on j.id = a.journey_id
   where a.journey_id = p_journey and a.direction = 'hin' and j.superseded_at is null
   group by j.daily_offer_id, a.direction, a.question_id
   order by a.question_id
  on conflict (daily_offer_id, direction, question_id, sprache) do update set
    n_total = z.n_total + excluded.n_total;

  insert into public.answer_daily_stats as s (daily_offer_id, direction, question_id, canonical, sprache, antwort_kod, n, n_total, share, seltenheit, final)
  select j.daily_offer_id, a.direction, a.question_id, a.canonical, v_l, a.antwort_kod, 1, z.n_total,   -- 63-03e: šifra iz odgovora vožnje
         least(1, round(1::numeric / greatest(z.n_total, 1), 5)), null,
         coalesce((select ds.final from public.daily_summary ds where ds.daily_offer_id = j.daily_offer_id), false)
    from public.journey_answers a
    join public.journeys j on j.id = a.journey_id
    join public.frage_zaehler_sprache z
      on z.daily_offer_id = j.daily_offer_id and z.direction = a.direction and z.question_id = a.question_id and z.sprache = v_l
   where a.journey_id = p_journey and a.direction = 'hin' and a.canonical is not null and j.superseded_at is null
   order by a.question_id, a.canonical
  on conflict (daily_offer_id, direction, question_id, canonical, sprache) do update set
    n = s.n + 1,
    n_total = excluded.n_total,
    share = least(1, round((s.n + 1)::numeric / greatest(excluded.n_total, 1), 5)),
    computed_at = now();
end;
$function$;

CREATE OR REPLACE FUNCTION public.apply_recalc(p_job bigint, p jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_job public.recalc_jobs;
  v_j public.journeys;
  v_changed boolean := coalesce((p ->> 'changed')::boolean, true);
  v_aend jsonb;
  v_final boolean;
  v_l text;
begin
  select * into v_job from public.recalc_jobs where id = p_job for update;
  if not found then raise exception 'Job % fehlt', p_job; end if;

  select * into v_j from public.journeys where id = v_job.journey_id for update;
  if not found then
    update public.recalc_jobs set status = 'skipped', done_at = now(), error = 'Fahrt fehlt' where id = p_job;
    return jsonb_build_object('status', 'skipped');
  end if;
  -- 68-01: statistika po jeziku vožnje
  v_l := public.fahrt_sprache(v_j.sprache, (select o.igra from public.daily_offers o where o.id = v_j.daily_offer_id));

  if v_changed then
    -- 45-P1: što se mijenja u odgovorima (prije upisa); 45-K5a: za svaki dan (brojači vrijede i za današnji)
    v_final := exists (select 1 from public.daily_summary ds where ds.daily_offer_id = v_j.daily_offer_id and ds.final);
    select jsonb_agg(jsonb_build_object('direction', ja.direction, 'q_alt', ja.question_id, 'alt', ja.canonical,
                                        'q_neu', a.question_id, 'neu', a.canonical))
      into v_aend
      from public.journey_answers ja
      join jsonb_to_recordset(p -> 'answers') as a(direction public.direction, position smallint, question_id text, canonical text)
        on a.direction = ja.direction and a.position = ja.position
     where ja.journey_id = v_j.id
       and (ja.canonical is distinct from a.canonical or ja.question_id is distinct from a.question_id);

    update public.journeys set
      hin_result = p -> 'hin_result',
      rueck_result = case when v_j.rueck_result is null then null else nullif(p -> 'rueck_result', 'null'::jsonb) end,
      calc_version = (p ->> 'calc_version')::integer,
      recalculated_at = now(),
      recalc_count = v_j.recalc_count + 1
    where id = v_j.id;

    update public.journey_answers ja set
      antwort_kod = a.antwort_kod,   -- 63-03e: šifra odgovora iz preračuna servera
      question_id = a.question_id,
      canonical = a.canonical,
      answer_index = a.answer_index,
      recognition = a.recognition,
      vehicle = a.vehicle,
      km = coalesce(a.km, 0)
    from jsonb_to_recordset(p -> 'answers') as a(
      direction public.direction, position smallint, question_id text, canonical text, antwort_kod text,
      answer_index integer, recognition text, vehicle text, km numeric)
    where ja.journey_id = v_j.id
      and ja.direction = a.direction
      and ja.position = a.position;

    -- 45-K2: histogram dana – stari rezultat van, novi unutra (greška ovdje ne smije zaustaviti preračun)
    begin
      perform public.fahrt_hist_aendern(v_j.daily_offer_id, 'hin', v_j.hin_result, -1);
      perform public.fahrt_hist_aendern(v_j.daily_offer_id, 'hin', p -> 'hin_result', 1);
    exception when others then
      raise warning 'apply_recalc: fahrt_histogramm – %', sqlerrm;
    end;

    insert into public.journey_events (journey_id, owner_id, event, data)
    values (v_j.id, v_j.owner_id, 'recalculated',
            jsonb_build_object('job', p_job, 'reason', v_job.reason, 'alt', p -> 'alt', 'neu', p -> 'neu'));

    -- 45-P1: brojač (greška ovdje nikad ne smije zaustaviti preračun vožnje)
    if v_aend is not null then
      -- 45-K5a: brojač po pitanju (pogodak ±1; ako se promijenilo pitanje, i vožnje ±1); 68-01: isto po jeziku
      begin
        insert into public.frage_zaehler as z (daily_offer_id, direction, question_id, n_total, treffer)
        select v_j.daily_offer_id, d.direction, d.q, sum(d.dn)::integer, sum(d.dt)::integer
          from (
            select x.direction, x.q_alt as q,
                   case when x.q_alt is distinct from x.q_neu then -1 else 0 end as dn,
                   case when x.alt is not null then -1 else 0 end as dt
              from jsonb_to_recordset(v_aend) as x(direction public.direction, q_alt text, alt text, q_neu text, neu text)
            union all
            select x.direction, x.q_neu,
                   case when x.q_alt is distinct from x.q_neu then 1 else 0 end,
                   case when x.neu is not null then 1 else 0 end
              from jsonb_to_recordset(v_aend) as x(direction public.direction, q_alt text, alt text, q_neu text, neu text)
          ) d
         where d.q is not null
         group by d.direction, d.q
        having sum(d.dn) <> 0 or sum(d.dt) <> 0
         order by d.q
        on conflict (daily_offer_id, direction, question_id) do update set
          n_total = greatest(0, z.n_total + excluded.n_total),
          treffer = greatest(0, z.treffer + excluded.treffer);

        insert into public.frage_zaehler_sprache as z (daily_offer_id, direction, question_id, sprache, n_total)
        select v_j.daily_offer_id, d.direction, d.q, v_l, sum(d.dn)::integer
          from (
            select x.direction, x.q_alt as q, -1 as dn
              from jsonb_to_recordset(v_aend) as x(direction public.direction, q_alt text, q_neu text)
             where x.q_alt is distinct from x.q_neu
            union all
            select x.direction, x.q_neu, 1
              from jsonb_to_recordset(v_aend) as x(direction public.direction, q_alt text, q_neu text)
             where x.q_alt is distinct from x.q_neu
          ) d
         where d.q is not null
         group by d.direction, d.q
        having sum(d.dn) <> 0
         order by d.q
        on conflict (daily_offer_id, direction, question_id, sprache) do update set
          n_total = greatest(0, z.n_total + excluded.n_total);
      exception when others then
        raise warning 'apply_recalc: frage_zaehler – %', sqlerrm;
      end;
      begin
        update public.answer_daily_stats s set
          n = s.n - 1,
          share = round((s.n - 1)::numeric / greatest(s.n_total, 1), 5),
          computed_at = now()
        from jsonb_to_recordset(v_aend) as x(direction public.direction, q_alt text, alt text)
        where s.daily_offer_id = v_j.daily_offer_id and s.direction = x.direction
          and s.question_id = x.q_alt and s.canonical = x.alt and s.sprache = v_l and s.n > 0;

        insert into public.answer_daily_stats as s (daily_offer_id, direction, question_id, canonical, sprache, n, n_total, share, seltenheit, final)
        select v_j.daily_offer_id, x.direction, x.q_neu, x.neu, v_l, count(*)::integer, t.n_total,
               least(1, round(count(*)::numeric / greatest(t.n_total, 1), 5)), null, v_final
          from jsonb_to_recordset(v_aend) as x(direction public.direction, q_neu text, neu text)
          cross join lateral (
            select coalesce(
                     (select z.n_total from public.frage_zaehler_sprache z
                       where z.daily_offer_id = v_j.daily_offer_id and z.direction = x.direction and z.question_id = x.q_neu and z.sprache = v_l),
                     (select max(s2.n_total) from public.answer_daily_stats s2
                       where s2.daily_offer_id = v_j.daily_offer_id and s2.direction = x.direction and s2.question_id = x.q_neu and s2.sprache = v_l),
                     1)::integer as n_total
          ) t
         where x.neu is not null
         group by x.direction, x.q_neu, x.neu, t.n_total
        on conflict (daily_offer_id, direction, question_id, canonical, sprache) do update set
          n = s.n + excluded.n,
          share = least(1, round((s.n + excluded.n)::numeric / greatest(s.n_total, 1), 5)),
          computed_at = now();
      exception when others then
        raise warning 'apply_recalc: Zähler answer_daily_stats – %', sqlerrm;
      end;
    end if;
  end if;

  -- ostali poslovi iste vožnje su time riješeni (preračun uvijek uzima sve trenutne odluke)
  update public.recalc_jobs set status = 'done', done_at = now(), error = null
   where journey_id = v_j.id and (id = p_job or status = 'queued');

  return jsonb_build_object('status', 'done', 'changed', v_changed);
end;
$function$;

CREATE OR REPLACE FUNCTION public.bahnhof_liste(p_spiel text DEFAULT 'de'::text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select jsonb_build_object(
    'stationen', coalesce((
      select jsonb_object_agg(x.s, jsonb_build_object('trokut', x.n, 'zuletzt', x.z))
        from (select unnest(o.stations) as s, count(*) as n, max(o.game_date) as z
                from public.daily_offers o
               where o.igra = p_spiel and o.status = 'published' and public.reisen_offen(o.game_date, p_spiel)
               group by 1) x), '{}'::jsonb),
    'heute', coalesce((
      -- 73-04b: danas samo polazište (cilj je skriven do kraja vožnje)
      select to_jsonb(o.stations[1:1]) from public.daily_offers o
       where o.igra = p_spiel and o.status = 'published' and o.game_date = public.game_today(p_spiel)), '[]'::jsonb),
    'stand', now()
  )
$function$;

CREATE OR REPLACE FUNCTION public.bahnhof_seite(p_id text, p_spiel text DEFAULT 'de'::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_min integer := (public.reisen_konst() ->> 'min_tag')::int;
  v_tage jsonb;
  v_heute boolean;
  v_stat jsonb;
  v_befahren boolean;
  v_heimat bigint;
  v_fragen jsonb := '[]'::jsonb;
  r record;
begin
  if p_id is null or p_id !~ '^[a-z0-9_]{2,40}$' then return null; end if;

  -- dani u trokutu (samo zatvoreni) + Sprint 16: polasci / dolasci toga dana
  select coalesce(jsonb_agg(jsonb_build_object(
           'datum', o.game_date, 'tag', o.day_no, 'stationen', to_jsonb(o.stations),
           -- 45-K6c: iz brojača po danu i kolodvoru (bahnhof_tag, K6b)
           'start', public.reisen_zelle(coalesce((select b.start from public.bahnhof_tag b
                                                   where b.daily_offer_id = o.id and b.station = p_id), 0)::bigint),
           'ziel', public.reisen_zelle(coalesce((select b.ziel from public.bahnhof_tag b
                                                  where b.daily_offer_id = o.id and b.station = p_id), 0)::bigint))
                            order by o.game_date desc), '[]'::jsonb)
    into v_tage
    from public.daily_offers o
   where o.igra = p_spiel and o.status = 'published' and p_id = any (o.stations) and public.reisen_offen(o.game_date, p_spiel);

  select exists (select 1 from public.daily_offers o
                  where o.igra = p_spiel and o.status = 'published' and o.game_date = public.game_today(p_spiel)
                    and p_id = o.stations[1])  -- 73-04b: danas samo polazište (cilj je skriven do kraja vožnje)
    into v_heute;

  -- službene vožnje zatvorenih dana
  -- 45-K6c: zbroj brojača zatvorenih dana (jedan redak po danu u kojem je kolodvor dotaknut) – vožnje se ne čitaju
  select jsonb_build_object(
           'start', public.reisen_zelle(coalesce(sum(b.start), 0)::bigint),
           'ziel', public.reisen_zelle(coalesce(sum(b.ziel), 0)::bigint),
           'durch', public.reisen_zelle(coalesce(sum(b.durch), 0)::bigint),
           'endstation', public.reisen_zelle(coalesce(sum(b.endstation), 0)::bigint)),
         -- Sprint 16 (O6): je li ijedna službena vožnja krenula, stigla, prošla ili stala ovdje (redak u brojaču postoji)
         count(*) > 0
    into v_stat, v_befahren
    from public.bahnhof_tag b
    join public.daily_offers o on o.id = b.daily_offer_id
   where b.station = p_id and o.igra = p_spiel and public.reisen_offen(o.game_date, p_spiel);

  select count(*) into v_heimat from public.profiles where heimat_station = p_id;

  -- lokalna pitanja ove stanice koja su se već pojavila (zadnjih 30 dana s takvim pitanjem)
  for r in
    select distinct o.id, o.game_date, public.reisen_fahrten(o.id) >= v_min as ok,
           o.public_day -> 'routenfrage' -> 'je_ort' -> p_id as codes
      from public.daily_offers o
     where o.igra = p_spiel and o.status = 'published' and public.reisen_offen(o.game_date, p_spiel)
       -- 45-K6c: pitanje se taj dan pojavilo = ima redak u brojaču pitanja (frage_zaehler, K5a) – odgovori se ne čitaju
       and exists (
         select 1 from public.frage_zaehler z
          where z.daily_offer_id = o.id and z.n_total > 0
            and z.question_id in (
              select lower(replace(x, '-', '_'))
                from jsonb_array_elements_text(coalesce(o.public_day -> 'routenfrage' -> 'je_ort' -> p_id, '[]'::jsonb)) x))
     order by o.game_date desc
     limit 30
  loop
    v_fragen := v_fragen || (
      select coalesce(jsonb_agg(f || jsonb_build_object('datum', r.game_date)), '[]'::jsonb)
        from jsonb_array_elements(public.reisen_fragen(r.id, r.ok)) f
       where (f ->> 'lokal')::boolean
         and f ->> 'id' in (select lower(replace(x, '-', '_')) from jsonb_array_elements_text(coalesce(r.codes, '[]'::jsonb)) x));
  end loop;

  return jsonb_build_object(
    'id', p_id,
    'heute', v_heute,
    'tage', v_tage,
    'trokut', jsonb_array_length(v_tage),
    'statistik', v_stat,
    'befahren', coalesce(v_befahren, false),
    'heimat', public.reisen_zelle(v_heimat),
    'fragen', v_fragen,
    'index', jsonb_array_length(v_tage) > 0,
    'stand', now(),
    'konst', public.reisen_konst()
  );
end;
$function$;

CREATE OR REPLACE FUNCTION public.fahrt_punkte(p_spiel text, p_datum date)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  with ich as (select (select auth.uid()) as id),
       j as (select j.id, j.hin_completed_at from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id, ich
              where j.owner_id = ich.id and j.superseded_at is null and o.igra = p_spiel and o.game_date = p_datum)
  select jsonb_build_object(
    'punkte', coalesce((select sum(b.punkte) from public.punkte_buchungen b, ich, j
                         where b.user_id = ich.id and b.spiel = p_spiel
                           and (b.ref = j.id::text or b.ref like j.id::text || ':%' or b.ref = p_spiel || ':' || p_datum)), 0),
    'posten', coalesce((select jsonb_agg(jsonb_build_object('quelle', b.quelle, 'punkte', b.punkte))
                          from public.punkte_buchungen b, ich, j
                         where b.user_id = ich.id and b.spiel = p_spiel
                           and (b.ref = j.id::text or b.ref like j.id::text || ':%' or b.ref = p_spiel || ':' || p_datum)), '[]'::jsonb),
    'neue_erfolge', coalesce((select jsonb_agg(jsonb_build_object('id', f.id, 'ikona', coalesce(nullif(f.ikona, ''), f.id), 'gruppe', f.gruppe,
                                                                  'name', public.erfolg_text(f.id, public.ui_sprache_von((select auth.uid())), 'name'), 'teil', f.sammlung is not null,
                                                                  'stufe', case when f.sammlung is null then x.stufe end, 'punkte', coalesce(f.punkte[x.stufe], 0))
                                               order by f.reihenfolge, x.stufe)
                                from public.erfolg_stufen_erreicht x join public.erfolg_familien f on f.id = x.familie, ich, j
                               where x.user_id = ich.id and x.spiel in (p_spiel, 'global')
                                 and x.am >= j.hin_completed_at - interval '2 minutes'
                                 and x.am <= j.hin_completed_at + interval '10 minutes'), '[]'::jsonb),
    'summe', public.fs_summe((select id from ich)),
    'stufe', public.fs_stufe(public.fs_summe((select id from ich))));
$function$;

CREATE OR REPLACE FUNCTION public.fortschritt_berechnen(p_user uuid)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  pk jsonb := (select punkte from public.fortschritt_konfig where id = 1);
  v_heute date := public.game_today();
  v_heimat text;
  r record;
  w jsonb;
  v_min integer;
  v_ligen integer;
  v_gmin integer;
  v_gmax integer;
begin
  if p_user is null or not exists (select 1 from public.profiles where id = p_user) then return; end if;
  if pk is null then return; end if;
  v_min := coalesce((pk->>'min_fahrten_tag')::int, 10);
  v_gmin := coalesce((pk->>'gruppe_min_fertig')::int, 3);
  v_gmax := coalesce((pk->>'gruppe_max_tag')::int, 3);
  v_ligen := greatest((select count(*) from public.spiele where aktiv)::int, 2);
  select heimat_station into v_heimat from public.profiles where id = p_user;

  -- 1) službene vožnje igrača (sve lige)
  create temp table if not exists _fs_j (
    id uuid, spiel text, offer bigint, datum date, origin text, destination text, stations text[], radar boolean,
    km numeric, proz numeric, roh numeric, station text, ids jsonb, start_ts timestamptz, ende_ts timestamptz,
    raketen integer, perfekt boolean) on commit drop;
  truncate _fs_j;
  insert into _fs_j
  select j.id, o.igra, o.id, o.game_date, j.origin, j.destination, o.stations,
         coalesce((j.hin_result->>'radar')::boolean, false),
         coalesce((j.hin_result->>'km')::numeric, 0), coalesce((j.hin_result->>'proz')::numeric, 0),
         coalesce((j.hin_result->>'roh')::numeric, 0), j.hin_result->>'station',
         case when jsonb_typeof(j.hin_result->'ids') = 'array' then j.hin_result->'ids' else '[]'::jsonb end,
         coalesce(j.hin_started_at, j.hin_completed_at), j.hin_completed_at,
         -- 45-K7a: trajna obilježja vožnje (fahrt_merkmale); odgovori samo ako retka nema (detalji se nakon 15 dana brišu)
         coalesce((select m.raketen::int from public.fahrt_merkmale m where m.journey_id = j.id),
                  (select count(*) from public.journey_answers a where a.journey_id = j.id and a.direction = 'hin' and a.vehicle = 'rakete')::int),
         coalesce((select m.perfekt from public.fahrt_merkmale m where m.journey_id = j.id),
                  (select count(*) >= 6 and count(*) = count(a.answer_index) from public.journey_answers a
                    where a.journey_id = j.id and a.direction = 'hin'))
    from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
   where j.owner_id = p_user and j.superseded_at is null;

  -- priznati predloženi odgovori
  create temp table if not exists _fs_aa (journey uuid, spiel text, pos integer, am timestamptz) on commit drop;
  truncate _fs_aa;
  insert into _fs_aa
  select j.id, j.spiel, a.position, j.ende_ts
    from _fs_j j join public.journey_answers a on a.journey_id = j.id
   where a.candidate_no is not null and not a.candidate_auto
     and exists (select 1 from public.answer_entries e join public.answer_reviews rv on rv.id = e.review_id
                  where e.journey_id = a.journey_id and e.direction = a.direction and e.position = a.position
                    and e.attempt_no = a.candidate_no and rv.status in ('heute', 'dauerhaft', 'alias'));

  -- 2) duel, grupni izazov, dnevne pobjede u Freundeslizi
  create temp table if not exists _fs_d (id uuid, beendet timestamptz, sieg boolean, remis boolean, ich integer, gegner integer, elo integer) on commit drop;
  truncate _fs_d;
  insert into _fs_d
  select d.id, d.beendet,
         (d.ergebnis = 'a' and d.spieler_a = p_user) or (d.ergebnis = 'b' and d.spieler_b = p_user),
         d.ergebnis = 'remis',
         case when d.spieler_a = p_user then d.punkte_a else d.punkte_b end,
         case when d.spieler_a = p_user then d.punkte_b else d.punkte_a end,
         case when d.spieler_a = p_user then d.elo_a_nachher else d.elo_b_nachher end
    from public.duelle d
   where d.status = 'beendet' and (d.spieler_a = p_user or d.spieler_b = p_user);

  create temp table if not exists _fs_g (id uuid, fertig timestamptz, gespielt boolean, sieg boolean, fertig_n integer, voll boolean, herausf boolean) on commit drop;
  truncate _fs_g;
  insert into _fs_g
  select g.id, t.fertig_um, t.status = 'fertig',
         t.status = 'fertig' and g.status in ('beendet', 'abgelaufen')
           and not exists (select 1 from public.gruppen_teilnehmer o
                            where o.gruppe_id = g.id and o.user_id <> p_user and o.status = 'fertig'
                              and (o.punkte > t.punkte or (o.punkte = t.punkte and o.zeit_ms < t.zeit_ms))),
         (select count(*) from public.gruppen_teilnehmer o where o.gruppe_id = g.id and o.status = 'fertig')::int,
         t.status = 'fertig'
           and (select count(*) from public.gruppen_antworten a where a.gruppe_id = g.id and a.user_id = p_user and a.richtig) >= cardinality(g.fragen),
         t.rolle = 'herausforderer'
    from public.gruppen_duelle g join public.gruppen_teilnehmer t on t.gruppe_id = g.id and t.user_id = p_user;

  create temp table if not exists _fs_ts (liga_id uuid, datum date) on commit drop;
  truncate _fs_ts;
  insert into _fs_ts
  with meine as (select m.liga_id from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id and l.archiviert_at is null
                  where m.user_id = p_user),
       f as (select ml.liga_id, j.daily_offer_id as offer, o.game_date as datum, j.owner_id,
                    coalesce((j.hin_result->>'radar')::boolean, false) as radar, coalesce((j.hin_result->>'proz')::numeric, 0) as proz
               from meine ml
               join public.liga_mitglieder m on m.liga_id = ml.liga_id
               join public.journeys j on j.owner_id = m.user_id and j.superseded_at is null
               join public.daily_offers o on o.id = j.daily_offer_id and o.igra = public.liga_spiel(ml.liga_id) and o.game_date < v_heute),
       t as (select liga_id, offer, count(*) as n, max(proz) filter (where not radar) as mx from f group by 1, 2)
  select f.liga_id, f.datum from f join t on t.liga_id = f.liga_id and t.offer = f.offer
   where f.owner_id = p_user and not f.radar and t.n >= 3 and f.proz = t.mx and f.proz > 0;

  -- 3) metrike – zajedno za sve lige ('global')
  w := (select jsonb_build_object(
          'fahrten', count(*) filter (where not radar),
          'ziele', count(*) filter (where not radar and station = destination),
          'km', round(coalesce(sum(km) filter (where not radar), 0)),
          'raketen', coalesce(sum(raketen) filter (where not radar), 0),
          'perfekt', count(*) filter (where not radar and perfekt),
          'geblitzt', count(*) filter (where radar),
          'mitternacht', count(*) filter (where (start_ts at time zone public.spiel_zone(spiel))::time >= time '23:55'
                                             or (start_ts at time zone public.spiel_zone(spiel))::time < time '00:05'),
          'fruehaufsteher', count(*) filter (where not radar and (ende_ts at time zone public.spiel_zone(spiel))::time >= time '04:00'
                                                and (ende_ts at time zone public.spiel_zone(spiel))::time < time '06:00'),
          'punktlandung', count(*) filter (where not radar and station = destination and roh > 0 and roh <= km * 1.005),
          'knapp_daneben', count(*) filter (where not radar and station is distinct from destination and proz >= 95),
          'doppelrakete', count(*) filter (where not radar and raketen >= 2),
          'heimspiel', count(*) filter (where v_heimat is not null and origin = v_heimat),
          'feiertag', count(*) filter (where to_char(datum, 'MM-DD') in ('12-24', '12-25', '12-26', '01-01')),
          'antworten_anerkannt', (select count(*) from _fs_aa),
          'serie_max', (select coalesce(max(n), 0) from (
                          select count(*) n from (
                            select datum - (row_number() over (order by datum))::int as g
                              from (select distinct datum from _fs_j x where not x.radar) d) y
                           group by g) z),
          'grosser_tag', (select count(*) from (select datum from _fs_j x where not x.radar group by datum
                                                  having count(distinct spiel) >= v_ligen) z),
          'regio_ligen', (select count(distinct x.spiel) from _fs_j x join public.spiele s on s.id = x.spiel and s.art = 'regio'
                           where not x.radar))
        from _fs_j);

  -- zatvoreni dani s dovoljno vožnji: Rarität, Einsamer Wolf, Tagesbester
  w := w || (
    with tage as (select x.offer, x.id, x.proz from _fs_j x
                   where x.datum < v_heute and not x.radar
                     and (select count(*) from public.journeys q where q.daily_offer_id = x.offer and q.superseded_at is null) >= v_min),
         cnt as (select q.daily_offer_id as offer, a.question_id, a.answer_index, count(distinct q.owner_id) as n
                   from public.journey_answers a join public.journeys q on q.id = a.journey_id
                  where q.daily_offer_id in (select offer from tage) and q.superseded_at is null
                    and a.direction = 'hin' and a.answer_index is not null
                  group by 1, 2, 3),
         mine as (select t.offer, a.question_id, a.answer_index from tage t
                    join public.journey_answers a on a.journey_id = t.id and a.direction = 'hin' and a.answer_index is not null),
         m as (select mine.offer, c.n, (select min(c2.n) from cnt c2 where c2.offer = mine.offer) as mn
                 from mine join cnt c on c.offer = mine.offer and c.question_id = mine.question_id and c.answer_index = mine.answer_index)
    select jsonb_build_object(
      'einsamer_wolf', count(distinct m.offer) filter (where m.n = 1),
      'seltenste', count(distinct m.offer) filter (where m.n = m.mn),
      'tagesbester', (select count(*) from tage t
                       where t.proz > 0
                         and t.proz >= (select max(coalesce((q.hin_result->>'proz')::numeric, 0)) from public.journeys q
                                         where q.daily_offer_id = t.offer and q.superseded_at is null
                                           and not coalesce((q.hin_result->>'radar')::boolean, false))))
      from m);

  w := w || jsonb_build_object(
    'duelle', (select count(*) from _fs_d),
    'duell_siege', (select count(*) from _fs_d where sieg),
    'duell_remis', (select count(*) from _fs_d where remis),
    'duell_perfekt', (select count(*) from _fs_d where ich >= 15),
    'duell_serie_max', (select coalesce(max(n), 0) from (
                          select count(*) n from (
                            select sieg, sum(case when sieg then 0 else 1 end) over (order by beendet, id) as g from _fs_d) x
                           where sieg group by g) y),
    'duell_elo_max', (select coalesce(max(elo), 0) from _fs_d),
    'aufholjagd', (select count(*) from _fs_d d where d.sieg
                     and (select count(*) from public.duell_antworten a where a.duell_id = d.id and a.user_id = p_user and a.runde <= 3 and a.richtig)
                       < (select count(*) from public.duell_antworten a where a.duell_id = d.id and a.user_id <> p_user and a.runde <= 3 and a.richtig)),
    'gruppen_gestartet', (select count(*) from _fs_g where herausf),
    'gruppensiege', (select count(*) from _fs_g where sieg and fertig_n >= v_gmin),
    'volle_zehn', (select count(*) from _fs_g where voll),
    'ligen', (select count(*) from public.liga_mitglieder m join public.ligen l on l.id = m.liga_id and l.archiviert_at is null where m.user_id = p_user),
    'ligen_gegruendet', (select count(*) from public.ligen l where l.besitzer = p_user and l.archiviert_at is null),
    'mitspieler', (select count(distinct m2.user_id) from public.liga_mitglieder m1
                     join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id and m2.user_id <> p_user
                     join public.ligen l on l.id = m1.liga_id and l.archiviert_at is null
                    where m1.user_id = p_user),
    'liga_tagessiege', (select count(*) from _fs_ts),
    'werber', 0,
    'fruehzug', (select count(*) from public.fahrscheine where user_id = p_user and grund = 'fahrten' and fenster = 'fruehzug'),
    'pendlerzug', (select count(*) from public.fahrscheine where user_id = p_user and grund = 'fahrten' and fenster = 'pendlerzug'),
    'duell_fenster', (select count(*) from public.fahrscheine where user_id = p_user and grund = 'fenster'),
    'fenster', (select count(*) from public.fahrscheine where user_id = p_user and fenster is not null
                  and ((grund = 'fahrten' and fenster in ('fruehzug', 'pendlerzug')) or grund = 'fenster')));
  -- 45-K7a: brojke koje se računaju iz detalja odgovora (vlastitih i tuđih) nakon brisanja detalja više se ne mogu ponoviti –
  -- osvojeno ostaje: vrijedi veća od stare i nove vrijednosti
  w := w || coalesce((select jsonb_object_agg(k.k, greatest((w->>k.k)::numeric, (st.werte->>k.k)::numeric))
                        from public.fortschritt_stand st
                       cross join unnest(array['antworten_anerkannt', 'einsamer_wolf', 'seltenste', 'tagesbester']) k(k)
                       where st.user_id = p_user and st.spiel = 'global' and st.werte ? k.k), '{}'::jsonb);
  insert into public.fortschritt_stand (user_id, spiel, werte, aktualisiert) values (p_user, 'global', w, now())
    on conflict (user_id, spiel) do update set werte = excluded.werte, aktualisiert = now();

  -- 4) karta po ligi: osvojena polja, kolodvori, cijele savezne zemlje
  for r in select distinct spiel from _fs_j loop
    w := (
      with ids as (select distinct jsonb_array_elements_text(x.ids) as id from _fs_j x where x.spiel = r.spiel and not x.radar),
           f as (select * from public.spiel_felder sf where sf.spiel = r.spiel),
           b as (select f.bl, bool_and(f.id in (select id from ids)) as alle from f where f.bl is not null group by f.bl)
      select jsonb_build_object(
        'flaeche_proz', case when (select sum(km2) from f) > 0
                             then round(100.0 * coalesce((select sum(km2) from f where f.id in (select id from ids)), 0) / (select sum(km2) from f), 1)
                             else 0 end,
        'bahnhoefe_proz', case when (select count(*) from f) > 0
                               then round(100.0 * (select count(*) from f where f.id in (select id from ids)) / (select count(*) from f), 1)
                               else 0 end,
        'laender_ganz', case when (select count(*) from b) > 0 and (select bool_and(alle) from b) then 999
                             else (select count(*) from b where alle) end,
        'bahnhoefe_n', (select count(*) from f where f.id in (select id from ids))));
    insert into public.fortschritt_stand (user_id, spiel, werte, aktualisiert) values (p_user, r.spiel, w, now())
      on conflict (user_id, spiel) do update set werte = excluded.werte, aktualisiert = now();
  end loop;

  -- 4b) zajedno iz liga: kolodvori u svim ligama, cijela savezna zemlja, cijela karta (37-07)
  update public.fortschritt_stand g
     set werte = g.werte || (select jsonb_build_object(
                   'bahnhoefe_alle', coalesce(sum((s.werte->>'bahnhoefe_n')::int), 0),
                   'laender_ganz_max', coalesce(max(case when (s.werte->>'laender_ganz')::int > 0 then 1 else 0 end), 0),
                   'karte_komplett', count(*) filter (where (s.werte->>'flaeche_proz')::numeric >= 99.95))
                   from public.fortschritt_stand s
                  where s.user_id = p_user and s.spiel <> 'global' and s.spiel in (select distinct spiel from _fs_j))
   where g.user_id = p_user and g.spiel = 'global';

  -- 5) dosegnute razine i stavke zbirki (nikad se ne brišu); zatim zbirka = zbroj svih događaja stavki (37-07b)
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

  -- 6) Bahnpunkte: željeno stanje → punkte_buchungen (ispravci i brisanja, npr. nakon preračuna)
  create temp table if not exists _fs_soll (spiel text, quelle text, ref text, punkte integer, am timestamptz) on commit drop;
  truncate _fs_soll;
  insert into _fs_soll
  select spiel, 'fahrt', id::text, round(km / greatest(coalesce((pk->>'fahrt_km_teiler')::numeric, 20), 1))::int, ende_ts
    from _fs_j where not radar and km > 0;
  insert into _fs_soll
  select spiel, 'ziel', id::text, coalesce((pk->>'ziel')::int, 0), ende_ts from _fs_j where not radar and station = destination;
  insert into _fs_soll
  select spiel, 'rakete', id::text, raketen * coalesce((pk->>'rakete')::int, 0), ende_ts from _fs_j where not radar and raketen > 0;
  insert into _fs_soll
  select spiel, 'serie', spiel || ':' || datum, coalesce((pk->>'serie_7')::int, 0), (datum + time '12:00') at time zone public.spiel_zone(spiel)
    from (select spiel, datum, row_number() over (partition by spiel, g order by datum) as n
            from (select spiel, datum, datum - (row_number() over (partition by spiel order by datum))::int as g
                    from (select distinct spiel, datum from _fs_j where not radar) d) x) y
   where n % 7 = 0;
  insert into _fs_soll
  select spiel, 'antwort', journey || ':' || pos, coalesce((pk->>'antwort_anerkannt')::int, 0), am from _fs_aa;
  insert into _fs_soll
  select 'global', 'duell', id::text,
         case when sieg then coalesce((pk->>'duell_sieg')::int, 0) when remis then coalesce((pk->>'duell_remis')::int, 0)
              else coalesce((pk->>'duell_niederlage')::int, 0) end,
         beendet
    from _fs_d;
  insert into _fs_soll
  select public.liga_spiel(liga_id), 'liga', liga_id || ':' || datum, coalesce((pk->>'liga_tagessieg')::int, 0), (datum + time '23:00') at time zone public.spiel_zone(public.liga_spiel(liga_id))
    from _fs_ts;
  -- grupni izazov: odigran + 1. mjesto (od v_gmin gotovih), najviše v_gmax izazova dnevno
  insert into _fs_soll
  select 'global', 'gruppe', id::text, coalesce((pk->>'gruppe_gespielt')::int, 0), fertig
    from (select g.*, row_number() over (partition by (g.fertig at time zone public.fs_zone(p_user))::date order by g.fertig, g.id) as n
            from _fs_g g where g.gespielt and g.fertig is not null) x
   where n <= v_gmax;
  insert into _fs_soll
  select 'global', 'gruppe', id || ':sieg', coalesce((pk->>'gruppe_sieg')::int, 0), fertig
    from (select g.*, row_number() over (partition by (g.fertig at time zone public.fs_zone(p_user))::date order by g.fertig, g.id) as n
            from _fs_g g where g.gespielt and g.fertig is not null) x
   where n <= v_gmax and sieg and fertig_n >= v_gmin;
  -- razine Erfolga
  insert into _fs_soll
  select es.spiel, 'erfolg', es.familie || ':' || es.stufe, coalesce(f.punkte[es.stufe], 0), es.am
    from public.erfolg_stufen_erreicht es join public.erfolg_familien f on f.id = es.familie
   where es.user_id = p_user and coalesce(f.punkte[es.stufe], 0) > 0;
  delete from _fs_soll where punkte <= 0;

  delete from public.punkte_buchungen b
   where b.user_id = p_user
     and b.quelle <> 'antwort' -- 45-K7a: priznati odgovori starijih vožnji se više ne mogu ponovno izračunati – stavka ostaje
     and not exists (select 1 from _fs_soll s where s.spiel = b.spiel and s.quelle = b.quelle and s.ref = b.ref);
  insert into public.punkte_buchungen (user_id, spiel, quelle, ref, punkte, am)
  select p_user, spiel, quelle, ref, max(punkte), min(am) from _fs_soll group by spiel, quelle, ref
  on conflict (user_id, spiel, quelle, ref) do update set punkte = excluded.punkte, am = excluded.am
   where public.punkte_buchungen.punkte is distinct from excluded.punkte or public.punkte_buchungen.am is distinct from excluded.am;
end;
$function$;

CREATE OR REPLACE FUNCTION public.fortschritt_fahrt(p_journey uuid)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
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
  v_zone := public.spiel_zone(o.igra);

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
  select count(distinct o2.igra) into v_n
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
    values (u, o.igra, '{}'::jsonb, v_ids, now())
    on conflict (user_id, spiel) do update set
      felder = array(select distinct x.id from unnest(st.felder || excluded.felder) as x(id)), aktualisiert = now()
    returning st.felder, st.zustand into v_felder, z;
    w := (
      with f as (select * from public.spiel_felder sf where sf.spiel = o.igra),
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
        values (u, o.igra, 'serie', o.igra || ':' || o.game_date, (pk->>'serie_7')::int, (o.game_date + time '12:00') at time zone v_zone)
        on conflict (user_id, spiel, quelle, ref) do nothing;
      end if;
    else
      z := '{}'::jsonb;
    end if;
    update public.fortschritt_stand st set werte = st.werte || w, zustand = st.zustand || z
     where st.user_id = u and st.spiel = o.igra;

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
    select u, o.igra, x.quelle, j.id::text, x.punkte, v_ende
      from (values ('fahrt', case when v_km > 0 then round(v_km / greatest(coalesce((pk->>'fahrt_km_teiler')::numeric, 20), 1))::int else 0 end),
                   ('ziel', case when v_station = j.destination then coalesce((pk->>'ziel')::int, 0) else 0 end),
                   ('rakete', v_raketen * coalesce((pk->>'rakete')::int, 0))) as x(quelle, punkte)
     where x.punkte > 0
    on conflict (user_id, spiel, quelle, ref) do nothing;
  end if;

  perform public.fs_stufen(u);
end;
$function$;

CREATE OR REPLACE FUNCTION public.fortschritt_nacht()
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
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
    select d.id, d.igra, d.game_date from public.daily_offers d
     where d.game_date < v_heute and d.game_date >= v_heute - 3
       and not exists (select 1 from public.fortschritt_tag_fertig f where f.daily_offer_id = d.id)
     order by d.game_date, d.igra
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
                where l.archiviert_at is null and public.liga_spiel(l.id) = o.igra),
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
      select fl.user_id, o.igra, 'liga', fl.liga_id || ':' || o.game_date, (pk->>'liga_tagessieg')::int,
             (o.game_date + time '23:00') at time zone public.spiel_zone(o.igra)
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
  select j.owner_id, d.igra, j.id || ':' || a.position, coalesce(j.hin_completed_at, now())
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
$function$;

CREATE OR REPLACE FUNCTION public.fortschritt_zustand_neu(p_user uuid)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
begin
  -- polja i niz dana po ligi
  update public.fortschritt_stand st set
    felder = coalesce((
      select array_agg(distinct x.id)
        from public.journeys j
        join public.daily_offers o on o.id = j.daily_offer_id and o.igra = st.spiel
        cross join lateral jsonb_array_elements_text(case when jsonb_typeof(j.hin_result->'ids') = 'array' then j.hin_result->'ids' else '[]'::jsonb end) as x(id)
       where j.owner_id = p_user and j.superseded_at is null and not coalesce((j.hin_result->>'radar')::boolean, false)), '{}'::text[]),
    zustand = st.zustand || (
      with tage as (select distinct o.game_date as datum
                      from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id and o.igra = st.spiel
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
$function$;

CREATE OR REPLACE FUNCTION public.fs_alle_fahrten(p_user uuid, p_datum date)
 RETURNS boolean
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  with noetig as (
    select o.id from public.daily_offers o
     where o.game_date = p_datum and o.status <> 'draft'
       and (o.igra = any (public.meine_spiele(p_user))
            or (o.igra = any (public.regio_offen(p_datum)) and public.spiel_haupt(o.igra) = any (public.meine_spiele(p_user)))))
  select exists (select 1 from noetig)
     and not exists (select 1 from noetig n
                      where not exists (select 1 from public.journeys j
                                         where j.daily_offer_id = n.id and j.owner_id = p_user and j.superseded_at is null));
$function$;

CREATE OR REPLACE FUNCTION public.fs_fahrten_fenster(p_user uuid, p_datum date, p_tz text)
 RETURNS text
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  with noetig as (
    select o.id from public.daily_offers o
     where o.game_date = p_datum and o.status <> 'draft'
       and (o.igra = any (public.meine_spiele(p_user))
            or (o.igra = any (public.regio_offen(p_datum)) and public.spiel_haupt(o.igra) = any (public.meine_spiele(p_user))))),
  j as (
    select coalesce(j.hin_started_at, j.hin_completed_at) as s, j.hin_completed_at as e
      from public.journeys j join noetig n on n.id = j.daily_offer_id
     where j.owner_id = p_user and j.superseded_at is null)
  select f from unnest(array['fruehzug', 'pendlerzug']) f
   where public.fs_wert(f || '_faktor') > 0
     and exists (select 1 from j)
     and (select count(*) from j) = (select count(*) from noetig)
     and not exists (select 1 from j where not (public.fs_im_fenster(j.s, p_tz, f) and public.fs_im_fenster(j.e, p_tz, f)))
     and (select count(distinct d) from (select (s at time zone p_tz)::date d from j union select (e at time zone p_tz)::date from j) x) = 1
   limit 1;
$function$;

CREATE OR REPLACE FUNCTION public.kandidat_eintragen(p_journey uuid, p_direction direction, p_position smallint)
 RETURNS bigint
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_a public.journey_answers;
  v_e jsonb;
  v_offer bigint;
  v_date date;
  v_done timestamptz;
  v_zeit timestamptz;
  v_review bigint;
  v_status public.review_status;
  v_rule public.answer_rules;
  v_sprache text;      -- 65-04b1: jezik upisa = jezik igrača u vožnji
begin
  select * into v_a from public.journey_answers
   where journey_id = p_journey and direction = p_direction and position = p_position;
  if not found or v_a.candidate_no is null then return null; end if;
  -- 45-02c2b2: prijedlog blokiranog igrača ne ide u moderaciju (ostaje zapisan uz njegov odgovor, bez prijave)
  if public.sperre_stufe((select j.owner_id from public.journeys j where j.id = p_journey)) is not null then return null; end if;

  select e into v_e
    from jsonb_array_elements(coalesce(v_a.kandidat_upisi, '[]'::jsonb)) e
   where (e ->> 'nr')::smallint = v_a.candidate_no
   limit 1;
  if v_e is null then return null; end if;

  select j.daily_offer_id, o.game_date,
         coalesce(case when p_direction = 'hin' then j.hin_completed_at else j.rueck_completed_at end, now()),
         coalesce(j.sprache, left(public.spiel_sprache(o.igra), 2), 'de')
    into v_offer, v_date, v_done, v_sprache
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
   where j.id = p_journey;

  v_zeit := case when v_e ->> 'zeit' ~ '^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}' then (v_e ->> 'zeit')::timestamptz end;

  insert into public.answer_reviews as r (daily_offer_id, question_id, sprache, normalized, sample, first_entered_at)
  values (v_offer, v_a.question_id, v_sprache, v_e ->> 'norm', v_e ->> 'text', coalesce(v_zeit, v_done))
  on conflict (daily_offer_id, question_id, sprache, normalized) do update
    set first_entered_at = least(r.first_entered_at, excluded.first_entered_at)
  returning r.id, r.status into v_review, v_status;

  insert into public.answer_entries (review_id, journey_id, direction, position, attempt_no, raw_text, entered_at, field_hit)
  values (v_review, p_journey, p_direction, p_position, v_a.candidate_no, v_e ->> 'text', v_zeit, false)
  on conflict (journey_id, direction, position, attempt_no) do nothing;

  if v_status = 'pending' then
    -- već postoji trajna odluka za ovaj upis → riješi automatski (i preračunaj ako treba)
    select * into v_rule from public.answer_rules
     where question_id = v_a.question_id and sprache = v_sprache and normalized = v_e ->> 'norm';
    if found then
      update public.answer_reviews set
        status = v_rule.kind,
        canonical = v_rule.canonical,
        auto = true,
        decided_at = now()
      where id = v_review;
      if v_rule.kind <> 'falsch' then
        insert into public.recalc_jobs (journey_id, reason)
        values (p_journey, 'rule:' || v_rule.id)
        on conflict (journey_id, reason) do nothing;
      end if;
    end if;
  elsif v_status in ('heute', 'dauerhaft', 'alias') and v_date >= public.game_today((select o.igra from public.daily_offers o where o.id = v_offer)) - 1 then
    insert into public.recalc_jobs (journey_id, reason)
    values (p_journey, 'kandidat:' || v_review)
    on conflict (journey_id, reason) do nothing;
  end if;

  return v_review;
end;
$function$;

CREATE OR REPLACE FUNCTION public.kandidat_waehlen(p_owner uuid, p_journey uuid, p_direction text, p_position smallint, p_nr smallint)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_j public.journeys;
  v_date date;
  v_a public.journey_answers;
  v_dir public.direction;
  v_review bigint;
  v_status public.review_status;
begin
  if p_direction not in ('hin', 'rueck') then raise exception 'kandidat:richtung'; end if;
  v_dir := p_direction::public.direction;

  select j.* into v_j from public.journeys j where j.id = p_journey for update;
  if not found or v_j.owner_id <> p_owner then raise exception 'kandidat:fahrt_fehlt'; end if;
  if v_j.superseded_at is not null then raise exception 'kandidat:nur_offiziell'; end if;
  select o.game_date into v_date from public.daily_offers o where o.id = v_j.daily_offer_id;
  if v_date <> public.game_today((select o.igra from public.daily_offers o where o.id = v_j.daily_offer_id)) then raise exception 'kandidat:zu_spaet'; end if;

  select * into v_a from public.journey_answers
   where journey_id = p_journey and direction = v_dir and position = p_position
   for update;
  if not found then raise exception 'kandidat:frage_fehlt'; end if;
  if v_a.candidate_no is not null then raise exception 'kandidat:schon'; end if;
  if coalesce(jsonb_array_length(v_a.kandidat_upisi), 0) = 0 then raise exception 'kandidat:nichts'; end if;
  if not exists (select 1 from jsonb_array_elements(v_a.kandidat_upisi) e where (e ->> 'nr')::smallint = p_nr) then
    raise exception 'kandidat:antwort_fehlt';
  end if;

  update public.journey_answers set
    candidate_no = p_nr,
    candidate_auto = false,
    candidate_at = now()
  where journey_id = p_journey and direction = v_dir and position = p_position;

  v_review := public.kandidat_eintragen(p_journey, v_dir, p_position);
  select status into v_status from public.answer_reviews where id = v_review;

  insert into public.journey_events (journey_id, owner_id, event, data)
  values (p_journey, p_owner, 'kandidat',
          jsonb_build_object('direction', p_direction, 'position', p_position, 'nr', p_nr, 'review', v_review));

  return jsonb_build_object('review', v_review, 'status', v_status);
end;
$function$;

CREATE OR REPLACE FUNCTION public.liga_antworten(p_liga uuid, p_user uuid, p_datum date DEFAULT NULL::date, p_spiel text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
  v_heute date := public.game_today(p_spiel);
  v_datum date := coalesce(p_datum, public.game_today(p_spiel));
  l public.ligen;
  v_spiel text;
  v_offer bigint;
  v_journey uuid;
  v_meine uuid;
  j public.journeys;
begin
  select * into l from public.ligen where id = p_liga and archiviert_at is null;
  if l.id is null
     or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid)
     or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = p_user) then
    raise exception 'liga_kein_mitglied' using errcode = 'P0001';
  end if;
  if not public.ist_angemeldet(v_uid) then
    raise exception 'liga_antworten_konto' using errcode = 'P0001';
  end if;
  if v_datum <> v_heute and not public.recht(v_uid, 'premium') then
    raise exception 'liga_antworten_nur_heute' using errcode = 'P0001';
  end if;
  v_spiel := coalesce(nullif(p_spiel, ''), l.basis_spiel);
  if v_spiel <> l.basis_spiel and public.spiel_haupt(v_spiel) <> l.basis_spiel then
    raise exception 'liga_spiel_unbekannt' using errcode = 'P0001';
  end if;
  select o.id into v_offer from public.daily_offers o where o.igra = v_spiel and o.game_date = v_datum;
  if v_offer is null then raise exception 'liga_antworten_keine_fahrt' using errcode = 'P0001'; end if;
  select jo.id into v_meine from public.journeys jo where jo.daily_offer_id = v_offer and jo.owner_id = v_uid and jo.superseded_at is null;
  if v_datum = v_heute and v_meine is null and p_user <> v_uid then
    raise exception 'liga_antworten_erst_fahren' using errcode = 'P0001';
  end if;
  select * into j from public.journeys jo where jo.daily_offer_id = v_offer and jo.owner_id = p_user and jo.superseded_at is null;
  if j.id is null then raise exception 'liga_antworten_keine_fahrt' using errcode = 'P0001'; end if;

  return jsonb_build_object(
    'von', j.origin,
    'nach', j.destination,
    'antworten', coalesce((
      select jsonb_agg(jsonb_build_object(
               'pos', a.position,
               'frage', a.question_id,
               'eingabe', a.raw_answer,
               'antwort', coalesce(public.katalog_antwort_text(a.antwort_kod, public.anzeige_sprache(), a.question_id), a.canonical),
               'fahrzeug', a.vehicle,
               'km', a.km,
               -- udio službenih vožnji toga dana s istim priznatim odgovorom na isto pitanje
               'anteil', case when a.canonical is null then null else (
                 select round((count(*) filter (where x.canonical = a.canonical))::numeric / nullif(count(*), 0), 4)
                   from public.journey_answers x
                   join public.journeys jx on jx.id = x.journey_id and jx.superseded_at is null and jx.daily_offer_id = v_offer
                  where x.direction = 'hin' and x.question_id = a.question_id) end,
               -- Sprint 37-02 dopuna 6: usporedba s drugima na istom pitanju (isti dan, ista igra)
               -- mjesto u ligi po km (jednaki km = isto mjesto) i broj članova lige s tim pitanjem
               'liga_platz', 1 + (select count(*) from public.journey_answers y
                   join public.journeys jy on jy.id = y.journey_id and jy.superseded_at is null and jy.daily_offer_id = v_offer
                   join public.liga_mitglieder m on m.liga_id = p_liga and m.user_id = jy.owner_id
                  where y.direction = 'hin' and y.question_id = a.question_id and y.km > a.km),
               'liga_n', (select count(*) from public.journey_answers y
                   join public.journeys jy on jy.id = y.journey_id and jy.superseded_at is null and jy.daily_offer_id = v_offer
                   join public.liga_mitglieder m on m.liga_id = p_liga and m.user_id = jy.owner_id
                  where y.direction = 'hin' and y.question_id = a.question_id),
               -- najbolji priznati odgovor u ligi (najviše km)
               'liga_beste', (select jsonb_build_object('antwort', coalesce(public.katalog_antwort_text(y.antwort_kod, public.anzeige_sprache(), y.question_id), y.canonical), 'km', y.km) from public.journey_answers y
                   join public.journeys jy on jy.id = y.journey_id and jy.superseded_at is null and jy.daily_offer_id = v_offer
                   join public.liga_mitglieder m on m.liga_id = p_liga and m.user_id = jy.owner_id
                  where y.direction = 'hin' and y.question_id = a.question_id and y.canonical is not null
                  order by y.km desc, y.canonical limit 1),
               -- najčešći priznati odgovor svih igrača i udio bez odgovora
               'haeufigste', (select jsonb_build_object('antwort', coalesce(public.katalog_antwort_text(h.kod, public.anzeige_sprache(), a.question_id), h.canonical), 'anteil', round(h.anteil, 4)) from (
                   select x.canonical, min(x.antwort_kod) as kod, count(*)::numeric / sum(count(*)) over () as anteil
                     from public.journey_answers x
                     join public.journeys jx on jx.id = x.journey_id and jx.superseded_at is null and jx.daily_offer_id = v_offer
                    where x.direction = 'hin' and x.question_id = a.question_id
                    group by x.canonical) h
                  where h.canonical is not null order by h.anteil desc, h.canonical limit 1),
               'ohne', (select round((count(*) filter (where x.canonical is null))::numeric / nullif(count(*), 0), 4)
                   from public.journey_answers x
                   join public.journeys jx on jx.id = x.journey_id and jx.superseded_at is null and jx.daily_offer_id = v_offer
                  where x.direction = 'hin' and x.question_id = a.question_id),
               -- „isto kao ti“: igrač je na isto pitanje dao isti priznati odgovor
               'gleich', p_user <> v_uid and a.canonical is not null and exists (
                 select 1 from public.journey_answers y
                  where y.journey_id = v_meine and y.direction = 'hin' and y.question_id = a.question_id and y.canonical = a.canonical))
             order by a.position)
        from public.journey_answers a
       where a.journey_id = j.id and a.direction = 'hin'), '[]'::jsonb)
  );
end;
$function$;

CREATE OR REPLACE FUNCTION public.liga_statistik(p_liga uuid, p_spiel text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
  v_heute date := public.game_today(p_spiel);
  v_abo boolean;
  v_von date;
  v_spiel text;
  l public.ligen;
begin
  select * into l from public.ligen where id = p_liga and archiviert_at is null;
  if l.id is null or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'liga_kein_mitglied' using errcode = 'P0001';
  end if;
  v_abo := public.recht(v_uid, 'premium');
  v_von := case when v_abo then date '2000-01-01' else date_trunc('month', v_heute)::date end;
  -- dopuna 37-02 (odluka Kresimira 25. 11. 2026): statistika i po Regio ligama (bez p_spiel: osnovna igra lige = Bundesliga)
  v_spiel := coalesce(nullif(p_spiel, ''), l.basis_spiel);
  if v_spiel <> l.basis_spiel and public.spiel_haupt(v_spiel) <> l.basis_spiel then
    raise exception 'liga_spiel_unbekannt' using errcode = 'P0001';
  end if;
  return (
    with f as (
      select m.user_id, o.game_date as tag,
             case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else coalesce((j.hin_result->>'proz')::numeric, 0) end as proz,
             j.origin as von, j.destination as nach, (j.hin_result->>'km')::numeric as km,
             coalesce((j.hin_result->>'radar')::boolean, false) as radar
        from public.liga_mitglieder m
        join public.journeys j on j.owner_id = m.user_id and j.superseded_at is null
        join public.daily_offers o on o.id = j.daily_offer_id and o.igra = v_spiel and o.game_date between v_von and v_heute
       where m.liga_id = p_liga),
    s as (select f.*, (f.proz > 0 and f.proz = max(f.proz) over (partition by f.tag)) as sieg from f),
    g as (select f.user_id, f.tag, f.tag - (row_number() over (partition by f.user_id order by f.tag))::int as grp from f),
    sl as (select g.user_id, count(*)::int as laenge, max(g.tag) as bis from g group by g.user_id, g.grp),
    p as (select s.user_id, count(*)::int as tage, round(avg(s.proz), 1) as schnitt, max(s.proz) as beste,
                 (count(*) filter (where s.sieg))::int as siege
            from s group by s.user_id)
    select jsonb_build_object(
      'zeitraum', case when v_abo then 'alle' else 'monat' end,
      'spiel', v_spiel,
      'heute', v_heute,
      -- dopuna 3: vožnje razdoblja za kartu lige (trase i polja računa igra): [igrač, dan, od, do, km], bez radara
      'fahrten', coalesce((select jsonb_agg(jsonb_build_array(f.user_id, f.tag, f.von, f.nach, f.km) order by f.tag)
                             from f where not f.radar and f.von is not null and f.nach is not null and f.km is not null), '[]'::jsonb),
      -- igre u kojima su članovi vozili u razdoblju: prvo osnovna (Bundesliga), zatim Regio lige
      'spiele', (select coalesce(jsonb_agg(x.c order by x.c <> l.basis_spiel, x.c), jsonb_build_array(l.basis_spiel))
                   from (select distinct o2.igra as c
                           from public.liga_mitglieder m2
                           join public.journeys j2 on j2.owner_id = m2.user_id and j2.superseded_at is null
                           join public.daily_offers o2 on o2.id = j2.daily_offer_id and o2.game_date between v_von and v_heute
                          where m2.liga_id = p_liga
                            and (o2.igra = l.basis_spiel or public.spiel_haupt(o2.igra) = l.basis_spiel)
                         union select l.basis_spiel) x),
      'von', case when v_abo then null else v_von end,
      'tage', (select count(distinct f.tag) from f),
      'mitglieder', coalesce((
        select jsonb_agg(jsonb_build_object(
                 'user', m.user_id, 'name', public.anzeige_name(m.user_id), 'ich', m.user_id = v_uid,
                 'tage', coalesce(p.tage, 0), 'schnitt', p.schnitt, 'beste', p.beste, 'siege', coalesce(p.siege, 0),
                 'serie_max', coalesce((select max(sl.laenge) from sl where sl.user_id = m.user_id), 0),
                 'serie', coalesce((select sl.laenge from sl where sl.user_id = m.user_id and sl.bis >= v_heute - 1
                                     order by sl.bis desc limit 1), 0))
               order by coalesce(p.siege, 0) desc, p.schnitt desc nulls last, m.user_id)
          from public.liga_mitglieder m left join p on p.user_id = m.user_id
         where m.liga_id = p_liga), '[]'::jsonb),
      'rekord', (select jsonb_build_object('name', public.anzeige_name(s.user_id), 'proz', s.proz, 'tag', s.tag)
                   from s order by s.proz desc, s.tag limit 1))
  );
end;
$function$;

CREATE OR REPLACE FUNCTION public.liga_tabelle(p_liga uuid, p_datum date DEFAULT NULL::date, p_spiel text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
  v_heute date := public.game_today(p_spiel);
  v_datum date := coalesce(p_datum, public.game_today(p_spiel));
  l public.ligen;
  v_spiel text;
  v_spiele text[];
begin
  select * into l from public.ligen where id = p_liga and archiviert_at is null;
  if l.id is null or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'liga:kein_zugang' using errcode = 'P0001';
  end if;
  if v_datum > v_heute then raise exception 'liga:tag_zukunft' using errcode = 'P0001'; end if;
  if v_datum < v_heute - 1 and not public.recht(v_uid, 'premium') then
    raise exception 'liga:aeltere_abo' using errcode = 'P0001';
  end if;
  -- Sprint 37-02 (dopuna, odluka Kresimira 25. 11. 2026): uz Bundesligu i Regio lige otvorene taj dan (iste za sve igrače)
  v_spiele := array[l.basis_spiel] || array(select x from unnest(public.regio_offen(v_datum)) x where public.spiel_haupt(x) = l.basis_spiel);
  v_spiel := coalesce(nullif(p_spiel, ''), l.basis_spiel);
  if not (v_spiel = any (v_spiele)) then
    raise exception 'liga_spiel_nicht_offen' using errcode = 'P0001';
  end if;
  return jsonb_build_object(
    'liga', jsonb_build_object('id', l.id, 'name', l.name, 'basis', l.basis_spiel),
    'spiel', v_spiel,
    'spiele', to_jsonb(v_spiele),
    'datum', v_datum,
    'heute', v_heute,
    'premium', public.recht(v_uid, 'premium'),
    'ich_besitzer', l.besitzer = v_uid,
    'zeilen', coalesce((
      select jsonb_agg(z order by (z->>'gefahren')::boolean desc, (z->>'radar')::boolean, (z->>'proz')::numeric desc nulls last,
                       (z->>'km2')::numeric desc nulls last, z->>'name')
      from (
        select jsonb_build_object(
          'user', m.user_id,
          'name', public.anzeige_name(m.user_id),
          'ich', m.user_id = v_uid,
          'besitzer', m.rolle = 'besitzer',
          'gast', not public.ist_angemeldet(m.user_id),
          'gefahren', j.id is not null,
          'radar', coalesce((j.hin_result->>'radar')::boolean, false),
          'proz', case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else (j.hin_result->>'proz')::numeric end,
          'km2', (j.hin_result->>'km2')::numeric,
          'km', (j.hin_result->>'km')::numeric,
          'station', j.hin_result->>'station',
          'von', j.origin,
          'nach', j.destination
        ) as z
        from public.liga_mitglieder m
        left join public.daily_offers o on o.igra = v_spiel and o.game_date = v_datum
        left join public.journeys j on j.daily_offer_id = o.id and j.owner_id = m.user_id and j.superseded_at is null
                                    -- 45-02c2b2: vožnju blokiranog člana vidi samo on sam (ostalima „nicht gefahren“)
                                    and (m.user_id = v_uid or public.sperre_stufe(m.user_id) is null)
        where m.liga_id = p_liga
      ) t
    ), '[]'::jsonb)
  );
end;
$function$;

CREATE OR REPLACE FUNCTION public.meine_fahrt_gleich(p_datum date, p_spiel text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select coalesce(jsonb_agg(jsonb_build_object('pos', a.position, 'share', s.share, 'final', s.final) order by a.position), '[]'::jsonb)
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
    join public.journey_answers a on a.journey_id = j.id and a.direction = 'hin'
    left join public.answer_daily_stats s
      on s.daily_offer_id = o.id and s.direction = 'hin' and s.question_id = a.question_id and s.canonical = a.canonical
     and s.sprache = public.fahrt_sprache(j.sprache, o.igra)   -- 68-01
   where j.owner_id = (select auth.uid()) and (select auth.uid()) is not null
     and j.superseded_at is null and o.game_date = p_datum and o.igra = coalesce(nullif(p_spiel, ''), public.standard_spiel());
$function$;

CREATE OR REPLACE FUNCTION public.meine_ligen_heute()
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  with ich as (select (select auth.uid()) as uid, public.game_today() as heute),
  meine as (
    select l.id, l.basis_spiel from public.ligen l
      join public.liga_mitglieder m on m.liga_id = l.id
     where m.user_id = (select uid from ich) and l.archiviert_at is null),
  tage as (select (select heute from ich) as tag union all select (select heute from ich) - 1),
  f as (
    select me.id as liga_id, m.user_id, t.tag, j.id is not null as gefahren,
           case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else coalesce((j.hin_result->>'proz')::numeric, 0) end as proz
      from meine me
      join public.liga_mitglieder m on m.liga_id = me.id
      cross join tage t
      left join public.daily_offers o on o.igra = me.basis_spiel and o.game_date = t.tag
      left join public.journeys j on j.daily_offer_id = o.id and j.owner_id = m.user_id and j.superseded_at is null
                                  -- 45-02c2b2: vožnju blokiranog člana vidi samo on sam
                                  and (m.user_id = (select uid from ich) or public.sperre_stufe(m.user_id) is null)),
  r as (select f.*, rank() over (partition by f.liga_id, f.tag order by f.proz desc)::int as platz from f where f.gefahren),
  a as (
    select f.liga_id, (count(*) filter (where f.gefahren))::int as gefahren, count(*)::int as mitglieder,
           coalesce(bool_or(f.gefahren and f.user_id = (select uid from ich)), false) as ich_gefahren
      from f where f.tag = (select heute from ich) group by f.liga_id),
  mon as (
    select me.id as liga_id, m.user_id,
           coalesce((select pm.punkte from public.punkte_monat pm
                      where pm.user_id = m.user_id
                        and (m.user_id = (select uid from ich) or public.sperre_stufe(m.user_id) is null) -- 45-02c2b2
                        and pm.monat = date_trunc('month', (select heute from ich))::date), 0) as p -- 45-K3b: brojač mjeseca
      from meine me join public.liga_mitglieder m on m.liga_id = me.id),
  monr as (select mon.*, rank() over (partition by mon.liga_id order by mon.p desc)::int as platz from mon where mon.p > 0),
  regio as (
    -- 45-K3b: od današnjih ponuda prema vožnji člana (indeks igrač + dan), ne kroz sve vožnje članova
    select me.id as liga_id, jsonb_agg(distinct o.igra) as spiele
      from meine me
      join public.daily_offers o on o.game_date = (select heute from ich) and o.igra <> me.basis_spiel
     where public.spiel_haupt(o.igra) = me.basis_spiel
       and exists (select 1 from public.liga_mitglieder m
                     join public.journeys j on j.owner_id = m.user_id and j.daily_offer_id = o.id and j.superseded_at is null
                    where m.liga_id = me.id)
     group by me.id)
  select coalesce(jsonb_object_agg(a.liga_id, jsonb_build_object(
           'gefahren', a.gefahren, 'mitglieder', a.mitglieder, 'ich_gefahren', a.ich_gefahren,
           'ich_platz', (select r.platz from r where r.liga_id = a.liga_id and r.tag = (select heute from ich) and r.user_id = (select uid from ich)),
           'ich_proz', (select r.proz from r where r.liga_id = a.liga_id and r.tag = (select heute from ich) and r.user_id = (select uid from ich)),
           'platz_gestern', (select r.platz from r where r.liga_id = a.liga_id and r.tag = (select heute from ich) - 1 and r.user_id = (select uid from ich)),
           'monat_platz', (select monr.platz from monr where monr.liga_id = a.liga_id and monr.user_id = (select uid from ich)),
           'vorne', (select jsonb_build_object('name', public.anzeige_name(r.user_id), 'proz', r.proz, 'ich', r.user_id = (select uid from ich))
                       from r where r.liga_id = a.liga_id and r.tag = (select heute from ich) and r.platz = 1
                      order by (r.user_id = (select uid from ich)) desc limit 1),
           'regio', coalesce((select regio.spiele from regio where regio.liga_id = a.liga_id), '[]'::jsonb))), '{}'::jsonb)
    from a;
$function$;

CREATE OR REPLACE FUNCTION public.meine_meldungen()
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select coalesce(jsonb_agg(z.m order by z.zeit desc), '[]'::jsonb)
    from (
      select jsonb_build_object(
               'd', o.game_date, 'spiel', o.igra,
               'frage', coalesce(public.katalog_frage_text(r.question_id, public.anzeige_sprache()), (select e->>'frage' from jsonb_array_elements(coalesce(o.public_day->'fragen', o.public_day->'hin')) e where e->>'id' = r.question_id limit 1),
                                 r.question_id),
               'text', ae.raw_text, 'status', r.status::text, 'antwort', coalesce(public.katalog_antwort_text(r.antwort_kod, public.anzeige_sprache()), r.canonical), 'grund', r.grund_kod) as m,
             coalesce(ae.entered_at, ae.created_at) as zeit
        from public.answer_entries ae
        join public.answer_reviews r on r.id = ae.review_id
        join public.journeys j on j.id = ae.journey_id
        join public.daily_offers o on o.id = j.daily_offer_id
       where j.owner_id = (select auth.uid())
         and (select auth.uid()) is not null
         and o.game_date > public.game_today() - 14
       order by coalesce(ae.entered_at, ae.created_at) desc
       limit 10
    ) z;
$function$;

CREATE OR REPLACE FUNCTION public.meine_statistik(p_spiel text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
  v_spiel text := nullif(p_spiel, '');
  v_karte text := coalesce(nullif(p_spiel, ''), public.standard_spiel());
  v_voll boolean;
  v_zone text;
  v_heute date := public.game_today(p_spiel);
  v_j jsonb;          -- službene vožnje (odabrane lige) kao niz – osnova za sve odjeljke
  v_w jsonb;          -- 45-K4c: zbrojevi odgovora iz spieler_wissen (odabrana liga ili zbroj svih liga)
  v_l jsonb;          -- 45-K4c: kratke liste iz spieler_wissen
  v_r record;
  v_tage jsonb;       -- nizovi (od–do, dana)
  v_bereiche jsonb;
  v_karte_j jsonb;
  v_out jsonb;
  v_q jsonb;          -- po vožnji: % drugih nižih (q) i prosjek svih tog dana
  -- najbolji mogući udio km po odgovoru = km_anteil_max iz content/regeln.yaml (0,125); Raketa se reže na 100 %
  c_max constant numeric := 0.125;
begin
  if v_uid is null or not public.ist_angemeldet(v_uid) then
    return jsonb_build_object('stufe', 'gast');
  end if;
  v_voll := public.recht(v_uid, 'premium');
  select coalesce(nullif(zeitzone, ''), public.standard_zone()) into v_zone from public.profiles where id = v_uid;
  v_zone := coalesce(v_zone, public.standard_zone());

  select coalesce(jsonb_agg(jsonb_build_object(
           'id', j.id, 'spiel', o.igra, 'd', o.game_date, 'von', j.origin, 'nach', j.destination,
           'proz', coalesce((j.hin_result->>'proz')::numeric, 0),
           'km', coalesce((j.hin_result->>'km')::numeric, 0),
           'radar', coalesce((j.hin_result->>'radar')::boolean, false),
           'ids', coalesce(j.hin_result->'ids', '[]'::jsonb),
           'start', j.hin_started_at, 'ende', j.hin_completed_at, 'offer', o.id, 'nr', o.day_no,
           'l', nullif(coalesce(o.public_day->'trasse'->>'km', o.public_day->'trassen'->(j.origin || '>' || j.destination)->>'km'), '')::numeric)), '[]'::jsonb)
    into v_j
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
   where j.owner_id = v_uid and j.superseded_at is null
     and (v_spiel is null or o.igra = v_spiel);

  -- nizovi uzastopnih dana (sve odabrane lige: dan s barem jednom službenom vožnjom)
  with t as (select distinct (x->>'d')::date as d from jsonb_array_elements(v_j) x),
       g as (select d, d - (row_number() over (order by d))::int as grp from t),
       s as (select min(d) as von, max(d) as bis, count(*) as tage from g group by grp)
  select coalesce(jsonb_agg(jsonb_build_object('von', von, 'bis', bis, 'tage', tage) order by bis desc), '[]'::jsonb)
    into v_tage from s;

  -- karta: osvojena polja odabrane lige (sve lige → Bundesliga); vožnje s radarom ne osvajaju
  with ids as (select distinct jsonb_array_elements_text(x->'ids') as id
                 from jsonb_array_elements(v_j) x
                where x->>'spiel' = v_karte and not (x->>'radar')::boolean),
       f as (select * from public.spiel_felder sf where sf.spiel = v_karte)
  select jsonb_build_object(
           'spiel', v_karte,
           'proz', case when (select sum(km2) from f) > 0
                        then round(100.0 * coalesce((select sum(km2) from f where f.id in (select id from ids)), 0) / (select sum(km2) from f), 1)
                        else 0 end,
           'bahnhoefe', (select count(*) from f where f.id in (select id from ids)),
           'bahnhoefe_alle', (select count(*) from f),
           'laender', coalesce((select jsonb_agg(jsonb_build_object('bl', b.bl, 'proz', b.proz) order by b.proz desc, b.bl)
                                  from (select f.bl, round(100.0 * coalesce(sum(f.km2) filter (where f.id in (select id from ids)), 0) / nullif(sum(f.km2), 0), 1) as proz
                                          from f where f.bl is not null group by f.bl) b), '[]'::jsonb))
    into v_karte_j;

  v_out := jsonb_build_object(
    'stufe', case when v_voll then 'voll' else 'konto' end,
    'probe_moeglich', not v_voll and not exists (select 1 from public.entitlements e where e.user_id = v_uid and e.entitlement_key = 'probe'),
    'spiel', v_spiel,
    -- lige u kojima je igrač ikad vozio (čipovi), Bundesliga prva
    'spiele', coalesce((select jsonb_agg(s.igra order by (public.spiel_haupt(s.igra) = s.igra) desc, s.igra)
                          from (select distinct o.igra from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
                                 where j.owner_id = v_uid and j.superseded_at is null) s), '[]'::jsonb),
    'uebersicht', (select jsonb_build_object(
        'fahrten', count(*),
        'gesamt_km', coalesce(round(sum((x->>'km')::numeric)), 0),
        'weiteste', coalesce(max((x->>'km')::numeric) filter (where not (x->>'radar')::boolean), 0),
        'erobert', (v_karte_j->>'proz')::numeric,
        'karte', v_karte,
        'serie', coalesce((select (s->>'tage')::int from jsonb_array_elements(v_tage) s
                            where (s->>'bis')::date >= v_heute - 1 order by (s->>'bis')::date desc limit 1), 0),
        'laengste', coalesce((select max((s->>'tage')::int) from jsonb_array_elements(v_tage) s), 0),
        'geblitzt', count(*) filter (where (x->>'radar')::boolean),
        -- 37-12b: datum i Tag N uz rekorde
        'weiteste_d', (select jsonb_build_object('d', y->>'d', 'nr', (y->>'nr')::int, 'spiel', y->>'spiel') from jsonb_array_elements(v_j) y
                        where not (y->>'radar')::boolean order by (y->>'km')::numeric desc, (y->>'d')::date desc limit 1),
        'bester_d', (select jsonb_build_object('d', y->>'d', 'nr', (y->>'nr')::int, 'spiel', y->>'spiel') from jsonb_array_elements(v_j) y
                      order by (y->>'proz')::numeric desc, (y->>'d')::date desc limit 1),
        'schnitt', coalesce(round(avg((x->>'proz')::numeric), 1), 0),
        'bester', coalesce(max((x->>'proz')::numeric), 0))
      from jsonb_array_elements(v_j) x));

  -- 45-K4c: odgovori iz brojača igrača (spieler_wissen, K4b) – odgovori vožnji se više ne čitaju.
  -- Sve lige = zbroj redaka po ligi; liste se spajaju (najnovije / najbolje prve).
  v_w := '{}'::jsonb;
  for v_r in select w.werte from public.spieler_wissen w where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel) loop
    v_w := public.jsonb_plus(v_w, v_r.werte);
  end loop;
  v_l := jsonb_build_object(
    'raketen', coalesce((select jsonb_agg(t.e) from (
                 select u.e from public.spieler_wissen w
                  cross join lateral jsonb_array_elements(coalesce(w.listen->'raketen', '[]'::jsonb)) with ordinality u(e, i)
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel)
                  order by u.e->>'d' desc, u.i limit 30) t), '[]'::jsonb),
    'fehler', coalesce((select jsonb_agg(t.e) from (
                 select u.e from public.spieler_wissen w
                  cross join lateral jsonb_array_elements(coalesce(w.listen->'fehler', '[]'::jsonb)) with ordinality u(e, i)
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel)
                  order by u.e->>'d' desc, u.i limit 5) t), '[]'::jsonb),
    'einzig', coalesce((select jsonb_agg(t.e) from (
                 select u.e from public.spieler_wissen w
                  cross join lateral jsonb_array_elements(coalesce(w.listen->'einzig', '[]'::jsonb)) with ordinality u(e, i)
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel)
                  order by u.e->>'d' desc, u.i limit 30) t), '[]'::jsonb),
    'seltenste', coalesce((select jsonb_agg(t.e) from (
                 select u.e from public.spieler_wissen w
                  cross join lateral jsonb_array_elements(coalesce(w.listen->'seltenste', '[]'::jsonb)) with ordinality u(e, i)
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel)
                  order by (u.e->>'share')::numeric asc, u.e->>'d' desc, u.i limit 10) t), '[]'::jsonb),
    'meiste_km', (select w.listen->'meiste_km' from public.spieler_wissen w
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel) and jsonb_typeof(w.listen->'meiste_km') = 'object'
                  order by (w.listen->'meiste_km'->>'km')::numeric desc, w.listen->'meiste_km'->>'d' desc limit 1),
    'laengste', (select w.listen->'laengste' from public.spieler_wissen w
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel) and jsonb_typeof(w.listen->'laengste') = 'object'
                  order by char_length(w.listen->'laengste'->>'antwort') desc, w.listen->'laengste'->>'d' desc limit 1),
    'schnellste', (select w.listen->'schnellste' from public.spieler_wissen w
                  where w.user_id = v_uid and (v_spiel is null or w.spiel = v_spiel) and jsonb_typeof(w.listen->'schnellste') = 'object'
                  order by (w.listen->'schnellste'->>'s')::numeric asc limit 1));
  -- 63-03d: tekst odgovora i pitanja po šifri na jeziku izabrane igre (i „Alle“ preko igara na različitim jezicima pokazuje jedan jezik)
  v_l := public.wissen_sprache(v_l, public.anzeige_sprache());

  -- 37-10b (odluka Kresimira 27. 11. 2026): dva stupnja – područje i u njemu grupe Kataloga („anteil“ u brojaču je zbroj → prosjek = zbroj / n)
  select coalesce(jsonb_agg(jsonb_build_object('bereich', b.key, 'n', (b.value->>'n')::numeric,
                    'anteil', round(100 * (b.value->>'anteil')::numeric / nullif((b.value->>'n')::numeric, 0), 1),
                    'leer', coalesce((b.value->>'leer')::numeric, 0),
                    'richtig', round(100.0 * coalesce((b.value->>'richtig')::numeric, 0) / nullif((b.value->>'n')::numeric, 0), 1),
                    'gruppen', coalesce((select jsonb_agg(jsonb_build_object('gruppe', g.key, 'n', (g.value->>'n')::numeric,
                                                  'anteil', round(100 * (g.value->>'anteil')::numeric / nullif((g.value->>'n')::numeric, 0), 1),
                                                  'richtig', round(100.0 * coalesce((g.value->>'richtig')::numeric, 0) / nullif((g.value->>'n')::numeric, 0), 1))
                                                order by round(100 * (g.value->>'anteil')::numeric / nullif((g.value->>'n')::numeric, 0), 1) desc, g.key)
                                           from jsonb_each(coalesce(b.value->'gruppen', '{}'::jsonb)) g), '[]'::jsonb))
                            order by round(100 * (b.value->>'anteil')::numeric / nullif((b.value->>'n')::numeric, 0), 1) desc nulls last, b.key), '[]'::jsonb)
    into v_bereiche
    from jsonb_each(coalesce(v_w->'bereiche', '{}'::jsonb)) b;

  -- Wissen ukratko (i za Konto): najjače i najslabije područje (barem 3 odgovora)
  v_out := v_out || jsonb_build_object('wissen_kurz', (
    select jsonb_build_object(
      'stark', (select b->>'bereich' from jsonb_array_elements(v_bereiche) b where (b->>'n')::int >= 3
                 order by (b->>'anteil')::numeric desc limit 1),
      'schwach', (select b->>'bereich' from jsonb_array_elements(v_bereiche) b where (b->>'n')::int >= 3
                   order by (b->>'anteil')::numeric asc limit 1))));

  if not v_voll then
    return v_out;
  end if;

  -- 37-12: po vožnji udio drugih službenih vožnji istog dana s nižim % (q) i prosjek svih (daily_summary)
  select coalesce(jsonb_agg(jsonb_build_object('d', x->>'d', 'proz', (x->>'proz')::numeric, 'alle', ds.hin_proz_avg,
           -- 45-K4a: iz histograma dana (fahrt_histogramm, K2) – jedan redak po danu umjesto svih vožnji tog dana.
           -- Iza mene = geblitzt + niži cijeli postotak; od ostalih (n − 1); moja geblitzt vožnja = 0.
           'q', (select case when h.n > 1 then least(1,
                          (case when (x->>'radar')::boolean then 0
                                else h.radar + coalesce((select sum(b.v) from unnest(h.bins) with ordinality b(v, k)
                                                          where b.k < least(120, greatest(0, floor((x->>'proz')::numeric)))::int + 1), 0)
                           end)::numeric / (h.n - 1)) end
                   from public.fahrt_histogramm h
                  where h.daily_offer_id = (x->>'offer')::bigint and h.dir = 'hin'))), '[]'::jsonb)
    into v_q
    from jsonb_array_elements(v_j) x
    left join public.daily_summary ds on ds.daily_offer_id = (x->>'offer')::bigint;

  v_out := v_out || jsonb_build_object(
    -- B Fahrten: kalendar (zadnjih 365 dana), po ligi, doba dana, trajanje
    'kalender', coalesce((select jsonb_agg(jsonb_build_object('d', d, 'proz', proz, 'n', n) order by d)
                            from (select (x->>'d')::date as d, round(avg((x->>'proz')::numeric), 1) as proz, count(*) as n
                                    from jsonb_array_elements(v_j) x where (x->>'d')::date > v_heute - 365 group by 1) k), '[]'::jsonb),
    'ligen', coalesce((select jsonb_agg(jsonb_build_object('spiel', spiel, 'n', n, 'schnitt', schnitt) order by n desc, spiel)
                         from (select x->>'spiel' as spiel, count(*) as n, round(avg((x->>'proz')::numeric), 1) as schnitt
                                 from jsonb_array_elements(v_j) x group by 1) l), '[]'::jsonb),
    'tageszeit', (select jsonb_build_object(
                    'morgen', count(*) filter (where h between 5 and 10),
                    'mittag', count(*) filter (where h between 11 and 16),
                    'abend', count(*) filter (where h between 17 and 22),
                    'nacht', count(*) filter (where h >= 23 or h <= 4))
                    from (select extract(hour from (coalesce(x->>'start', x->>'ende'))::timestamptz at time zone v_zone)::int as h
                            from jsonb_array_elements(v_j) x where coalesce(x->>'start', x->>'ende') is not null) z),
    'dauer_s', (select round(avg(s)) from (select extract(epoch from (x->>'ende')::timestamptz - (x->>'start')::timestamptz) as s
                                             from jsonb_array_elements(v_j) x where x->>'start' is not null and x->>'ende' is not null) z
                 where s between 10 and 3600),
    -- C najboljih 5
    'beste', coalesce((select jsonb_agg(b) from (
                 select jsonb_build_object('d', x->>'d', 'spiel', x->>'spiel', 'von', x->>'von', 'nach', x->>'nach',
                                           'km', (x->>'km')::numeric, 'proz', (x->>'proz')::numeric) as b
                   from jsonb_array_elements(v_j) x where not (x->>'radar')::boolean
                  order by (x->>'proz')::numeric desc, (x->>'d')::date desc limit 5) t), '[]'::jsonb),
    -- D karta
    'karte_info', v_karte_j || jsonb_build_object(
        'von', coalesce((select jsonb_agg(jsonb_build_object('id', id, 'n', n)) from (
                 select x->>'von' as id, count(*) as n from jsonb_array_elements(v_j) x group by 1 order by 2 desc, 1 limit 3) t), '[]'::jsonb),
        'nach', coalesce((select jsonb_agg(jsonb_build_object('id', id, 'n', n)) from (
                 select x->>'nach' as id, count(*) as n from jsonb_array_elements(v_j) x group by 1 order by 2 desc, 1 limit 3) t), '[]'::jsonb)),
    -- E nizovi od 3 dana (najdulji prvi, najviše 10)
    'serien', coalesce((select jsonb_agg(s order by (s->>'tage')::int desc, (s->>'bis')::date desc)
                          from (select s from jsonb_array_elements(v_tage) s where (s->>'tage')::int >= 3
                                 order by (s->>'tage')::int desc, (s->>'bis')::date desc limit 10) t), '[]'::jsonb),
    -- F radar
    'blitz', coalesce((select jsonb_agg(jsonb_build_object('d', x->>'d', 'spiel', x->>'spiel', 'von', x->>'von', 'nach', x->>'nach')
                                        order by (x->>'d')::date desc)
                         from jsonb_array_elements(v_j) x where (x->>'radar')::boolean), '[]'::jsonb),
    -- G tjedni prosjek: ti i svi igrači na iste dane (daily_summary)
    'verlauf', coalesce((select jsonb_agg(jsonb_build_object('woche', w, 'ich', ich, 'alle', alle) order by w) from (
                 select date_trunc('week', (x->>'d')::date)::date as w,
                        round(avg((x->>'proz')::numeric), 1) as ich,
                        round(avg(ds.hin_proz_avg), 1) as alle
                   from jsonb_array_elements(v_j) x
                   left join public.daily_summary ds on ds.daily_offer_id = (x->>'offer')::bigint
                  where (x->>'d')::date > v_heute - 364
                  group by 1) t), '[]'::jsonb),
    -- „besser als x % der Spieler“: po vožnji udio drugih službenih vožnji istog dana s nižim %, prosjek
    'besser_als', (select round(100 * avg((y->>'q')::numeric), 0) from jsonb_array_elements(v_q) y where y->>'q' is not null),
    -- 37-12: dani iznad prosjeka svih i dani u najboljih 10 %
    'vergleich', (select jsonb_build_object(
                    'ueber', count(*) filter (where (y->>'alle') is not null and (y->>'proz')::numeric > (y->>'alle')::numeric),
                    'von', count(*) filter (where (y->>'alle') is not null),
                    'top10', count(*) filter (where (y->>'q')::numeric >= 0.9),
                    'top_von', count(*) filter (where (y->>'q') is not null))
                    from jsonb_array_elements(v_q) y),
    -- H Wissen
    'wissen', jsonb_build_object(
        'bereiche', v_bereiche,
        'seltenste', v_l->'seltenste',
        'fahrzeuge', coalesce(v_w->'fahrzeuge', '{}'::jsonb),
        'zeit_s', round((v_w->>'zeit_s')::numeric / nullif((v_w->>'zeit_n')::numeric, 0), 1),
        'gesamt', coalesce((v_w->>'gesamt')::numeric, 0),
        'leer', coalesce((v_w->>'leer')::numeric, 0),
        'verziehen', coalesce((v_w->>'verziehen')::numeric, 0)));

  -- 37-12: vožnje – medijan, najkraća, do cilja; gdje staneš (% duljine rute); km po danu u tjednu
  v_out := v_out || jsonb_build_object(
    'fahrten_mehr', (select jsonb_build_object(
        'median', coalesce(round((percentile_cont(0.5) within group (order by (x->>'km')::numeric))::numeric), 0),
        'kuerzeste', coalesce(round(min((x->>'km')::numeric)), 0),
        -- Kresimir 12:34: prikaz u % (ne u km)
        'median_proz', coalesce(round((percentile_cont(0.5) within group (order by (x->>'proz')::numeric))::numeric, 1), 0),
        'schwaechste', coalesce(min((x->>'proz')::numeric), 0),
        'ziel', count(*) filter (where (x->>'l')::numeric > 0 and (x->>'km')::numeric >= (x->>'l')::numeric))
      from jsonb_array_elements(v_j) x),
    'halt', (select coalesce(jsonb_agg(coalesce(c.n, 0) order by g.b), '[]'::jsonb)
               from generate_series(0, 10) g(b)
               left join (select case when (x->>'km')::numeric >= (x->>'l')::numeric then 10
                                      else least(9, floor(10 * (x->>'km')::numeric / (x->>'l')::numeric))::int end as b, count(*) as n
                            from jsonb_array_elements(v_j) x where (x->>'l')::numeric > 0 group by 1) c on c.b = g.b),
    'wochentage', (select coalesce(jsonb_agg(jsonb_build_object('tag', g.t, 'km', coalesce(w.km, 0), 'proz', coalesce(w.proz, 0), 'n', coalesce(w.n, 0)) order by g.t), '[]'::jsonb)
                     from generate_series(1, 7) g(t)
                     left join (select extract(isodow from (x->>'d')::date)::int as t, round(avg((x->>'km')::numeric)) as km,
                                       round(avg((x->>'proz')::numeric), 1) as proz, count(*) as n
                                  from jsonb_array_elements(v_j) x group by 1) w on w.t = g.t),
    -- 37-12: odgovori (45-K4c: iz brojača)
    'antworten', jsonb_build_object(
        'gesamt', coalesce((v_w->>'gesamt')::numeric, 0),
        'richtig', coalesce((v_w->>'richtig')::numeric, 0),
        'erste', coalesce((v_w->>'erste')::numeric, 0),
        'versuche', round((v_w->>'versuche')::numeric / nullif((v_w->>'gesamt')::numeric, 0), 1),
        -- „nur du“, prosječni udio istog odgovora: noćni prolaz zatvorenog dana (K4b2) – današnja vožnja ulazi sutra
        'einzig', coalesce((v_w->>'einzig')::numeric, 0),
        -- 37-12b: krivo upisano / bez upisa; priznate prijave (kandidati)
        'falsch', coalesce((v_w->>'falsch')::numeric, 0),
        'ohne', coalesce((v_w->>'ohne')::numeric, 0),
        -- 45-K7b: priznati predloženi odgovori = stavke Bahnpunkte „antwort“ (trajne); answer_entries se briše s detaljima vožnje
        'anerkannt', (select count(*) from public.punkte_buchungen pb
                       where pb.user_id = v_uid and pb.quelle = 'antwort' and (v_spiel is null or pb.spiel = v_spiel)),
        'gleich_schnitt', round(100 * (v_w->>'share_s')::numeric / nullif((v_w->>'share_n')::numeric, 0), 1),
        'meiste_km', case when jsonb_typeof(v_l->'meiste_km') = 'object'
                          then (v_l->'meiste_km') || jsonb_build_object('km', round((v_l->'meiste_km'->>'km')::numeric)) end,
        'laengste', v_l->'laengste',
        'schnellste', case when jsonb_typeof(v_l->'schnellste') = 'object'
                           then (v_l->'schnellste') || jsonb_build_object('s', round((v_l->'schnellste'->>'s')::numeric, 1)) end,
        'fehler', v_l->'fehler',
        'buchstaben', coalesce((select jsonb_agg(jsonb_build_object('b', t.b, 'n', t.n) order by t.n desc, t.b) from (
                         select e.key as b, (e.value #>> '{}')::numeric as n
                           from jsonb_each(coalesce(v_w->'buchstaben', '{}'::jsonb)) e
                          order by 2 desc, 1 limit 5) t), '[]'::jsonb)),
    -- 37-12: po redu pitanja (Ø km po mjestu pitanja)
    -- (Kresimir 12:16: u % ostvarenih najviše mogućih km – kao „vom Max.“ u Wissen)
    'positionen', coalesce((select jsonb_agg(jsonb_build_object('pos', t.p, 'km', t.km, 'proz', t.proz, 'n', t.n) order by t.p) from (
                     select e.key::int as p,
                            round((e.value->>'km')::numeric / nullif((e.value->>'n')::numeric, 0)) as km,
                            round(100 * (e.value->>'anteil')::numeric / nullif((e.value->>'n')::numeric, 0), 1) as proz,
                            (e.value->>'n')::numeric as n
                       from jsonb_each(coalesce(v_w->'positionen', '{}'::jsonb)) e) t), '[]'::jsonb));

  -- 37-12b: zadnjih 14 dana – ti i prosjek svih (po danu); vožnje po satu (24); Raketen (jackpot vozilo iz regeln.yaml: id 'rakete')
  v_out := v_out || jsonb_build_object(
    'tage14', coalesce((select jsonb_agg(z order by z->>'d') from (
                 select jsonb_build_object('d', y->>'d', 'ich', round(avg((y->>'proz')::numeric), 1), 'alle', round(avg((y->>'alle')::numeric), 1)) as z
                   from jsonb_array_elements(v_q) y group by y->>'d' order by y->>'d' desc limit 14) t), '[]'::jsonb),
    'stunden', (select coalesce(jsonb_agg(coalesce(c.n, 0) order by g.h), '[]'::jsonb)
                  from generate_series(0, 23) g(h)
                  left join (select extract(hour from (coalesce(x->>'start', x->>'ende'))::timestamptz at time zone v_zone)::int as h, count(*) as n
                               from jsonb_array_elements(v_j) x where coalesce(x->>'start', x->>'ende') is not null group by 1) c on c.h = g.h),
    'raketen', jsonb_build_object(
        'n', coalesce((v_w->>'raketen')::numeric, 0),
        'letzte', v_l->'raketen'->0,
        -- Kresimir 12:58: pločica otvara popis (najviše 30, najnovije prve)
        'liste', v_l->'raketen'),
    -- Kresimir 12:58: odgovori koje je dao samo igrač (pločica „nur du“ otvara popis; najviše 30) – 45-K4c: iz noćnog prolaza
    'einzig_liste', v_l->'einzig');
  return v_out;
end;
$function$;

CREATE OR REPLACE FUNCTION public.pakete_ersetzen(p_spiel text, p_zielgruppe text)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_genutzt int := 0;
  v_haupt boolean;
begin
  v_haupt := exists (select 1 from public.spiele where id = p_spiel and zielgruppe = p_zielgruppe);
  if v_haupt then
    select coalesce(max(t.tag), 0) into v_genutzt
      from public.tag_trassen t
      join public.daily_offers o on o.igra = t.spiel and o.game_date = t.datum
     where t.spiel = p_spiel;
    delete from public.tag_pakete p
     using (select runde, nr, row_number() over (order by runde, nr) as pos
              from public.tag_pakete where spiel = p_spiel and zielgruppe = p_zielgruppe) x
     where p.spiel = p_spiel and p.zielgruppe = p_zielgruppe and p.runde = x.runde and p.nr = x.nr and x.pos > v_genutzt;
  else
    delete from public.tag_pakete p
     where p.spiel = p_spiel and p.zielgruppe = p_zielgruppe
       and not exists (select 1 from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
                        where o.igra = p_spiel and g.zielgruppe = p_zielgruppe and g.runde = p.runde and g.nr = p.nr);
  end if;
  perform public.katalog_stufen_aktualisieren();
  return public.pakete_erzeugen(p_spiel, p_zielgruppe);
end;
$function$;

CREATE OR REPLACE FUNCTION public.partner_fahrt(p_journey uuid)
 RETURNS void
 LANGUAGE sql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
  insert into public.partner_spieler (buchung_id, user_id, erst)
  select sb.id, j.owner_id, o.game_date
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
    join public.sponsor_buchungen sb on sb.spiel = o.igra and o.game_date between sb.von and sb.bis and not sb.storniert
   where j.id = p_journey and j.superseded_at is null
     and coalesce((j.hin_result->>'testdaten')::boolean, false) = false and public.partner_zaehlt(j.owner_id)
     and exists (select 1 from public.journey_answers a
                  where a.journey_id = j.id and a.vehicle = sb.fahrzeug and a.answer_index is not null)
  on conflict do nothing;
$function$;

CREATE OR REPLACE FUNCTION public.plan_rechnen(p_spiel text, p_zielgruppe text, p_izdanja text[], p_ab date, p_tage integer)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_heute date := public.game_today(p_spiel);
  v_haupt boolean;
  v_ab date;
  v_bis date;
  v_heute_bleibt boolean := false;
  v_fragen int;
  v_letzter date;
begin
  if p_ab is null then raise exception 'plan:ab_vergangen'; end if; -- 9. 12.: i prošli dani (Kresimir)
  if p_tage is null or p_tage < 1 or p_tage > 400 then raise exception 'plan:tage'; end if;
  if coalesce(cardinality(p_izdanja), 0) = 0 then raise exception 'plan:izdanja'; end if;
  if not exists (select 1 from public.zielgruppen where id = p_zielgruppe) then raise exception 'plan:skupina'; end if;
  if exists (select 1 from unnest(p_izdanja) e(ed)
              where not exists (select 1 from public.katalog_izdanje_status s
                                 where s.zielgruppe = p_zielgruppe and s.edition = e.ed and s.status = 'fertig')) then
    raise exception 'plan:nicht_fertig';
  end if;
  v_haupt := exists (select 1 from public.spiele where id = p_spiel and zielgruppe = p_zielgruppe);

  -- prvi dan ostaje ako već ima vožnji (glavna skupina: bilo koje vožnje dana; ostale: vožnje te skupine)
  v_ab := p_ab;
  if exists (select 1 from public.daily_offers o join public.journeys j on j.daily_offer_id = o.id
              where o.igra = p_spiel and o.game_date = p_ab
                and (v_haupt or j.zielgruppe = p_zielgruppe)) then
    v_heute_bleibt := true;
    v_ab := p_ab + 1;
  end if;
  v_bis := v_ab + p_tage - 1;

  -- zadnji postojeći dan skupine iza plana (ostaje nepromijenjen)
  select max(o.game_date) into v_letzter
    from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
   where o.igra = p_spiel and g.zielgruppe = p_zielgruppe;

  select count(*) into v_fragen from public.katalog_fragen_spiel k
   where k.zielgruppe = p_zielgruppe and k.edition = any (p_izdanja) and k.stufe in ('leicht', 'mittel', 'schwer');

  return jsonb_build_object(
    'haupt', v_haupt,
    'ab', v_ab,
    'bis', v_bis,
    'tage', p_tage,
    'erster_bleibt', v_heute_bleibt,
    'danach_bis', case when v_letzter > v_bis then v_letzter end,
    'ersetzt', (select count(*) from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
                 where o.igra = p_spiel and g.zielgruppe = p_zielgruppe and o.game_date between v_ab and v_bis),
    'neu', (select count(*) from generate_series(v_ab, v_bis, interval '1 day') d(x)
             where not exists (select 1 from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
                                where o.igra = p_spiel and o.game_date = d.x::date and g.zielgruppe = p_zielgruppe)),
    'ohne_trasse', (select count(*) from generate_series(v_ab, v_bis, interval '1 day') d(x)
                     where not exists (select 1 from public.tag_trassen t where t.spiel = p_spiel and t.datum = d.x::date)),
    'fragen', v_fragen,
    'tage_ohne_wdh', v_fragen / 8);
end;
$function$;

CREATE OR REPLACE FUNCTION public.recalc_enqueue(p_review bigint, p_reason text)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_n integer;
begin
  insert into public.recalc_jobs (journey_id, reason)
  select distinct e.journey_id, p_reason
    from public.answer_entries e
    join public.journeys j on j.id = e.journey_id
    join public.daily_offers o on o.id = j.daily_offer_id
   where e.review_id = p_review
     and not e.field_hit
     and j.superseded_at is null
     and o.game_date >= public.game_today(o.igra) - 1
  on conflict (journey_id, reason) do nothing;
  get diagnostics v_n = row_count;
  return v_n;
end;
$function$;

CREATE OR REPLACE FUNCTION public.recalc_impact(p_review bigint)
 RETURNS integer
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select count(distinct e.journey_id)::integer
    from public.answer_entries e
    join public.journeys j on j.id = e.journey_id
    join public.daily_offers o on o.id = j.daily_offer_id
   where e.review_id = p_review
     and not e.field_hit
     and j.superseded_at is null
     and o.game_date >= public.game_today(o.igra) - 1
$function$;

CREATE OR REPLACE FUNCTION public.recalc_tag(p_offer bigint, p_reason text)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_n integer;
begin
  insert into public.recalc_jobs (journey_id, reason)
  select j.id, p_reason
    from public.journeys j
    join public.daily_offers o on o.id = j.daily_offer_id
   where j.daily_offer_id = p_offer
     and j.superseded_at is null
     and o.game_date >= public.game_today(o.igra) - 1
  on conflict (journey_id, reason) do nothing;
  get diagnostics v_n = row_count;
  return v_n;
end;
$function$;

CREATE OR REPLACE FUNCTION public.regio_offen(p_datum date DEFAULT NULL::date)
 RETURNS text[]
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select coalesce(array_agg(distinct s.id order by s.id), '{}')
  from public.daily_offers o
  cross join lateral unnest(o.stations) as st(id)
  join public.bahnhof_land b on b.id = st.id
  join public.spiele s on s.art = 'regio' and s.haupt = o.igra and b.land = any (s.laender)   -- bez s.aktiv: to je zastavica objave (kao dosad u recht)
  where o.status <> 'draft'
    and o.game_date = coalesce(p_datum, (now() at time zone public.spiel_zone(o.igra))::date);
$function$;

CREATE OR REPLACE FUNCTION public.reisen_archiv(p_monat text DEFAULT NULL::text, p_spiel text DEFAULT 'de'::text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select coalesce(jsonb_agg(jsonb_build_object(
           'datum', x.game_date,
           'tag', x.day_no,
           'stationen', to_jsonb(x.stations),
           'fahrten', case when x.n >= (public.reisen_konst() ->> 'min_tag')::int then x.n end,
           'index', x.n >= (public.reisen_konst() ->> 'min_tag')::int)
         order by x.game_date desc), '[]'::jsonb)
    from (
      select o.game_date, o.day_no, o.stations, public.reisen_fahrten(o.id) as n
        from public.daily_offers o
       where o.igra = p_spiel and o.status = 'published'
         and public.reisen_offen(o.game_date, p_spiel)
         and (p_monat is null or to_char(o.game_date, 'YYYY-MM') = p_monat)
    ) x
$function$;

CREATE OR REPLACE FUNCTION public.reisen_fragen(p_offer bigint, p_mit_stat boolean, p_sprache text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  with k as (select public.reisen_konst() as c),
  -- 75-04 (Kresimir 9. 12. 2026: sadržaj po ciljnoj skupini, bez zamjene): jezik stranice (Worker) → ciljna skupina (zielgruppe_waehlen);
  -- bez jezika → glavna skupina igre. Pitanja te skupine kakva jesu (glavna = full_day, ostale = daily_offer_gruppe_content), bez prijevoda;
  -- skupina bez pitanja toga dana → prazno. Najčešći odgovori među igračima jezika skupine.
  zg as (
    select x.haupt, coalesce(x.w, x.haupt) as zg,
           (select z.sprache from public.zielgruppen z where z.id = coalesce(x.w, x.haupt)) as sprache
      from (select (select s.zielgruppe from public.spiele s join public.daily_offers o on o.igra = s.id where o.id = p_offer) as haupt,
                   case when left(p_sprache, 2) ~ '^[a-z]{2}$' then public.zielgruppe_waehlen(null, array[p_sprache]) end as w) x
  ),
  tag as (
    select case when zg.zg is not distinct from zg.haupt then coalesce(c.full_day -> 'fragen', c.full_day -> 'hin', '[]'::jsonb)
                else coalesce((select g.fragen from public.daily_offer_gruppe_content g where g.daily_offer_id = p_offer and g.zielgruppe = zg.zg), '[]'::jsonb)
           end as fr
      from public.daily_offer_content c, zg
     where c.daily_offer_id = p_offer
  ),
  basis as (
    select 'hin'::text as dir, t.ord::int as pos, t.q, false as lokal
      from tag, jsonb_array_elements(tag.fr) with ordinality as t(q, ord)
  ),
  -- 45-K6a: lokalna pitanja koja su se pojavila = pitanja u brojaču dana koja nisu u osnovnom setu (samo glavna skupina)
  lokal as (
    select z.direction::text as dir, z.pos::int as pos,
           public.frage_aus_tag(p_offer, z.question_id) as q, true as lokal
      from public.frage_zaehler z, zg
     where z.daily_offer_id = p_offer and z.n_total > 0 and zg.zg is not distinct from zg.haupt
       and not exists (select 1 from basis b where b.dir = z.direction::text and b.q ->> 'id' = z.question_id)
  ),
  alle as (select * from basis union all select * from lokal where q is not null),
  quote as (
    select z.direction::text as dir, z.question_id, z.n_total, z.treffer
      from public.frage_zaehler z
     where z.daily_offer_id = p_offer
  )
  select coalesce(jsonb_agg(
    jsonb_build_object(
      'richtung', al.dir,
      'position', al.pos,
      'lokal', al.lokal,
      'id', al.q ->> 'id',
      'frage', al.q ->> 'frage',
      'grenzen', al.q ->> 'grenzen',
      'bereich', al.q ->> 'bereich',
      'schwierigkeit', al.q ->> 'schwierigkeit',
      'ort', al.q ->> 'ort',
      'anzahl_antworten', jsonb_array_length(coalesce(al.q -> 'antworten', '[]'::jsonb)),
      'fahrten', coalesce(qu.n_total, 0),
      'treffer', case when p_mit_stat then qu.treffer end,
      'treffer_prozent', case when p_mit_stat and qu.n_total >= (k.c ->> 'min_prozent')::int
                              then round(100.0 * qu.treffer / qu.n_total, 1) end,
      'top', case when p_mit_stat then (
        select coalesce(jsonb_agg(jsonb_build_object(
                 'antwort', coalesce(public.katalog_antwort_text(s.antwort_kod, zg.sprache, al.q ->> 'id'), s.canonical),
                 'prozent', case when s.n_total >= (k.c ->> 'min_prozent')::int then round(100 * s.share, 1) end)
               order by s.n desc, s.canonical), '[]'::jsonb)
          from (
            select st.*
              from public.answer_daily_stats st
             where st.daily_offer_id = p_offer
               and st.direction::text = al.dir
               and st.question_id = al.q ->> 'id'
               and st.sprache = zg.sprache
               and (
                 exists (select 1 from jsonb_array_elements(coalesce(al.q -> 'antworten', '[]'::jsonb)) x
                          where x ->> 'n' = st.canonical)
                 or exists (select 1 from public.answer_rules ru
                             where ru.question_id = st.question_id and ru.kind = 'dauerhaft' and ru.canonical = st.canonical)
                 or st.n >= (k.c ->> 'min_spieler')::int)
             order by st.n desc, st.canonical
             limit (k.c ->> 'top')::int
          ) s) end)
    order by (al.dir = 'rueck'), al.pos, al.lokal), '[]'::jsonb)
    from alle al
    cross join k
    cross join zg
    left join quote qu on qu.dir = al.dir and qu.question_id = al.q ->> 'id'
$function$;

CREATE OR REPLACE FUNCTION public.reisen_tag(p_datum date, p_spiel text DEFAULT 'de'::text, p_sprache text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_o public.daily_offers;
  v_n integer;
  v_ok boolean;
  v_fragen jsonb;
  v_stat jsonb;
  v_stand timestamptz;
begin
  if not public.reisen_offen(p_datum, p_spiel) then return null; end if;
  select * into v_o from public.daily_offers
   where igra = p_spiel and game_date = p_datum and status = 'published';
  if not found then return null; end if;

  v_n := public.reisen_fahrten(v_o.id);
  v_ok := v_n >= (public.reisen_konst() ->> 'min_tag')::int;
  v_fragen := public.reisen_fragen(v_o.id, v_ok, p_sprache); -- 65-06: pitanja i odgovori na jeziku zahtjeva
  select computed_at into v_stand from public.daily_summary where daily_offer_id = v_o.id;

  if v_ok then
    -- 45-K6a: iz brojača dana (fahrt_histogramm K2, daily_summary K5b) – vožnje dana se ne čitaju
    select jsonb_build_object(
             'rueck', coalesce(hr.n, 0),
             'meister', public.reisen_zelle(coalesce(ds.meister, 0)::bigint),
             'radar_hin', public.reisen_zelle(coalesce(hh.radar, 0)::bigint),
             'radar_rueck', public.reisen_zelle(coalesce(hr.radar, 0)::bigint),
             'richtungen', (select coalesce(jsonb_object_agg(x.key, public.reisen_zelle((x.value #>> '{}')::bigint)), '{}'::jsonb)
                              from jsonb_each(coalesce(ds.richtungen, '{}'::jsonb)) x),
             'hin', public.reisen_histogramm(v_o.id, 'hin'),
             'rueck_hist', case when coalesce(hr.n, 0) >= (public.reisen_konst() ->> 'min_tag')::int
                                then public.reisen_histogramm(v_o.id, 'rueck') end)
      into v_stat
      from (select 1) e
      left join public.fahrt_histogramm hh on hh.daily_offer_id = v_o.id and hh.dir = 'hin'
      left join public.fahrt_histogramm hr on hr.daily_offer_id = v_o.id and hr.dir = 'rueck'
      left join public.daily_summary ds on ds.daily_offer_id = v_o.id;
  end if;

  return jsonb_build_object(
    'datum', p_datum,
    'tag', v_o.day_no,
    'stationen', to_jsonb(v_o.stations),
    -- 61-05: trasa dana (format 3: von, ziel, trasse); Worker i dalje dobiva mapu "von>ziel"
    'trassen', coalesce(v_o.public_day -> 'trassen',
                        jsonb_build_object((v_o.public_day ->> 'von') || '>' || (v_o.public_day ->> 'ziel'), v_o.public_day -> 'trasse')),
    'endgueltig', p_datum < public.game_today(p_spiel) - 1,  -- od dana +2 se više ništa ne preračunava
    'stand', coalesce(v_stand, now()),
    'fahrten', v_n,
    'statistik_ok', v_ok,
    'statistik', v_stat,
    'fragen', v_fragen,
    'schwerste', case when v_ok then public.reisen_schwerste(v_fragen) end,
    'vortag', (select max(o2.game_date) from public.daily_offers o2
                where o2.igra = p_spiel and o2.status = 'published' and o2.game_date < p_datum),
    'folgetag', (select min(o2.game_date) from public.daily_offers o2
                  where o2.igra = p_spiel and o2.status = 'published' and o2.game_date > p_datum
                    and public.reisen_offen(o2.game_date, p_spiel)),
    'konst', public.reisen_konst()
  );
end;
$function$;

CREATE OR REPLACE FUNCTION public.reisen_uebersicht(p_spiel text DEFAULT 'de'::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_heute public.daily_offers;
  v_gestern date;
  v_g jsonb;
begin
  select * into v_heute from public.daily_offers
   where igra = p_spiel and status = 'published' and game_date = public.game_today(p_spiel);

  select max(o.game_date) into v_gestern from public.daily_offers o
   where o.igra = p_spiel and o.status = 'published' and public.reisen_offen(o.game_date, p_spiel);
  v_g := public.reisen_tag(v_gestern, p_spiel);

  return jsonb_build_object(
    'heute', case when v_heute.id is not null then
               jsonb_build_object('datum', v_heute.game_date, 'tag', v_heute.day_no, 'stationen', to_jsonb(v_heute.stations)) end,
    'gestern', case when v_g is not null then
                 jsonb_build_object('datum', v_g -> 'datum', 'tag', v_g -> 'tag', 'stationen', v_g -> 'stationen',
                                    'fahrten', case when (v_g ->> 'statistik_ok')::boolean then v_g -> 'fahrten' end,
                                    'statistik_ok', v_g -> 'statistik_ok', 'schwerste', v_g -> 'schwerste') end,
    'letzte', (select coalesce(jsonb_agg(e order by e ->> 'datum' desc), '[]'::jsonb)
                 from (select e from jsonb_array_elements(public.reisen_archiv(null, p_spiel)) e limit 7) z),
    'monate', (select coalesce(jsonb_agg(jsonb_build_object('monat', m.monat, 'tage', m.n) order by m.monat desc), '[]'::jsonb)
                 from (select to_char(o.game_date, 'YYYY-MM') as monat, count(*) as n
                         from public.daily_offers o
                        where o.igra = p_spiel and o.status = 'published' and public.reisen_offen(o.game_date, p_spiel)
                        group by 1) m),
    'konst', public.reisen_konst()
  );
end;
$function$;

CREATE OR REPLACE FUNCTION public.spieler_karte(p_user uuid)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
  k jsonb := public.duell_konst();
  pr public.profiles;
  v_abo boolean;
  v_stufe text;
  v_liga boolean;
  v_nah boolean;
  v_privat boolean;
  v_ich boolean;
begin
  if v_uid is null then raise exception 'spieler_karte_ohne_sitzung' using errcode = 'P0001'; end if;
  select * into pr from public.profiles where id = p_user;
  if pr.id is null then raise exception 'spieler_karte_unbekannt' using errcode = 'P0001'; end if;
  v_ich := p_user = v_uid;
  v_abo := public.recht(v_uid, 'premium');
  v_stufe := case when v_abo then 'abo' when public.ist_angemeldet(v_uid) then 'konto' else 'gast' end;
  v_liga := v_ich or exists (select 1 from public.liga_mitglieder m1
                               join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id
                               join public.ligen l on l.id = m1.liga_id and l.archiviert_at is null
                              where m1.user_id = v_uid and m2.user_id = p_user);
  v_nah := v_liga or exists (select 1 from public.duelle d
                              where (d.spieler_a = v_uid and d.spieler_b = p_user) or (d.spieler_a = p_user and d.spieler_b = v_uid));
  v_privat := coalesce(pr.statistik_privat, false) and not v_ich;
  return jsonb_build_object(
    'user', p_user,
    'name', public.anzeige_name(p_user),
    'ich', v_ich,
    'gast', not public.ist_angemeldet(p_user),
    'sicht', v_stufe,
    'stufe', public.fs_stufe(public.fs_summe(p_user)) - 'naechste',
    'abzeichen', public.abzeichen_info(p_user),
    'duell', coalesce((select jsonb_build_object('rating', w.rating, 'duelle', w.duelle, 'siege', w.siege, 'remis', w.remis, 'niederlagen', w.niederlagen)
                         from public.duell_wertung w where w.user_id = p_user),
                      jsonb_build_object('rating', (k->>'elo_start')::int, 'duelle', 0, 'siege', 0, 'remis', 0, 'niederlagen', 0)),
    'ligen', case when v_liga and not v_ich then coalesce((
               select jsonb_agg(jsonb_build_object('id', l.id, 'name', l.name) order by l.name)
                 from public.ligen l
                 join public.liga_mitglieder m1 on m1.liga_id = l.id and m1.user_id = v_uid
                 join public.liga_mitglieder m2 on m2.liga_id = l.id and m2.user_id = p_user
                where l.archiviert_at is null), '[]'::jsonb) else '[]'::jsonb end,
    'blockiert', exists (select 1 from public.blockiert b where b.user_id = v_uid and b.blockiert = p_user),
    'duell_offen', (select d.id from public.duelle d
                     where d.status in ('angefragt', 'angebot', 'laeuft')
                       and least(d.spieler_a, d.spieler_b) = least(v_uid, p_user) and greatest(d.spieler_a, d.spieler_b) = greatest(v_uid, p_user)
                     limit 1),
    -- Konto i Abo
    'bahnpunkte', case when v_stufe <> 'gast' then public.fs_summe(p_user) end,
    'heimat', case when v_stufe <> 'gast' and v_nah then coalesce(nullif(pr.heimat_ort, ''), pr.heimat_station) end,
    'heimat_station', case when v_stufe <> 'gast' and v_nah and coalesce(pr.heimat_ort, '') = '' then pr.heimat_station end,
    'h2h', case when v_stufe <> 'gast' and not v_ich then
             (select jsonb_build_object('s', count(*) filter (where b.erg = 's'), 'r', count(*) filter (where b.erg = 'r'),
                                        'n', count(*) filter (where b.erg = 'n'))
                from public.duell_beendete(v_uid) b where b.gegner = p_user) end,
    'heute', case when v_stufe <> 'gast' and v_liga then
               (select jsonb_build_object('von', j.origin, 'nach', j.destination, 'station', j.hin_result->>'station',
                                          'km', (j.hin_result->>'km')::numeric, 'radar', coalesce((j.hin_result->>'radar')::boolean, false),
                                          'proz', case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else (j.hin_result->>'proz')::numeric end)
                  from public.daily_offers o
                  join public.journeys j on j.daily_offer_id = o.id and j.owner_id = p_user and j.superseded_at is null
                 where o.igra = public.standard_spiel() and o.game_date = public.game_today() limit 1) end,
    -- samo Abo, osim ako je igrač sakrio detaljnu statistiku
    'privat', v_privat and v_stufe = 'abo',
    'details', case when v_stufe = 'abo' and not v_privat then jsonb_build_object(
                 'fahrten', (select count(*) from public.journeys j where j.owner_id = p_user and j.superseded_at is null and j.hin_result is not null),
                 'schnitt', (select round(avg(case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else (j.hin_result->>'proz')::numeric end), 1)
                               from public.journeys j where j.owner_id = p_user and j.superseded_at is null and j.hin_result is not null),
                 'beste', (select max((j.hin_result->>'proz')::numeric) from public.journeys j
                            where j.owner_id = p_user and j.superseded_at is null and not coalesce((j.hin_result->>'radar')::boolean, false)),
                 'treffer', (select case when count(*) > 0 then round((count(*) filter (where a.richtig))::numeric / count(*), 3) end
                               from public.duell_antworten a where a.user_id = p_user and a.richtig is not null),
                 'thema', (select jsonb_build_object('bereich', t.bereich, 'n', t.n, 'r', t.r) from public.duell_themen_stat(p_user) t
                            where t.n >= 6 order by t.r::numeric / t.n desc, t.n desc limit 1)) end
  );
end;
$function$;

CREATE OR REPLACE FUNCTION public.statistik_aktiv(p_von date, p_bis date)
 RETURNS TABLE(user_id uuid, datum date, spiel text)
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select j.owner_id, o.game_date, o.igra
    from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
   where j.superseded_at is null and o.game_date between p_von and p_bis
  union
  select a.user_id, (a.gezeigt_um at time zone public.standard_zone())::date, 'duell'
    from public.duell_antworten a
   where a.gezeigt_um >= public.statistik_tagesbeginn(p_von)
     and a.gezeigt_um < public.statistik_tagesbeginn(p_bis + 1)
$function$;

CREATE OR REPLACE FUNCTION public.statistik_fahrt(p_journey uuid)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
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
  select o.game_date, o.igra into v_datum, v_spiel from public.daily_offers o where o.id = j.daily_offer_id;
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
$function$;

CREATE OR REPLACE FUNCTION public.statistik_fahrzeuge_werte(p_d date)
 RETURNS TABLE(spiel text, fahrzeug text, anzeigen integer, spieler integer)
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select o.igra, a.vehicle, count(*)::integer, count(distinct j.owner_id)::integer
    from public.journey_answers a
    join public.journeys j on j.id = a.journey_id
    join public.daily_offers o on o.id = j.daily_offer_id
   where j.superseded_at is null and o.game_date = p_d and a.vehicle is not null and a.answer_index is not null
     and coalesce((j.hin_result->>'testdaten')::boolean, false) = false
     and public.partner_zaehlt(j.owner_id)
   group by o.igra, a.vehicle
$function$;

CREATE OR REPLACE FUNCTION public.statistik_tag_aktivzahlen(p_d date)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_n integer;
  v_x date;
begin
  -- redak dana za 'alle' i svaku ligu koja je taj dan imala igru (i bez ijedne vožnje)
  insert into public.statistik_tag (datum, spiel, werte, berechnet)
  select p_d, z.spiel, '{}'::jsonb, now()
    from (select 'alle' as spiel union select o.igra from public.daily_offers o where o.game_date = p_d) z
  on conflict (datum, spiel) do nothing;

  update public.statistik_tag st
     set werte = jsonb_build_object('aktive', 0, 'neue', 0, 'fahrten', 0, 'fahrten_rueck', 0, 'perfekt', 0) || st.werte || jsonb_build_object(
           'wau', (select count(distinct t.user_id) from public.aktiv_tag t where t.spiel = st.spiel and t.datum between p_d - 6 and p_d),
           'mau', (select count(distinct t.user_id) from public.aktiv_tag t where t.spiel = st.spiel and t.datum between p_d - 29 and p_d),
           'spieler_gesamt', (select count(*) from public.aktiv_erst e where e.spiel = st.spiel and e.datum <= p_d))
   where st.datum = p_d;

  -- povratak: igrači čiji je prvi dan bio prije 1 / 7 / 30 dana – koliko ih je aktivno na dan p_d (isti opseg: liga ili 'alle')
  foreach v_n in array array[1, 7, 30] loop
    v_x := p_d - v_n;
    update public.statistik_tag st
       set werte = st.werte || jsonb_build_object(
             'rk_d' || v_n || '_n', (select count(*) from public.aktiv_erst e where e.spiel = st.spiel and e.datum = v_x),
             'rk_d' || v_n, (select count(*) from public.aktiv_erst e
                               join public.aktiv_tag t on t.user_id = e.user_id and t.spiel = e.spiel and t.datum = p_d
                              where e.spiel = st.spiel and e.datum = v_x))
     where st.datum = v_x;
  end loop;
end;
$function$;

CREATE OR REPLACE FUNCTION public.statistik_tag_werte(p_d date, p_spiel text DEFAULT 'alle'::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_beg timestamptz := public.statistik_tagesbeginn(p_d);
  v_end timestamptz := public.statistik_tagesbeginn(p_d + 1);
  w jsonb;
  v_fahrt jsonb;
begin
  -- vožnje toga dana (za 'alle' sve igre)
  select jsonb_build_object(
           'fahrten', count(*),
           'fahrten_rueck', count(*) filter (where j.rueck_completed_at is not null),
           'fahrer', count(distinct j.owner_id),
           'km_schnitt', round(avg((j.hin_result->>'km')::numeric) filter (where not coalesce((j.hin_result->>'radar')::boolean, false)), 1),
           'proz_schnitt', round(avg((j.hin_result->>'proz')::numeric) filter (where not coalesce((j.hin_result->>'radar')::boolean, false)), 1),
           'perfekt', count(*) filter (where not coalesce((j.hin_result->>'radar')::boolean, false) and (
                        select count(*) >= 6 and count(*) = count(a.answer_index) from public.journey_answers a
                         where a.journey_id = j.id and a.direction = 'hin')))
    into v_fahrt
    from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
   where j.superseded_at is null and o.game_date = p_d and (p_spiel = 'alle' or o.igra = p_spiel);

  if p_spiel <> 'alle' then
    -- igra: aktivni = vozači te igre; novi = prva vožnja u toj igri
    return v_fahrt || jsonb_build_object(
      'aktive', v_fahrt->'fahrer',
      'neue', (select count(*) from (
                 select j.owner_id from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
                  where j.superseded_at is null and o.igra = p_spiel
                  group by j.owner_id having min(o.game_date) = p_d) x));
  end if;

  with akt as (select distinct a.user_id from public.statistik_aktiv(p_d, p_d) a),
       neu as (select k.user_id from akt k
                where not exists (select 1 from public.journeys j join public.daily_offers o on o.id = j.daily_offer_id
                                   where j.owner_id = k.user_id and j.superseded_at is null and o.game_date < p_d)
                  and not exists (select 1 from public.duell_antworten a where a.user_id = k.user_id and a.gezeigt_um < v_beg)),
       ser as (select u, max(g) ende, count(*) n from (
                 select u, g, g - (row_number() over (partition by u order by g))::int grp
                   from (select distinct j.owner_id u, o.game_date g from public.journeys j
                           join public.daily_offers o on o.id = j.daily_offer_id
                          where j.superseded_at is null and o.game_date between p_d - 400 and p_d) d) x
                group by u, grp)
  select jsonb_build_object(
           'aktive', (select count(*) from akt),
           'neue', (select count(*) from neu),
           'aktive_gaeste', (select count(*) from akt k join auth.users u on u.id = k.user_id where u.is_anonymous),
           'aktive_angemeldet', (select count(*) from akt k join auth.users u on u.id = k.user_id where not u.is_anonymous),
           'wau', (select count(distinct a.user_id) from public.statistik_aktiv(p_d - 6, p_d) a),
           'mau', (select count(distinct a.user_id) from public.statistik_aktiv(p_d - 29, p_d) a),
           'duell_spieler', (select count(distinct a.user_id) from public.duell_antworten a
                              where a.gezeigt_um >= v_beg and a.gezeigt_um < v_end),
           'duelle_neu', (select count(*) from public.duelle d where d.erstellt >= v_beg and d.erstellt < v_end),
           'duelle_beendet', (select count(*) from public.duelle d
                               where d.status = 'beendet' and d.beendet >= v_beg and d.beendet < v_end),
           'serie_7', (select count(*) from ser where ende = p_d and n >= 7),
           'serie_30', (select count(*) from ser where ende = p_d and n >= 30),
           'antworten_neu', (select count(*) from public.answer_reviews r where r.created_at >= v_beg and r.created_at < v_end),
           'moderiert', (select count(*) from public.answer_reviews r
                          where not r.auto and r.decided_at >= v_beg and r.decided_at < v_end),
           'ligen_neu', (select count(*) from public.ligen l where l.created_at >= v_beg and l.created_at < v_end),
           'ligen_aktiv', (select count(*) from public.ligen l
                            where l.created_at < v_end and (l.archiviert_at is null or l.archiviert_at >= v_end)),
           'liga_beitritte', (select count(*) from public.liga_mitglieder m where m.beigetreten_at >= v_beg and m.beigetreten_at < v_end),
           'liga_mitglieder', (select count(distinct m.user_id) from public.liga_mitglieder m where m.beigetreten_at < v_end),
           'abo_aktiv', (select count(distinct e.user_id) from public.entitlements e
                          where e.source = 'abo' and e.status in ('active', 'grace')
                            and e.starts_at < v_end and (e.ends_at is null or e.ends_at >= v_end)))
    into w;
  return v_fahrt || w;
end;
$function$;

CREATE OR REPLACE FUNCTION public.tag_gruppe_erstellen(p_spiel text, p_datum date, p_zielgruppe text, p_ersetzen boolean DEFAULT false)
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_offer bigint;
  v_sp text;
  v_runde int;
  v_nr int;
  v_paket text[];
  v_fragen jsonb;
  v_versuch int := 0;
begin
  select o.id into v_offer from public.daily_offers o where o.igra = p_spiel and o.game_date = p_datum;
  if v_offer is null then return 'kein_tag'; end if;
  if exists (select 1 from public.spiele s where s.id = p_spiel and s.zielgruppe = p_zielgruppe) then return 'hauptgruppe'; end if;
  select z.sprache into v_sp from public.zielgruppen z where z.id = p_zielgruppe;
  if v_sp is null then raise exception 'nepoznata ciljna skupina %', p_zielgruppe; end if;

  if exists (select 1 from public.daily_offer_gruppe g where g.daily_offer_id = v_offer and g.zielgruppe = p_zielgruppe) then
    if not p_ersetzen then return 'vorhanden'; end if;
    if exists (select 1 from public.journeys j where j.daily_offer_id = v_offer and j.zielgruppe = p_zielgruppe) then return 'gesperrt'; end if;
    delete from public.daily_offer_gruppe g where g.daily_offer_id = v_offer and g.zielgruppe = p_zielgruppe;
  end if;

  loop
    select p.runde, p.nr, p.fragen into v_runde, v_nr, v_paket
      from public.tag_pakete p
     where p.spiel = p_spiel and p.zielgruppe = p_zielgruppe
       and not exists (select 1 from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
                        where o.igra = p_spiel and g.zielgruppe = p_zielgruppe and g.runde = p.runde and g.nr = p.nr)
     order by p.runde, p.nr
     limit 1;
    exit when found;
    v_versuch := v_versuch + 1;
    if v_versuch > 3 then raise exception 'nema paketa za % (%)', p_zielgruppe, p_spiel; end if;
    perform public.katalog_stufen_aktualisieren();
    perform public.pakete_erzeugen(p_spiel, p_zielgruppe);
  end loop;

  v_fragen := public.tag_fragen_bauen(v_paket, v_sp);
  if coalesce(jsonb_array_length(v_fragen), 0) <> 8 then
    raise exception '% %: paket ima % pitanja s tekstom umjesto 8', p_zielgruppe, p_datum, coalesce(jsonb_array_length(v_fragen), 0);
  end if;
  perform public.tag_gruppe_speichern(v_offer, p_zielgruppe, v_runde, v_nr, v_paket, v_fragen);
  return 'neu';
end;
$function$;

CREATE OR REPLACE FUNCTION public.tag_gruppe_speichern(p_offer bigint, p_zielgruppe text, p_runde integer, p_nr integer, p_paket text[], p_fragen jsonb)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_o public.daily_offers;
begin
  select * into v_o from public.daily_offers where id = p_offer;
  insert into public.daily_offer_gruppe as g (daily_offer_id, zielgruppe, runde, nr, paket, fragen, plan_version, updated_at)
  values (p_offer, p_zielgruppe, p_runde, p_nr, p_paket, public.tag_fragen_oeffentlich(p_fragen), left(md5(p_fragen::text), 12), now())
  on conflict (daily_offer_id, zielgruppe) do update set
    runde = excluded.runde, nr = excluded.nr, paket = excluded.paket, fragen = excluded.fragen,
    plan_version = excluded.plan_version, updated_at = now();
  insert into public.daily_offer_gruppe_content as c (daily_offer_id, zielgruppe, fragen, updated_at)
  values (p_offer, p_zielgruppe, p_fragen, now())
  on conflict (daily_offer_id, zielgruppe) do update set fragen = excluded.fragen, updated_at = now();

  delete from public.katalog_objave where spiel = v_o.igra and tag = v_o.day_no and zielgruppe = p_zielgruppe;
  insert into public.katalog_objave (edition, zielgruppe, code, spiel, tag, datum)
  select f.edition, f.zielgruppe, f.code, v_o.igra, v_o.day_no, v_o.game_date
    from unnest(p_paket) k(kat_id) join public.katalog_fragen f on f.kat_id = k.kat_id
  on conflict do nothing;
end;
$function$;

CREATE OR REPLACE FUNCTION public.tag_gruppe_waehlen(p_offer bigint, p_sprache text)
 RETURNS text
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select g.zielgruppe
    from public.daily_offer_gruppe g
    join public.zielgruppen z on z.id = g.zielgruppe
    join public.daily_offers o on o.id = g.daily_offer_id
    join public.spiele s on s.id = o.igra
   where g.daily_offer_id = p_offer and z.sprache = left(lower(coalesce(p_sprache, '')), 2)
     and g.zielgruppe is distinct from s.zielgruppe
   order by z.sortierung, z.id
   limit 1;
$function$;

CREATE OR REPLACE FUNCTION public.tage_gruppe(p_spiel text, p_sprache text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select coalesce(jsonb_agg(jsonb_build_object('tag', o.day_no, 'zielgruppe', g.zielgruppe, 'fragen', g.fragen) order by o.day_no), '[]'::jsonb)
    from public.daily_offers o
    join public.daily_offer_gruppe g on g.daily_offer_id = o.id and g.zielgruppe = public.tag_gruppe_waehlen(o.id, p_sprache)
   where o.igra = p_spiel and o.status <> 'draft' and o.game_date <= public.game_today(p_spiel);
$function$;

CREATE OR REPLACE FUNCTION public.tage_gruppe_zg(p_spiel text, p_zielgruppe text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select jsonb_build_object(
    'haupt', exists (select 1 from public.spiele s where s.id = p_spiel and s.zielgruppe = p_zielgruppe),
    'tage', coalesce((
      select jsonb_agg(jsonb_build_object('tag', o.day_no, 'zielgruppe', g.zielgruppe, 'fragen', g.fragen) order by o.day_no)
        from public.daily_offers o
        join public.daily_offer_gruppe g on g.daily_offer_id = o.id and g.zielgruppe = p_zielgruppe
        join public.spiele s on s.id = o.igra
       where o.igra = p_spiel and o.status <> 'draft' and o.game_date <= public.game_today(p_spiel)
         and g.zielgruppe is distinct from s.zielgruppe), '[]'::jsonb));
$function$;

CREATE OR REPLACE FUNCTION public.wissen_fahrt(p_journey uuid)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_user uuid;
  v_liga text;
  v_a jsonb;          -- odgovori vožnje (isti oblik kao v_a u meine_statistik, bez udjela drugih)
  v_delta jsonb;
  v_li jsonb;
  v_rak jsonb;
  v_feh jsonb;
  v_km jsonb;
  v_lang jsonb;
  v_schnell jsonb;
  -- najbolji mogući udio km po odgovoru = km_anteil_max iz content/regeln.yaml (0,125) – kao u meine_statistik
  c_max constant numeric := 0.125;
begin
  select q.owner_id, q.igra, jsonb_agg(q.z order by q.pos)
    into v_user, v_liga, v_a
    from (
      select jj.owner_id, o.igra, a.position as pos,
             jsonb_build_object(
               'pos', a.position, 'd', o.game_date,
               'antwort', a.canonical, 'kod', a.antwort_kod, 'q', a.question_id, 'km', a.km,   -- 63-03d: šifre uz tekst 'fz', a.vehicle, 'erk', a.recognition,
               'roh', nullif(btrim(a.raw_answer), ''), 'vers', jsonb_array_length(coalesce(a.attempts, '[]'::jsonb)),
               'zuletzt', nullif(btrim(a.attempts->-1->>'text'), ''),
               -- vrijeme odgovora: od prethodnog odgovora (ili od početka vožnje)
               's', extract(epoch from a.answered_at
                      - coalesce(max(a.answered_at) over (order by a.position rows between unbounded preceding and 1 preceding), jj.hin_started_at)),
               'bereich', (select e->>'bereich' from jsonb_array_elements(coalesce(o.public_day->'fragen', o.public_day->'hin')) e where e->>'id' = a.question_id limit 1),
               'gruppe', substring(a.question_id from '^kat_(?:[a-z]+_)?e[0-9]{2}_([0-9]{2})_[0-9]{2}_[0-9]{2}$'),
               'frage', coalesce((select e->>'frage' from jsonb_array_elements(coalesce(o.public_day->'fragen', o.public_day->'hin')) e where e->>'id' = a.question_id limit 1),
                                 a.question_id),
               'anteil', case when a.canonical is null then 0
                              else least(1, a.km / nullif(c_max * nullif(coalesce(o.public_day->'trasse'->>'km', o.public_day->'trassen'->(jj.origin || '>' || jj.destination)->>'km'), '')::numeric, 0)) end
             ) as z
        from public.journey_answers a
        join public.journeys jj on jj.id = a.journey_id
        join public.daily_offers o on o.id = jj.daily_offer_id
       where a.journey_id = p_journey and a.direction = 'hin' and jj.superseded_at is null
    ) q
   group by q.owner_id, q.igra;
  if v_a is null or v_user is null then return; end if;

  select jsonb_build_object(
           'gesamt', count(*),
           'richtig', count(*) filter (where x->>'antwort' is not null),
           'leer', count(*) filter (where x->>'antwort' is null),
           'verziehen', count(*) filter (where x->>'antwort' is not null and coalesce(x->>'erk', '') <> 'exakt'),
           'erste', count(*) filter (where x->>'antwort' is not null and (x->>'vers')::int = 0),
           'versuche', coalesce(sum((x->>'vers')::int + case when x->>'antwort' is not null then 1 else 0 end), 0),
           'falsch', count(*) filter (where x->>'antwort' is null and coalesce(x->>'roh', x->>'zuletzt') is not null),
           'ohne', count(*) filter (where x->>'antwort' is null and coalesce(x->>'roh', x->>'zuletzt') is null),
           'zeit_n', count(*) filter (where (x->>'s')::numeric between 1 and 120),
           'zeit_s', coalesce(sum((x->>'s')::numeric) filter (where (x->>'s')::numeric between 1 and 120), 0),
           'raketen', count(*) filter (where x->>'fz' = 'rakete'))
    into v_delta
    from jsonb_array_elements(v_a) x;

  v_delta := v_delta || jsonb_build_object(
    'bereiche', coalesce((
      select jsonb_object_agg(b.bereich, jsonb_build_object('n', b.n, 'anteil', b.anteil, 'leer', b.leer, 'richtig', b.richtig,
               'gruppen', coalesce((select jsonb_object_agg(g.gruppe, jsonb_build_object('n', g.n, 'anteil', g.anteil, 'richtig', g.richtig))
                                      from (select y->>'gruppe' as gruppe, count(*) as n,
                                                   sum(coalesce((y->>'anteil')::numeric, 0)) as anteil,
                                                   count(*) filter (where y->>'antwort' is not null) as richtig
                                              from jsonb_array_elements(v_a) y
                                             where y->>'bereich' = b.bereich and y->>'gruppe' is not null group by 1) g), '{}'::jsonb)))
        from (select x->>'bereich' as bereich, count(*) as n,
                     sum(coalesce((x->>'anteil')::numeric, 0)) as anteil,
                     count(*) filter (where x->>'antwort' is null) as leer,
                     count(*) filter (where x->>'antwort' is not null) as richtig
                from jsonb_array_elements(v_a) x where x->>'bereich' is not null group by 1) b), '{}'::jsonb),
    'fahrzeuge', coalesce((select jsonb_object_agg(t.fz, t.n) from (
                    select x->>'fz' as fz, count(*) as n from jsonb_array_elements(v_a) x where x->>'fz' is not null group by 1) t), '{}'::jsonb),
    'positionen', coalesce((select jsonb_object_agg(t.p, jsonb_build_object('n', t.n, 'km', t.km, 'anteil', t.anteil)) from (
                    select x->>'pos' as p, count(*) as n, sum(coalesce((x->>'km')::numeric, 0)) as km,
                           sum(coalesce((x->>'anteil')::numeric, 0)) as anteil
                      from jsonb_array_elements(v_a) x group by 1) t), '{}'::jsonb),
    'buchstaben', coalesce((select jsonb_object_agg(t.b, t.n) from (
                    select upper(left(x->>'antwort', 1)) as b, count(*) as n
                      from jsonb_array_elements(v_a) x where coalesce(x->>'antwort', '') <> '' group by 1) t), '{}'::jsonb));

  -- liste: novo iz ove vožnje
  select jsonb_agg(jsonb_build_object('d', x->>'d', 'antwort', x->>'antwort', 'frage', x->>'frage') || jsonb_strip_nulls(jsonb_build_object('kod', x->'kod', 'q', x->'q')) order by (x->>'pos')::int desc)
    into v_rak from jsonb_array_elements(v_a) x where x->>'fz' = 'rakete';
  select jsonb_agg(jsonb_build_object('d', x->>'d', 'frage', x->>'frage', 'text', coalesce(x->>'roh', x->>'zuletzt')) || jsonb_strip_nulls(jsonb_build_object('q', x->'q')) order by (x->>'pos')::int desc)
    into v_feh from jsonb_array_elements(v_a) x where x->>'antwort' is null and coalesce(x->>'roh', x->>'zuletzt') is not null;
  select jsonb_build_object('antwort', x->>'antwort', 'frage', x->>'frage', 'km', (x->>'km')::numeric, 'd', x->>'d') || jsonb_strip_nulls(jsonb_build_object('kod', x->'kod', 'q', x->'q'))
    into v_km from jsonb_array_elements(v_a) x where x->>'antwort' is not null
   order by (x->>'km')::numeric desc limit 1;
  select jsonb_build_object('antwort', x->>'antwort', 'frage', x->>'frage', 'd', x->>'d') || jsonb_strip_nulls(jsonb_build_object('kod', x->'kod', 'q', x->'q'))
    into v_lang from jsonb_array_elements(v_a) x where x->>'antwort' is not null
   order by char_length(x->>'antwort') desc limit 1;
  select jsonb_build_object('antwort', x->>'antwort', 'frage', x->>'frage', 's', (x->>'s')::numeric, 'd', x->>'d') || jsonb_strip_nulls(jsonb_build_object('kod', x->'kod', 'q', x->'q'))
    into v_schnell from jsonb_array_elements(v_a) x where x->>'antwort' is not null and (x->>'s')::numeric between 0.5 and 120
   order by (x->>'s')::numeric asc limit 1;

  select w.listen into v_li from public.spieler_wissen w where w.user_id = v_user and w.spiel = v_liga for update;
  v_li := coalesce(v_li, '{}'::jsonb);
  v_li := jsonb_strip_nulls(v_li || jsonb_build_object(
    'raketen', (select jsonb_agg(t.e order by t.i) from (
                  select u.e, u.i from jsonb_array_elements(coalesce(v_rak, '[]'::jsonb) || coalesce(v_li->'raketen', '[]'::jsonb)) with ordinality u(e, i)
                   order by u.i limit 30) t),
    'fehler', (select jsonb_agg(t.e order by t.i) from (
                 select u.e, u.i from jsonb_array_elements(coalesce(v_feh, '[]'::jsonb) || coalesce(v_li->'fehler', '[]'::jsonb)) with ordinality u(e, i)
                  order by u.i limit 5) t),
    'meiste_km', case when v_km is not null and (v_li->'meiste_km' is null or (v_km->>'km')::numeric >= (v_li->'meiste_km'->>'km')::numeric)
                      then v_km else v_li->'meiste_km' end,
    'laengste', case when v_lang is not null and (v_li->'laengste' is null
                          or char_length(v_lang->>'antwort') >= char_length(v_li->'laengste'->>'antwort'))
                     then v_lang else v_li->'laengste' end,
    'schnellste', case when v_schnell is not null and (v_li->'schnellste' is null or (v_schnell->>'s')::numeric < (v_li->'schnellste'->>'s')::numeric)
                       then v_schnell else v_li->'schnellste' end));

  insert into public.spieler_wissen as w (user_id, spiel, werte, listen)
  values (v_user, v_liga, v_delta, v_li)
  on conflict (user_id, spiel) do update set
    werte = public.jsonb_plus(w.werte, excluded.werte),
    listen = excluded.listen,
    aktualisiert = now();
end;
$function$;

CREATE OR REPLACE FUNCTION public.wissen_nacht()
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_heute date := public.game_today();
  v_anz integer := 0;
  o record;
  r record;
begin
  for o in
    select d.id from public.daily_offers d
     where d.game_date < v_heute and d.game_date >= v_heute - 3
       and exists (select 1 from public.daily_summary ds where ds.daily_offer_id = d.id and ds.final)
       and not exists (select 1 from public.wissen_tag_fertig f where f.daily_offer_id = d.id)
     order by d.game_date, d.igra
  loop
    for r in select j.id, j.owner_id from public.journeys j where j.daily_offer_id = o.id and j.superseded_at is null order by j.id loop
      begin
        perform public.wissen_nacht_fahrt(r.id);
        v_anz := v_anz + 1;
      exception when others then
        perform public.fs_fehler(r.owner_id, 'wissen nacht ' || r.id, sqlerrm);
      end;
    end loop;
    insert into public.wissen_tag_fertig (daily_offer_id) values (o.id) on conflict do nothing;
  end loop;
  return v_anz;
end;
$function$;

CREATE OR REPLACE FUNCTION public.wissen_nacht_fahrt(p_journey uuid)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_user uuid;
  v_liga text;
  v_a jsonb;          -- priznati odgovori vožnje s udjelom dana, zadnje pitanje prvo
  v_delta jsonb;
  v_li jsonb;
  v_einzig jsonb;
  v_selten jsonb;
begin
  select q.owner_id, q.igra, jsonb_agg(q.z order by q.pos desc)
    into v_user, v_liga, v_a
    from (
      select jj.owner_id, o.igra, a.position as pos,
             jsonb_build_object(
               'd', o.game_date, 'antwort', a.canonical, 'kod', a.antwort_kod, 'q', a.question_id,   -- 63-03d: šifre uz tekst
               'frage', coalesce((select e->>'frage' from jsonb_array_elements(coalesce(o.public_day->'fragen', o.public_day->'hin')) e where e->>'id' = a.question_id limit 1),
                                 a.question_id),
               'share', st.share, 'gleich', st.n) as z
        from public.journey_answers a
        join public.journeys jj on jj.id = a.journey_id
        join public.daily_offers o on o.id = jj.daily_offer_id
        left join public.answer_daily_stats st
          on st.daily_offer_id = o.id and st.direction = 'hin' and st.question_id = a.question_id and st.canonical = a.canonical
         and st.sprache = public.fahrt_sprache(jj.sprache, o.igra)   -- 68-01
       where a.journey_id = p_journey and a.direction = 'hin' and a.canonical is not null and jj.superseded_at is null
    ) q
   group by q.owner_id, q.igra;
  if v_a is null or v_user is null then return; end if;

  select jsonb_build_object(
           'einzig', count(*) filter (where (x->>'gleich')::int = 1),
           'share_n', count(*) filter (where x->>'share' is not null),
           'share_s', coalesce(sum((x->>'share')::numeric), 0))
    into v_delta
    from jsonb_array_elements(v_a) x;

  select jsonb_agg(jsonb_build_object('d', u.e->>'d', 'antwort', u.e->>'antwort', 'frage', u.e->>'frage') || jsonb_strip_nulls(jsonb_build_object('kod', u.e->'kod', 'q', u.e->'q')) order by u.i)
    into v_einzig
    from jsonb_array_elements(v_a) with ordinality u(e, i) where (u.e->>'gleich')::int = 1;
  select jsonb_agg(jsonb_build_object('d', u.e->>'d', 'frage', u.e->>'frage', 'antwort', u.e->>'antwort', 'share', (u.e->>'share')::numeric) || jsonb_strip_nulls(jsonb_build_object('kod', u.e->'kod', 'q', u.e->'q')) order by u.i)
    into v_selten
    from jsonb_array_elements(v_a) with ordinality u(e, i) where u.e->>'share' is not null;

  select w.listen into v_li from public.spieler_wissen w where w.user_id = v_user and w.spiel = v_liga for update;
  v_li := coalesce(v_li, '{}'::jsonb);
  v_li := jsonb_strip_nulls(v_li || jsonb_build_object(
    'einzig', (select jsonb_agg(t.e order by t.i) from (
                 select u.e, u.i from jsonb_array_elements(coalesce(v_einzig, '[]'::jsonb) || coalesce(v_li->'einzig', '[]'::jsonb)) with ordinality u(e, i)
                  order by u.i limit 30) t),
    'seltenste', (select jsonb_agg(t.e order by t.sh asc, t.tag desc, t.i) from (
                    select u.e, u.i, (u.e->>'share')::numeric as sh, u.e->>'d' as tag
                      from jsonb_array_elements(coalesce(v_selten, '[]'::jsonb) || coalesce(v_li->'seltenste', '[]'::jsonb)) with ordinality u(e, i)
                     order by 3 asc, 4 desc, 2 limit 10) t)));

  insert into public.spieler_wissen as w (user_id, spiel, werte, listen)
  values (v_user, v_liga, v_delta, v_li)
  on conflict (user_id, spiel) do update set
    werte = public.jsonb_plus(w.werte, excluded.werte),
    listen = excluded.listen,
    aktualisiert = now();
end;
$function$;

CREATE OR REPLACE FUNCTION public.zaehler_neu_aus_fahrten(p_offer bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_final boolean := coalesce((select ds.final from public.daily_summary ds where ds.daily_offer_id = p_offer), false);
begin
  if exists (select 1 from public.journeys j
              where j.daily_offer_id = p_offer and j.superseded_at is null and j.hin_completed_at is not null
                and not exists (select 1 from public.journey_answers a where a.journey_id = j.id)) then
    return jsonb_build_object('offer', p_offer, 'preskoceno', true);
  end if;

  delete from public.frage_zaehler where daily_offer_id = p_offer;
  insert into public.frage_zaehler (daily_offer_id, direction, question_id, n_total, treffer, pos)
  select j.daily_offer_id, a.direction, a.question_id, count(*)::integer, count(a.canonical)::integer, min(a.position)::smallint
    from public.journey_answers a join public.journeys j on j.id = a.journey_id
   where j.daily_offer_id = p_offer and j.superseded_at is null and j.hin_completed_at is not null and a.direction = 'hin'
   group by 1, 2, 3;

  delete from public.frage_zaehler_sprache where daily_offer_id = p_offer;
  insert into public.frage_zaehler_sprache (daily_offer_id, direction, question_id, sprache, n_total)
  select j.daily_offer_id, a.direction, a.question_id, public.fahrt_sprache(j.sprache, o.igra), count(*)::integer
    from public.journey_answers a join public.journeys j on j.id = a.journey_id join public.daily_offers o on o.id = j.daily_offer_id
   where j.daily_offer_id = p_offer and j.superseded_at is null and j.hin_completed_at is not null and a.direction = 'hin'
   group by 1, 2, 3, 4;

  delete from public.answer_daily_stats where daily_offer_id = p_offer;
  insert into public.answer_daily_stats (daily_offer_id, direction, question_id, canonical, sprache, antwort_kod, n, n_total, share, seltenheit, final)
  select x.daily_offer_id, x.direction, x.question_id, x.canonical, x.l, x.kod, x.n, z.n_total,
         least(1, round(x.n::numeric / greatest(z.n_total, 1), 5)), null, v_final
    from (select j.daily_offer_id, a.direction, a.question_id, a.canonical, public.fahrt_sprache(j.sprache, o.igra) l,
                 max(a.antwort_kod) kod, count(*)::integer n
            from public.journey_answers a join public.journeys j on j.id = a.journey_id join public.daily_offers o on o.id = j.daily_offer_id
           where j.daily_offer_id = p_offer and j.superseded_at is null and j.hin_completed_at is not null
             and a.direction = 'hin' and a.canonical is not null
           group by 1, 2, 3, 4, 5) x
    join public.frage_zaehler_sprache z
      on z.daily_offer_id = x.daily_offer_id and z.direction = x.direction and z.question_id = x.question_id and z.sprache = x.l;

  return jsonb_build_object('offer', p_offer, 'preskoceno', false);
end;
$function$;


-- ---------- raspored: slaganje dana ----------
-- upis dana (igra + datum); dan s vožnjama se ne mijenja (stare vožnje ostaju kakve jesu) osim uz force
create or replace function public.upsert_day(p jsonb)
returns bigint
language plpgsql security definer set search_path = '' as $$
declare
  v_igra text := coalesce(p ->> 'igra', public.standard_spiel());
  v_date date := (p ->> 'game_date')::date;
  v_status public.offer_status := coalesce(p ->> 'status', 'published')::public.offer_status;
  v_id bigint;
  v_old text;
begin
  select o.id, o.plan_version into v_id, v_old
    from public.daily_offers o
   where o.igra = v_igra and o.game_date = v_date;
  if v_id is not null
     and v_old is distinct from p ->> 'plan_version'
     and exists (select 1 from public.journeys j where j.daily_offer_id = v_id)
     and not coalesce((p ->> 'force')::boolean, false) then
    raise exception 'Tag % (%) hat schon offizielle Fahrten – Inhalt wird nicht geändert', p ->> 'day_no', v_date;
  end if;
  insert into public.daily_offers as o
    (igra, game_date, day_no, time_zone, stations, ruta, paket, plan_version, rules_version, status, public_day, published_at, updated_at)
  values (
    v_igra, v_date, (p ->> 'day_no')::integer, public.spiel_zone(v_igra),
    array(select jsonb_array_elements_text(p -> 'stations')),
    p ->> 'ruta', p ->> 'paket',
    p ->> 'plan_version', p ->> 'rules_version', v_status, p -> 'public_day',
    case when v_status <> 'draft' then now() end, now()
  )
  on conflict (igra, game_date) do update set
    day_no = excluded.day_no,
    time_zone = excluded.time_zone,
    stations = excluded.stations,
    ruta = excluded.ruta,
    paket = excluded.paket,
    plan_version = excluded.plan_version,
    rules_version = excluded.rules_version,
    status = excluded.status,
    public_day = excluded.public_day,
    published_at = coalesce(o.published_at, excluded.published_at),
    updated_at = now()
  returning o.id into v_id;
  insert into public.daily_offer_content as c (daily_offer_id, full_day, updated_at)
  values (v_id, p -> 'full_day', now())
  on conflict (daily_offer_id) do update set full_day = excluded.full_day, updated_at = now();
  return v_id;
end;
$$;

-- redni broj dana: prvi_dan_nr igre + broj dana od prvog datuma u rasporedu (O6); poslije upisa ranijeg dana brojevi se pomaknu
create or replace function public.raspored_brojevi(p_igra text)
returns void
language plpgsql security definer set search_path = '' as $$
declare
  v_prvi date;
  v_nr int;
begin
  select min(game_date) into v_prvi from public.daily_offers where igra = p_igra;
  select prvi_dan_nr into v_nr from public.igre where kod = p_igra;
  if v_prvi is null then return; end if;
  -- privremeno negativno i jedinstveno po datumu, da jedinstveni (igra, day_no) ne smeta pri pomaku
  update public.daily_offers set day_no = -(game_date - date '2000-01-01') - 1 where igra = p_igra and day_no <> v_nr + (game_date - v_prvi);
  update public.daily_offers o set
    day_no = v_nr + (o.game_date - v_prvi),
    public_day = jsonb_set(o.public_day, '{tag}', to_jsonb(v_nr + (o.game_date - v_prvi)))
   where o.igra = p_igra and o.day_no < 0;
  update public.daily_offer_content c set full_day = jsonb_set(c.full_day, '{tag}', to_jsonb(o.day_no))
    from public.daily_offers o
   where o.id = c.daily_offer_id and o.igra = p_igra and (c.full_day ->> 'tag')::int is distinct from o.day_no;
end;
$$;

-- jedan dan: igra + datum + ruta + paket → public_day / full_day (pitanja na jeziku igre)
create or replace function public.raspored_tag(p_igra text, p_datum date, p_ruta text, p_paket text, p_ersetzen boolean default false)
returns text
language plpgsql security definer set search_path = '' as $$
declare
  v_i public.igre;
  v_r public.rute;
  v_p public.pakete;
  v_offer bigint;
  v_prvi date;
  v_tag int;
  v_trasse jsonb;
  v_fragen jsonb;
  v_full jsonb;
  v_public jsonb;
  v_rules text;
begin
  select * into v_i from public.igre where kod = p_igra;
  if not found then return 'keine_igra'; end if;
  select * into v_r from public.rute where kod = p_ruta;
  if not found then return 'keine_ruta'; end if;
  if v_r.karta <> v_i.karta then return 'ruta_andere_karta'; end if;
  select * into v_p from public.pakete where kod = p_paket;
  if not found then return 'kein_paket'; end if;
  if v_p.jezik <> v_i.jezik then return 'paket_anderer_jezik'; end if;

  select id into v_offer from public.daily_offers where igra = p_igra and game_date = p_datum;
  if v_offer is not null then
    if not p_ersetzen then return 'vorhanden'; end if;
    if exists (select 1 from public.journeys j where j.daily_offer_id = v_offer) then return 'gesperrt'; end if;
  end if;

  v_fragen := public.tag_fragen_bauen(v_p.fragen, v_i.jezik);
  if coalesce(jsonb_array_length(v_fragen), 0) <> 8 then
    raise exception 'paket % (%): % pitanja s tekstom umjesto 8', p_paket, v_i.jezik, coalesce(jsonb_array_length(v_fragen), 0);
  end if;

  select least(min(game_date), p_datum) into v_prvi from public.daily_offers where igra = p_igra;
  v_tag := v_i.prvi_dan_nr + (p_datum - coalesce(v_prvi, p_datum));
  v_trasse := jsonb_build_object('ueber', to_jsonb(v_r.ueber), 'km', v_r.km, 'ids', to_jsonb(v_r.ids));
  v_full := jsonb_build_object('tag', v_tag, 'format', 3, 'igra', p_igra, 'ruta', v_r.kod, 'paket', v_p.kod,
                               'von', v_r.von, 'ziel', v_r.ziel, 'trasse', v_trasse,
                               'trassen', jsonb_build_object(v_r.von || '>' || v_r.ziel, v_trasse), 'fragen', v_fragen);
  v_public := jsonb_set(v_full, '{fragen}', public.tag_fragen_oeffentlich(v_fragen));

  select o.rules_version into v_rules from public.daily_offers o where o.igra = p_igra order by o.game_date desc limit 1;

  perform public.upsert_day(jsonb_build_object(
    'igra', p_igra,
    'game_date', p_datum,
    'day_no', -(p_datum - date '2000-01-01') - 1, -- privremeno; raspored_brojevi upisuje pravi broj
    'stations', jsonb_build_array(v_r.von, v_r.ziel),
    'ruta', v_r.kod,
    'paket', v_p.kod,
    'plan_version', left(md5(v_full::text), 12),
    'rules_version', coalesce(v_rules, 'db'),
    'status', 'published',
    'public_day', v_public,
    'full_day', v_full,
    'force', p_ersetzen));
  perform public.raspored_brojevi(p_igra);
  return case when v_offer is null then 'neu' else 'ersetzt' end;
end;
$$;

-- sljedeća ruta karte / paket jezika iza zadnjeg korištenog u rasporedu igre (kružno, po šifri) – ponavljanje dopušteno
create or replace function public.raspored_naechste_ruta(p_igra text, p_nach text default null)
returns text
language sql stable security definer set search_path = '' as $$
  with i as (select karta from public.igre where kod = p_igra),
       zadnja as (select coalesce(p_nach, (select o.ruta from public.daily_offers o where o.igra = p_igra order by o.game_date desc limit 1)) as kod)
  select coalesce(
    (select r.kod from public.rute r, i, zadnja where r.karta = i.karta and r.kod > coalesce(zadnja.kod, '') order by r.kod limit 1),
    (select r.kod from public.rute r, i where r.karta = i.karta order by r.kod limit 1));
$$;

create or replace function public.raspored_naechstes_paket(p_igra text, p_nach text default null)
returns text
language sql stable security definer set search_path = '' as $$
  with i as (select jezik, quellen from public.igre where kod = p_igra),
       moguci as (select p.kod from public.pakete p, i
                   where p.jezik = i.jezik
                     and exists (select 1 from jsonb_array_elements(i.quellen) q where q ->> 'quelle' = p.quelle and q ->> 'izdanje' = p.izdanje)),
       zadnji as (select coalesce(p_nach, (select o.paket from public.daily_offers o where o.igra = p_igra order by o.game_date desc limit 1)) as kod)
  select coalesce(
    (select m.kod from moguci m, zadnji where m.kod > coalesce(zadnji.kod, '') order by m.kod limit 1),
    (select m.kod from moguci m order by m.kod limit 1));
$$;

-- niz dana: od – do; bez zadane rute / paketa uzima sljedeće (kružno). Cron: tage_erzeugen(igra) dopuni 30 dana unaprijed.
create or replace function public.tage_erzeugen(p_spiel text default null, p_ab date default null, p_bis date default null, p_ersetzen boolean default false)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v_igra text := coalesce(p_spiel, public.standard_spiel());
  v_ab date := coalesce(p_ab, public.game_today(v_igra));
  v_bis date := coalesce(p_bis, public.game_today(v_igra) + 30);
  v_d date;
  v_ruta text;
  v_paket text;
  v_st text;
  v_erg jsonb := '{}'::jsonb;
begin
  if v_bis < v_ab then raise exception 'bis (%) prije ab (%)', v_bis, v_ab; end if;
  if v_bis - v_ab > 800 then raise exception 'najviše 800 dana odjednom'; end if;
  select o.ruta, o.paket into v_ruta, v_paket from public.daily_offers o where o.igra = v_igra and o.game_date < v_ab order by o.game_date desc limit 1;
  v_d := v_ab;
  while v_d <= v_bis loop
    if not p_ersetzen and exists (select 1 from public.daily_offers where igra = v_igra and game_date = v_d) then
      select ruta, paket into v_ruta, v_paket from public.daily_offers where igra = v_igra and game_date = v_d;
      v_st := 'vorhanden';
    else
      v_ruta := public.raspored_naechste_ruta(v_igra, v_ruta);
      v_paket := public.raspored_naechstes_paket(v_igra, v_paket);
      v_st := case when v_ruta is null then 'keine_ruta' when v_paket is null then 'kein_paket'
                   else public.raspored_tag(v_igra, v_d, v_ruta, v_paket, p_ersetzen) end;
    end if;
    v_erg := jsonb_set(v_erg, array[v_st], to_jsonb(coalesce((v_erg ->> v_st)::int, 0) + 1));
    v_d := v_d + 1;
  end loop;
  return v_erg; -- npr. {"neu": 30, "vorhanden": 1}
end;
$$;

-- admin: niz dana (čarobnjak Raspored) – po izboru zadane rute i paketi redom (ponavljaju se kružno ako ih je manje od dana)
create or replace function public.admin_raspored_anwenden(p_igra text, p_ab date, p_tage int, p_rute text[] default null, p_pakete text[] default null, p_ersetzen boolean default false)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v_n int;
  v_st text;
  v_ruta text;
  v_paket text;
  v_erg jsonb := '{}'::jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_ab is null or coalesce(p_tage, 0) < 1 or p_tage > 400 then raise exception 'admin:zeitraum'; end if;
  if coalesce(cardinality(p_rute), 0) = 0 and coalesce(cardinality(p_pakete), 0) = 0 then
    v_erg := public.tage_erzeugen(p_igra, p_ab, p_ab + p_tage - 1, coalesce(p_ersetzen, false));
  else
    select o.ruta, o.paket into v_ruta, v_paket from public.daily_offers o where o.igra = p_igra and o.game_date < p_ab order by o.game_date desc limit 1;
    for v_n in 0 .. p_tage - 1 loop
      v_ruta := coalesce(p_rute[1 + v_n % greatest(cardinality(p_rute), 1)], public.raspored_naechste_ruta(p_igra, v_ruta));
      v_paket := coalesce(p_pakete[1 + v_n % greatest(cardinality(p_pakete), 1)], public.raspored_naechstes_paket(p_igra, v_paket));
      v_st := public.raspored_tag(p_igra, p_ab + v_n, v_ruta, v_paket, coalesce(p_ersetzen, false));
      v_erg := jsonb_set(v_erg, array[v_st], to_jsonb(coalesce((v_erg ->> v_st)::int, 0) + 1));
    end loop;
  end if;
  perform public.admin_protokoll_schreiben('raspored', null, p_igra,
    jsonb_build_object('ab', p_ab, 'tage', p_tage, 'rute', p_rute, 'pakete', p_pakete, 'ersetzen', coalesce(p_ersetzen, false)) || v_erg);
  return v_erg;
end;
$$;

-- admin: jedan dan – druga ruta i/ili paket (null = ostaje); dan s vožnjama se ne mijenja
create or replace function public.admin_raspored_tag(p_igra text, p_datum date, p_ruta text default null, p_paket text default null)
returns text
language plpgsql security definer set search_path = '' as $$
declare
  v_o public.daily_offers;
  v_st text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into v_o from public.daily_offers where igra = p_igra and game_date = p_datum;
  v_st := public.raspored_tag(p_igra, p_datum,
                              coalesce(p_ruta, v_o.ruta, public.raspored_naechste_ruta(p_igra)),
                              coalesce(p_paket, v_o.paket, public.raspored_naechstes_paket(p_igra)), true);
  perform public.admin_protokoll_schreiben('raspored_tag', null, p_igra,
    jsonb_build_object('datum', p_datum, 'ruta', p_ruta, 'paket', p_paket, 'status', v_st));
  return v_st;
end;
$$;

-- admin: raspored igre po danima (za tablicu u adminu)
create or replace function public.admin_raspored(p_igra text, p_ab date default null, p_bis date default null)
returns jsonb
language sql stable security definer set search_path = '' as $$
  select case when public.is_admin() then coalesce(jsonb_agg(jsonb_build_object(
           'datum', o.game_date, 'tag', o.day_no, 'ruta', o.ruta, 'paket', o.paket, 'von', r.von, 'ziel', r.ziel, 'km', r.km, 'status', o.status,
           'fahrten', (select count(*) from public.journeys j where j.daily_offer_id = o.id and j.superseded_at is null)) order by o.game_date), '[]'::jsonb) end
    from public.daily_offers o join public.rute r on r.kod = o.ruta
   where o.igra = p_igra and o.game_date >= coalesce(p_ab, '-infinity'::date) and o.game_date <= coalesce(p_bis, 'infinity'::date);
$$;

revoke all on function public.raspored_tag(text, date, text, text, boolean), public.raspored_brojevi(text),
                       public.raspored_naechste_ruta(text, text), public.raspored_naechstes_paket(text, text) from public, anon, authenticated;
revoke all on function public.admin_raspored_anwenden(text, date, int, text[], text[], boolean), public.admin_raspored_tag(text, date, text, text),
                       public.admin_raspored(text, date, date) from public, anon;
grant execute on function public.admin_raspored_anwenden(text, date, int, text[], text[], boolean), public.admin_raspored_tag(text, date, text, text),
                          public.admin_raspored(text, date, date) to authenticated;

-- stari put (dan iz tag_trassen + tag_pakete) zamijenjen rasporedom
drop function if exists public.tag_erstellen(text, date, boolean);

-- ---------- vožnja: igra, ruta, paket i jezik iz dana ----------
create or replace function public.complete_hin(p_owner uuid, p jsonb)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v_offer public.daily_offers;
  v_request uuid := (p ->> 'request_id')::uuid;
  v_journey public.journeys;
begin
  select * into v_journey from public.journeys where hin_request_id = v_request;
  if found then
    if v_journey.owner_id <> p_owner then raise exception 'fahrt:request_fremd'; end if;
    return jsonb_build_object('status', 'repeat', 'journey', to_jsonb(v_journey));
  end if;

  select * into v_offer from public.daily_offers
   where igra = coalesce(p ->> 'igra', public.standard_spiel()) and game_date = (p ->> 'game_date')::date;
  if not found or v_offer.status <> 'published' then raise exception 'fahrt:tag_unveroeffentlicht'; end if;
  if not public.game_date_open(v_offer.game_date, v_offer.igra) then raise exception 'fahrt:tag_vorbei'; end if;
  if not (p ->> 'origin' = any (v_offer.stations) and p ->> 'destination' = any (v_offer.stations))
     or p ->> 'origin' = p ->> 'destination' then
    raise exception 'fahrt:strecke_falsch';
  end if;

  insert into public.journeys
    (owner_id, daily_offer_id, origin, destination, hin_started_at, calc_version, hin_result, hin_request_id, sprache,
     igra, ruta, paket, jezik)
  values (
    p_owner, v_offer.id, p ->> 'origin', p ->> 'destination',
    (p ->> 'started_at')::timestamptz, (p ->> 'calc_version')::integer, p -> 'result', v_request,
    case when p ->> 'sprache' ~ '^[a-z]{2}$' then p ->> 'sprache' end, -- 65-04b1: jezik upisa igrača (prijedlozi i pravila po jeziku)
    v_offer.igra, v_offer.ruta, v_offer.paket, public.spiel_sprache(v_offer.igra) -- 77-06: što je stvarno igrano
  )
  on conflict (owner_id, daily_offer_id) where superseded_at is null do nothing
  returning * into v_journey;

  if v_journey.id is null then
    select * into v_journey from public.journeys
     where owner_id = p_owner and daily_offer_id = v_offer.id and superseded_at is null;
    return jsonb_build_object('status', 'other_device', 'journey', to_jsonb(v_journey));
  end if;

  insert into public.journey_answers
    (journey_id, direction, position, question_id, raw_answer, normalized, canonical, antwort_kod, answer_index,
     recognition, vehicle, km, attempts, answered_at, rules_version, confirmed)
  select v_journey.id, 'hin', a.position, a.question_id, coalesce(a.raw_answer, ''), coalesce(a.normalized, ''),
         a.canonical, a.antwort_kod, a.answer_index, a.recognition, a.vehicle, coalesce(a.km, 0), coalesce(a.attempts, '[]'),
         a.answered_at, p ->> 'rules_version', coalesce(a.confirmed, false)
    from jsonb_to_recordset(p -> 'answers') as a(
      position smallint, question_id text, raw_answer text, normalized text, canonical text, antwort_kod text, answer_index integer,
      recognition text, vehicle text, km numeric, attempts jsonb, answered_at timestamptz, confirmed boolean);

  insert into public.journey_events (journey_id, owner_id, event, data)
  values (v_journey.id, p_owner, 'hin_completed',
          jsonb_build_object('request_id', v_request, 'origin', v_journey.origin, 'destination', v_journey.destination));

  return jsonb_build_object('status', 'official', 'journey', to_jsonb(v_journey));
end;
$$;

-- cron: dani po aktivnim igrama (ostaje pauziran do 77-10)
select cron.alter_job(jobid, command := ' select public.tage_erzeugen(i.kod) from public.igre i where i.aktiv; ')
  from cron.job where jobname = 'wieweit-tage-erzeugen';

commit;

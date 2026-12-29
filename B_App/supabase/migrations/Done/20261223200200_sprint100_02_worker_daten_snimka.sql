-- Sprint 100-02 (23. 12. 2026, nalaz NALAZ_2026-12-23_sporo-otvaranje): worker_daten() je trajala 15,9 s, anon prekida nakon 3 s –
-- Worker nikad nije dobio sadržaj. Sada: gotov rezultat u tablici (jedan redak), računa ga zakazani posao samo kad se verzija sadržaja
-- (karte.igre.regeln – isti ključ kao Worker) promijeni; worker_daten() ga samo pročita (+ _v = verzija snimke).
-- Okidač ne računa ništa (pravilo: okidač nikad ne pokreće puni izračun).
begin;

create table if not exists public.worker_daten_snimka (
  id smallint primary key default 1 check (id = 1),
  v text not null,
  daten jsonb not null,
  izracunato timestamptz not null default now()
);
alter table public.worker_daten_snimka enable row level security; -- bez politika: čita samo worker_daten() (security definer)
revoke all on public.worker_daten_snimka from public, anon, authenticated;

-- dosadašnja worker_daten() (isto tijelo, dio „orte“ ubrzan: fl, dom i koordinate po igri jednom – nalaz: 8,7 s → 0,97 s, isti rezultat)
CREATE OR REPLACE FUNCTION public.worker_daten_izracun()
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  with sp as (  -- aktivne igre (redoslijed iz admina; prva = zadana igra Workera)
    select x ->> 'id' as id, x ->> 'karta' as karta, t.nr
      from jsonb_array_elements(public.igre_liste()) with ordinality t(x, nr)
  ),
  ka as (  -- karte aktivnih igara s objavljenom mrežom
    select k.kod, k.jezik, k.obris, g.netz, g.felder
      from public.karte k join public.karta_geometrie g on g.karta = k.kod
     where k.aktiv and k.kod in (select karta from sp)
  ),
  st as (  -- kolodvori objavljene mreže + činjenice iz netz_orte
    select ka.kod as karta, ka.jezik, n.id, (o ->> 'x')::numeric as x, (o ->> 'y')::numeric as y, n.name, n.typ, n.land, n.lat, n.lon,
           n.wikipedia, n.wikidata, n.einwohner, n.einwohner_stand, n.hoehe_m,
           n.bild_datei, n.bild_autor, n.bild_lizenz, n.bild_lizenz_url, n.bild_seite, n.bild_freigabe
      from ka cross join lateral jsonb_array_elements(ka.netz -> 'orte') o
      join public.netz_orte n on n.karta = ka.kod and n.id = o ->> 'id'
  ),
  h as (  -- 16. 12. 2026: jedan redak po kolodvoru – karta zemlje (2 slova) ako je u igri, inače prva karta (prije: zadnji redak pregazio ostale)
    select distinct on (st.id) st.* from st order by st.id, (st.karta ~ '^[A-Z]{2}$') desc, st.karta
  ),
  dom as materialized (  -- 16. 12. 2026: zemlja kolodvora = karta zemlje u netz_orte (kolodvor je uvijek u svojoj zemlji; /it/stazione/…)
    select distinct on (n.id) n.id, n.karta from public.netz_orte n where n.karta ~ '^[A-Z]{2}$' order by n.id, n.karta
  ),
  fl as materialized (  -- površina polja kolodvora
    select ka.kod as karta, f ->> 'id' as id, f -> 'a' as a from ka cross join lateral jsonb_array_elements(ka.felder) f
  ),
  sa as materialized (  -- Sprint 100-02: koordinate i površina po igri jednom po kolodvoru (prije: svih karata za svaki kolodvor)
    select s2.id, jsonb_object_agg(sp.id, jsonb_build_array(s2.x, s2.y, fl.a)) as s
      from st s2 join sp on sp.karta = s2.karta left join fl on fl.karta = s2.karta and fl.id = s2.id
     group by s2.id
  ),
  box as (  -- okvir karte = obris zemlje + rub 12 (isto kao dosadašnji vorbereiten.mjs: parni brojevi puta = x, neparni = y)
    select b.kod, floor(min(b.v) filter (where b.nr % 2 = 1) - 12) as x0, floor(min(b.v) filter (where b.nr % 2 = 0) - 12) as y0,
           ceil(max(b.v) filter (where b.nr % 2 = 1) + 12) as x1, ceil(max(b.v) filter (where b.nr % 2 = 0) + 12) as y1
      from (select ka.kod, m.t[1]::numeric as v, m.nr
              from ka cross join lateral jsonb_array_elements(ka.obris -> 'laender') l
              cross join lateral regexp_matches(l ->> 'd', '-?\d+(?:\.\d+)?', 'g') with ordinality m(t, nr)) b
     group by b.kod
  )
  select jsonb_build_object(
    'spiele', public.igre_liste(),
    'domain', coalesce((select i.domain from public.igre i join sp on sp.id = i.kod order by sp.nr limit 1), 'wieweit.com'),
    'bahnhof_basis', coalesce((select jsonb_object_agg(lower(k.kod), k.bahnhof_pfad) from public.karte k
                                where k.aktiv and nullif(k.bahnhof_pfad, '') is not null), '{}'::jsonb),
    -- mjesta svih igara: s = { <igra>: [x, y, površina polja] }; tx/g = tekst i pozdrav na jeziku karte
    'orte', coalesce((select jsonb_object_agg(st.id,
               jsonb_strip_nulls(jsonb_build_object('n', st.name, 't', st.typ, 'lat', st.lat, 'lon', st.lon,
                                                    'w', nullif(st.wikipedia, ''), 'q', nullif(st.wikidata, '')))
               || jsonb_build_object('l', st.land,
                    's', (select sa.s from sa where sa.id = st.id))
               || jsonb_strip_nulls(jsonb_build_object('k', (select dom.karta from dom where dom.id = st.id)))
               || coalesce((select jsonb_build_object('tx', x.text, 'g', x.gruss) from public.netz_texte x
                             where x.karta = st.karta and x.ort = st.id and x.sprache = st.jezik
                               and (coalesce(x.gruss, '') <> '' or coalesce(x.text, '') <> '')), '{}'::jsonb))
             from h st), '{}'::jsonb),
    -- slike (samo odobrene) i činjenice (stanovnici + datum, visina) – rečenicu slaže tekst sučelja
    'medien', coalesce((select jsonb_object_agg(st.id,
               jsonb_strip_nulls(jsonb_build_object('wiki', nullif(st.wikipedia, '')))
               || case when st.bild_freigabe and nullif(st.bild_datei, '') is not null
                       then jsonb_build_object('bild', jsonb_build_object('datei', st.bild_datei, 'autor', st.bild_autor, 'lizenz', st.bild_lizenz,
                                                                          'lizenz_url', st.bild_lizenz_url, 'seite', st.bild_seite))
                       else '{}'::jsonb end
               || jsonb_build_object('fakten',
                    case when st.einwohner is not null then jsonb_build_object('ew', st.einwohner, 'stand', st.einwohner_stand) else '{}'::jsonb end
                    || case when st.hoehe_m is not null then jsonb_build_object('hoehe', st.hoehe_m) else '{}'::jsonb end))
             from h st
            where (st.bild_freigabe and nullif(st.bild_datei, '') is not null) or st.einwohner is not null or st.hoehe_m is not null), '{}'::jsonb),
    -- nazivi (egzonimi) i rečenice po jeziku igrača: { <jezik 2 slova>: { <kolodvor>: { n?, t? } } }
    'orteSprachen', coalesce((select jsonb_object_agg(j.sprache, j.d) from (
               select coalesce((select jz.ui_sprache from public.jezici jz where jz.kod = x.sprache and left(jz.ui_sprache, 2) <> x.sprache), x.sprache) as sprache /* 81-09 */, jsonb_object_agg(x.ort, jsonb_strip_nulls(jsonb_build_object('n', nullif(x.name, ''), 't', nullif(x.text, '')))) as d
                 from public.netz_texte x join h st on st.karta = x.karta and st.id = x.ort
                where nullif(x.name, '') is not null or nullif(x.text, '') is not null
                group by 1) j), '{}'::jsonb),
    'kantenSpiel', coalesce((select jsonb_object_agg(sp.id, coalesce(ka.netz -> 'kanten', '[]'::jsonb)) from sp join ka on ka.kod = sp.karta), '{}'::jsonb),
    -- obris po karti: w, h, okvir, putovi zemlje i jezera
    'karten', coalesce((select jsonb_object_agg(ka.kod, jsonb_build_object(
               'w', ka.obris -> 'w', 'h', ka.obris -> 'h',
               'box', jsonb_build_array(box.x0, box.y0, box.x1 - box.x0, box.y1 - box.y0),
               'laender', coalesce(jsonb_path_query_array(ka.obris, '$.laender[*].d'), '[]'::jsonb),
               'seen', coalesce((select jsonb_agg(case jsonb_typeof(s) when 'string' then s else s -> 'd' end)
                                   from jsonb_array_elements(coalesce(ka.obris -> 'seen', '[]'::jsonb)) s
                                  where nullif(case jsonb_typeof(s) when 'string' then s #>> '{}' else s ->> 'd' end, '') is not null), '[]'::jsonb)))
             from ka join box on box.kod = ka.kod where ka.obris is not null), '{}'::jsonb),
    -- vozila i raketa zadane igre (prikaz na Reisen, „Deine Fahrt“)
    'fahrzeuge', coalesce((select jsonb_agg(jsonb_build_object('id', f ->> 'id', 'e', f ->> 'emoji', 'ab', coalesce((f ->> 'ab_seltenheit')::numeric, 0)) order by t.nr)
                             from public.spiel_regeln r cross join lateral jsonb_array_elements(r.regeln -> 'fahrzeuge') with ordinality t(f, nr)
                            where r.spiel = (select id from sp order by nr limit 1)), '[]'::jsonb),
    'jackpot', (select jsonb_build_object('id', r.regeln -> 'jackpot' ->> 'id', 'e', r.regeln -> 'jackpot' ->> 'emoji')
                  from public.spiel_regeln r where r.spiel = (select id from sp order by nr limit 1) and r.regeln ? 'jackpot')
  );
$function$;
revoke all on function public.worker_daten_izracun() from public, anon, authenticated;

create or replace function public.worker_daten_osvjezi(p_sila boolean default false)
 returns text
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_v text;
  v_stari text;
begin
  -- isti ključ kao Worker (inhalt.ts): verzije područja karte, igre, regeln spojene točkom
  select string_agg(coalesce((select iv.verzija from public.inhalt_verzija iv where iv.bereich = u.b), 0)::text, '.' order by u.n)
    into v_v from unnest(array['karte', 'igre', 'regeln']) with ordinality u(b, n);
  select s.v into v_stari from public.worker_daten_snimka s where s.id = 1;
  if not p_sila and v_stari is not distinct from v_v then return 'isto ' || v_v; end if;
  insert into public.worker_daten_snimka (id, v, daten, izracunato) values (1, v_v, public.worker_daten_izracun(), now())
  on conflict (id) do update set v = excluded.v, daten = excluded.daten, izracunato = excluded.izracunato;
  return 'novo ' || v_v;
end;
$function$;
revoke all on function public.worker_daten_osvjezi(boolean) from public, anon, authenticated;

create or replace function public.worker_daten()
 returns jsonb
 language sql
 stable security definer
 set search_path to ''
as $function$
  select s.daten || jsonb_build_object('_v', s.v) from public.worker_daten_snimka s where s.id = 1;
$function$;

select cron.unschedule('wieweit-worker-daten') where exists (select 1 from cron.job where jobname = 'wieweit-worker-daten');
select cron.schedule('wieweit-worker-daten', '* * * * *', $job$ select public.worker_daten_osvjezi(); $job$);

commit;

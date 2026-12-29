-- 23. 12. 2026 (Kresimir: nazivi kolodvora ispravni za sve jezike i pisma) – nazivi, korak 2:
-- 1. igra_daten: nazivi kolodvora na jeziku igre (netz_texte), ne izvorni naziv mreže (Balkan hr: Beograd, Skoplje, Podgorica).
-- 2. orte_sprache: bez naziva na jeziku igrača, a izvorni u pismu koje igrač ne čita → engleski naziv (zaštita za buduće kolodvore).
-- 3. netz_ir_tekstovi (čarobnjaci IR / KO, „Dodaj zemlju“): postojeći redak s praznim nazivom dobiva naziv s karte države.
begin;

create or replace function public.netz_ir_tekstovi(p_karta text, p_parovi jsonb, p_jezici text[])
returns int
language plpgsql
security definer
set search_path to ''
as $function$
declare
  n int;
begin
  with b as (
    select j.kod, coalesce((select x.kod from public.jezici x where x.kod = split_part(j.ui_sprache, '-', 1)), j.kod) as baza from public.jezici j
  ), p as (
    select * from jsonb_to_recordset(coalesce(p_parovi, '[]'::jsonb)) as r(id text, izvor text, ort text)
  ), k as (
    select p.id, x.sprache, x.name, x.gruss, x.text, x.qa, 1 as prio
      from p join public.netz_texte x on x.karta = p.izvor and x.ort = p.ort join b on b.kod = x.sprache
     where b.baza = x.sprache or x.sprache = any (p_jezici)
    union all
    select p.id, b.baza, x.name, x.gruss, x.text, x.qa, 2
      from p join public.netz_texte x on x.karta = p.izvor and x.ort = p.ort join b on b.kod = x.sprache and b.baza <> x.sprache
    union all
    select p.id, v.kod, x.name, x.gruss, x.text, x.qa, 3
      from p join public.netz_texte x on x.karta = p.izvor and x.ort = p.ort join b v on v.baza = x.sprache and v.kod <> x.sprache
     where v.kod = any (p_jezici)
  )
  insert into public.netz_texte (karta, ort, sprache, name, gruss, text, qa, geaendert)
  select distinct on (k.id, k.sprache) p_karta, k.id, k.sprache, k.name, k.gruss, k.text, k.qa, now()
    from k
   order by k.id, k.sprache, (coalesce(btrim(k.text), '') = ''), k.prio
  -- 23. 12. 2026: postojeći redak ostaje, ali prazan naziv dobiva naziv s karte države (prije je ostajao prazan)
  on conflict (karta, ort, sprache) do update set name = excluded.name, geaendert = now()
    where nullif(btrim(public.netz_texte.name), '') is null and nullif(btrim(excluded.name), '') is not null;
  get diagnostics n = row_count;
  return n;
end;
$function$;
revoke all on function public.netz_ir_tekstovi(text, jsonb, text[]) from public, anon, authenticated;

CREATE OR REPLACE FUNCTION public.igra_daten(p_igra text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select jsonb_build_object(
    'generiert', g.objavljeno,
    'spiel', (select x from jsonb_array_elements(public.igre_liste()) x where x ->> 'id' = i.kod),
    'spiele', public.igre_liste(),
    'domain', i.domain,
    'katalog_gruppen', coalesce((select jsonb_object_agg(kg.kod, kg.bereich) from public.katalog_gruppen kg
                                  where kg.ober is null and kg.edition = (select max(e.edition) from public.katalog_editionen e where e.status = 'aktiv')), '{}'::jsonb),
    'regeln', '{"seltenheit_min_fahrten": 50, "seltenheit_k": 100, "fragen_pro_tag": 8}'::jsonb || coalesce((select r.regeln from public.spiel_regeln r where r.spiel = i.kod), '{}'::jsonb),
    -- Sprint 102-02: bez koordinata i veza – samo nazivi (profil, statistika, nazivi osvojenih polja); vožnja ide po koridoru rute (tage_koridori)
    'netz', jsonb_build_object('orte', coalesce((select jsonb_agg(jsonb_build_object('id', o -> 'id', 'typ', o -> 'typ',
                                           -- 23. 12. 2026: naziv na jeziku igre (IR-EXYU hr: Skoplje, ne Скопје), inače naziv mreže
                                           'name', coalesce((select nullif(btrim(x.name), '') from public.netz_texte x
                                                              where x.karta = k.kod and x.ort = o ->> 'id' and x.sprache = i.jezik), o ->> 'name')) order by n)
                                         from jsonb_array_elements(g.netz -> 'orte') with ordinality t(o, n)), '[]'::jsonb),
                           'kanten', '[]'::jsonb),
    'felder', g.felder,
    'deutschland_km2', g.flaeche_km2,
    'klein', g.klein,
    'texte', coalesce((select jsonb_object_agg(x.ort, jsonb_build_object('gruss', x.gruss, 'text', x.text))
                         from public.netz_texte x join public.netz_orte o on o.karta = x.karta and o.id = x.ort and o.aktiv
                        where x.karta = k.kod and x.sprache = k.jezik and (x.gruss <> '' or x.text <> '')), '{}'::jsonb),
    'tage', '[]'::jsonb)
  from public.igre i
  join public.karte k on k.kod = i.karta
  join public.karta_geometrie g on g.karta = k.kod
  where i.kod = p_igra and i.aktiv;
$function$;

CREATE OR REPLACE FUNCTION public.orte_sprache(p_igra text, p_jezik text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  with j as materialized (  -- Sprint 100-01: jezik igre jednom, ne za svaki redak
    select case lower(p_jezik) when 'ca' then 'es' when 'lb' then 'de' when 'la' then 'it' else lower(p_jezik) end as roh,
           case when coalesce(array_length(public.igra_jezici(p_igra), 1), 1) > 1 then public.igra_jezik_za(p_igra, p_jezik) end as kod
  ),
  z as materialized (  -- 23. 12. 2026: pismo jezika igrača
    select j.*, case when j.roh in ('bg', 'mk', 'ru', 'uk') then 'cyr' when j.roh = 'el' then 'grc' when j.roh = 'ka' then 'geo'
                     when j.roh = 'hy' then 'arm' else 'lat' end as pismo from j
  ),
  o as materialized (
    select i.karta, o.id, o.name from public.igre i join public.netz_orte o on o.karta = i.karta and o.aktiv where i.kod = p_igra
  ),
  t as materialized (
    select distinct on (x.ort) x.ort, x.name, x.text
      from o cross join z
      join public.netz_texte x on x.karta = o.karta and x.ort = o.id and x.sprache in (z.roh, z.kod)
     where x.name is not null or x.text <> ''
     order by x.ort, (x.sprache = z.roh) desc, (x.sprache = z.kod) desc
  ),
  r as (  -- 23. 12. 2026: bez naziva na jeziku igrača, a izvorni u drugom pismu (latinični igrač, ćirilica / grčki / gruzijski / armenski) → engleski
    select o.id, (select nullif(btrim(e.name), '') from public.netz_texte e where e.karta = o.karta and e.ort = o.id and e.sprache = 'en') as name
      from o cross join z
     where z.pismo = 'lat' and o.name ~ '[Ͱ-ϿЀ-ӿ԰-֏Ⴀ-ჿ]'
       and not exists (select 1 from t where t.ort = o.id and nullif(btrim(t.name), '') is not null)
  )
  select coalesce(jsonb_object_agg(s.id, s.w), '{}'::jsonb)
    from (select coalesce(t.ort, r.id) as id,
                 jsonb_strip_nulls(jsonb_build_object('n', coalesce(nullif(btrim(t.name), ''), r.name), 't', nullif(t.text, ''))) as w
            from t full join r on r.id = t.ort) s
   where s.w <> '{}'::jsonb;
$function$;

update public.inhalt_verzija set verzija = verzija + 1, geaendert = now() where bereich = 'karte';

commit;

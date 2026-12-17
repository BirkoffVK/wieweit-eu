-- 16. 12. 2026 (Kresimir: „popravi sve“): IR/KO karte preuzimaju tekstove kolodvora s karata država pod PRAVIM jezikom.
-- Greška: admin_netz_ir_uvoz i admin_netz_dodaj spremali su tekst na jeziku karte države pod jezik IR karte (IR-APEN it = engleski za Maltu,
-- IR-EXYU hr = sr/mk/sl/sq, KO-EU en = bg/mk/el …). Podaci popravljeni u 20261216180000; ovdje kod.
-- netz_ir_tekstovi: za svaki par (kolodvor IR karte ← kolodvor karte države) i svaki jezik: 1 isti jezik (osnovni ili varijanta koju karta koristi),
-- 2 varijanta → osnovni (chd/at → de, chf → fr, chi → it, us → en …), 3 osnovni → varijanta koju karta koristi (it → chi). Postojeći redak ostaje.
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
  on conflict (karta, ort, sprache) do nothing;
  get diagnostics n = row_count;
  return n;
end;
$function$;
revoke all on function public.netz_ir_tekstovi(text, jsonb, text[]) from public, anon, authenticated;

CREATE OR REPLACE FUNCTION public.admin_netz_ir_uvoz(p_karta text, p_orte jsonb, p_kanten jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_jezik text;
  v_orte jsonb;
  v_r jsonb;
  v_texte int;
  v_slike int;
  v_jez text[];
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_karta !~ '^(IR|KO)-' then raise exception 'admin:netz_spiel'; end if;
  if jsonb_typeof(p_orte) is distinct from 'array' then raise exception 'admin:netz_uvoz'; end if;
  select jezik into v_jezik from public.karte where kod = p_karta;

  drop table if exists pg_temp._ir;
  create temp table _ir on commit drop as
    select e ->> 'karta' as izvor, e ->> 'ort' as ort, e ->> 'id' as id, nullif(btrim(coalesce(e ->> 'land', '')), '') as land, n::int as nr
      from jsonb_array_elements(p_orte) with ordinality x(e, n);
  if exists (select 1 from pg_temp._ir i where i.izvor = p_karta or not (i.izvor = any (public.karta_laender(p_karta)))
                                              or not exists (select 1 from public.netz_orte o where o.karta = i.izvor and o.id = i.ort)) then
    raise exception 'admin:netz_uvoz';
  end if;

  -- osnovni podaci kroz admin_netz_uvoz (iste provjere, briše stare kolodvore i veze IR karte)
  select jsonb_agg(jsonb_build_object('id', i.id, 'name', o.name, 'typ', o.typ, 'lat', o.lat, 'lon', o.lon, 'land', i.land,
                                      'einwohner', coalesce(o.einwohner, o.einwohner_tsd * 1000, 0), 'wikidata', o.wikidata,
                                      'wikipedia', o.wikipedia, 'endpunkt', o.endpunkt) order by i.nr)
    into v_orte
    from pg_temp._ir i join public.netz_orte o on o.karta = i.izvor and o.id = i.ort;
  v_r := public.admin_netz_uvoz(p_karta, v_orte, p_kanten);

  -- slika, visina, stanje stanovnika
  update public.netz_orte t
     set hoehe_m = o.hoehe_m, einwohner_stand = o.einwohner_stand, bild_datei = o.bild_datei, bild_autor = o.bild_autor,
         bild_lizenz = o.bild_lizenz, bild_lizenz_url = o.bild_lizenz_url, bild_seite = o.bild_seite, bild_freigabe = o.bild_freigabe, geaendert = now()
    from pg_temp._ir i join public.netz_orte o on o.karta = i.izvor and o.id = i.ort
   where t.karta = p_karta and t.id = i.id;
  select count(*) into v_slike from public.netz_orte where karta = p_karta and bild_datei is not null and bild_freigabe;

  -- tekstovi i nazivi (16. 12. 2026): svaki jezik pod SVOJOM oznakom s karte države (netz_ir_tekstovi); varijante koje karta
  -- već koristi (npr. chf/chi) ostaju; prije se tekst jezika karte države spremao pod jezik IR karte (engleski pod it, srpski pod hr)
  v_jez := array(select distinct sprache from public.netz_texte where karta = p_karta union select jezik from public.igre where karta = p_karta and jezik is not null
                 union select v_jezik);
  delete from public.netz_texte where karta = p_karta;
  perform public.netz_ir_tekstovi(p_karta, (select jsonb_agg(jsonb_build_object('id', i.id, 'izvor', i.izvor, 'ort', i.ort)) from pg_temp._ir i), v_jez);
  select count(*) into v_texte from public.netz_texte where karta = p_karta and sprache = v_jezik and coalesce(btrim(text), '') <> '';

  perform public.admin_protokoll_schreiben('netz', null, 'ir_uvoz ' || p_karta,
    v_r || jsonb_build_object('texte', v_texte, 'slike', v_slike));
  return v_r || jsonb_build_object('texte', v_texte, 'slike', v_slike);
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_netz_dodaj(p_karta text, p_orte jsonb, p_kanten jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_jezik text;
  v_orte int;
  v_kanten int := 0;
  v_texte int;
  v_slike int;
  v_start int;
  k jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_karta !~ '^(IR|KO)-' then raise exception 'admin:netz_spiel'; end if;
  if jsonb_typeof(p_orte) is distinct from 'array' or jsonb_array_length(p_orte) > 2000 or jsonb_typeof(p_kanten) is distinct from 'array' then
    raise exception 'admin:netz_uvoz';
  end if;
  select jezik into v_jezik from public.karte where kod = p_karta;
  if v_jezik is null then raise exception 'admin:netz_spiel'; end if;

  drop table if exists pg_temp._dz;
  create temp table _dz on commit drop as
    select e ->> 'karta' as izvor, e ->> 'ort' as ort, e ->> 'id' as id, nullif(btrim(coalesce(e ->> 'land', '')), '') as land, n::int as nr
      from jsonb_array_elements(p_orte) with ordinality x(e, n);
  -- izvor = karta države ove karte, kolodvor postoji; nova šifra ispravna, jedinstvena i još nije na karti
  if exists (select 1 from pg_temp._dz i where i.izvor = p_karta or not (i.izvor = any (public.karta_laender(p_karta)))
                                              or not exists (select 1 from public.netz_orte o where o.karta = i.izvor and o.id = i.ort)) then
    raise exception 'admin:netz_uvoz';
  end if;
  if exists (select 1 from pg_temp._dz i where coalesce(i.id, '') !~ '^[a-z][a-z0-9_]{1,40}$')
     or (select count(distinct id) from pg_temp._dz) <> (select count(*) from pg_temp._dz)
     or exists (select 1 from pg_temp._dz i join public.netz_orte t on t.karta = p_karta and t.id = i.id) then
    raise exception 'admin:netz_id';
  end if;

  select coalesce(max(reihenfolge), 0) into v_start from public.netz_orte where karta = p_karta;
  insert into public.netz_orte (karta, id, name, typ, lat, lon, land, einwohner_tsd, einwohner, einwohner_stand, wikipedia, wikidata, endpunkt, aktiv,
                                reihenfolge, hoehe_m, bild_datei, bild_autor, bild_lizenz, bild_lizenz_url, bild_seite, bild_freigabe, geaendert)
  select p_karta, i.id, o.name, o.typ, o.lat, o.lon, i.land, o.einwohner_tsd, o.einwohner, o.einwohner_stand, o.wikipedia, o.wikidata, o.endpunkt, true,
         v_start + i.nr, o.hoehe_m, o.bild_datei, o.bild_autor, o.bild_lizenz, o.bild_lizenz_url, o.bild_seite, o.bild_freigabe, now()
    from pg_temp._dz i join public.netz_orte o on o.karta = i.izvor and o.id = i.ort;
  get diagnostics v_orte = row_count;

  -- veze: oba kraja na karti (stari ili novi kolodvor); postojeće veze ostaju
  for k in select * from jsonb_array_elements(p_kanten) loop
    if not exists (select 1 from public.netz_orte t where t.karta = p_karta and t.id = k ->> 0)
       or not exists (select 1 from public.netz_orte t where t.karta = p_karta and t.id = k ->> 1) or (k ->> 0) = (k ->> 1) then
      raise exception 'admin:netz_kante';
    end if;
    if jsonb_typeof(k -> 2) is distinct from 'number' or (k ->> 2)::numeric <= 0 or (k ->> 2)::numeric > 2000 then raise exception 'admin:netz_km'; end if;
    insert into public.netz_kanten (karta, a, b, km) values (p_karta, k ->> 0, k ->> 1, round((k ->> 2)::numeric)) on conflict do nothing;
    v_kanten := v_kanten + 1;
  end loop;

  -- tekstovi i nazivi novih kolodvora (16. 12. 2026): svaki jezik pod SVOJOM oznakom s karte države (netz_ir_tekstovi)
  perform public.netz_ir_tekstovi(p_karta, (select jsonb_agg(jsonb_build_object('id', i.id, 'izvor', i.izvor, 'ort', i.ort)) from pg_temp._dz i),
    array(select distinct sprache from public.netz_texte where karta = p_karta union select jezik from public.igre where karta = p_karta and jezik is not null
          union select v_jezik));
  select count(*) into v_texte from public.netz_texte t join pg_temp._dz i on i.id = t.ort
   where t.karta = p_karta and t.sprache = v_jezik and coalesce(btrim(t.text), '') <> '';
  select count(*) into v_slike from public.netz_orte t join pg_temp._dz i on i.id = t.id
   where t.karta = p_karta and t.bild_datei is not null and t.bild_freigabe;

  perform public.admin_protokoll_schreiben('netz', null, 'dodaj ' || p_karta,
    jsonb_build_object('orte', v_orte, 'kanten', v_kanten, 'texte', v_texte, 'slike', v_slike,
                       'laender', (select jsonb_agg(distinct izvor) from pg_temp._dz)));
  return jsonb_build_object('orte', v_orte, 'kanten', v_kanten, 'texte', v_texte, 'slike', v_slike);
end;
$function$;

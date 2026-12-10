-- Sprint 77-06b (10. 12. 2026): mreža i polja kolodvora po KARTI (netz_*.karta, spiel_felder.karta od 77-04).
-- Karta dobiva izvorni jezik (tekstovi kolodvora s Wikipedije zemlje: DE → de, HR → hr, GB → en).
-- Admin Mreža: parametar p_spiel = šifra karte (DE/HR/GB); igra: polja preko spiel_karta(igra).
-- spiel_daten_lesen: igre (aktivne) + mreža, tekstovi i prijevodi po karti.
begin;

alter table public.karte add column jezik text references public.jezici (kod) on update cascade;
update public.karte set jezik = case kod when 'DE' then 'de' when 'HR' then 'hr' when 'GB' then 'en' end;
alter table public.karte alter column jezik set not null;
comment on column public.karte.jezik is 'izvorni jezik karte (tekstovi kolodvora s Wikipedije zemlje)';

create or replace function public.spiel_daten_lesen()
returns jsonb
language sql stable security definer set search_path to 'public' as $function$
  select jsonb_build_object(
    'domain', coalesce((select i.domain from public.igre i where i.aktiv order by i.reihenfolge, i.nr limit 1), 'wieweit.com'),
    -- 77-06: igre (karta + jezik) – ono što igrač bira
    'igre', public.igre_aktivne(),
    'netz', coalesce((select jsonb_object_agg(k.kod, jsonb_build_object(
                'orte', coalesce((select jsonb_agg(jsonb_strip_nulls(jsonb_build_object('id', o.id, 'name', o.name, 'typ', o.typ, 'lat', o.lat, 'lon', o.lon,
                                    'land', o.land, 'einwohner_tsd', o.einwohner_tsd, 'wikipedia', o.wikipedia, 'wikidata', o.wikidata,
                                    'einwohner', o.einwohner, 'einwohner_stand', o.einwohner_stand, 'hoehe_m', o.hoehe_m,
                                    'bild_datei', case when o.bild_freigabe then o.bild_datei end, 'bild_autor', case when o.bild_freigabe then o.bild_autor end,
                                    'bild_lizenz', case when o.bild_freigabe then o.bild_lizenz end, 'bild_lizenz_url', case when o.bild_freigabe then o.bild_lizenz_url end,
                                    'bild_seite', case when o.bild_freigabe then o.bild_seite end)) order by o.reihenfolge nulls last, o.id)
                                  from public.netz_orte o where o.karta = k.kod and o.aktiv), '[]'::jsonb),
                'kanten', coalesce((select jsonb_agg(jsonb_build_array(n.a, n.b, n.km) order by n.a, n.b)
                                    from public.netz_kanten n
                                    join public.netz_orte oa on oa.karta = n.karta and oa.id = n.a and oa.aktiv
                                    join public.netz_orte ob on ob.karta = n.karta and ob.id = n.b and ob.aktiv
                                    where n.karta = k.kod), '[]'::jsonb)))
              from public.karte k where k.aktiv), '{}'::jsonb),
    'gruppen', coalesce((select jsonb_object_agg(g.kod, g.bereich)
                from public.katalog_gruppen g
                where g.ober is null
                  and g.edition = (select max(e.edition) from public.katalog_editionen e where e.status = 'aktiv')), '{}'::jsonb),
    'regeln', public.spiel_regeln_lesen(),
    -- pozdrav i tekst kolodvora na izvornom jeziku karte { "<karta>": { "<kolodvor>": { gruss, text } } }
    'texte', coalesce((select jsonb_object_agg(k.kod, coalesce((select jsonb_object_agg(x.ort, jsonb_build_object('gruss', x.gruss, 'text', x.text))
                                   from public.netz_texte x
                                   join public.netz_orte o on o.karta = x.karta and o.id = x.ort and o.aktiv
                                   where x.karta = k.kod and x.sprache = k.jezik and (x.gruss <> '' or x.text <> '')), '{}'::jsonb))
              from public.karte k where k.aktiv), '{}'::jsonb),
    -- nazivi i tekstovi na ostalim jezicima { "<karta>": { "<kolodvor>": { "<jezik>": { name?, text? } } } }
    'texte_i18n', coalesce((select jsonb_object_agg(k.kod, coalesce((select jsonb_object_agg(t.ort, t.j) from (
                     select x.ort, jsonb_object_agg(x.sprache, jsonb_strip_nulls(jsonb_build_object('name', x.name, 'text', nullif(x.text, '')))) j
                     from public.netz_texte x
                     join public.netz_orte o on o.karta = x.karta and o.id = x.ort and o.aktiv
                     where x.karta = k.kod and x.sprache <> k.jezik and (x.name is not null or x.text <> '')
                     group by x.ort) t), '{}'::jsonb))
              from public.karte k where k.aktiv), '{}'::jsonb)
  );
$function$;

-- admin_netz
CREATE OR REPLACE FUNCTION public.admin_netz(p_spiel text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.karte where kod = p_spiel) then raise exception 'admin:netz_spiel'; end if;
  return jsonb_build_object(
    'karta', (select jsonb_build_object('kod', k.kod, 'naziv', k.naziv, 'pfad', '/' || lower(k.kod) || '/', 'zeitzone', k.zeitzone, 'trasse', k.trasse,
                                        'jezik', k.jezik, 'aktiv', k.aktiv, 'reihenfolge', k.reihenfolge,
                                        'igre', coalesce((select jsonb_agg(jsonb_build_object('kod', i.kod, 'jezik', i.jezik, 'aktiv', i.aktiv) order by i.nr) from public.igre i where i.karta = k.kod), '[]'::jsonb))
              from public.karte k where k.kod = p_spiel),
    'orte', coalesce((select jsonb_agg(jsonb_build_object('id', o.id, 'name', o.name, 'typ', o.typ, 'lat', o.lat, 'lon', o.lon, 'land', o.land,
                                         'einwohner_tsd', o.einwohner_tsd, 'wikipedia', o.wikipedia, 'wikidata', o.wikidata, 'endpunkt', o.endpunkt,
                                         'einwohner', o.einwohner, 'einwohner_stand', o.einwohner_stand, 'hoehe_m', o.hoehe_m, 'bild_datei', o.bild_datei,
                                         'bild_autor', o.bild_autor, 'bild_lizenz', o.bild_lizenz, 'bild_lizenz_url', o.bild_lizenz_url, 'bild_seite', o.bild_seite,
                                         'bild_freigabe', o.bild_freigabe, 'aktiv', o.aktiv,
                                         'reihenfolge', o.reihenfolge, 'geaendert', o.geaendert)
                                       order by o.reihenfolge nulls last, o.id)
                      from public.netz_orte o where o.karta = p_spiel), '[]'::jsonb),
    'kanten', coalesce((select jsonb_agg(jsonb_build_array(k.a, k.b, k.km) order by k.a, k.b)
                        from public.netz_kanten k where k.karta = p_spiel), '[]'::jsonb),
    -- 64-03a: tekstovi kolodvora po jeziku { "<kolodvor>": { "<jezik>": { gruss, text, qa } } }
    'texte', coalesce((select jsonb_object_agg(t.ort, t.j) from (
                 select x.ort, jsonb_object_agg(x.sprache, jsonb_build_object('name', x.name, 'gruss', x.gruss, 'text', x.text, 'qa', x.qa)) j
                 from public.netz_texte x where x.karta = p_spiel group by x.ort) t), '{}'::jsonb),
    'verlauf', coalesce((select jsonb_agg(jsonb_build_object('am', p.am, 'wer', p.admin_email, 'aktion', p.aktion, 'ziel', p.ziel, 'daten', p.daten)
                                          order by p.id desc)
                         from (select * from public.admin_protokoll
                               where aktion in ('netz', 'spiel') and daten ->> 'spiel' = p_spiel order by id desc limit 30) p), '[]'::jsonb)
  );
end;
$function$;

-- admin_netz_kante_speichern
CREATE OR REPLACE FUNCTION public.admin_netz_kante_speichern(p_spiel text, p_a text, p_b text, p_km numeric)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_a text;
  v_b text;
  alt numeric;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_a is null or p_b is null or p_a = p_b then raise exception 'admin:netz_kante'; end if;
  if not exists (select 1 from public.netz_orte where karta = p_spiel and id = p_a)
     or not exists (select 1 from public.netz_orte where karta = p_spiel and id = p_b) then
    raise exception 'admin:netz_kante';
  end if;
  -- veza je neusmjerena: postojeća u bilo kojem smjeru se mijenja, nova se sprema kako je zadana
  select a, b, km into v_a, v_b, alt from public.netz_kanten
   where karta = p_spiel and ((a = p_a and b = p_b) or (a = p_b and b = p_a)) for update;
  if p_km is null then
    if v_a is null then raise exception 'admin:netz_kante'; end if;
    delete from public.netz_kanten where karta = p_spiel and a = v_a and b = v_b;
  else
    if p_km <= 0 or p_km > 2000 then raise exception 'admin:netz_km'; end if;
    if v_a is null then
      insert into public.netz_kanten (karta, a, b, km) values (p_spiel, p_a, p_b, round(p_km));
    else
      update public.netz_kanten set km = round(p_km) where karta = p_spiel and a = v_a and b = v_b;
    end if;
  end if;
  perform public.admin_protokoll_schreiben('netz', null, p_a || ' – ' || p_b,
    jsonb_build_object('spiel', p_spiel, 'kante', jsonb_build_array(p_a, p_b), 'alt', alt, 'neu', round(p_km)));
  return public.admin_netz(p_spiel);
end;
$function$;

-- admin_netz_namen_speichern
CREATE OR REPLACE FUNCTION public.admin_netz_namen_speichern(p_spiel text, p_sprache text, p_namen jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  r record;
  v_name text;
  n int := 0;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_sprache is null or p_sprache !~ '^[a-z]{2}$' then raise exception 'admin:sprache'; end if;
  if jsonb_typeof(p_namen) is distinct from 'object' then raise exception 'admin:netz_name'; end if;
  for r in select key, value from jsonb_each(p_namen) loop
    if not exists (select 1 from public.netz_orte where karta = p_spiel and id = r.key) then raise exception 'admin:netz_kante'; end if;
    v_name := nullif(btrim(coalesce(r.value #>> '{}', '')), '');
    if length(v_name) > 80 then raise exception 'admin:netz_name'; end if;
    if v_name is null then
      update public.netz_texte set name = null, geaendert = now() where karta = p_spiel and ort = r.key and sprache = p_sprache and name is not null;
      delete from public.netz_texte where karta = p_spiel and ort = r.key and sprache = p_sprache and name is null and gruss = '' and text = '';
    else
      insert into public.netz_texte as x (karta, ort, sprache, name, geaendert)
      values (p_spiel, r.key, p_sprache, v_name, now())
      on conflict (karta, ort, sprache) do update set name = excluded.name, geaendert = now()
      where x.name is distinct from excluded.name;
    end if;
    n := n + 1;
  end loop;
  perform public.admin_protokoll_schreiben('netz', null, 'namen (' || p_sprache || ')', jsonb_build_object('spiel', p_spiel, 'sprache', p_sprache, 'n', n));
  return public.admin_netz(p_spiel);
end;
$function$;

-- admin_netz_offen
CREATE OR REPLACE FUNCTION public.admin_netz_offen(p_sprache text, p_limit integer DEFAULT 40, p_nach text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_sprache is null or p_sprache !~ '^[a-z]{2}$' then raise exception 'admin:sprache'; end if;
  return jsonb_build_object(
    'zeilen', coalesce((select jsonb_agg(z order by z ->> 'code') from (
        select jsonb_build_object(
                 'code', 'N:' || x.karta || ':' || x.ort,
                 'name', o.name,
                 'texte', (select jsonb_object_agg(q.sprache, q.text) from public.netz_texte q
                            where q.karta = x.karta and q.ort = x.ort and q.text <> '' and q.sprache in (s.jezik, 'de', 'hr', 'en') and q.sprache <> p_sprache)) z
          from public.netz_texte x
          join public.karte s on s.kod = x.karta
          join public.netz_orte o on o.karta = x.karta and o.id = x.ort and o.aktiv
         where x.sprache = s.jezik and x.text <> '' and x.sprache <> p_sprache
           and not exists (select 1 from public.netz_texte t where t.karta = x.karta and t.ort = x.ort and t.sprache = p_sprache and t.text <> '')
           and (p_nach is null or 'N:' || x.karta || ':' || x.ort > p_nach)
         order by 'N:' || x.karta || ':' || x.ort
         limit greatest(1, least(coalesce(p_limit, 40), 200))) t), '[]'::jsonb),
    -- izvorni naziv → naziv na ciljnom jeziku (samo gdje postoji egzonim)
    'namen', coalesce((select jsonb_object_agg(o.name, t.name) from public.netz_texte t
                        join public.netz_orte o on o.karta = t.karta and o.id = t.ort
                       where t.sprache = p_sprache and t.name is not null), '{}'::jsonb)
  );
end;
$function$;

-- admin_netz_ort_speichern
CREATE OR REPLACE FUNCTION public.admin_netz_ort_speichern(p_spiel text, p_ort jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_id text := lower(btrim(coalesce(p_ort ->> 'id', '')));
  alt public.netz_orte;
  neu public.netz_orte;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.karte where kod = p_spiel) then raise exception 'admin:netz_spiel'; end if;
  if v_id !~ '^[a-z][a-z0-9_]{1,40}$' then raise exception 'admin:netz_id'; end if;
  if length(btrim(coalesce(p_ort ->> 'name', ''))) not between 1 and 80 then raise exception 'admin:netz_name'; end if;
  if coalesce(p_ort ->> 'typ', '') not in ('metropole', 'grossstadt', 'stadt', 'natur') then raise exception 'admin:netz_typ'; end if;
  if jsonb_typeof(p_ort -> 'lat') is distinct from 'number' or jsonb_typeof(p_ort -> 'lon') is distinct from 'number'
     or (p_ort ->> 'lat')::float8 not between -90 and 90 or (p_ort ->> 'lon')::float8 not between -180 and 180 then
    raise exception 'admin:netz_koordinaten';
  end if;
  if jsonb_typeof(p_ort -> 'einwohner_tsd') not in ('number', 'null') and p_ort ? 'einwohner_tsd' then raise exception 'admin:netz_einwohner'; end if;
  if nullif(btrim(coalesce(p_ort ->> 'wikidata', '')), '') !~ '^Q[0-9]{1,12}$' then raise exception 'admin:netz_wikidata'; end if;
  -- 64-04a: činjenice (brojevi) i slika; odobrena slika mora imati datoteku, autora i licencu
  if (jsonb_typeof(p_ort -> 'einwohner') not in ('number', 'null') and p_ort ? 'einwohner')
     or (jsonb_typeof(p_ort -> 'hoehe_m') not in ('number', 'null') and p_ort ? 'hoehe_m') then raise exception 'admin:netz_fakten'; end if;
  if nullif(p_ort ->> 'einwohner_stand', '') !~ '^\d{4}-\d{2}-\d{2}$' then raise exception 'admin:netz_fakten'; end if;
  if coalesce((p_ort ->> 'bild_freigabe')::boolean, false)
     and (nullif(btrim(coalesce(p_ort ->> 'bild_datei', '')), '') is null or nullif(btrim(coalesce(p_ort ->> 'bild_autor', '')), '') is null
          or nullif(btrim(coalesce(p_ort ->> 'bild_lizenz', '')), '') is null) then
    raise exception 'admin:netz_bild';
  end if;

  select * into alt from public.netz_orte where karta = p_spiel and id = v_id for update;
  insert into public.netz_orte as o (karta, id, name, typ, lat, lon, land, einwohner_tsd, wikipedia, wikidata, endpunkt, aktiv, reihenfolge, geaendert,
                                     einwohner, einwohner_stand, hoehe_m, bild_datei, bild_autor, bild_lizenz, bild_lizenz_url, bild_seite, bild_freigabe)
  values (p_spiel, v_id, btrim(p_ort ->> 'name'), p_ort ->> 'typ', (p_ort ->> 'lat')::float8, (p_ort ->> 'lon')::float8,
          nullif(btrim(coalesce(p_ort ->> 'land', '')), ''), (p_ort ->> 'einwohner_tsd')::numeric::int,
          nullif(btrim(coalesce(p_ort ->> 'wikipedia', '')), ''), nullif(btrim(coalesce(p_ort ->> 'wikidata', '')), ''),
          coalesce((p_ort ->> 'endpunkt')::boolean, true), coalesce((p_ort ->> 'aktiv')::boolean, true),
          (select coalesce(max(reihenfolge), 0) + 1 from public.netz_orte where karta = p_spiel), now(),
          (p_ort ->> 'einwohner')::numeric::int, nullif(p_ort ->> 'einwohner_stand', '')::date, (p_ort ->> 'hoehe_m')::numeric::int,
          nullif(btrim(coalesce(p_ort ->> 'bild_datei', '')), ''), nullif(btrim(coalesce(p_ort ->> 'bild_autor', '')), ''),
          nullif(btrim(coalesce(p_ort ->> 'bild_lizenz', '')), ''), nullif(btrim(coalesce(p_ort ->> 'bild_lizenz_url', '')), ''),
          nullif(btrim(coalesce(p_ort ->> 'bild_seite', '')), ''), coalesce((p_ort ->> 'bild_freigabe')::boolean, false))
  on conflict (karta, id) do update set
    name = excluded.name, typ = excluded.typ, lat = excluded.lat, lon = excluded.lon, land = excluded.land,
    einwohner_tsd = excluded.einwohner_tsd, wikipedia = excluded.wikipedia, wikidata = excluded.wikidata, endpunkt = excluded.endpunkt, aktiv = excluded.aktiv,
    einwohner = excluded.einwohner, einwohner_stand = excluded.einwohner_stand, hoehe_m = excluded.hoehe_m, bild_datei = excluded.bild_datei,
    bild_autor = excluded.bild_autor, bild_lizenz = excluded.bild_lizenz, bild_lizenz_url = excluded.bild_lizenz_url, bild_seite = excluded.bild_seite,
    bild_freigabe = excluded.bild_freigabe,
    geaendert = now()                                   -- redoslijed postojeće stanice ostaje (boje polja)
  returning * into neu;

  perform public.admin_protokoll_schreiben('netz', null, neu.name, jsonb_build_object('spiel', p_spiel, 'ort', v_id,
    'alt', case when alt.id is null then null else to_jsonb(alt) - 'geaendert' - 'karta' end, 'neu', to_jsonb(neu) - 'geaendert' - 'karta'));
  return public.admin_netz(p_spiel);
end;
$function$;

-- admin_netz_text_speichern
CREATE OR REPLACE FUNCTION public.admin_netz_text_speichern(p_spiel text, p_ort text, p_sprache text, p_gruss text, p_text text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  alt public.netz_texte;
  v_gruss text := btrim(coalesce(p_gruss, ''));
  v_text text := btrim(coalesce(p_text, ''));
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.netz_orte where karta = p_spiel and id = p_ort) then raise exception 'admin:netz_kante'; end if;
  if p_sprache is null or p_sprache !~ '^[a-z]{2}$' then raise exception 'admin:sprache'; end if;
  if length(v_gruss) > 60 or length(v_text) > 400 then raise exception 'admin:netz_text'; end if;
  select * into alt from public.netz_texte where karta = p_spiel and ort = p_ort and sprache = p_sprache for update;
  if v_gruss = '' and v_text = '' and alt.name is null then          -- 64-03b: naziv na tom jeziku ostaje
    delete from public.netz_texte where karta = p_spiel and ort = p_ort and sprache = p_sprache;
  else
    insert into public.netz_texte as x (karta, ort, sprache, gruss, text, qa, geaendert)
    values (p_spiel, p_ort, p_sprache, v_gruss, v_text, 'mensch', now())
    on conflict (karta, ort, sprache) do update set gruss = excluded.gruss, text = excluded.text, qa = 'mensch', geaendert = now();
  end if;
  perform public.admin_protokoll_schreiben('netz', null, p_ort || ' (' || p_sprache || ')', jsonb_build_object('spiel', p_spiel, 'ort', p_ort, 'sprache', p_sprache,
    'alt', case when alt.ort is null then null else jsonb_build_object('gruss', alt.gruss, 'text', alt.text) end,
    'neu', jsonb_build_object('gruss', v_gruss, 'text', v_text)));
  return public.admin_netz(p_spiel);
end;
$function$;

-- admin_netz_uebersetzung_speichern
CREATE OR REPLACE FUNCTION public.admin_netz_uebersetzung_speichern(p_sprache text, p_zeilen jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  z jsonb;
  v_spiel text;
  v_ort text;
  v_text text;
  n int := 0;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_sprache is null or p_sprache !~ '^[a-z]{2}$' then raise exception 'admin:sprache'; end if;
  for z in select * from jsonb_array_elements(coalesce(p_zeilen, '[]'::jsonb)) loop
    v_spiel := split_part(z ->> 'code', ':', 2);
    v_ort := split_part(z ->> 'code', ':', 3);
    v_text := btrim(coalesce(z ->> 'text', ''));
    if split_part(z ->> 'code', ':', 1) <> 'N' or v_text = '' or length(v_text) > 400 then continue; end if;
    if not exists (select 1 from public.netz_orte where karta = v_spiel and id = v_ort) then continue; end if;
    insert into public.netz_texte as x (karta, ort, sprache, text, qa, geaendert)
    values (v_spiel, v_ort, p_sprache, v_text, 'ki', now())
    on conflict (karta, ort, sprache) do update set text = excluded.text, qa = 'ki', geaendert = now()
    where x.text = '' or x.qa = 'ki';                 -- ljudski tekst se ne prepisuje
    n := n + 1;
  end loop;
  perform public.admin_protokoll_schreiben('uebersetzt', null, 'netz', jsonb_build_object('sprache', p_sprache, 'n', n));
  return jsonb_build_object('gespeichert', n);
end;
$function$;

-- admin_uebersetzen_stand
CREATE OR REPLACE FUNCTION public.admin_uebersetzen_stand(p_sprache text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'katalog_antwort', (select jsonb_build_object('gesamt', count(*),
                          'fertig', count(*) filter (where exists (select 1 from public.katalog_antworten_text t
                                                                    where t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = p_sprache)))
                          from public.katalog_antworten a
                          join public.katalog_fragen f on f.edition = a.edition and f.zielgruppe = a.zielgruppe and f.code = a.frage_code
                         where a.aktiv and a.status <> 'Neaktivno' and f.aktiv),
    'katalog_frage', (select jsonb_build_object('gesamt', count(*),
                        'fertig', count(*) filter (where exists (select 1 from public.katalog_fragen_text t
                                                                  where t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code and t.sprache = p_sprache)))
                        from public.katalog_fragen f where f.aktiv),
    'duell', (select jsonb_build_object('gesamt', count(*),
                'fertig', count(*) filter (where exists (select 1 from public.duell_texte t where t.code = d.id and t.sprache = p_sprache)))
                from public.duell_fragen d where d.aktiv and not d.test),
    'lernen', (select jsonb_build_object('gesamt', count(*),
                 'fertig', count(*) filter (where exists (select 1 from public.lern_woerter w where w.kod = b.kod and w.sprache = p_sprache)))
                 from public.lern_begriffe b where b.aktiv),
    -- 64-03c: rečenice kolodvora (izvor = tekst na jeziku igre)
    'netz', (select jsonb_build_object('gesamt', count(*),
               'fertig', count(*) filter (where exists (select 1 from public.netz_texte z
                                                         where z.karta = x.karta and z.ort = x.ort and z.sprache = p_sprache and z.text <> '')))
               from public.netz_texte x
               join public.karte s on s.kod = x.karta
               join public.netz_orte o on o.karta = x.karta and o.id = x.ort and o.aktiv
              where x.sprache = s.jezik and x.text <> ''));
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
      with f as (select * from public.spiel_felder sf where sf.karta = public.spiel_karta(o.igra)),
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
       f as (select * from public.spiel_felder sf where sf.karta = public.spiel_karta(v_karte))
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
           f as (select * from public.spiel_felder sf where sf.karta = public.spiel_karta(r.spiel)),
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

CREATE OR REPLACE FUNCTION public.erfolge_laden(p jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_ueber boolean := coalesce((p->>'ueberschreiben')::boolean, false);
  n_neu integer := 0;
  n_f integer := 0;
  x jsonb;
  i integer := 0;
  v_neu boolean;
begin
  if p ? 'punkte' then
    update public.fortschritt_konfig
       set punkte = case when v_ueber then punkte || (p->'punkte') else (p->'punkte') || punkte end, geladen = now()
     where id = 1;
  end if;
  for x in select * from jsonb_array_elements(coalesce(p->'familien', '[]'::jsonb)) loop
    i := i + 1;
    v_neu := not exists (select 1 from public.erfolg_familien where id = x->>'id');
    insert into public.erfolg_familien (id, gruppe, reihenfolge, name, text, text_eins, hinweis, sammlung, metrik, scope, stufen, punkte, ikona, geheim, aktiv)
    values (x->>'id', x->>'gruppe', i, x->>'name', x->>'text', x->>'text_eins', x->>'hinweis', x->>'sammlung', x->>'metrik', coalesce(x->>'scope', 'global'),
            (select array_agg(v::numeric order by o) from jsonb_array_elements_text(x->'stufen') with ordinality t(v, o)),
            (select array_agg(v::int order by o) from jsonb_array_elements_text(x->'punkte') with ordinality t(v, o)),
            nullif(x->>'ikona', ''), coalesce((x->>'geheim')::boolean, false), coalesce((x->>'aktiv')::boolean, true))
    on conflict (id) do update set gruppe = excluded.gruppe, reihenfolge = excluded.reihenfolge, name = excluded.name, text = excluded.text,
      text_eins = excluded.text_eins, hinweis = excluded.hinweis, sammlung = excluded.sammlung, metrik = excluded.metrik, scope = excluded.scope, stufen = excluded.stufen, punkte = excluded.punkte,
      ikona = excluded.ikona, geheim = excluded.geheim, aktiv = excluded.aktiv, geaendert = now()
     where v_ueber;
    if v_neu then n_neu := n_neu + 1; end if;
  end loop;
  -- izbačeni (37-07): ostaju u bazi, neaktivni
  if v_ueber and p ? 'ausgemustert' then
    update public.erfolg_familien set aktiv = false, geaendert = now()
     where id in (select jsonb_array_elements_text(p->'ausgemustert'));
  end if;
  if p ? 'felder' then
    delete from public.spiel_felder where karta in (select distinct upper(f->>'spiel') from jsonb_array_elements(p->'felder') f);
    insert into public.spiel_felder (karta, id, km2, bl)
    select upper(f->>'spiel'), f->>'id', (f->>'km2')::numeric, f->>'bl' from jsonb_array_elements(p->'felder') f
     where exists (select 1 from public.karte k where k.kod = upper(f->>'spiel'));
    get diagnostics n_f = row_count;
  end if;
  return jsonb_build_object('familien', i, 'neu', n_neu, 'ueberschrieben', v_ueber, 'felder', n_f);
end;
$function$;

commit;

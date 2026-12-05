-- Sprint 64-03b (Kresimir 5. 12. 2026: „sav sadržaj koji prikazujemo korisniku mora moći biti na jeziku koji igrač želi“):
-- nazivi kolodvora po jeziku (egzonimi: Köln → Cologne / Colonia, München → Munich), izvor Wikidata.
--   netz_orte + wikidata             – Q-broj mjesta (81 kolodvor, provjereno preko de.wikipedia 5. 12. 2026)
--   netz_texte + name                – naziv na tom jeziku; null = vrijedi izvorni naziv iz netz_orte. Pozdrav ostaje izvoran (samo jezik igre).
--   admin_netz_namen_speichern(...)  – admin Inhalte › Netz › „Nazivi po jeziku“: nazivi jednog jezika odjednom (prijedlog iz Wikidate u pregledniku)
--   admin_netz, admin_netz_ort_speichern, admin_netz_text_speichern, spiel_daten_lesen – dopunjeni (wikidata, name, texte_i18n)
-- Prikaz naziva i teksta na jeziku igrača u igri i na stranicama kolodvora: 64-03d. Prijevod rečenica (KI): 64-03c.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

alter table public.netz_orte add column if not exists wikidata text;
comment on column public.netz_orte.wikidata is '64-03b: Wikidata Q-broj mjesta – izvor naziva po jeziku (admin Inhalte › Netz)';
alter table public.netz_texte add column if not exists name text;
comment on column public.netz_texte.name is '64-03b: naziv kolodvora na tom jeziku (egzonim); null = izvorni naziv';

update public.netz_orte n set wikidata = v.q
from (values
  ('muenchen', 'Q1726'),
  ('nuernberg', 'Q2090'),
  ('augsburg', 'Q2749'),
  ('regensburg', 'Q2978'),
  ('wuerzburg', 'Q2999'),
  ('ingolstadt', 'Q3004'),
  ('bamberg', 'Q3936'),
  ('bayreuth', 'Q3923'),
  ('passau', 'Q4190'),
  ('bad_fuessing', 'Q506896'),
  ('berchtesgaden', 'Q278221'),
  ('garmisch', 'Q127043'),
  ('fuessen', 'Q262684'),
  ('lindau', 'Q153969'),
  ('stuttgart', 'Q1022'),
  ('mannheim', 'Q2119'),
  ('karlsruhe', 'Q1040'),
  ('freiburg', 'Q2833'),
  ('heidelberg', 'Q2966'),
  ('heilbronn', 'Q715'),
  ('ulm', 'Q3012'),
  ('tuebingen', 'Q3806'),
  ('konstanz', 'Q3834'),
  ('goeppingen', 'Q4072'),
  ('baden_baden', 'Q4100'),
  ('koeln', 'Q365'),
  ('duesseldorf', 'Q1718'),
  ('dortmund', 'Q1295'),
  ('essen', 'Q2066'),
  ('bonn', 'Q586'),
  ('bielefeld', 'Q2112'),
  ('muenster', 'Q2742'),
  ('aachen', 'Q1017'),
  ('paderborn', 'Q2971'),
  ('siegen', 'Q3167'),
  ('hannover', 'Q1715'),
  ('braunschweig', 'Q2773'),
  ('oldenburg', 'Q2936'),
  ('osnabrueck', 'Q2916'),
  ('goettingen', 'Q3033'),
  ('lueneburg', 'Q3920'),
  ('emden', 'Q4174'),
  ('goslar', 'Q3896'),
  ('frankfurt', 'Q1794'),
  ('wiesbaden', 'Q1721'),
  ('kassel', 'Q2865'),
  ('marburg', 'Q3869'),
  ('fulda', 'Q3963'),
  ('leipzig', 'Q2079'),
  ('dresden', 'Q1731'),
  ('chemnitz', 'Q2795'),
  ('zwickau', 'Q3778'),
  ('goerlitz', 'Q4077'),
  ('mainz', 'Q1720'),
  ('koblenz', 'Q3104'),
  ('trier', 'Q3138'),
  ('kaiserslautern', 'Q3758'),
  ('kiel', 'Q1707'),
  ('luebeck', 'Q2843'),
  ('flensburg', 'Q3798'),
  ('sylt', 'Q3107'),
  ('rostock', 'Q2861'),
  ('schwerin', 'Q1709'),
  ('neubrandenburg', 'Q3958'),
  ('ruegen', 'Q3237'),
  ('potsdam', 'Q1711'),
  ('cottbus', 'Q3214'),
  ('frankfurt_oder', 'Q4024'),
  ('neuruppin', 'Q16085'),
  ('magdeburg', 'Q1733'),
  ('halle', 'Q2814'),
  ('wittenberg', 'Q6837'),
  ('wernigerode', 'Q15982'),
  ('erfurt', 'Q1729'),
  ('jena', 'Q3150'),
  ('eisenach', 'Q7070'),
  ('berlin', 'Q64'),
  ('hamburg', 'Q1055'),
  ('bremen', 'Q24879'),
  ('bremerhaven', 'Q2706'),
  ('saarbruecken', 'Q1724')
) as v (id, q)
where n.spiel = 'de' and n.id = v.id and n.wikidata is null;

create or replace function public.spiel_daten_lesen()
returns jsonb
language sql stable security definer set search_path = public
as $$
  select jsonb_build_object(
    'domain', coalesce((select s.domain from public.spiele s where s.art = 'haupt' order by s.reihenfolge, s.id limit 1), 'wieweit.com'),
    'spiele', coalesce((select jsonb_agg(jsonb_strip_nulls(jsonb_build_object(
                'id', s.id, 'name', s.name, 'kurz', coalesce(s.kurz, s.name), 'art', s.art, 'pfad', s.pfad, 'einstieg', s.einstieg,
                'start', coalesce(s.start, date '2026-11-01'), 'sprache', s.sprache, 'zeitzone', s.zeitzone, 'trasse', s.trasse))
              order by s.reihenfolge, s.id)
              from public.spiele s where s.art = 'haupt' and s.aktiv), '[]'::jsonb),
    'netz', coalesce((select jsonb_object_agg(s.id, jsonb_build_object(
                'orte', coalesce((select jsonb_agg(jsonb_strip_nulls(jsonb_build_object('id', o.id, 'name', o.name, 'typ', o.typ, 'lat', o.lat, 'lon', o.lon,
                                    'land', o.land, 'einwohner_tsd', o.einwohner_tsd, 'wikipedia', o.wikipedia, 'wikidata', o.wikidata)) order by o.reihenfolge nulls last, o.id)
                                  from public.netz_orte o where o.spiel = s.id and o.aktiv), '[]'::jsonb),
                'kanten', coalesce((select jsonb_agg(jsonb_build_array(k.a, k.b, k.km) order by k.a, k.b)
                                    from public.netz_kanten k
                                    join public.netz_orte oa on oa.spiel = k.spiel and oa.id = k.a and oa.aktiv
                                    join public.netz_orte ob on ob.spiel = k.spiel and ob.id = k.b and ob.aktiv
                                    where k.spiel = s.id), '[]'::jsonb)))
              from public.spiele s where s.art = 'haupt' and s.aktiv), '{}'::jsonb),
    'gruppen', coalesce((select jsonb_object_agg(g.kod, g.bereich)
                from public.katalog_gruppen g
                where g.ober is null
                  and g.edition = (select max(e.edition) from public.katalog_editionen e where e.status = 'aktiv')), '{}'::jsonb),
    'regeln', public.spiel_regeln_lesen(),
    -- 64-03a: pozdrav i tekst po kolodvoru na jeziku igre (spiele.sprache de-DE → de)
    'texte', coalesce((select jsonb_object_agg(s.id, coalesce((select jsonb_object_agg(x.ort, jsonb_build_object('gruss', x.gruss, 'text', x.text))
                                   from public.netz_texte x
                                   join public.netz_orte o on o.spiel = x.spiel and o.id = x.ort and o.aktiv
                                   where x.spiel = s.id and x.sprache = left(s.sprache, 2) and (x.gruss <> '' or x.text <> '')), '{}'::jsonb))
              from public.spiele s where s.art = 'haupt' and s.aktiv), '{}'::jsonb),
    -- 64-03b: nazivi i tekstovi po jeziku za prikaz na jeziku igrača { "<igra>": { "<kolodvor>": { "<jezik>": { name?, text? } } } }
    'texte_i18n', coalesce((select jsonb_object_agg(s.id, coalesce((select jsonb_object_agg(t.ort, t.j) from (
                     select x.ort, jsonb_object_agg(x.sprache, jsonb_strip_nulls(jsonb_build_object('name', x.name, 'text', nullif(x.text, '')))) j
                     from public.netz_texte x
                     join public.netz_orte o on o.spiel = x.spiel and o.id = x.ort and o.aktiv
                     where x.spiel = s.id and x.sprache <> left(s.sprache, 2) and (x.name is not null or x.text <> '')
                     group by x.ort) t), '{}'::jsonb))
              from public.spiele s where s.art = 'haupt' and s.aktiv), '{}'::jsonb)
  );
$$;
revoke all on function public.spiel_daten_lesen() from public;
grant execute on function public.spiel_daten_lesen() to anon, authenticated, service_role;

create or replace function public.admin_netz(p_spiel text)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.spiele where id = p_spiel) then raise exception 'admin:netz_spiel'; end if;
  return jsonb_build_object(
    'spiel', (select jsonb_build_object('id', s.id, 'name', s.name, 'kurz', coalesce(s.kurz, s.name), 'pfad', s.pfad, 'einstieg', s.einstieg,
                                        'domain', s.domain, 'start', s.start, 'sprache', s.sprache, 'zeitzone', s.zeitzone, 'trasse', s.trasse)
              from public.spiele s where s.id = p_spiel),
    'orte', coalesce((select jsonb_agg(jsonb_build_object('id', o.id, 'name', o.name, 'typ', o.typ, 'lat', o.lat, 'lon', o.lon, 'land', o.land,
                                         'einwohner_tsd', o.einwohner_tsd, 'wikipedia', o.wikipedia, 'wikidata', o.wikidata, 'endpunkt', o.endpunkt, 'aktiv', o.aktiv,
                                         'reihenfolge', o.reihenfolge, 'geaendert', o.geaendert)
                                       order by o.reihenfolge nulls last, o.id)
                      from public.netz_orte o where o.spiel = p_spiel), '[]'::jsonb),
    'kanten', coalesce((select jsonb_agg(jsonb_build_array(k.a, k.b, k.km) order by k.a, k.b)
                        from public.netz_kanten k where k.spiel = p_spiel), '[]'::jsonb),
    -- 64-03a: tekstovi kolodvora po jeziku { "<kolodvor>": { "<jezik>": { gruss, text, qa } } }
    'texte', coalesce((select jsonb_object_agg(t.ort, t.j) from (
                 select x.ort, jsonb_object_agg(x.sprache, jsonb_build_object('name', x.name, 'gruss', x.gruss, 'text', x.text, 'qa', x.qa)) j
                 from public.netz_texte x where x.spiel = p_spiel group by x.ort) t), '{}'::jsonb),
    'verlauf', coalesce((select jsonb_agg(jsonb_build_object('am', p.am, 'wer', p.admin_email, 'aktion', p.aktion, 'ziel', p.ziel, 'daten', p.daten)
                                          order by p.id desc)
                         from (select * from public.admin_protokoll
                               where aktion in ('netz', 'spiel') and daten ->> 'spiel' = p_spiel order by id desc limit 30) p), '[]'::jsonb)
  );
end;
$$;
revoke all on function public.admin_netz(text) from public, anon;
grant execute on function public.admin_netz(text) to authenticated;

create or replace function public.admin_netz_ort_speichern(p_spiel text, p_ort jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_id text := lower(btrim(coalesce(p_ort ->> 'id', '')));
  alt public.netz_orte;
  neu public.netz_orte;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.spiele where id = p_spiel) then raise exception 'admin:netz_spiel'; end if;
  if v_id !~ '^[a-z][a-z0-9_]{1,40}$' then raise exception 'admin:netz_id'; end if;
  if length(btrim(coalesce(p_ort ->> 'name', ''))) not between 1 and 80 then raise exception 'admin:netz_name'; end if;
  if coalesce(p_ort ->> 'typ', '') not in ('metropole', 'grossstadt', 'stadt', 'natur') then raise exception 'admin:netz_typ'; end if;
  if jsonb_typeof(p_ort -> 'lat') is distinct from 'number' or jsonb_typeof(p_ort -> 'lon') is distinct from 'number'
     or (p_ort ->> 'lat')::float8 not between -90 and 90 or (p_ort ->> 'lon')::float8 not between -180 and 180 then
    raise exception 'admin:netz_koordinaten';
  end if;
  if jsonb_typeof(p_ort -> 'einwohner_tsd') not in ('number', 'null') and p_ort ? 'einwohner_tsd' then raise exception 'admin:netz_einwohner'; end if;
  if nullif(btrim(coalesce(p_ort ->> 'wikidata', '')), '') !~ '^Q[0-9]{1,12}$' then raise exception 'admin:netz_wikidata'; end if;

  select * into alt from public.netz_orte where spiel = p_spiel and id = v_id for update;
  insert into public.netz_orte as o (spiel, id, name, typ, lat, lon, land, einwohner_tsd, wikipedia, wikidata, endpunkt, aktiv, reihenfolge, geaendert)
  values (p_spiel, v_id, btrim(p_ort ->> 'name'), p_ort ->> 'typ', (p_ort ->> 'lat')::float8, (p_ort ->> 'lon')::float8,
          nullif(btrim(coalesce(p_ort ->> 'land', '')), ''), (p_ort ->> 'einwohner_tsd')::numeric::int,
          nullif(btrim(coalesce(p_ort ->> 'wikipedia', '')), ''), nullif(btrim(coalesce(p_ort ->> 'wikidata', '')), ''),
          coalesce((p_ort ->> 'endpunkt')::boolean, true), coalesce((p_ort ->> 'aktiv')::boolean, true),
          (select coalesce(max(reihenfolge), 0) + 1 from public.netz_orte where spiel = p_spiel), now())
  on conflict (spiel, id) do update set
    name = excluded.name, typ = excluded.typ, lat = excluded.lat, lon = excluded.lon, land = excluded.land,
    einwohner_tsd = excluded.einwohner_tsd, wikipedia = excluded.wikipedia, wikidata = excluded.wikidata, endpunkt = excluded.endpunkt, aktiv = excluded.aktiv,
    geaendert = now()                                   -- redoslijed postojeće stanice ostaje (boje polja)
  returning * into neu;

  perform public.admin_protokoll_schreiben('netz', null, neu.name, jsonb_build_object('spiel', p_spiel, 'ort', v_id,
    'alt', case when alt.id is null then null else to_jsonb(alt) - 'geaendert' - 'spiel' end, 'neu', to_jsonb(neu) - 'geaendert' - 'spiel'));
  return public.admin_netz(p_spiel);
end;
$$;
revoke all on function public.admin_netz_ort_speichern(text, jsonb) from public, anon;
grant execute on function public.admin_netz_ort_speichern(text, jsonb) to authenticated;

create or replace function public.admin_netz_text_speichern(p_spiel text, p_ort text, p_sprache text, p_gruss text, p_text text)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  alt public.netz_texte;
  v_gruss text := btrim(coalesce(p_gruss, ''));
  v_text text := btrim(coalesce(p_text, ''));
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.netz_orte where spiel = p_spiel and id = p_ort) then raise exception 'admin:netz_kante'; end if;
  if p_sprache is null or p_sprache !~ '^[a-z]{2}$' then raise exception 'admin:sprache'; end if;
  if length(v_gruss) > 60 or length(v_text) > 400 then raise exception 'admin:netz_text'; end if;
  select * into alt from public.netz_texte where spiel = p_spiel and ort = p_ort and sprache = p_sprache for update;
  if v_gruss = '' and v_text = '' and alt.name is null then          -- 64-03b: naziv na tom jeziku ostaje
    delete from public.netz_texte where spiel = p_spiel and ort = p_ort and sprache = p_sprache;
  else
    insert into public.netz_texte as x (spiel, ort, sprache, gruss, text, qa, geaendert)
    values (p_spiel, p_ort, p_sprache, v_gruss, v_text, 'mensch', now())
    on conflict (spiel, ort, sprache) do update set gruss = excluded.gruss, text = excluded.text, qa = 'mensch', geaendert = now();
  end if;
  perform public.admin_protokoll_schreiben('netz', null, p_ort || ' (' || p_sprache || ')', jsonb_build_object('spiel', p_spiel, 'ort', p_ort, 'sprache', p_sprache,
    'alt', case when alt.ort is null then null else jsonb_build_object('gruss', alt.gruss, 'text', alt.text) end,
    'neu', jsonb_build_object('gruss', v_gruss, 'text', v_text)));
  return public.admin_netz(p_spiel);
end;
$$;
revoke all on function public.admin_netz_text_speichern(text, text, text, text, text) from public, anon;
grant execute on function public.admin_netz_text_speichern(text, text, text, text, text) to authenticated;

-- p_namen = { "<kolodvor>": "<naziv>" | null }  (null ili prazno = izvorni naziv)
create or replace function public.admin_netz_namen_speichern(p_spiel text, p_sprache text, p_namen jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  r record;
  v_name text;
  n int := 0;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_sprache is null or p_sprache !~ '^[a-z]{2}$' then raise exception 'admin:sprache'; end if;
  if jsonb_typeof(p_namen) is distinct from 'object' then raise exception 'admin:netz_name'; end if;
  for r in select key, value from jsonb_each(p_namen) loop
    if not exists (select 1 from public.netz_orte where spiel = p_spiel and id = r.key) then raise exception 'admin:netz_kante'; end if;
    v_name := nullif(btrim(coalesce(r.value #>> '{}', '')), '');
    if length(v_name) > 80 then raise exception 'admin:netz_name'; end if;
    if v_name is null then
      update public.netz_texte set name = null, geaendert = now() where spiel = p_spiel and ort = r.key and sprache = p_sprache and name is not null;
      delete from public.netz_texte where spiel = p_spiel and ort = r.key and sprache = p_sprache and name is null and gruss = '' and text = '';
    else
      insert into public.netz_texte as x (spiel, ort, sprache, name, geaendert)
      values (p_spiel, r.key, p_sprache, v_name, now())
      on conflict (spiel, ort, sprache) do update set name = excluded.name, geaendert = now()
      where x.name is distinct from excluded.name;
    end if;
    n := n + 1;
  end loop;
  perform public.admin_protokoll_schreiben('netz', null, 'namen (' || p_sprache || ')', jsonb_build_object('spiel', p_spiel, 'sprache', p_sprache, 'n', n));
  return public.admin_netz(p_spiel);
end;
$$;
revoke all on function public.admin_netz_namen_speichern(text, text, jsonb) from public, anon;
grant execute on function public.admin_netz_namen_speichern(text, text, jsonb) to authenticated;

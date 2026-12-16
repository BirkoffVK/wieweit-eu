-- 87-14c (15. 12. 2026, A_Doku/AC_Sprint/Sprint-87/87-14_Kontinentalne_karte.md): „Dodaj zemlju“ – kolodvori i veze s karte zemlje dodaju se
-- na kartu od više zemalja (IR ili kontinent) BEZ brisanja; smije i kad karta već ima rute (postojeći kolodvori, veze i rute ostaju).
-- Kandidati dobivaju oznaku na_karti (ista Wikidata ili isto mjesto) – admin nudi samo nove.
begin;

CREATE OR REPLACE FUNCTION public.admin_netz_ir_kandidati(p_karta text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_laender text[];
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_karta !~ '^(IR|KO)-' then raise exception 'admin:netz_spiel'; end if;
  v_laender := public.karta_laender(p_karta);
  return jsonb_build_object(
    'orte', coalesce((select jsonb_agg(jsonb_build_object('karta', o.karta, 'id', o.id, 'name', o.name, 'typ', o.typ, 'lat', o.lat, 'lon', o.lon,
                                                          'einwohner', coalesce(o.einwohner, o.einwohner_tsd * 1000, 0), 'wikidata', o.wikidata,
                                                          'wikipedia', o.wikipedia, 'bild', o.bild_datei is not null and o.bild_freigabe,
                                                          -- 87-14c: kolodvor je već na ovoj karti (ista Wikidata ili isto mjesto)
                                                          'na_karti', exists (select 1 from public.netz_orte t where t.karta = p_karta
                                                                               and ((t.wikidata is not null and t.wikidata = o.wikidata)
                                                                                    or (abs(t.lat - o.lat) < 0.001 and abs(t.lon - o.lon) < 0.001))))
                                       order by o.karta, o.reihenfolge, o.id)
                        from public.netz_orte o
                       where o.karta = any (v_laender) and o.aktiv), '[]'::jsonb),
    'bez_karte', coalesce((select jsonb_agg(l order by l) from unnest(v_laender) l
                            where not exists (select 1 from public.netz_orte o where o.karta = l)), '[]'::jsonb));
end;
$function$;

create or replace function public.admin_netz_dodaj(p_karta text, p_orte jsonb, p_kanten jsonb)
 returns jsonb
 language plpgsql
 security definer
 set search_path to ''
as $function$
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

  -- tekstovi i nazivi novih kolodvora (kao admin_netz_ir_uvoz): jezik karte izvora → jezik ove karte, zatim ostali jezici
  insert into public.netz_texte (karta, ort, sprache, name, gruss, text, qa, geaendert)
  select p_karta, i.id, v_jezik, x.name, x.gruss, x.text, x.qa, now()
    from pg_temp._dz i
    join public.karte kk on kk.kod = i.izvor
    join public.netz_texte x on x.karta = i.izvor and x.ort = i.ort and x.sprache = kk.jezik
  on conflict (karta, ort, sprache) do nothing;
  insert into public.netz_texte (karta, ort, sprache, name, gruss, text, qa, geaendert)
  select p_karta, i.id, x.sprache, x.name, x.gruss, x.text, x.qa, now()
    from pg_temp._dz i
    join public.karte kk on kk.kod = i.izvor
    join public.netz_texte x on x.karta = i.izvor and x.ort = i.ort and x.sprache <> kk.jezik
  on conflict (karta, ort, sprache) do nothing;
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
revoke all on function public.admin_netz_dodaj(text, jsonb, jsonb) from public, anon;
grant execute on function public.admin_netz_dodaj(text, jsonb, jsonb) to authenticated;

-- ---------- tekstovi admina (de-DE u web/texte-admin/de-DE.json) ----------
insert into public.ui_texte (bereich, schluessel, sprache, wert, qa) values
  ('admin', 'admin.km_dz_titel', 'hr-HR', to_jsonb('Dodaj zemlju'::text), 'import'),
  ('admin', 'admin.km_dz_titel', 'en-GB', to_jsonb('Add country'::text), 'import'),
  ('admin', 'admin.km_dz_h', 'hr-HR', to_jsonb('Kolodvori zemlje koja još nije na ovoj karti dodaju se uz postojeće – ništa se ne briše, rute ostaju. Zatim korak „Objava mreže“.'::text), 'import'),
  ('admin', 'admin.km_dz_h', 'en-GB', to_jsonb('Stations of a country not yet on this map are added to the existing ones – nothing is deleted, routes stay. Then step “Publish network”.'::text), 'import'),
  ('admin', 'admin.km_dz_zemlja', 'hr-HR', to_jsonb('Zemlja'::text), 'import'),
  ('admin', 'admin.km_dz_zemlja', 'en-GB', to_jsonb('Country'::text), 'import'),
  ('admin', 'admin.km_dz_nema', 'hr-HR', to_jsonb('Nema zemlje s kartom koja još nije na ovoj karti.'::text), 'import'),
  ('admin', 'admin.km_dz_nema', 'en-GB', to_jsonb('No country with a map that is not on this map yet.'::text), 'import'),
  ('admin', 'admin.km_dz_pripremi', 'hr-HR', to_jsonb('Pripremi'::text), 'import'),
  ('admin', 'admin.km_dz_pripremi', 'en-GB', to_jsonb('Prepare'::text), 'import'),
  ('admin', 'admin.km_dz_stand', 'hr-HR', to_jsonb('{n} novih kolodvora od {von}, {kanten} novih veza (uz {postojeci} postojećih kolodvora)'::text), 'import'),
  ('admin', 'admin.km_dz_stand', 'en-GB', to_jsonb('{n} new stations of {von}, {kanten} new connections (next to {postojeci} existing stations)'::text), 'import'),
  ('admin', 'admin.km_dz_spremi', 'hr-HR', to_jsonb('Dodaj na kartu'::text), 'import'),
  ('admin', 'admin.km_dz_spremi', 'en-GB', to_jsonb('Add to map'::text), 'import'),
  ('admin', 'admin.km_dz_ok', 'hr-HR', to_jsonb('Dodano: {orte} kolodvora, {kanten} veza – {texte} s tekstom, {slike} sa slikom. Sada korak „Objava mreže“.'::text), 'import'),
  ('admin', 'admin.km_dz_ok', 'en-GB', to_jsonb('Added: {orte} stations, {kanten} connections – {texte} with text, {slike} with picture. Now step “Publish network”.'::text), 'import')
on conflict do nothing;

commit;

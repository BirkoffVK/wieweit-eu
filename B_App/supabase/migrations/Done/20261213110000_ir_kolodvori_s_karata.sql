-- 13. 12. 2026 (Kresimir: „cilj nije da imamo nove kolodvore nego da recikliramo postojeće podatke“): Nova karta › 3 Kolodvori i veze za IR kartu –
-- kolodvori se preuzimaju s karata država regije (karta_laender) zajedno s Wikidatom, slikom i netz_texte (nazivi, pozdrav, tekst na svim jezicima).
-- Jezik karte izvora (DE: de, AT: at, CH: chd) postaje jezik IR karte; ostali jezici ostaju pod svojom oznakom. Veze slaže admin iznova (i preko granica).

-- kandidati: svi kolodvori karata država regije + države bez karte
create or replace function public.admin_netz_ir_kandidati(p_karta text)
returns jsonb
language plpgsql
stable
security definer
set search_path to ''
as $function$
declare
  v_laender text[];
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_karta !~ '^IR-' then raise exception 'admin:netz_spiel'; end if;
  v_laender := public.karta_laender(p_karta);
  return jsonb_build_object(
    'orte', coalesce((select jsonb_agg(jsonb_build_object('karta', o.karta, 'id', o.id, 'name', o.name, 'typ', o.typ, 'lat', o.lat, 'lon', o.lon,
                                                          'einwohner', coalesce(o.einwohner, o.einwohner_tsd * 1000, 0), 'wikidata', o.wikidata,
                                                          'wikipedia', o.wikipedia, 'bild', o.bild_datei is not null and o.bild_freigabe)
                                       order by o.karta, o.reihenfolge, o.id)
                        from public.netz_orte o
                       where o.karta = any (v_laender) and o.aktiv), '[]'::jsonb),
    'bez_karte', coalesce((select jsonb_agg(l order by l) from unnest(v_laender) l
                            where not exists (select 1 from public.netz_orte o where o.karta = l)), '[]'::jsonb));
end;
$function$;
grant execute on function public.admin_netz_ir_kandidati(text) to authenticated;

-- uvoz: p_orte = [{karta, ort, id, land}] (id na IR karti, land = puna šifra dijela iz obrisa), p_kanten = [[id, id, km]]
create or replace function public.admin_netz_ir_uvoz(p_karta text, p_orte jsonb, p_kanten jsonb)
returns jsonb
language plpgsql
security definer
set search_path to ''
as $function$
declare
  v_jezik text;
  v_orte jsonb;
  v_r jsonb;
  v_texte int;
  v_slike int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_karta !~ '^IR-' then raise exception 'admin:netz_spiel'; end if;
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

  -- tekstovi i nazivi: prvo jezik karte izvora → jezik IR karte, zatim ostali jezici pod svojom oznakom
  delete from public.netz_texte where karta = p_karta;
  insert into public.netz_texte (karta, ort, sprache, name, gruss, text, qa, geaendert)
  select p_karta, i.id, v_jezik, x.name, x.gruss, x.text, x.qa, now()
    from pg_temp._ir i
    join public.karte k on k.kod = i.izvor
    join public.netz_texte x on x.karta = i.izvor and x.ort = i.ort and x.sprache = k.jezik
  on conflict (karta, ort, sprache) do nothing;
  insert into public.netz_texte (karta, ort, sprache, name, gruss, text, qa, geaendert)
  select p_karta, i.id, x.sprache, x.name, x.gruss, x.text, x.qa, now()
    from pg_temp._ir i
    join public.karte k on k.kod = i.izvor
    join public.netz_texte x on x.karta = i.izvor and x.ort = i.ort and x.sprache <> k.jezik
  on conflict (karta, ort, sprache) do nothing;
  select count(*) into v_texte from public.netz_texte where karta = p_karta and sprache = v_jezik and coalesce(btrim(text), '') <> '';

  perform public.admin_protokoll_schreiben('netz', null, 'ir_uvoz ' || p_karta,
    v_r || jsonb_build_object('texte', v_texte, 'slike', v_slike));
  return v_r || jsonb_build_object('texte', v_texte, 'slike', v_slike);
end;
$function$;
grant execute on function public.admin_netz_ir_uvoz(text, jsonb, jsonb) to authenticated;

insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.km_ir_preuzmi', 'de-DE', 'admin', to_jsonb('Bahnhöfe der Länderkarten übernehmen'::text), 'quelle'),
('admin.km_ir_preuzmi', 'en-GB', 'admin', to_jsonb('Take stations from the country maps'::text), 'import'),
('admin.km_ir_preuzmi', 'hr-HR', 'admin', to_jsonb('Preuzmi kolodvore s karata država'::text), 'import'),
('admin.km_ir_h', 'de-DE', 'admin', to_jsonb('Interrail-Karte: Die Bahnhöfe kommen von den Karten der Länder der Region – mit Wikidata, Bild, Namen und Texten. Verbindungen werden neu gelegt, auch über die Grenzen. GeoNames nur für Länder ohne Karte.'::text), 'quelle'),
('admin.km_ir_h', 'en-GB', 'admin', to_jsonb('Interrail map: stations come from the maps of the region''s countries – with Wikidata, image, names and texts. Connections are laid anew, across borders too. GeoNames only for countries without a map.'::text), 'import'),
('admin.km_ir_h', 'hr-HR', 'admin', to_jsonb('Interrail karta: kolodvori dolaze s karata država regije – s Wikidatom, slikom, nazivima i tekstovima. Veze se slažu iznova, i preko granica. GeoNames samo za države bez karte.'::text), 'import'),
('admin.km_ir_ucitano', 'de-DE', 'admin', to_jsonb('{n} Bahnhöfe von den Karten {karten} übernommen.'::text), 'quelle'),
('admin.km_ir_ucitano', 'en-GB', 'admin', to_jsonb('{n} stations taken from the maps {karten}.'::text), 'import'),
('admin.km_ir_ucitano', 'hr-HR', 'admin', to_jsonb('Preuzeto {n} kolodvora s karata {karten}.'::text), 'import'),
('admin.km_ir_bez_karte', 'de-DE', 'admin', to_jsonb('Ohne eigene Karte (keine Bahnhöfe): {laender}'::text), 'quelle'),
('admin.km_ir_bez_karte', 'en-GB', 'admin', to_jsonb('Without a map of their own (no stations): {laender}'::text), 'import'),
('admin.km_ir_bez_karte', 'hr-HR', 'admin', to_jsonb('Bez vlastite karte (nema kolodvora): {laender}'::text), 'import'),
('admin.km_ir_spremljeno', 'de-DE', 'admin', to_jsonb('{orte} Bahnhöfe und {kanten} Verbindungen gespeichert – {texte} mit Text, {slike} mit Bild.'::text), 'quelle'),
('admin.km_ir_spremljeno', 'en-GB', 'admin', to_jsonb('{orte} stations and {kanten} connections saved – {texte} with text, {slike} with image.'::text), 'import'),
('admin.km_ir_spremljeno', 'hr-HR', 'admin', to_jsonb('Spremljeno {orte} kolodvora i {kanten} veza – {texte} s tekstom, {slike} sa slikom.'::text), 'import'),
('admin.km_t_izvor', 'de-DE', 'admin', to_jsonb('Karte'::text), 'quelle'),
('admin.km_t_izvor', 'en-GB', 'admin', to_jsonb('Map'::text), 'import'),
('admin.km_t_izvor', 'hr-HR', 'admin', to_jsonb('Karta'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

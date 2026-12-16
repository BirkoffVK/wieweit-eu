-- 87-14a (15. 12. 2026, A_Doku/AC_Sprint/Sprint-87/87-14_Kontinentalne_karte.md): kontinent u bazi.
-- Odluke Kresimira 15. 12.: O1 šifra KO-EU / KO-NA; O2 kontinent = zapis u ir_regije s vrstom „kontinent“ (obris, kolodvori i pozadina kao IR);
-- O4 Europa bez CY, BY (i bez IS, RU, KZ). Karta kontinenta = karta od više zemalja kao IR karta; igra na njoj = razina zajednicko.
begin;

-- ---------- ir_regije: vrsta (ir / kontinent) ----------
alter table public.ir_regije add column vrsta text not null default 'ir' check (vrsta in ('ir', 'kontinent'));
comment on column public.ir_regije.vrsta is '87-14a: ir = Interrail regija (IR-…), kontinent = kontinentalna karta (KO-EU, KO-NA)';
alter table public.ir_regije drop constraint ir_regije_sifra_check;
alter table public.ir_regije add constraint ir_regije_sifra_check
  check (case vrsta when 'kontinent' then sifra ~ '^KO-[A-Z]{2}$' else sifra ~ '^IR-[A-Z0-9-]+$' end);

-- ---------- šifre karte, rute (KO-EU, KO-EU-R00001) ----------
alter table public.karte drop constraint karte_kod_check;
alter table public.karte add constraint karte_kod_check check (kod ~ '^([A-Z]{2}|IR-[A-Z0-9-]+|KO-[A-Z]{2})$');
alter table public.rute drop constraint rute_kod_check;
alter table public.rute add constraint rute_kod_check check (kod ~ '^([A-Z]{2}|IR-[A-Z0-9-]+|KO-[A-Z]{2})-R\d{5}$');

-- ---------- Europa ----------
insert into public.ir_regije (sifra, vrsta, podrucje, naziv, dijelovi, jezici, reihenfolge)
values ('KO-EU', 'kontinent', 'EU', '{"de": "Europa", "en": "Europe", "hr": "Europa"}'::jsonb,
        array['AD', 'AL', 'AM', 'AT', 'AZ', 'BA', 'BE', 'BG', 'CH', 'CZ', 'DE', 'DK', 'EE', 'ES', 'FI', 'FO', 'FR', 'GB', 'GE', 'GI', 'GR', 'HR', 'HU', 'IE', 'IT', 'LI', 'LT', 'LU', 'LV', 'MC', 'MD', 'ME', 'MK', 'MT', 'NL', 'NO', 'PL', 'PT', 'RO', 'RS', 'SE', 'SI', 'SK', 'SM', 'TR', 'UA', 'VA', 'XK'],
        array['en', 'de', 'fr', 'it', 'es', 'pt', 'nl', 'pl', 'tr', 'uk', 'ro', 'hr', 'sr', 'bs', 'sl', 'mk', 'sq', 'bg', 'el', 'cs', 'sk', 'hu', 'da', 'sv', 'nb', 'fi', 'et', 'lv', 'lt', 'is', 'ga', 'mt', 'lb', 'ka', 'hy', 'az', 'ru', 'at', 'chd', 'chf', 'chi'], 0);

-- ---------- funkcije ----------
CREATE OR REPLACE FUNCTION public.admin_ir_speichern(p_sifra text, p jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v text := upper(btrim(p_sifra));
  v_arr text[];
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if v !~ '^(IR-[A-Z0-9-]+|KO-[A-Z]{2})$' then raise exception 'ir:sifra'; end if;
  -- 87-14a: šifra KO-XX = kontinent
  insert into public.ir_regije (sifra, vrsta, podrucje)
  values (v, case when v like 'KO-%' then 'kontinent' else 'ir' end, coalesce(nullif(upper(btrim(p ->> 'podrucje')), ''), 'EU')) on conflict (sifra) do nothing;
  update public.ir_regije set
    podrucje    = coalesce(nullif(upper(btrim(p ->> 'podrucje')), ''), podrucje),
    naziv       = case when p ? 'naziv' then coalesce((select jsonb_object_agg(k, btrim(w)) from jsonb_each_text(p -> 'naziv') x(k, w) where btrim(w) <> ''), '{}'::jsonb) else naziv end,
    dijelovi    = case when p ? 'dijelovi' then array(select upper(btrim(x)) from jsonb_array_elements_text(p -> 'dijelovi') x where btrim(x) <> '') else dijelovi end,
    jezici      = case when p ? 'jezici' then array(select lower(btrim(x)) from jsonb_array_elements_text(p -> 'jezici') x where btrim(x) <> '') else jezici end,
    manjinski   = case when p ? 'manjinski' then array(select lower(btrim(x)) from jsonb_array_elements_text(p -> 'manjinski') x where btrim(x) <> '') else manjinski end,
    stanovnika  = case when p ? 'stanovnika' then nullif(p ->> 'stanovnika', '')::numeric else stanovnika end,
    reihenfolge = coalesce((p ->> 'reihenfolge')::int, reihenfolge)
  where sifra = v;
  perform public.admin_protokoll_schreiben('ir_regija', null, v, p);
  return (select to_jsonb(r) from public.ir_regije r where r.sifra = v);
exception when check_violation then
  raise exception 'ir:unos';
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_ir_regije()
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object(
             'sifra', r.sifra, 'vrsta', r.vrsta, 'podrucje', r.podrucje, 'naziv', r.naziv, 'stanovnika', r.stanovnika, 'reihenfolge', r.reihenfolge,
             'manjinski', to_jsonb(r.manjinski),
             'dijelovi', (select coalesce(jsonb_agg(jsonb_build_object(
                                   'kod', d,
                                   'karta', exists (select 1 from public.karte k where k.kod = d),
                                   'obris', exists (select 1 from public.obrisi_zemalja o where o.land = d)
                                            or exists (select 1 from public.obrisi_zemalja o, jsonb_array_elements(o.obris -> 'laender') l
                                                        where o.land = split_part(d, '-', 1) and l ->> 'iso' = d)) order by n), '[]'::jsonb)
                            from unnest(r.dijelovi) with ordinality as x(d, n)),
             'jezici', (select coalesce(jsonb_agg(jsonb_build_object('kod', j, 'postoji', exists (select 1 from public.jezici z where z.kod = j)) order by n), '[]'::jsonb)
                          from unnest(r.jezici) with ordinality as x(j, n)),
             'igre', (select coalesce(jsonb_agg(i.kod order by i.reihenfolge, i.kod), '[]'::jsonb)
                        from public.igre i where i.karta = any (r.dijelovi) or i.karta = r.sifra), -- 87-14a: kontinent – igre na njegovoj karti
             'pitanja', case when r.vrsta = 'kontinent' then (select count(distinct f.code) from public.katalog_fragen f where f.razina = 'zajednicko')
                             else (select count(*) from public.katalog_fragen f where f.razina = 'ir:' || r.sifra) end)
           order by r.reihenfolge, r.sifra)
      from public.ir_regije r), '[]'::jsonb);
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_igra_neu(p_karta text, p_jezik text, p_naziv text DEFAULT NULL::text, p_razina text DEFAULT NULL::text)
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_nr int;
  v_kod text;
  v_razina text := coalesce(nullif(btrim(p_razina), ''), case when upper(p_karta) like 'IR-%' then 'ir' when upper(p_karta) like 'KO-%' then 'zajednicko' else 'nac' end); -- 87-14a
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select coalesce(max(nr), 0) + 1 into v_nr from public.igre;
  v_kod := 'IG' || lpad(v_nr::text, 3, '0') || '-K-' || upper(p_karta) || '-L-' || lower(p_jezik);
  insert into public.igre (kod, nr, karta, jezik, naziv, kurz, razina)
  values (v_kod, v_nr, upper(p_karta), lower(p_jezik), coalesce(nullif(btrim(p_naziv), ''), v_kod), coalesce(nullif(btrim(p_naziv), ''), v_kod), v_razina);
  return v_kod;
end;
$function$;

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
                                                          'wikipedia', o.wikipedia, 'bild', o.bild_datei is not null and o.bild_freigabe)
                                       order by o.karta, o.reihenfolge, o.id)
                        from public.netz_orte o
                       where o.karta = any (v_laender) and o.aktiv), '[]'::jsonb),
    'bez_karte', coalesce((select jsonb_agg(l order by l) from unnest(v_laender) l
                            where not exists (select 1 from public.netz_orte o where o.karta = l)), '[]'::jsonb));
end;
$function$;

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

CREATE OR REPLACE FUNCTION public.karta_pozadina(p_karta text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select jsonb_build_object(
    'farben', k.farben,
    'krajolik', exists (select 1 from storage.objects o where o.bucket_id = 'krajolici' and o.name = k.kod || '.svg'),
    -- 87-06c: IR karta – boje svake države regije (igra: boja zemlje kolodvora na kojem je vlak)
    'laender', case when k.kod ~ '^(IR|KO)-' then (select jsonb_object_agg(k2.kod, k2.farben) from public.karte k2
                                                    where k2.kod = any (public.karta_laender(k.kod)) and k2.farben is not null) end,
    'podrucja', case when k.kod ~ '^(IR|KO)-' then
      coalesce((
        select jsonb_agg(x.p order by x.r1, x.r2, x.r3)
          from (
            -- područja s karata država (redom države, pa redom područja)
            select jsonb_build_object('kod', p.karta || '-' || p.kod, 'ime', p.karta || '-' || p.kod, 'regije', to_jsonb(p.regije), 'karta', p.karta,
                     'krajolik', exists (select 1 from storage.objects o where o.bucket_id = 'krajolici' and o.name = p.karta || '-' || p.kod || '.svg')) as p,
                   l.nr as r1, 0 as r2, p.reihenfolge as r3
              from unnest(public.karta_laender(k.kod)) with ordinality l(land, nr)
              join public.karte_podrucja p on p.karta = l.land
            union all
            -- ostatak države: krajolik cijele države
            select jsonb_build_object('kod', l.land, 'ime', l.land, 'karta', l.land,
                     'regije', coalesce((select jsonb_agg(distinct e ->> 'iso') from jsonb_array_elements(k.obris -> 'laender') e
                                          where e ->> 'iso' = l.land or e ->> 'iso' like l.land || '-%'), '[]'::jsonb),
                     'krajolik', exists (select 1 from storage.objects o where o.bucket_id = 'krajolici' and o.name = l.land || '.svg')),
                   l.nr, 1, 0
              from unnest(public.karta_laender(k.kod)) with ordinality l(land, nr)
          ) x), '[]'::jsonb)
    else
      coalesce((select jsonb_agg(jsonb_build_object('kod', p.kod, 'regije', to_jsonb(p.regije),
                     'krajolik', exists (select 1 from storage.objects o where o.bucket_id = 'krajolici' and o.name = k.kod || '-' || p.kod || '.svg'))
                     order by p.reihenfolge) from public.karte_podrucja p where p.karta = k.kod), '[]'::jsonb)
    end)
    from public.karte k where k.kod = upper(p_karta);
$function$;

CREATE OR REPLACE FUNCTION public.admin_ed_optionen()
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'zielgruppen', coalesce((select jsonb_agg(jsonb_build_object('id', z.id, 'name', z.name, 'sprache', z.sprache, 'gebiet', z.gebiet,
                                 'fragen', (select count(*) from public.katalog_fragen f where f.zielgruppe = z.id),
                                 'izdanja', coalesce((select jsonb_agg(jsonb_build_object('edition', x.edition, 'fragen', x.n) order by x.edition)
                                                        from (select f.edition, count(*) n from public.katalog_fragen f where f.zielgruppe = z.id group by f.edition) x), '[]'::jsonb))
                               order by z.sortierung, z.id) from public.zielgruppen z), '[]'::jsonb),
    'editionen', coalesce((select jsonb_agg(jsonb_build_object('edition', e.edition, 'name', e.name) order by e.edition) from public.katalog_editionen e), '[]'::jsonb),
    'gruppen', coalesce((select jsonb_agg(jsonb_build_object('kod', g.kod) order by g.kod) from public.inhalt_gruppen g where g.ober is null), '[]'::jsonb),
    'namen', coalesce((select jsonb_object_agg(x.zielgruppe, x.m) from (select n.zielgruppe, jsonb_object_agg(n.kod, n.name) as m
                                                                         from public.gruppen_namen n group by n.zielgruppe) x), '{}'::jsonb),
    'razine', coalesce((select jsonb_agg(r order by s, r) from (
                          select 'zajednicko' as r, 0 as s
                          union select 'ir:' || i.sifra, 1 from public.ir_regije i where i.vrsta = 'ir' -- 87-14a
                          union select 'nac:' || z.gebiet, 2 from public.zielgruppen z where z.gebiet ~ '^[A-Z]{2}$'
                          union select f.razina, case when f.razina like 'ir:%' then 1 else 2 end from public.katalog_fragen f
                           where f.razina is not null and f.razina <> 'zajednicko') x), '[]'::jsonb));
end;
$function$;

-- ---------- tekstovi admina (de-DE u web/texte-admin/de-DE.json) ----------
insert into public.ui_texte (bereich, schluessel, sprache, wert, qa) values
  ('admin', 'admin.ir_kontinenti', 'hr-HR', to_jsonb('Kontinenti ({n})'::text), 'import'),
  ('admin', 'admin.ir_kontinenti', 'en-GB', to_jsonb('Continents ({n})'::text), 'import'),
  ('admin', 'admin.ir_kontinenti_h', 'hr-HR', to_jsonb('Najviša razina Vožnje: karta kontinenta od kolodvora s karata zemalja (velikih gradova). Zemlja bez karte još nije na njoj – dodaje se kad dobije kartu.'::text), 'import'),
  ('admin', 'admin.ir_kontinenti_h', 'en-GB', to_jsonb('Top level of the ride: continent map made of stations from the country maps (large cities). A country without a map is not on it yet – it is added once it has a map.'::text), 'import'),
  ('admin', 'admin.ir_neu_kontinent', 'hr-HR', to_jsonb('Novi kontinent'::text), 'import'),
  ('admin', 'admin.ir_neu_kontinent', 'en-GB', to_jsonb('New continent'::text), 'import')
on conflict do nothing;

commit;

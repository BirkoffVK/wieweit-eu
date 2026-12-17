-- 16. 12. 2026 (Kresimir: „ko je dobro – ista pitanja za Ameriku i Europu, u pojedinoj igri se oslobađaju drugi jezici“):
-- razina zajedničkih pitanja i igara `zajednicko` → `ko` (kao ir:<regija> i nac:<zemlja>). Mijenja se samo VRIJEDNOST razine:
-- katalog_fragen.razina (7.448 pitanja ed_03), igre.razina (sada 0 igara), provjere dopuštenih vrijednosti i 17 funkcija
-- (definicije iz baze 16. 12., zamijenjeno samo 'zajednicko' → 'ko', 'razina:zajednicko' → 'razina:ko', ^(zajednicko| → ^(ko|).
-- NE mijenja se: kodovi grešaka `zajednicko:*` (admin ih prepoznaje), ključ teksta `razina.zajednicko`, putanja `-zaj`,
-- imena funkcija / tablice zajednicki_plan, zajednicki_paket.
-- Kod igre (web/lib/liga.ts, typen.ts, LigaWahl, Ligen, SpielOptionen), Edge (_shared/lib/typen.ts) i admin (EditorKatalog, Igre, Izdanja,
-- Paketi, Pokretanje) mijenja se u istom koraku – nakon izvođenja deploy Edge → web → Worker → admin.
begin;

alter table public.katalog_fragen drop constraint katalog_fragen_razina_chk;
alter table public.igre drop constraint igre_razina_check;

update public.katalog_fragen set razina = 'ko' where razina = 'zajednicko';
update public.igre set razina = 'ko' where razina = 'zajednicko';

alter table public.katalog_fragen add constraint katalog_fragen_razina_chk
  check (razina is null or razina ~ '^(ko|ir:IR-[A-Z0-9-]+|nac:[A-Z]{2})$');
alter table public.igre add constraint igre_razina_check
  check (razina = any (array['ko'::text, 'ir'::text, 'nac'::text]));

-- admin_ed_frage_speichern
CREATE OR REPLACE FUNCTION public.admin_ed_frage_speichern(p_zielgruppe text, p_edition text, p_code text, p_frage text, p_grenzen text, p_geltung text, p_art text, p_freigabe boolean, p_razina text DEFAULT NULL::text)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_sp text;
  v_alt jsonb;
  v_razina text := nullif(trim(p_razina), '');
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if coalesce(trim(p_frage), '') = '' then raise exception 'editor:frage_leer'; end if;
  if v_razina is not null and (v_razina !~ '^(ko|ir:IR-[A-Z0-9-]+|nac:[A-Z]{2})$'
     or (v_razina like 'ir:%' and not exists (select 1 from public.ir_regije r where 'ir:' || r.sifra = v_razina))) then
    raise exception 'editor:razina';
  end if;
  select sprache into v_sp from public.zielgruppen where id = p_zielgruppe;
  select jsonb_build_object('frage', ft.frage, 'grenzen', ft.grenzen, 'geltung', f.geltung, 'art', f.antworten_art, 'freigabe', f.freigabe,
                            'razina', f.razina)
    into v_alt
    from public.katalog_fragen f
    left join public.katalog_fragen_text ft on ft.edition = f.edition and ft.zielgruppe = f.zielgruppe and ft.code = f.code and ft.sprache = v_sp
   where f.zielgruppe = p_zielgruppe and f.edition = p_edition and f.code = p_code;
  if v_alt is null then raise exception 'editor:nicht_gefunden'; end if;
  update public.katalog_fragen
     set geltung = nullif(trim(p_geltung), ''), antworten_art = nullif(trim(p_art), ''), freigabe = coalesce(p_freigabe, freigabe),
         razina = coalesce(v_razina, razina), version = version + 1, geaendert = now()
   where zielgruppe = p_zielgruppe and edition = p_edition and code = p_code;
  insert into public.katalog_fragen_text (edition, zielgruppe, code, sprache, frage, grenzen, frage_quelle, version, qa, geaendert)
  values (p_edition, p_zielgruppe, p_code, v_sp, trim(p_frage), nullif(trim(p_grenzen), ''), 'editor', 1, 'neu', now())
  on conflict (edition, zielgruppe, code, sprache) do update
     set frage = excluded.frage, grenzen = excluded.grenzen, version = public.katalog_fragen_text.version + 1, geaendert = now();
  perform public.admin_protokoll_schreiben('ed_frage', null, p_zielgruppe || ' ' || p_edition || ' ' || p_code,
          jsonb_build_object('alt', v_alt, 'neu', jsonb_build_object('frage', p_frage, 'grenzen', p_grenzen, 'geltung', p_geltung, 'art', p_art,
                                                                     'freigabe', p_freigabe, 'razina', v_razina)));
end;
$function$;

-- admin_ed_optionen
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
                          select 'ko' as r, 0 as s
                          union select 'ir:' || i.sifra, 1 from public.ir_regije i where i.vrsta = 'ir' -- 87-14a
                          union select 'nac:' || z.gebiet, 2 from public.zielgruppen z where z.gebiet ~ '^[A-Z]{2}$'
                          union select f.razina, case when f.razina like 'ir:%' then 1 else 2 end from public.katalog_fragen f
                           where f.razina is not null and f.razina <> 'ko') x), '[]'::jsonb));
end;
$function$;

-- admin_igra_neu
CREATE OR REPLACE FUNCTION public.admin_igra_neu(p_karta text, p_jezik text, p_naziv text DEFAULT NULL::text, p_razina text DEFAULT NULL::text)
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_nr int;
  v_kod text;
  v_razina text := coalesce(nullif(btrim(p_razina), ''), case when upper(p_karta) like 'IR-%' then 'ir' when upper(p_karta) like 'KO-%' then 'ko' else 'nac' end); -- 87-14a
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select coalesce(max(nr), 0) + 1 into v_nr from public.igre;
  v_kod := 'IG' || lpad(v_nr::text, 3, '0') || '-K-' || upper(p_karta) || '-L-' || lower(p_jezik);
  insert into public.igre (kod, nr, karta, jezik, naziv, kurz, razina)
  values (v_kod, v_nr, upper(p_karta), lower(p_jezik), coalesce(nullif(btrim(p_naziv), ''), v_kod), coalesce(nullif(btrim(p_naziv), ''), v_kod), v_razina);
  return v_kod;
end;
$function$;

-- admin_igra_spremnost
CREATE OR REPLACE FUNCTION public.admin_igra_spremnost(p_igra text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  i public.igre;
  v_karta jsonb; v_heute date; v_bis date; v_pakete int; v_runden int; v_rute int; v_duel int; v_ui text; v_menue boolean;
  v_izvori jsonb; v_moguci jsonb; v_kol int; v_naz int; v_tek int;
  v_razine text[]; v_n int; v_frei int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into i from public.igre where kod = p_igra;
  if i.kod is null then raise exception 'admin:igra_fehlt' using errcode = 'P0001'; end if;
  v_razine := public.igra_razine(i.kod);
  v_n := public.igra_fragen_n(i.kod);
  v_karta := public.admin_karta_spremnost(i.karta);
  v_kol := (v_karta -> 'mreza' ->> 'kolodvori')::int;
  v_naz := coalesce((v_karta -> 'jezici' -> i.jezik ->> 'nazivi')::int, 0);
  v_tek := coalesce((v_karta -> 'jezici' -> i.jezik ->> 'tekstovi')::int, 0);

  -- izvori igre: status izdanja i broj (odobrenih) pitanja razina igre (87-13); ukupno = sva pitanja izvora
  v_izvori := (select coalesce(jsonb_agg(jsonb_build_object('quelle', q.quelle, 'izdanje', q.izdanje,
                  'status', coalesce((select s.status from public.katalog_izdanje_status s where s.edition = q.izdanje and s.zielgruppe = q.quelle), 'u_pripremi'),
                  'pitanja', (select count(*) from public.katalog_fragen f where f.zielgruppe = q.quelle and f.edition = q.izdanje and f.aktiv and f.razina = any (v_razine)),
                  'odobreno', (select count(*) from public.katalog_fragen f where f.zielgruppe = q.quelle and f.edition = q.izdanje and f.aktiv and f.freigabe and f.razina = any (v_razine)),
                  'ukupno', (select count(*) from public.katalog_fragen f where f.zielgruppe = q.quelle and f.edition = q.izdanje and f.aktiv))), '[]'::jsonb)
                 from jsonb_to_recordset(coalesce(i.quellen, '[]'::jsonb)) q(quelle text, izdanje text));
  -- izvori koji odgovaraju jeziku igre (gotova izdanja) i imaju pitanja razina igre – izbor u čarobnjaku
  v_moguci := (select coalesce(jsonb_agg(jsonb_build_object('quelle', x.zielgruppe, 'izdanje', x.edition, 'pitanja', x.n, 'dana', x.n / v_n)
                  order by x.zielgruppe, x.edition), '[]'::jsonb)
                 from (select s.zielgruppe, s.edition,
                              (select count(*) from public.katalog_fragen f where f.zielgruppe = s.zielgruppe and f.edition = s.edition
                                 and f.aktiv and f.freigabe and f.razina = any (v_razine))::int as n
                         from public.katalog_izdanje_status s
                        where s.status = 'fertig' and public.duell_quelle_jezik(s.zielgruppe) = i.jezik) x
                where x.n > 0);

  -- 15. 12. 2026: prvo skupine jezika (zielgruppen), pa brojanje po indeksu – funkcija na svakom od ≈ 770.000 redaka trajala je 7 s (statement timeout)
  select count(*) into v_duel from public.duell_fragen
   where zielgruppe = any (array(select z.id from public.zielgruppen z where public.duell_quelle_jezik(z.id) = i.jezik))
     and aktiv and not coalesce(test, false);
  select count(*) into v_rute from public.rute where karta = i.karta;
  select count(*), count(distinct (quelle, izdanje, runde)) into v_pakete, v_runden
    from public.pakete p where p.jezik = i.jezik and p.runde > 0
     and exists (select 1 from jsonb_to_recordset(coalesce(i.quellen, '[]'::jsonb)) q(quelle text, izdanje text) where q.quelle = p.quelle and q.izdanje = p.izdanje)
     and public.paket_razine_ok(p.fragen, v_razine);
  -- neiskorišteni paketi (zaliha dana)
  select count(*) into v_frei
    from public.pakete p where p.jezik = i.jezik and p.runde > 0
     and exists (select 1 from jsonb_to_recordset(coalesce(i.quellen, '[]'::jsonb)) q(quelle text, izdanje text) where q.quelle = p.quelle and q.izdanje = p.izdanje)
     and public.paket_razine_ok(p.fragen, v_razine)
     and not exists (select 1 from public.daily_offers o where o.igra = i.kod and o.paket = p.kod);
  v_heute := public.game_today(i.kod);
  select max(game_date) into v_bis from public.daily_offers where igra = i.kod and ruta is not null and paket is not null;
  select j.ui_sprache into v_ui from public.jezici j where j.kod = i.jezik;
  select u.im_menue into v_menue from public.ui_sprachen u where u.code = v_ui;

  return jsonb_build_object(
    'igra', i.kod, 'karta', i.karta, 'jezik', i.jezik, 'naziv', i.naziv, 'aktiv', i.aktiv, 'heute', v_heute,
    'razina', i.razina, 'razine', to_jsonb(v_razine), 'prijelaz', i.pitanja_prijelaz, 'n', v_n, -- 87-13
    'karta_stanje', jsonb_build_object(
      'stanje', case when not (v_karta->>'aktiv')::boolean or v_karta->'mreza'->>'stanje' <> 'gotovo' or v_karta->'objava'->>'stanje' = 'nedostaje' then 'nedostaje'
                     when v_tek < v_kol then 'nedostaje'
                     when v_karta->'objava'->>'stanje' = 'ceka' then 'ceka' else 'gotovo' end,
      'aktiv', (v_karta->>'aktiv')::boolean, 'objava', v_karta->'objava'->>'stanje', 'kolodvori', v_kol, 'nazivi', v_naz, 'tekstovi', v_tek,
      'trasa', v_karta->'trasa'->>'stanje'),
    'izvori', jsonb_build_object('stanje', case when jsonb_array_length(v_izvori) > 0
                                                 and not exists (select 1 from jsonb_array_elements(v_izvori) e where e->>'status' <> 'fertig' or (e->>'pitanja')::int = 0)
                                                then 'gotovo' else 'nedostaje' end,
                                 'popis', v_izvori, 'moguci', v_moguci),
    'duel', jsonb_build_object('stanje', case when v_duel >= 100 then 'gotovo' else 'nedostaje' end, 'pitanja', v_duel),
    'pravila', jsonb_build_object('stanje', case when exists (select 1 from public.spiel_regeln r where r.spiel = i.kod) then 'gotovo' else 'nedostaje' end),
    'rute', jsonb_build_object('stanje', case when v_rute >= 14 then 'gotovo' else 'nedostaje' end, 'n', v_rute),
    'paketi', jsonb_build_object('stanje', case when v_pakete >= 14 or i.razina = 'ko' then 'gotovo' else 'nedostaje' end, 'n', v_pakete, 'runde', v_runden, 'frei', v_frei),
    'raspored', jsonb_build_object('stanje', case when v_bis >= v_heute + 13 then 'gotovo' else 'nedostaje' end, 'do', v_bis,
                                   'dana', case when v_bis is null then 0 else greatest(0, v_bis - v_heute + 1) end),
    'postavke', jsonb_build_object('stanje', case when coalesce(i.naziv, '') <> '' and i.prvi_dan_nr between 1000 and 9999 then 'gotovo' else 'nedostaje' end,
                                   'naziv', i.naziv, 'kurz', i.kurz, 'prvi_dan_nr', i.prvi_dan_nr, 'einstieg', i.einstieg),
    'sucelje', jsonb_build_object('stanje', case when coalesce(v_menue, false) then 'gotovo' else 'nedostaje' end, 'ui', v_ui, 'im_menue', coalesce(v_menue, false)),
    'aktivna', jsonb_build_object('stanje', case when i.aktiv then 'gotovo' else 'nedostaje' end)
  );
end;
$function$;

-- admin_ir_regije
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
             'pitanja', case when r.vrsta = 'kontinent' then (select count(distinct f.code) from public.katalog_fragen f where f.razina = 'ko')
                             else (select count(*) from public.katalog_fragen f where f.razina = 'ir:' || r.sifra) end)
           order by r.reihenfolge, r.sifra)
      from public.ir_regije r), '[]'::jsonb);
end;
$function$;

-- admin_kontinent_izvori
CREATE OR REPLACE FUNCTION public.admin_kontinent_izvori(p_karta text, p_jezik text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_jezici text[];
  v_laender text[];
  v_ed text;
  v_out jsonb := '[]'::jsonb;
  v_fali text[] := '{}';
  v_pokriveno text[] := '{}';
  v_j text;
  v_z record;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select jezici into v_jezici from public.ir_regije where sifra = p_karta and vrsta = 'kontinent';
  if v_jezici is null then raise exception 'admin:netz_spiel'; end if;
  v_laender := public.karta_laender(p_karta);
  v_jezici := array[p_jezik] || array_remove(v_jezici, p_jezik);
  foreach v_j in array v_jezici loop
    continue when v_j = any (v_pokriveno);
    -- izvor jezika sa zajedničkim pitanjima: jezik izvora prije dodatnog, zemlja kontinenta prije ostalih, najviše zajedničkih pitanja
    select z.id, f.edition, z.sprache, z.dodatni_jezici into v_z
      from public.zielgruppen z
      join public.katalog_fragen f on f.zielgruppe = z.id and f.razina = 'ko' and f.aktiv
     where z.sprache = v_j or v_j = any (z.dodatni_jezici)
     group by z.id, f.edition, z.sprache, z.dodatni_jezici, z.sortierung, z.gebiet
     order by (z.sprache = v_j) desc, (z.gebiet = any (v_laender)) desc, count(*) desc, (f.edition = coalesce(v_ed, f.edition)) desc, z.sortierung
     limit 1;
    if not found then
      v_fali := v_fali || v_j;
      continue;
    end if;
    v_ed := coalesce(v_ed, v_z.edition);
    if not (v_out @> jsonb_build_array(jsonb_build_object('quelle', v_z.id, 'izdanje', v_z.edition))) then
      v_out := v_out || jsonb_build_array(jsonb_build_object('quelle', v_z.id, 'izdanje', v_z.edition));
    end if;
    v_pokriveno := v_pokriveno || v_z.sprache || coalesce(v_z.dodatni_jezici, '{}');
  end loop;
  return jsonb_build_object('quellen', v_out, 'fali', to_jsonb(v_fali),
                            'jezika', (select count(distinct j) from unnest(v_jezici) j where j = any (v_pokriveno)));
end;
$function$;

-- admin_pakete_neispravni
CREATE OR REPLACE FUNCTION public.admin_pakete_neispravni(p_igra text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_i public.igre;
  v_n int;
  v_razine text[];
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into v_i from public.igre where kod = p_igra;
  if not found then raise exception 'igra:nicht_gefunden'; end if;
  v_n := public.igra_fragen_n(p_igra);
  v_razine := public.igra_razine(p_igra);
  return coalesce((
    select jsonb_agg(jsonb_build_object('kod', x.kod, 'fehlt', x.fehlt, 'krivo', x.krivo, 'tage', x.tage, 'anzahl', x.anzahl) order by x.kod)
      from (select p.kod, p.runde, cardinality(p.fragen) as anzahl,
                   (select count(*) from unnest(p.fragen) k(kat_id)
                     where not exists (select 1 from public.katalog_fragen f
                                         join public.katalog_fragen_text ft on ft.edition = f.edition and ft.zielgruppe = f.zielgruppe
                                                                         and ft.code = f.code and ft.sprache = v_i.jezik
                                        where f.kat_id = k.kat_id)) as fehlt,
                   (select count(*) from public.katalog_fragen f where f.kat_id = any (p.fragen) and not (f.razina = any (v_razine))) as krivo,
                   (select count(*) from public.daily_offers o where o.paket = p.kod)
                   + (select count(*) from public.journeys j where j.paket = p.kod) as tage
              from public.pakete p
             where p.jezik = v_i.jezik
               and (p.runde > 0 or v_i.razina = 'ko')
               and exists (select 1 from jsonb_array_elements(coalesce(v_i.quellen, '[]'::jsonb)) q
                            where q ->> 'quelle' = p.quelle and q ->> 'izdanje' = p.izdanje)) x
     where x.fehlt > 0 or x.krivo > 0 or (x.runde > 0 and x.anzahl <> v_n)), '[]'::jsonb);
end;
$function$;

-- admin_raspored_anwenden
CREATE OR REPLACE FUNCTION public.admin_raspored_anwenden(p_igra text, p_ab date, p_tage integer, p_rute text[] DEFAULT NULL::text[], p_pakete text[] DEFAULT NULL::text[], p_ersetzen boolean DEFAULT false)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_n int;
  v_st text;
  v_ruta text;
  v_paket text;
  v_zaj boolean := (select razina from public.igre where kod = p_igra) = 'ko';
  v_erg jsonb := '{}'::jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_ab is null or coalesce(p_tage, 0) < 1 or p_tage > 400 then raise exception 'admin:zeitraum'; end if;
  -- 87-08: zajednička igra – bez plana za cijelo razdoblje ništa se ne slaže
  if v_zaj and exists (select 1 from generate_series(p_ab, p_ab + p_tage - 1, interval '1 day') d
                        where not exists (select 1 from public.zajednicki_plan z where z.datum = d::date)) then
    raise exception 'zajednicko:plan_fehlt';
  end if;
  if coalesce(cardinality(p_rute), 0) = 0 and coalesce(cardinality(p_pakete), 0) = 0 then
    v_erg := public.tage_erzeugen(p_igra, p_ab, p_ab + p_tage - 1, coalesce(p_ersetzen, false));
  else
    select o.ruta, o.paket into v_ruta, v_paket from public.daily_offers o where o.igra = p_igra and o.game_date < p_ab order by o.game_date desc limit 1;
    for v_n in 0 .. p_tage - 1 loop
      v_ruta := coalesce(p_rute[1 + v_n % greatest(cardinality(p_rute), 1)], public.raspored_naechste_ruta(p_igra, v_ruta));
      v_paket := case when v_zaj then public.zajednicki_paket(p_igra, p_ab + v_n)
                      else coalesce(p_pakete[1 + v_n % greatest(cardinality(p_pakete), 1)], public.raspored_naechstes_paket(p_igra, v_paket)) end;
      v_st := public.raspored_tag(p_igra, p_ab + v_n, v_ruta, v_paket, coalesce(p_ersetzen, false));
      v_erg := jsonb_set(v_erg, array[v_st], to_jsonb(coalesce((v_erg ->> v_st)::int, 0) + 1));
    end loop;
  end if;
  perform public.admin_protokoll_schreiben('raspored', null, p_igra,
    jsonb_build_object('ab', p_ab, 'tage', p_tage, 'rute', p_rute, 'pakete', p_pakete, 'ersetzen', coalesce(p_ersetzen, false)) || v_erg);
  return v_erg;
end;
$function$;

-- admin_razine_pregled
CREATE OR REPLACE FUNCTION public.admin_razine_pregled()
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_n int := least(8, greatest(4, coalesce((select (r.regeln ->> 'fragen_pro_tag')::int from public.regeln r limit 1), 8)));
  v_nz int := coalesce((select cardinality(z.fragen) from public.zajednicki_plan z order by z.datum desc limit 1), 8);
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object(
             'razina', r.razina, 'izvori', to_jsonb(r.izvori), 'pitanja', r.pitanja, 'odobreno', r.odobreno,
             'dana', r.odobreno / case when r.razina = 'ko' then v_nz else v_n end,
             'igre', coalesce((select jsonb_agg(jsonb_build_object('kod', i.kod, 'aktiv', i.aktiv, 'prijelaz', i.pitanja_prijelaz and r.razina = 'ko')
                                                order by i.reihenfolge, i.nr)
                                 from public.igre i where r.razina = any (public.igra_razine(i.kod))), '[]'::jsonb))
           order by case when r.razina = 'ko' then 0 when r.razina like 'ir:%' then 1 else 2 end, r.razina)
      from (select f.razina, array_agg(distinct f.zielgruppe order by f.zielgruppe) as izvori,
                   count(distinct f.code) filter (where f.aktiv)::int as pitanja,
                   count(distinct f.code) filter (where f.aktiv and f.freigabe)::int as odobreno
              from public.katalog_fragen f where f.razina is not null group by f.razina) r), '[]'::jsonb);
end;
$function$;

-- admin_zajednicki_plan
CREATE OR REPLACE FUNCTION public.admin_zajednicki_plan()
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'zaliha', (select count(distinct code) from public.katalog_fragen where razina = 'ko'),
    'od', (select min(datum) from public.zajednicki_plan where datum >= current_date),
    'do', (select max(datum) from public.zajednicki_plan),
    'dana', (select count(*) from public.zajednicki_plan where datum >= current_date),
    'igre', coalesce((select jsonb_agg(jsonb_build_object('kod', i.kod, 'naziv', i.naziv,
                        'do', (select max(o.game_date) from public.daily_offers o where o.igra = i.kod)) order by i.reihenfolge, i.nr)
                        from public.igre i where i.razina = 'ko'), '[]'::jsonb),
    'dani', coalesce((select jsonb_agg(jsonb_build_object('datum', p.datum, 'fragen', to_jsonb(p.fragen)) order by p.datum)
                        from public.zajednicki_plan p where p.datum >= current_date and p.datum < current_date + 14), '[]'::jsonb));
end;
$function$;

-- igra_fragen_n
CREATE OR REPLACE FUNCTION public.igra_fragen_n(p_igra text)
 RETURNS integer
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select case when (select razina from public.igre where kod = p_igra) = 'ko'
              then coalesce((select cardinality(z.fragen) from public.zajednicki_plan z order by z.datum desc limit 1), 8)
              else least(8, greatest(4, coalesce((select (r.regeln ->> 'fragen_pro_tag')::int from public.regeln r limit 1), 8))) end;
$function$;

-- igra_razine
CREATE OR REPLACE FUNCTION public.igra_razine(p_igra text)
 RETURNS text[]
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select case i.razina
           when 'ko' then array['ko']
           when 'ir' then array['ir:' || upper(i.karta)]
           else array['nac:' || upper(i.karta)] || case when i.pitanja_prijelaz then array['ko'] else '{}'::text[] end
         end
    from public.igre i where i.kod = p_igra;
$function$;

-- igre_liste
CREATE OR REPLACE FUNCTION public.igre_liste()
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object(
           'id', i.kod, 'name', i.naziv, 'kurz', coalesce(i.kurz, i.naziv), 'art', 'haupt',
           'pfad', '/' || lower(k.kod) || case when i.razina = 'ko' and k.kod not like 'KO-%' then '-zaj' else '' end || '/', 'einstieg', i.einstieg,
           'start', '', 'sprache', coalesce(j.ui_sprache, i.jezik), 'zeitzone', k.zeitzone, 'land', k.kod,
           'karta', k.kod, 'jezik', i.jezik, 'prvi_dan_nr', i.prvi_dan_nr, 'quelle', i.quellen -> 0 ->> 'quelle', 'razina', i.razina, 'znak', i.znak,
           'laender', case when i.razina = 'ir' or k.kod like 'KO-%' then to_jsonb(public.karta_laender(k.kod)) end,
           'sprachen', (select jsonb_agg(coalesce(js.ui_sprache, u.x) order by u.n)
                          from unnest(public.igra_jezici(i.kod)) with ordinality u(x, n)
                          left join public.jezici js on js.kod = u.x)))
         order by i.reihenfolge, i.nr), '[]'::jsonb)
    from public.igre i join public.karte k on k.kod = i.karta join public.jezici j on j.kod = i.jezik
   where i.aktiv and k.aktiv;
$function$;

-- liga_tabelle
CREATE OR REPLACE FUNCTION public.liga_tabelle(p_liga uuid, p_datum date DEFAULT NULL::date, p_spiel text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_uid uuid := (select auth.uid());
  l public.ligen;
  v_heute date;
  v_datum date;
  v_spiel text;
  v_spiele text[];
  v_zbir boolean;
begin
  select * into l from public.ligen where id = p_liga and archiviert_at is null;
  if l.id is null or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'liga:kein_zugang' using errcode = 'P0001';
  end if;
  v_spiel := coalesce(nullif(p_spiel, ''), l.basis_spiel);
  v_zbir := v_spiel like 'razina:%' or v_spiel = 'ukupno';
  v_heute := public.game_today(case when v_zbir then l.basis_spiel else v_spiel end);
  v_datum := coalesce(p_datum, v_heute);
  if v_datum > v_heute then raise exception 'liga:tag_zukunft' using errcode = 'P0001'; end if;
  if v_datum < v_heute - 1 and not public.recht(v_uid, 'premium') then
    raise exception 'liga:aeltere_abo' using errcode = 'P0001';
  end if;
  -- Sprint 37-02: igra lige; 87-09b: + zajednička, Interrail, ukupno (kad postoji aktivna igra te razine)
  v_spiele := array[l.basis_spiel]
    || case when exists (select 1 from public.igre where aktiv and razina = 'ko') then array['razina:ko'] else '{}' end
    || case when exists (select 1 from public.igre where aktiv and razina = 'ir') then array['razina:ir'] else '{}' end
    || case when exists (select 1 from public.igre where aktiv and razina <> 'nac') then array['ukupno'] else '{}' end;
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
          'gefahren', f.n > 0,
          'radar', coalesce(f.radar, false),
          'proz', f.proz,
          'km2', f.km2,
          'km', f.km,
          'station', f.station,
          'von', f.von,
          'nach', f.nach,
          'fahrten', case when v_zbir then f.n end
        ) as z
        from public.liga_mitglieder m
        left join lateral (
          -- vožnje člana toga dana u izabranoj igri / razini (blokiranog člana vidi samo on sam)
          with v as (
            select j.*, coalesce((j.hin_result->>'radar')::boolean, false) as rd,
                   case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else (j.hin_result->>'proz')::numeric end as pz
              from public.daily_offers o
              join public.igre i on i.kod = o.igra
              join public.journeys j on j.daily_offer_id = o.id and j.owner_id = m.user_id and j.superseded_at is null
             where o.game_date = v_datum
               and (m.user_id = v_uid or public.sperre_stufe(m.user_id) is null)
               and case when v_spiel = 'ukupno' then true
                        when v_spiel like 'razina:%' then i.razina = substr(v_spiel, 8)
                        else o.igra = v_spiel end
          )
          select count(*)::int as n,
                 case when v_spiel = 'ukupno' then sum(v.pz) else max(v.pz) end as proz,
                 case when v_spiel = 'ukupno' then bool_and(v.rd) else (array_agg(v.rd order by v.pz desc nulls last))[1] end as radar,
                 case when v_spiel = 'ukupno' then sum((v.hin_result->>'km2')::numeric) else (array_agg((v.hin_result->>'km2')::numeric order by v.pz desc nulls last))[1] end as km2,
                 case when v_zbir then null else (array_agg((v.hin_result->>'km')::numeric))[1] end as km,
                 case when v_zbir then null else (array_agg(v.hin_result->>'station'))[1] end as station,
                 case when v_zbir then null else (array_agg(v.origin))[1] end as von,
                 case when v_zbir then null else (array_agg(v.destination))[1] end as nach
            from v
        ) f on true
        where m.liga_id = p_liga
      ) t
    ), '[]'::jsonb)
  );
end;
$function$;

-- raspored_paket_fuer
CREATE OR REPLACE FUNCTION public.raspored_paket_fuer(p_igra text, p_datum date, p_nach text DEFAULT NULL::text)
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if (select razina from public.igre where kod = p_igra) = 'ko' then
    return public.zajednicki_paket(p_igra, p_datum);
  end if;
  return public.raspored_naechstes_paket(p_igra, p_nach);
end;
$function$;

-- zajednicki_paket
CREATE OR REPLACE FUNCTION public.zajednicki_paket(p_igra text, p_datum date)
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_i public.igre;
  v_codes text[];
  v_q text;
  v_ed text;
  v_kat text[];
  v_kod text;
begin
  select * into v_i from public.igre where kod = p_igra;
  if not found or v_i.razina <> 'ko' then raise exception 'zajednicko:keine_igra %', p_igra; end if;
  select fragen into v_codes from public.zajednicki_plan where datum = p_datum;
  if v_codes is null then raise exception 'zajednicko:plan_fehlt %', p_datum; end if;
  v_q := v_i.quellen -> 0 ->> 'quelle';
  v_ed := v_i.quellen -> 0 ->> 'izdanje';
  select array_agg(f.kat_id order by x.n) into v_kat
    from unnest(v_codes) with ordinality as x(code, n)
    join public.katalog_fragen f on f.code = x.code and f.zielgruppe = v_q and f.edition = v_ed;
  if coalesce(cardinality(v_kat), 0) <> cardinality(v_codes) then
    raise exception 'zajednicko:fragen_fehlen % % (%)', v_q, v_ed, p_datum;
  end if;
  select kod into v_kod from public.pakete
   where jezik = v_i.jezik and quelle = v_q and izdanje = v_ed and runde = 0 and fragen = v_kat limit 1;
  if v_kod is null then
    v_kod := public.pakete_kod_naechster(v_i.jezik);
    insert into public.pakete (kod, jezik, quelle, izdanje, runde, nr, fragen)
    values (v_kod, v_i.jezik, v_q, v_ed, 0, p_datum - date '2000-01-01', v_kat);
  end if;
  return v_kod;
end;
$function$;

-- zajednicki_plan_erzeugen
CREATE OR REPLACE FUNCTION public.zajednicki_plan_erzeugen(p_ab date, p_tage integer, p_broj integer DEFAULT 6)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_d date;
  v_n int := 0;
  v_slot int;
  v_stufe text;
  v_mittel int := greatest(1, p_broj / 4);
  v_codes text[];
  v_bereiche text[];
  v_basis text[];
  v_kurz boolean;
  v_k record;
begin
  if p_ab is null or coalesce(p_tage, 0) < 1 or p_tage > 400 or p_broj not between 4 and 12 then raise exception 'zajednicko:zeitraum'; end if;
  perform pg_advisory_xact_lock(hashtext('zajednicki_plan'));
  drop table if exists pg_temp._zp;
  -- zaliha: šifre razine zajednicko; područje / težina / podgrupa iz de-DE (inače prva skupina koja pitanje ima u igri)
  create temp table _zp on commit drop as
    select distinct on (s.code) s.code, s.bereich, s.stufe, s.basis, s.kurzliste,
           (select count(*) from public.zajednicki_plan p where s.code = any (p.fragen))::int as koristeno
      from public.katalog_fragen_spiel s
     where s.code in (select f.code from public.katalog_fragen f where f.razina = 'ko')
       and s.bereich is not null
     order by s.code, (s.zielgruppe = 'de-DE') desc, s.zielgruppe;
  if (select count(*) from pg_temp._zp) < p_broj then raise exception 'zajednicko:zaliha'; end if;

  for v_d in select generate_series(p_ab, p_ab + p_tage - 1, interval '1 day')::date loop
    continue when exists (select 1 from public.zajednicki_plan where datum = v_d);
    v_codes := '{}'; v_bereiche := '{}'; v_basis := '{}'; v_kurz := false;
    for v_slot in 1 .. p_broj loop
      v_stufe := case when v_slot = 1 then 'schwer' when v_slot <= 1 + v_mittel then 'mittel' else 'leicht' end;
      select z.code, z.bereich, z.basis, z.kurzliste into v_k
        from pg_temp._zp z
       where not (z.code = any (v_codes)) and not (z.bereich = any (v_bereiche))
         and (z.basis is null or not (z.basis = any (v_basis))) and (not v_kurz or not z.kurzliste)
       order by z.koristeno, (z.stufe = v_stufe) desc, random()
       limit 1;
      -- 9+ pitanja: područja se smiju ponoviti
      if not found then
        select z.code, z.bereich, z.basis, z.kurzliste into v_k
          from pg_temp._zp z
         where not (z.code = any (v_codes)) and (not v_kurz or not z.kurzliste)
         order by z.koristeno, (z.stufe = v_stufe) desc, random()
         limit 1;
      end if;
      exit when not found;
      v_codes := v_codes || v_k.code;
      v_bereiche := v_bereiche || v_k.bereich;
      if v_k.basis is not null then v_basis := v_basis || v_k.basis; end if;
      v_kurz := v_kurz or coalesce(v_k.kurzliste, false);
      update pg_temp._zp set koristeno = koristeno + 1 where code = v_k.code;
    end loop;
    if cardinality(v_codes) <> p_broj then raise exception 'zajednicko:zaliha'; end if;
    insert into public.zajednicki_plan (datum, fragen) values (v_d, v_codes);
    v_n := v_n + 1;
  end loop;
  return v_n;
end;
$function$;

do $$
begin
  if exists (select 1 from public.katalog_fragen where razina = 'zajednicko') or exists (select 1 from public.igre where razina = 'zajednicko') then
    raise exception 'razina zajednicko još postoji';
  end if;
end $$;

commit;

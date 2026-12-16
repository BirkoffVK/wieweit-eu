-- 87-14d (15. 12. 2026, A_Doku/AC_Sprint/Sprint-87/87-14_Kontinentalne_karte.md): igra na kontinentu – JEDNA igra, jezik → izvor.
-- 152 zajednička pitanja su u 49 izvora (jedan po jeziku) s istim šiframa. Igra kontinenta (karta KO-…) ima u quellen osnovni izvor
-- (jezik igre, npr. en-GB) i po jedan izvor za svaki jezik. Dan se gradi jednom na osnovnom jeziku (ruta, paket iz zajedničkog plana);
-- Edge igraču gradi pitanja iz izvora njegova jezika po šiframa (tag_fragen_izvor) – id pitanja ostaje osnovni, odgovor dobiva o = osnovni
-- naziv iste šifre (zajednička statistika). Dan na osnovnom jeziku ne nosi „l“ ostalih jezika (bilo bi nekoliko MB).
begin;

-- ---------- jezik → izvor igre ----------
create or replace function public.igra_izvori_jezika(p_igra text)
 returns jsonb
 language sql
 stable security definer
 set search_path to ''
as $function$
  -- jezik izvora (zielgruppen.sprache) ima prednost pred dodatnim jezicima; raniji izvor pred kasnijim
  select coalesce(jsonb_object_agg(j, jsonb_build_object('quelle', q, 'izdanje', ed)), '{}'::jsonb)
    from (select distinct on (j) j, q, ed
            from (select z.sprache as j, q.e ->> 'quelle' as q, q.e ->> 'izdanje' as ed, q.n * 100 as r
                    from public.igre i
                    cross join lateral jsonb_array_elements(coalesce(i.quellen, '[]'::jsonb)) with ordinality q(e, n)
                    join public.zielgruppen z on z.id = q.e ->> 'quelle'
                   where i.kod = p_igra
                  union all
                  select d.x, q.e ->> 'quelle', q.e ->> 'izdanje', 100000 + q.n * 100 + d.n
                    from public.igre i
                    cross join lateral jsonb_array_elements(coalesce(i.quellen, '[]'::jsonb)) with ordinality q(e, n)
                    join public.zielgruppen z on z.id = q.e ->> 'quelle'
                    cross join lateral unnest(z.dodatni_jezici) with ordinality d(x, n)
                   where i.kod = p_igra) a
           order by j, r) b;
$function$;

CREATE OR REPLACE FUNCTION public.igra_jezici(p_igra text)
 RETURNS text[]
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  -- 87-14d: igra kontinenta – svi jezici njezinih izvora (osnovni prvi)
  select case when (select karta from public.igre where kod = p_igra) like 'KO-%' then
    (select array_agg(k order by k <> i.jezik, k) from public.igre i, jsonb_object_keys(public.igra_izvori_jezika(p_igra)) k where i.kod = p_igra)
  else coalesce((
    select array_agg(x order by min_r)
      from (select x, min(r) as min_r
              from (select i.jezik as x, 0 as r from public.igre i where i.kod = p_igra
                    union all
                    select d.x, q.n * 10 + d.n
                      from public.igre i
                      cross join lateral jsonb_array_elements(coalesce(i.quellen, '[]'::jsonb)) with ordinality q(e, n)
                      join public.zielgruppen z on z.id = q.e ->> 'quelle'
                      cross join lateral unnest(z.dodatni_jezici) with ordinality d(x, n)
                     where i.kod = p_igra) a
             group by x) b), '{}') end;
$function$;

CREATE OR REPLACE FUNCTION public.raspored_tag(p_igra text, p_datum date, p_ruta text, p_paket text, p_ersetzen boolean DEFAULT false)
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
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

  -- 87-14d: igra kontinenta bez „l“ ostalih jezika – Edge gradi jezik igrača iz njegova izvora (tag_fragen_izvor)
  v_fragen := public.tag_fragen_bauen(v_p.fragen, v_i.jezik,
                                      case when v_i.karta like 'KO-%' then '{}'::text[] else (public.igra_jezici(p_igra))[2:] end) /* 81-02 */;
  if coalesce(jsonb_array_length(v_fragen), 0) <> cardinality(v_p.fragen) then /* 87-08: 6 ili 8 */
    raise exception 'paket % (%): % pitanja s tekstom umjesto %', p_paket, v_i.jezik, coalesce(jsonb_array_length(v_fragen), 0), cardinality(v_p.fragen);
  end if;

  select least(min(game_date), p_datum) into v_prvi from public.daily_offers where igra = p_igra;
  v_tag := v_i.prvi_dan_nr + (p_datum - coalesce(v_prvi, p_datum));
  v_trasse := jsonb_build_object('ueber', to_jsonb(v_r.ueber), 'km', v_r.km, 'ids', to_jsonb(v_r.ids));
  v_full := jsonb_build_object('tag', v_tag, 'format', 3, 'igra', p_igra, 'ruta', v_r.kod, 'paket', v_p.kod,
                               'von', v_r.von, 'ziel', v_r.ziel, 'trasse', v_trasse,
                               'trassen', jsonb_build_object(v_r.von || '>' || v_r.ziel, v_trasse), 'fragen', v_fragen, 'jezici', to_jsonb(public.igra_jezici(p_igra)));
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
$function$;

-- ---------- pitanja dana na jeziku igrača iz izvora tog jezika (Edge, service_role) ----------
create or replace function public.tag_fragen_izvor(p_kat text[], p_quelle text, p_izdanje text, p_jezik text)
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
declare
  v_map text[];
  v_f jsonb;
begin
  -- osnovni kat_id → šifra → kat_id u izvoru jezika (isti redoslijed)
  select array_agg(f2.kat_id order by x.n) into v_map
    from unnest(p_kat) with ordinality x(kat, n)
    join public.katalog_fragen f on f.kat_id = x.kat
    join public.katalog_fragen f2 on f2.code = f.code and f2.zielgruppe = p_quelle and f2.edition = p_izdanje;
  if coalesce(cardinality(v_map), 0) <> cardinality(p_kat) then return null; end if;
  v_f := public.tag_fragen_bauen(v_map, p_jezik, '{}'::text[]);
  if coalesce(jsonb_array_length(v_f), 0) <> cardinality(p_kat) then return null; end if;
  -- id = osnovno pitanje (moderacija, statistika); o = naziv iste šifre u osnovnom izvoru (zajednička statistika)
  return (select jsonb_agg((e - 'id') || jsonb_build_object('id', p_kat[i::int], 'antworten', coalesce((
            select jsonb_agg(case when b.name is not null and b.name <> a ->> 'n' then a || jsonb_build_object('o', b.name) else a end order by j)
              from jsonb_array_elements(e -> 'antworten') with ordinality y(a, j)
              left join lateral (select t.name
                                   from public.katalog_fragen fb
                                   join public.zielgruppen zb on zb.id = fb.zielgruppe
                                   join public.katalog_antworten_text t on t.zielgruppe = fb.zielgruppe and t.edition = fb.edition
                                                                         and t.code = a ->> 'k' and t.sprache = zb.sprache
                                  where fb.kat_id = p_kat[i::int] limit 1) b on true), '[]'::jsonb)) order by i)
            from jsonb_array_elements(v_f) with ordinality w(e, i));
end;
$function$;
revoke all on function public.tag_fragen_izvor(text[], text, text, text) from public, anon, authenticated;
grant execute on function public.tag_fragen_izvor(text[], text, text, text) to service_role;

-- ---------- admin: prijedlog izvora za igru kontinenta ----------
create or replace function public.admin_kontinent_izvori(p_karta text, p_jezik text)
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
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
      join public.katalog_fragen f on f.zielgruppe = z.id and f.razina = 'zajednicko' and f.aktiv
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

-- ---------- tekstovi admina (de-DE u web/texte-admin/de-DE.json) ----------
insert into public.ui_texte (bereich, schluessel, sprache, wert, qa) values
  ('admin', 'admin.ig_ko_izvori', 'hr-HR', to_jsonb('Izvori svih jezika kontinenta'::text), 'import'),
  ('admin', 'admin.ig_ko_izvori', 'en-GB', to_jsonb('Sources of all continent languages'::text), 'import'),
  ('admin', 'admin.ig_ko_izvori_h', 'hr-HR', to_jsonb('Igra kontinenta: jedan izvor po jeziku (ista zajednička pitanja, iste šifre). Svaki igrač igra na svom jeziku. Prvi izvor = jezik igre.'::text), 'import'),
  ('admin', 'admin.ig_ko_izvori_h', 'en-GB', to_jsonb('Continent game: one source per language (same common questions, same codes). Every player plays in their own language. First source = game language.'::text), 'import'),
  ('admin', 'admin.ig_ko_izvori_ok', 'hr-HR', to_jsonb('{n} izvora za {jezika} jezika – spremi igru.'::text), 'import'),
  ('admin', 'admin.ig_ko_izvori_ok', 'en-GB', to_jsonb('{n} sources for {jezika} languages – save the game.'::text), 'import'),
  ('admin', 'admin.ig_ko_izvori_fali', 'hr-HR', to_jsonb('Bez izvora: {jezici}'::text), 'import'),
  ('admin', 'admin.ig_ko_izvori_fali', 'en-GB', to_jsonb('No source: {jezici}'::text), 'import')
on conflict do nothing;

commit;

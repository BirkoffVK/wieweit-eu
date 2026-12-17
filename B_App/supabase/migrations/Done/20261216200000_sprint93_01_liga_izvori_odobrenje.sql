-- Sprint 93-01 (Kresimir 16. 12. 2026: „to treba ići kroz wizard … tri wizarda: KO, IR, nacionalne lige“)
-- Odluke O1–O5 u A_Doku/AC_Sprint/Sprint-93/93_Sprint_Carobnjaci_objava_voznje.md.
-- 1 admin_liga_izvori: izvori lige (KO: izvor po jeziku kontinenta; IR / nac: izvor razine) – pitanja, s tekstom, odobreno, jezici, razlikovne riječi (snimka)
-- 2 admin_liga_odobri: odobrenje cijelog izvora jednim klikom, samo pitanja te razine (izvor miješa razine: de-DE = ko + nac:DE)
-- 3 admin_igra_spremnost: izvori ✅ kad su pitanja razine igre odobrena (više ne „Izdanje gotovo“ cijelog izvora); mogući izvori bez statusa izdanja

create or replace function public.liga_razina(p_vrsta text, p_liga text)
returns text
language sql
immutable
set search_path to ''
as $$
  select case p_vrsta when 'ko' then 'ko' when 'ir' then 'ir:' || p_liga when 'nac' then 'nac:' || p_liga end
$$;

create or replace function public.admin_liga_izvori(p_vrsta text, p_liga text)
returns jsonb
language plpgsql
stable security definer
set search_path to ''
as $function$
declare
  v_razina text := public.liga_razina(p_vrsta, p_liga);
  v_jezik text;
  v_q jsonb;
  v_fali jsonb := '[]'::jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if v_razina is null or not exists (select 1 from public.karte where kod = p_liga) then raise exception 'admin:liga_fehlt' using errcode = 'P0001'; end if;
  select jezik into v_jezik from public.karte where kod = p_liga;

  if p_vrsta = 'ko' then
    v_q := public.admin_kontinent_izvori(p_liga, v_jezik);
    v_fali := coalesce(v_q -> 'fali', '[]'::jsonb);
    v_q := coalesce(v_q -> 'quellen', '[]'::jsonb);
  else
    v_q := (select coalesce(jsonb_agg(jsonb_build_object('quelle', x.zielgruppe, 'izdanje', x.edition) order by x.zielgruppe), '[]'::jsonb)
              from (select distinct f.zielgruppe, f.edition from public.katalog_fragen f where f.razina = v_razina and f.aktiv) x);
  end if;

  return jsonb_build_object('razina', v_razina, 'karta_jezik', v_jezik, 'fali', v_fali, 'izvori', (
    select coalesce(jsonb_agg(jsonb_build_object(
             'quelle', q.quelle, 'izdanje', q.izdanje, 'sprache', z.sprache,
             'jezici', to_jsonb(j.jezici),
             'pitanja', n.pitanja, 's_tekstom', n.s_tekstom, 'odobreno', n.odobreno,
             'kurz', (select coalesce(jsonb_object_agg(s.sprache, jsonb_build_object(
                                'odgovora', (s.podaci -> 'kurz' ->> 'odgovora')::int, 'generirano', (s.podaci -> 'kurz' ->> 'generirano')::int,
                                'snimljeno', s.snimljeno)), '{}'::jsonb)
                        from public.admin_stanje s where s.vrsta = 'izvor' and s.kljuc = q.quelle and s.sprache = any (j.jezici)))
             order by z.sprache), '[]'::jsonb)
      from jsonb_to_recordset(v_q) q(quelle text, izdanje text)
      join public.zielgruppen z on z.id = q.quelle
      cross join lateral (
        select count(*)::int as pitanja,
               count(*) filter (where exists (select 1 from public.katalog_fragen_text t where t.edition = f.edition and t.zielgruppe = f.zielgruppe
                                                and t.code = f.code and t.sprache = z.sprache))::int as s_tekstom,
               count(*) filter (where f.freigabe)::int as odobreno
          from public.katalog_fragen f
         where f.zielgruppe = q.quelle and f.edition = q.izdanje and f.razina = v_razina and f.aktiv and f.status = 'bereit') n
      -- jezici igrača iz ovog izvora: KO – jezik izvora i dodatni; IR / nac – svi jezici tekstova pitanja razine
      cross join lateral (
        select case when p_vrsta = 'ko' then array[z.sprache] || coalesce(z.dodatni_jezici, '{}')
                    else array(select distinct t.sprache from public.katalog_fragen f
                                 join public.katalog_fragen_text t on t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code
                                where f.zielgruppe = q.quelle and f.edition = q.izdanje and f.razina = v_razina and f.aktiv
                                order by 1) end as jezici) j));
end;
$function$;
revoke all on function public.admin_liga_izvori(text, text) from public, anon;
grant execute on function public.admin_liga_izvori(text, text) to authenticated;

create or replace function public.admin_liga_odobri(p_vrsta text, p_liga text, p_quelle text, p_izdanje text, p_freigabe boolean)
returns int
language plpgsql
security definer
set search_path to ''
as $function$
declare
  v_razina text := public.liga_razina(p_vrsta, p_liga);
  v_sprache text;
  n int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if v_razina is null then raise exception 'admin:liga_fehlt' using errcode = 'P0001'; end if;
  select sprache into v_sprache from public.zielgruppen where id = p_quelle;
  if v_sprache is null then raise exception 'admin:liga_izvor' using errcode = 'P0001'; end if;
  -- 93-03 (O5): IR regija se odobrava tek kad je dopuna odgovora gotova – provjera dolazi s čarobnjakom IR
  update public.katalog_fragen f set freigabe = p_freigabe, geaendert = now()
   where f.zielgruppe = p_quelle and f.edition = p_izdanje and f.razina = v_razina and f.aktiv and f.status = 'bereit'
     and f.freigabe is distinct from p_freigabe
     and (not p_freigabe or exists (select 1 from public.katalog_fragen_text t where t.edition = f.edition and t.zielgruppe = f.zielgruppe
                                      and t.code = f.code and t.sprache = v_sprache));
  get diagnostics n = row_count;
  perform public.admin_protokoll_schreiben('katalog', null, case when p_freigabe then 'odobri ' else 'povuci ' end || p_quelle || ' ' || v_razina,
    jsonb_build_object('zielgruppe', p_quelle, 'edition', p_izdanje, 'razina', v_razina, 'freigabe', p_freigabe, 'n', n));
  return n;
end;
$function$;
revoke all on function public.admin_liga_odobri(text, text, text, text, boolean) from public, anon;
grant execute on function public.admin_liga_odobri(text, text, text, text, boolean) to authenticated;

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
                 from (select s.zielgruppe, s.edition, count(*)::int as n
                         from public.katalog_fragen s
                        where s.aktiv and s.freigabe and s.razina = any (v_razine) and public.duell_quelle_jezik(s.zielgruppe) = i.jezik
                        group by s.zielgruppe, s.edition) x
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
                                                 and not exists (select 1 from jsonb_array_elements(v_izvori) e where (e->>'pitanja')::int = 0 or (e->>'odobreno')::int < (e->>'pitanja')::int)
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

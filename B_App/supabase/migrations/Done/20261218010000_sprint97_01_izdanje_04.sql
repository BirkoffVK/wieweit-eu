-- Sprint 97-01 (17. 12. 2026): izdanje 04 (ed_04) + grupe kopirane s 03; ed_04 ne smije ništa promijeniti u igrama ed_03 (odluka O2).
--
-- 1. katalog_editionen '04' sa statusom 'u_pripremi' (NE 'aktiv'): igra_daten / spiel_daten_lesen i dalje uzimaju grupe iz 03
--    (max izdanje sa statusom 'aktiv').
-- 2. katalog_gruppen: 168 redaka kopija s 03 (isti kod, ober, naziv, područje).
-- 3. „Vrata“ izdanja: funkcije koje skupljaju pitanja po razini PREKO svih izdanja gledaju samo izdanja sa statusom 'aktiv':
--    - admin_kontinent_izvori (KO čarobnjak: izbor izvora po jeziku – bez ovoga bi ed_04 s 168 pitanja istisnuo ed_03 sa 152)
--    - admin_liga_izvori (IR / nac čarobnjak: popis izvora, odobri sve, „složi igru“ upisuje sve izvore u igre.quellen)
--    - zajednicki_plan_erzeugen (KO plan: zaliha šifri razine ko iz svih izdanja → kod za ed_04 zajednicki_paket bi pao za igre ed_03)
--    - admin_razine_pregled (broj pitanja i dana po razini)
--    Za ed_03 je rezultat isti kao prije (jedino aktivno izdanje). Kad Kresimir uključi ed_04 u igre: status '04' → 'aktiv'
--    (admin_izdanje_status) – tada čarobnjaci vide oba izdanja.
-- Ostalo je već po izvoru i izdanju (igre.quellen): pakete_erzeugen_jezik, raspored_naechstes_paket, admin_igra_spremnost,
-- admin_pakete_neispravni, admin_liga_odobri (zadano izdanje), tag_fragen_izvor / zajednicki_paket (izdanje iz igre), pogled
-- katalog_fragen_spiel (rang po izvoru i izdanju), katalog_stufen_aktualisieren(izvor, izdanje).

insert into public.katalog_editionen (edition, name, status)
values ('04', 'ed_04', 'u_pripremi')
on conflict (edition) do nothing;

insert into public.katalog_gruppen (edition, kod, ober, name, bereich, geaendert)
select '04', g.kod, g.ober, g.name, g.bereich, now()
  from public.katalog_gruppen g
 where g.edition = '03'
on conflict (edition, kod) do nothing;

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
                                   and f.edition in (select e.edition from public.katalog_editionen e where e.status = 'aktiv')  -- 97-01: samo izdanja u igri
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

CREATE OR REPLACE FUNCTION public.admin_liga_izvori(p_vrsta text, p_liga text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_razina text := public.liga_razina(p_vrsta, p_liga);
  v_jezik text;
  v_q jsonb;
  v_fali jsonb := '[]'::jsonb;
  v_reg public.ir_regije;
  v_out jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if v_razina is null or not exists (select 1 from public.karte where kod = p_liga) then raise exception 'admin:liga_fehlt' using errcode = 'P0001'; end if;
  select jezik into v_jezik from public.karte where kod = p_liga;
  select * into v_reg from public.ir_regije where sifra = p_liga;

  if p_vrsta = 'ko' then
    v_q := public.admin_kontinent_izvori(p_liga, v_jezik);
    v_fali := coalesce(v_q -> 'fali', '[]'::jsonb);
    v_q := coalesce(v_q -> 'quellen', '[]'::jsonb);
  else
    v_q := (select coalesce(jsonb_agg(jsonb_build_object('quelle', x.zielgruppe, 'izdanje', x.edition) order by x.zielgruppe), '[]'::jsonb)
              from (select distinct f.zielgruppe, f.edition from public.katalog_fragen f where f.razina = v_razina and f.aktiv
                       and f.edition in (select e.edition from public.katalog_editionen e where e.status = 'aktiv')) x);  -- 97-01: samo izdanja u igri
  end if;

  v_out := (
    select coalesce(jsonb_agg(jsonb_build_object(
             'quelle', q.quelle, 'izdanje', q.izdanje, 'sprache', z.sprache,
             'jezici', to_jsonb(array[z.sprache] || coalesce(z.dodatni_jezici, '{}')),
             'pitanja', n.pitanja, 's_tekstom', n.s_tekstom, 'odobreno', n.odobreno,
             'po_jeziku', (select coalesce(jsonb_object_agg(x.sprache, x.n), '{}'::jsonb)
                             from (select t.sprache, count(*)::int as n
                                     from public.katalog_fragen f
                                     join public.katalog_fragen_text t on t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code
                                    where f.zielgruppe = q.quelle and f.edition = q.izdanje and f.razina = v_razina and f.aktiv and f.status = 'bereit'
                                      and coalesce(t.frage, '') <> ''
                                    group by t.sprache) x),
             'kurz', (select coalesce(jsonb_object_agg(s.sprache, jsonb_build_object(
                                'odgovora', (s.podaci -> 'kurz' ->> 'odgovora')::int, 'generirano', (s.podaci -> 'kurz' ->> 'generirano')::int,
                                'snimljeno', s.snimljeno)), '{}'::jsonb)
                        from public.admin_stanje s where s.vrsta = 'izvor' and s.kljuc = q.quelle
                         and s.sprache = any (array[z.sprache] || coalesce(z.dodatni_jezici, '{}'))))
             order by z.sprache), '[]'::jsonb)
      from jsonb_to_recordset(v_q) q(quelle text, izdanje text)
      join public.zielgruppen z on z.id = q.quelle
      cross join lateral (
        select count(*)::int as pitanja,
               count(*) filter (where exists (select 1 from public.katalog_fragen_text t where t.edition = f.edition and t.zielgruppe = f.zielgruppe
                                                and t.code = f.code and t.sprache = z.sprache))::int as s_tekstom,
               count(*) filter (where f.freigabe)::int as odobreno
          from public.katalog_fragen f
         where f.zielgruppe = q.quelle and f.edition = q.izdanje and f.razina = v_razina and f.aktiv and f.status = 'bereit') n);

  -- IR: jezici regije koje nijedan izvor ne nosi (sprache + dodatni_jezici)
  if p_vrsta = 'ir' then
    v_fali := (select coalesce(jsonb_agg(j order by n), '[]'::jsonb) from unnest(v_reg.jezici) with ordinality as x(j, n)
                where not exists (select 1 from jsonb_array_elements(v_out) e where e -> 'jezici' ? x.j));
  end if;

  return jsonb_build_object('razina', v_razina, 'karta_jezik', v_jezik, 'fali', v_fali, 'izvori', v_out,
                            'regija_jezici', case when p_vrsta = 'ir' then to_jsonb(v_reg.jezici) end,
                            'dopuna', case when p_vrsta = 'ir' then to_jsonb(v_reg.dopuna_gotova) end);
end;
$function$;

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
              from public.katalog_fragen f where f.razina is not null
               and f.edition in (select e.edition from public.katalog_editionen e where e.status = 'aktiv')  -- 97-01: samo izdanja u igri
             group by f.razina) r), '[]'::jsonb);
end;
$function$;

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
  -- zaliha: šifre razine ko; područje / težina / podgrupa iz de-DE (inače prva skupina koja pitanje ima u igri) – 98-03
  create temp table _zp on commit drop as
    with de as (
      select s.code, s.bereich, s.stufe, s.basis, s.kurzliste
        from public.katalog_fragen_spiel s
       where s.zielgruppe = 'de-DE'
         and s.edition in (select e.edition from public.katalog_editionen e where e.status = 'aktiv')  -- 97-01: samo izdanja u igri
         and s.code in (select f.code from public.katalog_fragen f where f.razina = 'ko')
         and s.bereich is not null
    ), ost as (
      select distinct on (f.code) f.code, coalesce(f.bereich, g.bereich) as bereich,
             coalesce(f.meta ->> 'schwierigkeit', st.stufe, 'mittel') as stufe, f.untergruppe as basis, f.kurzliste
        from public.katalog_fragen f
        left join public.katalog_gruppen g on g.edition = f.edition and g.kod = f.gruppe
        left join public.katalog_stufen st on st.kat_id = f.kat_id
       where f.razina = 'ko' and f.status = 'bereit' and f.freigabe and f.aktiv
         and f.edition in (select e.edition from public.katalog_editionen e where e.status = 'aktiv')  -- 97-01
         and coalesce(f.bereich, g.bereich) is not null
         and not exists (select 1 from de where de.code = f.code)
       order by f.code, f.zielgruppe
    )
    select x.code, x.bereich, x.stufe, x.basis, x.kurzliste,
           (select count(*) from public.zajednicki_plan p where x.code = any (p.fragen))::int as koristeno
      from (select * from de union all select * from ost) x;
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

-- status izdanja: 'u_pripremi' (priprema, ne vidi ga nijedna igra ni čarobnjak) ↔ 'aktiv' (u igri); poziva admin
create or replace function public.admin_izdanje_status(p_edition text, p_status text)
 returns jsonb
 language plpgsql
 security definer
 set search_path to ''
as $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_status not in ('aktiv', 'u_pripremi') then raise exception 'izdanje:status'; end if;
  update public.katalog_editionen set status = p_status where edition = p_edition;
  if not found then raise exception 'izdanje:fehlt'; end if;
  perform public.admin_protokoll_schreiben('izdanje_status', null, p_edition || ' → ' || p_status, jsonb_build_object('edition', p_edition, 'status', p_status));
  return (select to_jsonb(e) from public.katalog_editionen e where e.edition = p_edition);
end;
$function$;
revoke all on function public.admin_izdanje_status(text, text) from public, anon;
grant execute on function public.admin_izdanje_status(text, text) to authenticated;

-- Sprint 87-08 (12. 12. 2026): zajednička Vožnja – isti kodovi pitanja isti dan u svim zajedničkim igrama.
-- Model: zajednička vožnja je ZASEBNA IGRA (igre.razina = 'zajednicko') na karti zemlje i na jeziku igrača (isti karta + jezik kao nacionalna igra);
-- IR igra ima razinu 'ir', nacionalna 'nac' (zadano). Igrač pripada u tri igre – ljestvica „sve“, „po igri“ i „po IR ligi“ je samo filtar po razini /
-- igri (Kresimir 12. 12.: „samo pitanje sortiranja i filtera“).
-- Jedan dnevni plan (`zajednicki_plan`: datum → šifre) slaže `zajednicki_plan_erzeugen` (po defaultu 6 pitanja – R8; različita područja, 1 teško,
-- 1 srednje, ostalo lako – unutar kruga: najmanje korištena šifra prva, zatim težina). Raspored zajedničke igre uzima paket iz plana tog dana (`zajednicki_paket`:
-- šifre → kat_id izvora igre, paket runde 0); nacionalni krugovi paketa (runde ≥ 1) ne miješaju se s njima.

-- igre: razina
alter table public.igre add column if not exists razina text not null default 'nac';
alter table public.igre drop constraint if exists igre_razina_check;
alter table public.igre add constraint igre_razina_check check (razina in ('zajednicko', 'ir', 'nac'));
alter table public.igre drop constraint if exists igre_karta_jezik;
alter table public.igre add constraint igre_karta_jezik unique (karta, jezik, razina);
comment on column public.igre.razina is 'Sprint 87-08: zajednicko | ir | nac – razina Vožnje (tri vožnje dnevno, 87-09)';
update public.igre set razina = 'ir' where karta like 'IR-%' and razina <> 'ir';

-- paket smije imati 6 (R8) ili 8 pitanja
alter table public.pakete drop constraint if exists pakete_fragen_check;
alter table public.pakete add constraint pakete_fragen_check check (cardinality(fragen) between 4 and 12);

-- dnevni plan zajedničkih pitanja
create table if not exists public.zajednicki_plan (
  datum    date primary key,
  fragen   text[] not null check (cardinality(fragen) between 4 and 12),
  angelegt timestamptz not null default now()
);
comment on table public.zajednicki_plan is 'Sprint 87-08: šifre zajedničkih pitanja po danu (iste u svim zajedničkim igrama)';
alter table public.zajednicki_plan enable row level security;
revoke all on public.zajednicki_plan from anon, authenticated;

create or replace function public.zajednicki_plan_erzeugen(p_ab date, p_tage integer, p_broj integer default 6)
 returns integer
 language plpgsql
 security definer
 set search_path to ''
as $function$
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
     where s.code in (select f.code from public.katalog_fragen f where f.razina = 'zajednicko')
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
revoke all on function public.zajednicki_plan_erzeugen(date, integer, integer) from public;

-- paket zajedničke igre za dan: šifre iz plana → kat_id izvora igre (prvi izvor), paket runde 0 (ponovno se koristi ako postoji)
create or replace function public.zajednicki_paket(p_igra text, p_datum date)
 returns text
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_i public.igre;
  v_codes text[];
  v_q text;
  v_ed text;
  v_kat text[];
  v_kod text;
begin
  select * into v_i from public.igre where kod = p_igra;
  if not found or v_i.razina <> 'zajednicko' then raise exception 'zajednicko:keine_igra %', p_igra; end if;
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
revoke all on function public.zajednicki_paket(text, date) from public;

-- nacionalni / IR krugovi paketa bez paketa zajedničkog plana (runde 0)
create or replace function public.raspored_naechstes_paket(p_igra text, p_nach text default null)
 returns text
 language sql
 stable security definer
 set search_path to ''
as $function$
  with i as (select jezik, quellen from public.igre where kod = p_igra),
       moguci as (select p.kod from public.pakete p, i
                   where p.jezik = i.jezik and p.runde > 0
                     and exists (select 1 from jsonb_array_elements(i.quellen) q where q ->> 'quelle' = p.quelle and q ->> 'izdanje' = p.izdanje)),
       zadnji as (select coalesce(p_nach, (select o.paket from public.daily_offers o where o.igra = p_igra order by o.game_date desc limit 1)) as kod)
  select coalesce(
    (select m.kod from moguci m, zadnji where m.kod > coalesce(zadnji.kod, '') order by m.kod limit 1),
    (select m.kod from moguci m order by m.kod limit 1));
$function$;

-- paket za dan: zajednička igra iz plana, ostale sljedeći u krugu
create or replace function public.raspored_paket_fuer(p_igra text, p_datum date, p_nach text default null)
 returns text
 language plpgsql
 security definer
 set search_path to ''
as $function$
begin
  if (select razina from public.igre where kod = p_igra) = 'zajednicko' then
    return public.zajednicki_paket(p_igra, p_datum);
  end if;
  return public.raspored_naechstes_paket(p_igra, p_nach);
end;
$function$;
revoke all on function public.raspored_paket_fuer(text, date, text) from public;

create or replace function public.tage_erzeugen(p_spiel text default null, p_ab date default null, p_bis date default null, p_ersetzen boolean default false)
 returns jsonb
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_igra text := coalesce(p_spiel, public.standard_spiel());
  v_ab date := coalesce(p_ab, public.game_today(v_igra));
  v_bis date := coalesce(p_bis, public.game_today(v_igra) + 30);
  v_d date;
  v_ruta text;
  v_paket text;
  v_st text;
  v_erg jsonb := '{}'::jsonb;
begin
  if v_bis < v_ab then raise exception 'bis (%) prije ab (%)', v_bis, v_ab; end if;
  if v_bis - v_ab > 800 then raise exception 'najviše 800 dana odjednom'; end if;
  select o.ruta, o.paket into v_ruta, v_paket from public.daily_offers o where o.igra = v_igra and o.game_date < v_ab order by o.game_date desc limit 1;
  v_d := v_ab;
  while v_d <= v_bis loop
    if not p_ersetzen and exists (select 1 from public.daily_offers where igra = v_igra and game_date = v_d) then
      select ruta, paket into v_ruta, v_paket from public.daily_offers where igra = v_igra and game_date = v_d;
      v_st := 'vorhanden';
    else
      v_ruta := public.raspored_naechste_ruta(v_igra, v_ruta);
      -- 87-08: zajednička igra – paket iz plana tog dana (bez plana: 'kein_plan')
      begin
        v_paket := public.raspored_paket_fuer(v_igra, v_d, v_paket);
      exception when others then
        v_paket := null;
      end;
      v_st := case when v_ruta is null then 'keine_ruta' when v_paket is null then 'kein_paket'
                   else public.raspored_tag(v_igra, v_d, v_ruta, v_paket, p_ersetzen) end;
    end if;
    v_erg := jsonb_set(v_erg, array[v_st], to_jsonb(coalesce((v_erg ->> v_st)::int, 0) + 1));
    v_d := v_d + 1;
  end loop;
  return v_erg; -- npr. {"neu": 30, "vorhanden": 1}
end;
$function$;

create or replace function public.admin_raspored_anwenden(p_igra text, p_ab date, p_tage integer, p_rute text[] default null, p_pakete text[] default null, p_ersetzen boolean default false)
 returns jsonb
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_n int;
  v_st text;
  v_ruta text;
  v_paket text;
  v_zaj boolean := (select razina from public.igre where kod = p_igra) = 'zajednicko';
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

-- raspored_tag: broj pitanja = broj u paketu (6 ili 8), ne više stalno 8
do $$
declare v text;
begin
  v := pg_get_functiondef('public.raspored_tag(text, date, text, text, boolean)'::regprocedure);
  v := replace(v, 'if coalesce(jsonb_array_length(v_fragen), 0) <> 8 then',
                  'if coalesce(jsonb_array_length(v_fragen), 0) <> cardinality(v_p.fragen) then /* 87-08: 6 ili 8 */');
  v := replace(v, 'raise exception ''paket % (%): % pitanja s tekstom umjesto 8'', p_paket, v_i.jezik, coalesce(jsonb_array_length(v_fragen), 0);',
                  'raise exception ''paket % (%): % pitanja s tekstom umjesto %'', p_paket, v_i.jezik, coalesce(jsonb_array_length(v_fragen), 0), cardinality(v_p.fragen);');
  if v not like '%87-08: 6 ili 8%' then raise exception 'raspored_tag: zamjena nije uspjela'; end if;
  execute v;
end $$;

-- nova igra s razinom (zajednička igra na istoj karti i jeziku kao nacionalna)
drop function if exists public.admin_igra_neu(text, text, text);
create or replace function public.admin_igra_neu(p_karta text, p_jezik text, p_naziv text default null, p_razina text default null)
 returns text
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_nr int;
  v_kod text;
  v_razina text := coalesce(nullif(btrim(p_razina), ''), case when upper(p_karta) like 'IR-%' then 'ir' else 'nac' end);
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select coalesce(max(nr), 0) + 1 into v_nr from public.igre;
  v_kod := 'IG' || lpad(v_nr::text, 3, '0') || '-K-' || upper(p_karta) || '-L-' || lower(p_jezik);
  insert into public.igre (kod, nr, karta, jezik, naziv, kurz, razina)
  values (v_kod, v_nr, upper(p_karta), lower(p_jezik), coalesce(nullif(btrim(p_naziv), ''), v_kod), coalesce(nullif(btrim(p_naziv), ''), v_kod), v_razina);
  return v_kod;
end;
$function$;
revoke all on function public.admin_igra_neu(text, text, text, text) from public;
grant execute on function public.admin_igra_neu(text, text, text, text) to authenticated;

-- igre_liste: razina (90-07 / 90-11 čitaju info.razina)
create or replace function public.igre_liste()
 returns jsonb
 language sql
 stable security definer
 set search_path to ''
as $function$
  select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object(
           'id', i.kod, 'name', i.naziv, 'kurz', coalesce(i.kurz, i.naziv), 'art', 'haupt', 'pfad', '/' || lower(k.kod) || '/', 'einstieg', i.einstieg,
           'start', '', 'sprache', coalesce(j.ui_sprache, i.jezik), 'zeitzone', k.zeitzone, 'land', k.kod,
           'karta', k.kod, 'jezik', i.jezik, 'prvi_dan_nr', i.prvi_dan_nr, 'quelle', i.quellen -> 0 ->> 'quelle', 'razina', i.razina,
           'sprachen', (select jsonb_agg(coalesce(js.ui_sprache, u.x) order by u.n)
                          from unnest(public.igra_jezici(i.kod)) with ordinality u(x, n)
                          left join public.jezici js on js.kod = u.x)))
         order by i.reihenfolge, i.nr), '[]'::jsonb)
    from public.igre i join public.karte k on k.kod = i.karta join public.jezici j on j.kod = i.jezik
   where i.aktiv and k.aktiv;
$function$;

-- admin: stanje plana i slaganje
create or replace function public.admin_zajednicki_plan()
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'zaliha', (select count(distinct code) from public.katalog_fragen where razina = 'zajednicko'),
    'od', (select min(datum) from public.zajednicki_plan where datum >= current_date),
    'do', (select max(datum) from public.zajednicki_plan),
    'dana', (select count(*) from public.zajednicki_plan where datum >= current_date),
    'igre', coalesce((select jsonb_agg(jsonb_build_object('kod', i.kod, 'naziv', i.naziv,
                        'do', (select max(o.game_date) from public.daily_offers o where o.igra = i.kod)) order by i.reihenfolge, i.nr)
                        from public.igre i where i.razina = 'zajednicko'), '[]'::jsonb),
    'dani', coalesce((select jsonb_agg(jsonb_build_object('datum', p.datum, 'fragen', to_jsonb(p.fragen)) order by p.datum)
                        from public.zajednicki_plan p where p.datum >= current_date and p.datum < current_date + 14), '[]'::jsonb));
end;
$function$;
revoke all on function public.admin_zajednicki_plan() from public;
grant execute on function public.admin_zajednicki_plan() to authenticated;

create or replace function public.admin_zajednicki_plan_erzeugen(p_ab date, p_tage integer, p_broj integer default 6)
 returns integer
 language plpgsql
 security definer
 set search_path to ''
 set statement_timeout to '60s'
as $function$
declare v int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  v := public.zajednicki_plan_erzeugen(p_ab, p_tage, p_broj);
  perform public.admin_protokoll_schreiben('zajednicki_plan', null, p_ab::text, jsonb_build_object('tage', p_tage, 'broj', p_broj, 'neu', v));
  return v;
end;
$function$;
revoke all on function public.admin_zajednicki_plan_erzeugen(date, integer, integer) from public;
grant execute on function public.admin_zajednicki_plan_erzeugen(date, integer, integer) to authenticated;

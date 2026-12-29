-- Sprint 108-02 (Kresimir 27. 12. 2026): KO (zajednička Vožnja) se više ne slaže po datumu.
--
-- Do sada: zajednicki_plan (datum → šifre) slagao se unaprijed po datumu (admin_zajednicki_plan_erzeugen: od + broj dana), a broj paketa je bio
-- prikriveni datum (dani od 1. 1. 2000.). Sada: pitanja se slažu bez datuma u pakete_plan (razina 'ko', 108-01), a datum dobiva tek dan koji
-- raspored stvarno složi – zajednicki_plan ostaje samo kao zapis „koji je dan plana pao na koji datum“ (isti za sve KO igre i sve jezike).
--
-- 1. zajednicki_plan: stupci izdanje + nr (red plana iz pakete_plan; stari dani složeni po datumu ostaju s null).
-- 2. zajednicki_paket: datum bez zapisa uzima sljedeći slobodni red plana izdanja igre; nema ga → 'zajednicko:plan_fehlt' kao i prije.
--    Broj paketa = redni broj dana plana (stari paketi zadržavaju svoj broj).
-- 3. tage_erzeugen: bez rute se paket ne traži (dan plana se troši samo kad dan igre može nastati).
-- 4. admin_raspored_anwenden: KO – dana bez zapisa smije biti najviše koliko ima slobodnih redova plana.
-- 5. admin_zajednicki_plan: uz stanje po datumu i izdanje igre, složeno i slobodno iz plana.
-- admin_zajednicki_plan_erzeugen (slaganje po datumu) ostaje u bazi, ali ga admin više ne nudi.
begin;
set local lock_timeout = '3s';

alter table public.zajednicki_plan add column if not exists izdanje text;
alter table public.zajednicki_plan add column if not exists nr integer;
create unique index if not exists zajednicki_plan_plan_uidx on public.zajednicki_plan (izdanje, nr) where nr is not null;
comment on column public.zajednicki_plan.nr is '108-02: redni broj dana iz pakete_plan (razina ko, izdanje); null = stari dan složen po datumu';

create or replace function public.zajednicki_paket(p_igra text, p_datum date)
 returns text
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_i public.igre;
  v_codes text[];
  v_nr int;
  v_q text;
  v_ed text;
  v_kat text[];
  v_kod text;
begin
  select * into v_i from public.igre where kod = p_igra;
  if not found or v_i.razina <> 'ko' then raise exception 'zajednicko:keine_igra %', p_igra; end if;
  v_q := v_i.quellen -> 0 ->> 'quelle';
  v_ed := v_i.quellen -> 0 ->> 'izdanje';
  select fragen, nr into v_codes, v_nr from public.zajednicki_plan where datum = p_datum;
  if v_codes is null then
    -- 108-02: datum dobiva sljedeći slobodni dan plana (pakete_plan, izdanje igre)
    perform pg_advisory_xact_lock(hashtext('zajednicki_plan'));
    select fragen, nr into v_codes, v_nr from public.zajednicki_plan where datum = p_datum;
    if v_codes is null then
      select p.fragen, p.nr into v_codes, v_nr
        from public.pakete_plan p
       where p.razina = 'ko' and p.izdanje = v_ed
         and not exists (select 1 from public.zajednicki_plan z where z.izdanje = p.izdanje and z.nr = p.nr)
       order by p.nr
       limit 1;
      if v_codes is null then raise exception 'zajednicko:plan_fehlt %', p_datum; end if;
      insert into public.zajednicki_plan (datum, fragen, izdanje, nr) values (p_datum, v_codes, v_ed, v_nr);
    end if;
  end if;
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
    values (v_kod, v_i.jezik, v_q, v_ed, 0, coalesce(v_nr, p_datum - date '2000-01-01'), v_kat);
  end if;
  return v_kod;
end;
$function$;

create or replace function public.tage_erzeugen(p_spiel text default null::text, p_ab date default null::date, p_bis date default null::date, p_ersetzen boolean default false)
 returns jsonb
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_igra text := coalesce(p_spiel, public.standard_spiel());
  v_karta text := (select coalesce(i.zemlja, i.karta) from public.igre i where i.kod = coalesce(p_spiel, public.standard_spiel()));
  v_ab date := coalesce(p_ab, public.game_today(v_igra));
  v_bis date := coalesce(p_bis, public.game_today(v_igra) + 30);
  v_d date;
  v_ruta text;
  v_paket text;
  v_p text;
  v_st text;
  v_erg jsonb := '{}'::jsonb;
begin
  if v_bis < v_ab then raise exception 'bis (%) prije ab (%)', v_bis, v_ab; end if;
  if v_bis - v_ab > 800 then raise exception 'najviše 800 dana odjednom'; end if;
  select o.paket into v_paket from public.daily_offers o where o.igra = v_igra and o.game_date < v_ab order by o.game_date desc limit 1;
  v_d := v_ab;
  while v_d <= v_bis loop
    if not p_ersetzen and exists (select 1 from public.daily_offers where igra = v_igra and game_date = v_d) then
      select paket into v_paket from public.daily_offers where igra = v_igra and game_date = v_d;
      v_st := 'vorhanden';
    else
      v_ruta := (select p.ruta from public.rute_plan p where p.karta = v_karta and p.datum = v_d); -- 95-01: ruta po karti i datumu
      -- 87-08: zajednička igra – paket iz plana tog dana (bez plana: 'kein_plan')
      -- 108-02: bez rute se paket ne traži – dan plana se troši samo kad dan igre može nastati
      v_p := null;
      if v_ruta is not null then
        begin
          v_p := public.raspored_paket_fuer(v_igra, v_d, v_paket);
        exception when others then
          v_p := null;
        end;
      end if;
      v_st := case when v_ruta is null then 'keine_ruta' when v_p is null then 'kein_paket'
                   else public.raspored_tag(v_igra, v_d, v_ruta, v_p, p_ersetzen) end;
      if v_ruta is not null and v_p is not null then v_paket := v_p; end if; -- paket se troši samo kad dan nastane
    end if;
    v_erg := jsonb_set(v_erg, array[v_st], to_jsonb(coalesce((v_erg ->> v_st)::int, 0) + 1));
    v_d := v_d + 1;
  end loop;
  return v_erg; -- npr. {"neu": 30, "vorhanden": 1}
end;
$function$;

create or replace function public.admin_raspored_anwenden(p_igra text, p_ab date, p_tage integer, p_rute text[] default null::text[], p_pakete text[] default null::text[], p_ersetzen boolean default false)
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
  v_karta text := (select coalesce(zemlja, karta) from public.igre where kod = p_igra); -- 96-13: plan ruta zemlje
  v_zaj boolean := (select razina from public.igre where kod = p_igra) = 'ko';
  v_ed text := (select quellen -> 0 ->> 'izdanje' from public.igre where kod = p_igra);
  v_erg jsonb := '{}'::jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_ab is null or coalesce(p_tage, 0) < 1 or p_tage > 400 then raise exception 'admin:zeitraum'; end if;
  -- 87-08 / 108-02: zajednička igra – dana bez zapisa smije biti najviše koliko plan (pakete_plan, izdanje igre) ima slobodnih dana
  if v_zaj and (select count(*) from generate_series(p_ab, p_ab + p_tage - 1, interval '1 day') d
                 where not exists (select 1 from public.zajednicki_plan z where z.datum = d::date))
             > (select count(*) from public.pakete_plan p
                 where p.razina = 'ko' and p.izdanje = v_ed
                   and not exists (select 1 from public.zajednicki_plan z where z.izdanje = p.izdanje and z.nr = p.nr)) then
    raise exception 'zajednicko:plan_fehlt';
  end if;
  if coalesce(cardinality(p_pakete), 0) = 0 then
    v_erg := public.tage_erzeugen(p_igra, p_ab, p_ab + p_tage - 1, coalesce(p_ersetzen, false));
  else
    -- 95-01: ruta uvijek iz plana karte (p_rute se više ne koristi)
    select o.paket into v_paket from public.daily_offers o where o.igra = p_igra and o.game_date < p_ab order by o.game_date desc limit 1;
    for v_n in 0 .. p_tage - 1 loop
      v_ruta := (select p.ruta from public.rute_plan p where p.karta = v_karta and p.datum = p_ab + v_n);
      -- 108-02: KO bez rute ne traži paket (dan plana se ne troši)
      v_paket := case when v_zaj then (case when v_ruta is null then null else public.zajednicki_paket(p_igra, p_ab + v_n) end)
                      else coalesce(p_pakete[1 + v_n % greatest(cardinality(p_pakete), 1)], public.raspored_naechstes_paket(p_igra, v_paket)) end;
      v_st := case when v_ruta is null then 'keine_ruta' else public.raspored_tag(p_igra, p_ab + v_n, v_ruta, v_paket, coalesce(p_ersetzen, false)) end;
      v_erg := jsonb_set(v_erg, array[v_st], to_jsonb(coalesce((v_erg ->> v_st)::int, 0) + 1));
    end loop;
  end if;
  perform public.admin_protokoll_schreiben('raspored', null, p_igra,
    jsonb_build_object('ab', p_ab, 'tage', p_tage, 'pakete', p_pakete, 'ersetzen', coalesce(p_ersetzen, false)) || v_erg);
  return v_erg;
end;
$function$;

create or replace function public.admin_zajednicki_plan()
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
declare
  -- izdanje prve KO igre (sve KO igre voze isto izdanje)
  v_ed text := (select i.quellen -> 0 ->> 'izdanje' from public.igre i where i.razina = 'ko' order by i.reihenfolge, i.nr limit 1);
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'zaliha', (select count(distinct code) from public.katalog_fragen where razina = 'ko'),
    'od', (select min(datum) from public.zajednicki_plan where datum >= current_date),
    'do', (select max(datum) from public.zajednicki_plan),
    'dana', (select count(*) from public.zajednicki_plan where datum >= current_date),
    -- 108-02: plan bez datuma
    'izdanje', v_ed,
    'slozeno', (select count(*) from public.pakete_plan p where p.razina = 'ko' and p.izdanje = v_ed),
    'slobodno', (select count(*) from public.pakete_plan p where p.razina = 'ko' and p.izdanje = v_ed
                    and not exists (select 1 from public.zajednicki_plan z where z.izdanje = p.izdanje and z.nr = p.nr)),
    'igre', coalesce((select jsonb_agg(jsonb_build_object('kod', i.kod, 'naziv', i.naziv,
                        'do', (select max(o.game_date) from public.daily_offers o where o.igra = i.kod)) order by i.reihenfolge, i.nr)
                        from public.igre i where i.razina = 'ko'), '[]'::jsonb),
    'dani', coalesce((select jsonb_agg(jsonb_build_object('datum', p.datum, 'fragen', to_jsonb(p.fragen), 'izdanje', p.izdanje, 'nr', p.nr) order by p.datum)
                        from public.zajednicki_plan p where p.datum >= current_date and p.datum < current_date + 14), '[]'::jsonb));
end;
$function$;

commit;

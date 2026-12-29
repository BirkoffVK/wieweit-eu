-- Sprint 108-08 (Krešimir 28. 12. 2026): čarobnjak puštanja – jedan kalendar za sve igre: datum → izdanje + dan plana.
--
-- Odluke: bira se izdanje i datum početka, svako izdanje daje 20 dana svim igrama; sljedeće izdanje nastavlja se iza (ili od drugog datuma);
-- dva izdanja zajedno daju dvostruko više dana (redom ili naizmjence). Sve igre istog dana imaju isto izdanje i isti dan plana.
--
-- 1. kalendar_izdanja (datum → izdanje, nr): nr je redni broj dana u pakete_plan. proba = true: dani prije „počni ispočetka“, više se ne broje
--    (izdanje se smije ponovno pustiti od prvog dana).
-- 2. kalendar_paket(igra, datum): paket igre iz pakete_plan za taj dan (šifre → pitanja izvora igre), runde = 0. Samo odobrena pitanja.
-- 3. raspored_paket_fuer / zajednicki_paket: od prvog dana kalendara vrijedi samo kalendar. Datum iza kraja kalendara nema paketa – satni posao
--    ne dodaje dane iz starih krugova, pa igre ostaju usklađene. Prije prvog dana kalendara sve ostaje kao dosad.
-- 4. tag_fragen_izvor: izdanje iz samog pitanja (KO igra smije voziti dane različitih izdanja), ne iz izvora igre.
-- 5. igra_razine: nacionalna liga na IR karti (MT, IS, LU) ima razinu svoje zemlje (prije nac:<IR karta>).
-- 6. admin_kalendar_*: stanje, zadavanje, priprema igre, slaganje dana, čišćenje starog rasporeda.
begin;
set local lock_timeout = '3s';

create table if not exists public.kalendar_izdanja (
  datum    date primary key,
  izdanje  text not null,
  nr       integer not null check (nr >= 1),
  proba    boolean not null default false,
  angelegt timestamptz not null default now()
);
comment on table public.kalendar_izdanja is
  'Sprint 108-08: datum → izdanje i dan plana (pakete_plan.nr), isto za sve igre; proba = dan prije ponovnog početka, ne broji se';
create unique index if not exists kalendar_izdanja_dan on public.kalendar_izdanja (izdanje, nr) where not proba;
alter table public.kalendar_izdanja enable row level security;
revoke all on public.kalendar_izdanja from anon, authenticated;

-- ---------- razina igre ----------
create or replace function public.igra_razine(p_igra text)
 returns text[]
 language sql
 stable security definer
 set search_path to ''
as $function$
  select case i.razina
           when 'ko' then array['ko']
           when 'ir' then array['ir:' || upper(i.karta)]
           else array['nac:' || upper(coalesce(i.zemlja, i.karta))] || case when i.pitanja_prijelaz then array['ko'] else '{}'::text[] end -- 108-08: zemlja
         end
    from public.igre i where i.kod = p_igra;
$function$;

-- ---------- paket igre po kalendaru ----------
create or replace function public.kalendar_od()
 returns date
 language sql
 stable security definer
 set search_path to ''
as $function$ select min(datum) from public.kalendar_izdanja $function$;
revoke all on function public.kalendar_od() from public, anon, authenticated;

create or replace function public.kalendar_paket(p_igra text, p_datum date)
 returns text
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_i public.igre;
  v_ed text;
  v_nr int;
  v_razina text;
  v_q text;
  v_codes text[];
  v_kat text[];
  v_frei boolean;
  v_kod text;
begin
  select * into v_i from public.igre where kod = p_igra;
  if not found then return null; end if;
  select izdanje, nr into v_ed, v_nr from public.kalendar_izdanja where datum = p_datum;
  if v_ed is null then return null; end if;
  v_razina := (public.igra_razine(p_igra))[1];
  select fragen into v_codes from public.pakete_plan where razina = v_razina and izdanje = v_ed and nr = v_nr;
  if v_codes is null then return null; end if; -- liga nema to izdanje
  v_q := v_i.quellen -> 0 ->> 'quelle';

  -- šifra → pitanje glavnog izvora igre; IR liga smije imati više izvora (IR-AU), KO samo glavni (ostali jezici preko tag_fragen_izvor)
  select array_agg(x.kat_id order by c.n), bool_and(x.freigabe) into v_kat, v_frei
    from unnest(v_codes) with ordinality c(code, n)
    join lateral (
      select f.kat_id, f.freigabe
        from public.katalog_fragen f
       where f.code = c.code and f.edition = v_ed and f.razina = v_razina and f.aktiv and f.status = 'bereit'
         and (v_razina <> 'ko' or f.zielgruppe = v_q)
         and exists (select 1 from public.katalog_fragen_text t
                      where t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code and t.sprache = v_i.jezik)
       order by (f.zielgruppe = v_q) desc, f.zielgruppe
       limit 1) x on true;
  if coalesce(cardinality(v_kat), 0) <> cardinality(v_codes) then
    raise exception 'admin:kal_pitanja (% ed_% dan %)', v_razina, v_ed, v_nr using errcode = 'P0001';
  end if;
  if not v_frei then raise exception 'admin:kal_odobrenje (% ed_%)', v_razina, v_ed using errcode = 'P0001'; end if;

  perform pg_advisory_xact_lock(hashtext('pakete|' || v_i.jezik));
  select kod into v_kod from public.pakete
   where jezik = v_i.jezik and quelle = v_q and izdanje = v_ed and runde = 0 and fragen = v_kat limit 1;
  if v_kod is null then
    v_kod := public.pakete_kod_naechster(v_i.jezik);
    insert into public.pakete (kod, jezik, quelle, izdanje, runde, nr, fragen) values (v_kod, v_i.jezik, v_q, v_ed, 0, v_nr, v_kat);
  end if;
  return v_kod;
end;
$function$;
revoke all on function public.kalendar_paket(text, date) from public, anon, authenticated;

create or replace function public.raspored_paket_fuer(p_igra text, p_datum date, p_nach text default null::text)
 returns text
 language plpgsql
 security definer
 set search_path to ''
as $function$
begin
  if p_datum >= public.kalendar_od() then return public.kalendar_paket(p_igra, p_datum); end if; -- 108-08
  if (select razina from public.igre where kod = p_igra) = 'ko' then
    return public.zajednicki_paket(p_igra, p_datum);
  end if;
  return public.raspored_naechstes_paket(p_igra, p_nach);
end;
$function$;

-- KO paket iz starih mjesta (admin_raspored_anwenden) također ide po kalendaru
do $patch$
declare
  v text := pg_get_functiondef('public.zajednicki_paket(text, date)'::regprocedure);
  v_neu text;
begin
  v_neu := replace(v, '  v_q := v_i.quellen -> 0 ->> ''quelle'';',
                      '  if p_datum >= public.kalendar_od() then return public.kalendar_paket(p_igra, p_datum); end if; -- 108-08' || chr(10) ||
                      '  v_q := v_i.quellen -> 0 ->> ''quelle'';');
  if v_neu = v then raise exception 'zajednicki_paket: mjesto nije nađeno'; end if;
  execute v_neu;

  -- plan koji je u kalendaru od danas nadalje ne slaže se iznova (prije samo KO)
  v := pg_get_functiondef('public.plan_slozi(text, text, integer, boolean)'::regprocedure);
  v_neu := replace(v, '  -- plan koji je već dobio datum (KO raspored) ne slaže se iznova',
                      '  if v_ima > 0 and exists (select 1 from public.kalendar_izdanja k where k.izdanje = p_izdanje and not k.proba and k.datum >= current_date) then -- 108-08' || chr(10) ||
                      '    raise exception ''admin:plan_u_rasporedu'';' || chr(10) ||
                      '  end if;' || chr(10) ||
                      '  -- plan koji je već dobio datum (KO raspored) ne slaže se iznova');
  if v_neu = v then raise exception 'plan_slozi: mjesto nije nađeno'; end if;
  execute v_neu;

  -- izdanje iz samog pitanja
  v := pg_get_functiondef('public.tag_fragen_izvor(text[], text, text, text)'::regprocedure);
  v_neu := replace(v, 'f2.zielgruppe = p_quelle and f2.edition = p_izdanje;', 'f2.zielgruppe = p_quelle and f2.edition = f.edition; -- 108-08');
  if v_neu = v then raise exception 'tag_fragen_izvor: mjesto nije nađeno'; end if;
  execute v_neu;

  -- korak „Paketi“ u čarobnjaku lige: vrijedi i plan paketa bez datuma
  v := pg_get_functiondef('public.admin_igra_spremnost(text)'::regprocedure);
  v_neu := replace(v, 'when v_pakete >= 14 or i.razina = ''ko'' then',
                      'when v_pakete >= 14 or i.razina = ''ko'' or (select count(*) from public.pakete_plan pp where pp.razina = v_razine[1]) >= 14 then');
  if v_neu = v then raise exception 'admin_igra_spremnost: mjesto nije nađeno'; end if;
  execute v_neu;
end
$patch$;

-- ---------- stanje za čarobnjak ----------
create or replace function public.admin_kalendar_stanje()
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (
    with kal as (
      select datum, izdanje, nr from public.kalendar_izdanja where not proba
    ), pp as (
      select razina, izdanje, count(*)::int as n from public.pakete_plan group by 1, 2
    ), liga as (
      -- KO: red po igri kontinenta; IR i nacionalne: red po razini, i bez igre
      select 'ko'::text as razina, i.karta as karta, i.kod as igra from public.igre i where i.razina = 'ko'
      union all
      select r.razina, split_part(r.razina, ':', 2),
             (select i.kod from public.igre i
               where i.razina = split_part(r.razina, ':', 1) and upper(coalesce(i.zemlja, i.karta)) = split_part(r.razina, ':', 2)
               order by i.nr limit 1)
        from (select distinct razina from pp where razina <> 'ko') r
    ), iz as (
      select f.razina, f.edition, f.zielgruppe, count(*) filter (where not f.freigabe)::int as ceka
        from public.katalog_fragen f
       where f.razina is not null and f.aktiv and f.status = 'bereit' and exists (select 1 from pp where pp.razina = f.razina and pp.izdanje = f.edition)
       group by 1, 2, 3
    ), ed as (
      select pp.razina, jsonb_object_agg(pp.izdanje, jsonb_build_object(
               'dana', pp.n,
               'ceka', coalesce((select sum(iz.ceka) from iz where iz.razina = pp.razina and iz.edition = pp.izdanje), 0),
               'izvori', coalesce((select jsonb_agg(jsonb_build_object('quelle', iz.zielgruppe, 'ceka', iz.ceka) order by iz.zielgruppe)
                                     from iz where iz.razina = pp.razina and iz.edition = pp.izdanje), '[]'::jsonb))) as izd
        from pp group by pp.razina
    ), dani as (
      -- budući dani igre: koliko ih je po kalendaru, dokle, i dani na kojima je netko već vozio
      select o.igra, max(o.game_date) as bis,
             count(*) filter (where k.datum is not null and p.izdanje = k.izdanje and p.nr = k.nr and p.runde = 0)::int as slozeno,
             jsonb_agg(o.game_date order by o.game_date) filter (where exists (select 1 from public.journeys j where j.daily_offer_id = o.id)) as zakljucani
        from public.daily_offers o
        left join kal k on k.datum = o.game_date
        left join public.pakete p on p.kod = o.paket
       where o.game_date >= current_date
       group by o.igra
    )
    select jsonb_build_object(
      'heute', current_date,
      'kalendar', coalesce((select jsonb_agg(jsonb_build_object('datum', datum, 'izdanje', izdanje, 'nr', nr) order by datum) from kal), '[]'::jsonb),
      'izdanja', coalesce((select jsonb_agg(jsonb_build_object('izdanje', e.edition, 'naziv', e.name,
                              'dana', (select min(pp.n) from pp where pp.izdanje = e.edition),
                              'liga', (select count(*) from liga l join pp on pp.razina = l.razina and pp.izdanje = e.edition)) order by e.edition)
                             from public.katalog_editionen e where e.status = 'aktiv' and exists (select 1 from pp where pp.izdanje = e.edition)), '[]'::jsonb),
      'redovi', coalesce((select jsonb_agg(jsonb_build_object(
                    'razina', l.razina, 'karta', l.karta, 'naziv', k.naziv, 'igra', l.igra, 'igra_naziv', i.naziv, 'aktiv', coalesce(i.aktiv, false),
                    'karta_ok', coalesce(k.aktiv, false) and exists (select 1 from public.karta_geometrie g where g.karta = coalesce(k.nac_karta, k.kod) and g.objavljeno is not null),
                    'rute', (select count(*) from public.rute r where r.plan = l.karta and r.nr is not null),
                    'dopuna', case when l.razina like 'ir:%' then exists (select 1 from public.ir_regije x where x.sifra = l.karta and x.dopuna_gotova is not null) else true end,
                    'izdanja', coalesce(ed.izd, '{}'::jsonb),
                    'do', d.bis, 'slozeno', coalesce(d.slozeno, 0), 'zakljucani', coalesce(d.zakljucani, '[]'::jsonb)) order by l.razina, l.karta)
                  from liga l
                  left join public.karte k on k.kod = l.karta
                  left join public.igre i on i.kod = l.igra
                  left join ed on ed.razina = l.razina
                  left join dani d on d.igra = l.igra), '[]'::jsonb)));
end;
$function$;
revoke all on function public.admin_kalendar_stanje() from public, anon;
grant execute on function public.admin_kalendar_stanje() to authenticated;

-- ---------- zadavanje kalendara ----------
-- p_nacin: 'redom' (izdanje za izdanjem) | 'izmjenicno' (dan po dan). Svaki dan plana smije se zadati samo jednom, osim uz p_ispocetka.
create or replace function public.admin_kalendar_zadaj(p_od date, p_izdanja text[], p_dana integer default 20, p_nacin text default 'redom', p_ispocetka boolean default false)
 returns jsonb
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_ed text;
  v_n int;
  v_do date;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_od is null or p_od < current_date or coalesce(p_dana, 0) not between 1 and 60 then raise exception 'admin:zeitraum' using errcode = 'P0001'; end if;
  if coalesce(cardinality(p_izdanja), 0) not between 1 and 4 or p_nacin not in ('redom', 'izmjenicno')
     or (select count(distinct x) from unnest(p_izdanja) x) <> cardinality(p_izdanja)
     or exists (select 1 from unnest(p_izdanja) x where not exists (select 1 from public.katalog_editionen e where e.edition = x and e.status = 'aktiv')) then
    raise exception 'admin:kal_izdanje' using errcode = 'P0001';
  end if;
  perform pg_advisory_xact_lock(hashtext('kalendar_izdanja'));

  if coalesce(p_ispocetka, false) then
    update public.kalendar_izdanja set proba = true where datum < p_od and not proba;
  end if;
  delete from public.kalendar_izdanja where datum >= p_od;

  drop table if exists pg_temp._kal;
  create temp table _kal (ord int, izdanje text, nr int, rn int) on commit drop;
  for v_n in 1 .. cardinality(p_izdanja) loop
    v_ed := p_izdanja[v_n];
    insert into pg_temp._kal (ord, izdanje, nr, rn)
    select v_n, v_ed, g.nr, row_number() over (order by g.nr)
      -- dan plana koji ima svaka liga s tim izdanjem i koji još nije u kalendaru
      from generate_series(1, (select min(x.n) from (select count(*)::int as n from public.pakete_plan where izdanje = v_ed group by razina) x)) as g(nr)
     where not exists (select 1 from public.kalendar_izdanja k where k.izdanje = v_ed and k.nr = g.nr and not k.proba)
     order by g.nr
     limit p_dana;
    if (select count(*) from pg_temp._kal k where k.ord = v_n) < p_dana then
      raise exception 'admin:kal_premalo (ed_%)', v_ed using errcode = 'P0001';
    end if;
  end loop;

  insert into public.kalendar_izdanja (datum, izdanje, nr)
  select p_od + (row_number() over (order by case when p_nacin = 'redom' then k.ord else k.rn end, case when p_nacin = 'redom' then k.rn else k.ord end))::int - 1,
         k.izdanje, k.nr
    from pg_temp._kal k;
  select max(datum) into v_do from public.kalendar_izdanja;

  -- KO: isti zapis i u zajednicki_plan (admin pregled, broj pitanja dana)
  delete from public.zajednicki_plan where datum >= p_od;
  -- dan plana smije stajati samo na jednom datumu: raniji (probni) zapis zadrži pitanja, a oslobodi redni broj
  update public.zajednicki_plan z set izdanje = null, nr = null
   where z.datum < p_od and z.nr is not null
     and exists (select 1 from public.kalendar_izdanja k where k.datum >= p_od and k.izdanje = z.izdanje and k.nr = z.nr);
  insert into public.zajednicki_plan (datum, fragen, izdanje, nr)
  select k.datum, p.fragen, k.izdanje, k.nr
    from public.kalendar_izdanja k join public.pakete_plan p on p.razina = 'ko' and p.izdanje = k.izdanje and p.nr = k.nr
   where k.datum >= p_od;

  perform public.admin_protokoll_schreiben('kalendar_zadan', null, p_od::text,
    jsonb_build_object('izdanja', to_jsonb(p_izdanja), 'dana', p_dana, 'nacin', p_nacin, 'ispocetka', coalesce(p_ispocetka, false), 'do', v_do));
  return jsonb_build_object('od', p_od, 'do', v_do, 'dana', v_do - p_od + 1);
end;
$function$;
revoke all on function public.admin_kalendar_zadaj(date, text[], integer, text, boolean) from public, anon;
grant execute on function public.admin_kalendar_zadaj(date, text[], integer, text, boolean) to authenticated;

-- ---------- igra lige: stvori ako je nema, dopiši izvore izdanja ----------
create or replace function public.admin_kalendar_igra(p_razina text, p_karta text, p_izdanja text[])
 returns text
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_vrsta text := split_part(p_razina, ':', 1);
  v_karta text := upper(p_karta);
  v_igra text;
  v_q jsonb;
  v_neu jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if v_vrsta not in ('ko', 'ir', 'nac') or not exists (select 1 from public.karte where kod = v_karta) then
    raise exception 'admin:liga_fehlt' using errcode = 'P0001';
  end if;
  select kod, quellen into v_igra, v_q from public.igre
   where razina = v_vrsta and upper(coalesce(zemlja, karta)) = v_karta order by nr limit 1;
  if v_igra is null and v_vrsta = 'ko' then raise exception 'admin:igra_fehlt' using errcode = 'P0001'; end if; -- KO igru slaže čarobnjak KO lige

  if v_igra is null then
    v_igra := public.admin_igra_neu(v_karta,
      (select z.sprache from public.katalog_fragen f join public.zielgruppen z on z.id = f.zielgruppe
        where f.razina = p_razina and f.edition = any (p_izdanja) and f.aktiv and f.status = 'bereit'
        group by z.id, z.sprache order by z.id limit 1),
      case when v_vrsta = 'ir' then (select naziv from public.karte where kod = v_karta) end, v_vrsta);
    v_q := '[]'::jsonb;
  end if;
  v_q := coalesce(v_q, '[]'::jsonb);

  -- izvori se samo dopisuju: glavni izvor (prvi) i postojeći raspored ostaju
  select jsonb_agg(jsonb_build_object('quelle', x.quelle, 'izdanje', x.izdanje) order by x.ord, x.r, x.quelle) into v_neu
    from (select distinct f.zielgruppe as quelle, f.edition as izdanje, array_position(p_izdanja, f.edition) as ord,
                 coalesce((select min(e.n) from jsonb_array_elements(v_q) with ordinality e(q, n) where e.q ->> 'quelle' = f.zielgruppe), 1000) as r
            from public.katalog_fragen f
           where f.razina = p_razina and f.edition = any (p_izdanja) and f.aktiv and f.status = 'bereit'
             and (v_vrsta <> 'ko' or exists (select 1 from jsonb_array_elements(v_q) e where e ->> 'quelle' = f.zielgruppe))) x
   where not v_q @> jsonb_build_array(jsonb_build_object('quelle', x.quelle, 'izdanje', x.izdanje));
  if v_neu is not null then update public.igre set quellen = v_q || v_neu where kod = v_igra; end if;
  return v_igra;
end;
$function$;
revoke all on function public.admin_kalendar_igra(text, text, text[]) from public, anon;
grant execute on function public.admin_kalendar_igra(text, text, text[]) to authenticated;

-- ---------- dani igre ----------
-- Dan s vožnjom se ne dira ('gesperrt'). Ruta: n-ti dan kalendara = n-ta ruta plana, pa ponovni početak ne troši nove rute.
-- p_ocisti (prvi poziv igre): makni stare dane bez vožnje kojih u kalendaru nema, od prvog dana koji se slaže.
create or replace function public.admin_kalendar_dani(p_igra text, p_ab date, p_tage integer, p_ocisti boolean default false)
 returns jsonb
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_plan text;
  v_ab date;
  v_n int;
  v_k record;
  v_ruta text;
  v_paket text;
  v_st text;
  v_erg jsonb := '{}'::jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select coalesce(zemlja, karta) into v_plan from public.igre where kod = p_igra;
  if v_plan is null then raise exception 'admin:igra_fehlt' using errcode = 'P0001'; end if;
  if p_ab is null or coalesce(p_tage, 0) not between 1 and 60 then raise exception 'admin:zeitraum' using errcode = 'P0001'; end if;
  v_ab := greatest(p_ab, public.game_today(p_igra));

  if coalesce(p_ocisti, false) then
    delete from public.daily_offers o
     where o.igra = p_igra and o.game_date >= v_ab and o.game_date > public.game_today(p_igra)
       and not exists (select 1 from public.kalendar_izdanja k where k.datum = o.game_date and not k.proba)
       and not exists (select 1 from public.journeys j where j.daily_offer_id = o.id);
    get diagnostics v_n = row_count;
    v_erg := jsonb_build_object('ocisceno', v_n);
  end if;

  for v_k in
    select x.datum, x.rb from (select datum, row_number() over (order by datum) as rb from public.kalendar_izdanja where not proba) x
     where x.datum between v_ab and p_ab + p_tage - 1 order by x.datum
  loop
    if exists (select 1 from public.daily_offers o where o.igra = p_igra and o.game_date = v_k.datum
                  and exists (select 1 from public.journeys j where j.daily_offer_id = o.id)) then
      v_st := 'gesperrt';
    else
      v_paket := public.kalendar_paket(p_igra, v_k.datum);
      if v_paket is null then
        v_st := 'kein_paket';
      else
        select r.kod into v_ruta from public.rute r where r.plan = v_plan and r.nr is not null order by r.nr offset v_k.rb - 1 limit 1;
        if v_ruta is null then
          v_st := 'keine_ruta';
        else
          insert into public.rute_plan (karta, datum, ruta) values (v_plan, v_k.datum, v_ruta)
          on conflict (karta, datum) do update set ruta = excluded.ruta;
          v_st := public.raspored_tag(p_igra, v_k.datum, v_ruta, v_paket, true);
        end if;
      end if;
    end if;
    v_erg := jsonb_set(v_erg, array[v_st], to_jsonb(coalesce((v_erg ->> v_st)::int, 0) + 1));
  end loop;
  if coalesce(p_ocisti, false) then
    perform public.admin_protokoll_schreiben('kalendar_igra', null, p_igra, jsonb_build_object('ab', p_ab) || v_erg);
  end if;
  return v_erg;
end;
$function$;
revoke all on function public.admin_kalendar_dani(text, date, integer, boolean) from public, anon;
grant execute on function public.admin_kalendar_dani(text, date, integer, boolean) to authenticated;

commit;

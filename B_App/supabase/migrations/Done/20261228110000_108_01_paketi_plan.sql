-- Sprint 108-01 (Kresimir 27. 12. 2026): plan paketa bez datuma i zbirni pregled „koliko dana svaka igra može složiti“.
--
-- Odluke: svako izdanje mora u svakoj igri dati najmanje 20 dana bez ponavljanja; paketi se slažu posebno, bez datuma, sve igre jednako dugačke
-- (točno p_dana po izdanju); pojedini paket i njegova pitanja nisu bitni, bitan je zbirni pregled po karti.
--
-- 1. pakete_plan (razina, izdanje, nr → 8 šifri pitanja): jedan red = jedan dan igre, isti za sve jezike karte (šifra je ista na svim jezicima).
--    Razina kao u katalog_fragen.razina: 'ko' | 'ir:<KARTA>' | 'nac:<KARTA>'. Datum se ovdje ne upisuje.
-- 2. admin_paketi_pregled(cilj): po razini i izdanju broj pitanja po području, dana (= najslabije područje), što fali do cilja, koliko je složeno.
--    Jedan prolaz kroz katalog_fragen (≈ 38.000 redaka, bez odgovora).
-- 3. plan_slozi / admin_plan_slozi(razina, izdanje, dana, iznova): slaže točno p_dana dana – iz svakog od 8 područja po jedno pitanje dnevno.
--    Višak pitanja ostaje nesložen (prvo kratke liste, zatim težina koje ima previše). Težina (cilj 1 teško, 2 srednja, 5 lakih; što zaliha ima
--    više teških ili srednjih, dijeli se ravnomjerno po danima), različite podgrupe i najviše jedna kratka lista dnevno slažu se koliko zaliha
--    dopušta; broj dana jamči samo područje.
--    Premalo pitanja (neko područje ispod p_dana) → ništa se ne slaže ('premalo'). Već složeno → ostaje ('postoji'), osim uz p_iznova.
begin;
set local lock_timeout = '3s';

create table if not exists public.pakete_plan (
  razina   text not null,
  izdanje  text not null,
  nr       integer not null check (nr >= 1),
  fragen   text[] not null check (cardinality(fragen) between 4 and 12),
  angelegt timestamptz not null default now(),
  primary key (razina, izdanje, nr)
);
comment on table public.pakete_plan is
  'Sprint 108-01: plan paketa bez datuma – razina (ko | ir:<KARTA> | nac:<KARTA>) + izdanje + redni broj dana → šifre pitanja (iste na svim jezicima)';
alter table public.pakete_plan enable row level security;
revoke all on public.pakete_plan from anon, authenticated;

-- zbirni pregled: razina × izdanje
create or replace function public.admin_paketi_pregled(p_cilj integer default 20)
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
declare
  c_bereiche constant text[] := array['geografie', 'natur', 'essen', 'sport', 'kultur', 'wissenschaft', 'alltag', 'offen'];
  v_cilj int := least(60, greatest(1, coalesce(p_cilj, 20)));
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (
    with f as (
      select f.razina, f.edition, f.zielgruppe, f.code, coalesce(f.bereich, g.bereich) as bereich
        from public.katalog_fragen f
        left join public.katalog_gruppen g on g.edition = f.edition and g.kod = f.gruppe
       where f.razina is not null and f.aktiv and f.status = 'bereit'
    ), q as (
      select razina, edition, zielgruppe, count(*) as n from f group by 1, 2, 3
    ), qs as (
      -- izvori razine i koliko ih ima manje pitanja od najpunijeg (nepotpun prijevod)
      select x.razina, x.edition, count(*)::int as izvora, count(*) filter (where x.n < x.mx)::int as nepotpuno
        from (select q.*, max(q.n) over (partition by q.razina, q.edition) as mx from q) x
       group by 1, 2
    ), b as (
      select razina, edition, bereich, count(distinct code)::int as n from f where bereich = any (c_bereiche) group by 1, 2, 3
    ), re as (
      select razina, edition, count(distinct code)::int as pitanja from f group by 1, 2
    ), e as (
      select re.razina, re.edition, re.pitanja,
             min(coalesce(b.n, 0))::int as dana,
             (array_agg(a.b order by coalesce(b.n, 0), a.ord))[1] as slabo,
             sum(greatest(0, v_cilj - coalesce(b.n, 0)))::int as fali,
             jsonb_object_agg(a.b, coalesce(b.n, 0)) as podrucja
        from re
       cross join unnest(c_bereiche) with ordinality a(b, ord)
        left join b on b.razina = re.razina and b.edition = re.edition and b.bereich = a.b
       group by re.razina, re.edition, re.pitanja
    ), sl as (
      select razina, izdanje, count(*)::int as n from public.pakete_plan group by 1, 2
    ), u as (
      select izdanje, count(*)::int as n from public.zajednicki_plan where nr is not null group by 1
    ), r as (
      select e.razina,
             jsonb_object_agg(e.edition, jsonb_build_object(
               'pitanja', e.pitanja, 'dana', e.dana, 'slabo', e.slabo, 'fali', e.fali, 'podrucja', e.podrucja,
               'izvora', qs.izvora, 'nepotpuno', qs.nepotpuno, 'slozeno', coalesce(sl.n, 0),
               'iskoristeno', case when e.razina = 'ko' then coalesce(u.n, 0) else 0 end)) as izd
        from e
        join qs on qs.razina = e.razina and qs.edition = e.edition
        left join sl on sl.razina = e.razina and sl.izdanje = e.edition
        left join u on u.izdanje = e.edition
       group by e.razina
    )
    select jsonb_build_object(
      'cilj', v_cilj,
      'izdanja', coalesce((select jsonb_agg(jsonb_build_object('izdanje', k.edition, 'naziv', k.name, 'status', k.status) order by k.edition)
                             from public.katalog_editionen k where exists (select 1 from e where e.edition = k.edition)), '[]'::jsonb),
      'redovi', coalesce((select jsonb_agg(jsonb_build_object(
                    'razina', r.razina,
                    'naziv', (select k.naziv from public.karte k where upper(k.kod) = split_part(r.razina, ':', 2)),
                    'igre', coalesce((select jsonb_agg(jsonb_build_object('kod', i.kod, 'naziv', i.naziv, 'aktiv', i.aktiv) order by i.reihenfolge, i.nr)
                                        from public.igre i
                                       where case when r.razina = 'ko' then i.razina = 'ko'
                                                  -- nacionalna liga na IR karti (MT, IS, LU): zemlja igre
                                                  else i.razina = split_part(r.razina, ':', 1) and upper(coalesce(i.zemlja, i.karta)) = split_part(r.razina, ':', 2) end), '[]'::jsonb),
                    'izdanja', r.izd) order by r.razina)
                  from r), '[]'::jsonb)));
end;
$function$;
revoke all on function public.admin_paketi_pregled(integer) from public, anon;
grant execute on function public.admin_paketi_pregled(integer) to authenticated;

-- slaganje: točno p_dana dana za jednu razinu i izdanje (bez provjere admina – zove ga admin_plan_slozi)
create or replace function public.plan_slozi(p_razina text, p_izdanje text, p_dana integer default 20, p_iznova boolean default false)
 returns jsonb
 language plpgsql
 security definer
 set search_path to ''
 set statement_timeout to '60s'
as $function$
declare
  c_bereiche constant text[] := array['geografie', 'natur', 'essen', 'sport', 'kultur', 'wissenschaft', 'alltag', 'offen'];
  v_ima int;
  v_min int;
  v_d int;
  v_b text;
  v_tage int;
  v_ns int;
  v_nm int;
  v_schwer text[];
  v_red int[];
  v_mittel text[];
  v_stufe text;
  v_codes text[];
  v_basis text[];
  v_kurz boolean;
  v_muss boolean;
  v_k record;
begin
  if p_razina is null or p_izdanje is null or coalesce(p_dana, 0) not between 1 and 60 then raise exception 'admin:zeitraum'; end if;
  perform pg_advisory_xact_lock(hashtext('pakete_plan|' || p_razina || '|' || p_izdanje));

  select count(*) into v_ima from public.pakete_plan where razina = p_razina and izdanje = p_izdanje;
  if v_ima > 0 and not coalesce(p_iznova, false) then
    return jsonb_build_object('stanje', 'postoji', 'slozeno', v_ima);
  end if;
  -- plan koji je već dobio datum (KO raspored) ne slaže se iznova
  if v_ima > 0 and p_razina = 'ko' and exists (select 1 from public.zajednicki_plan z where z.izdanje = p_izdanje and z.nr is not null) then
    raise exception 'admin:plan_u_rasporedu';
  end if;

  -- zaliha: šifre razine i izdanja; područje, težina, podgrupa i kratka lista iz de-DE, inače iz prvog izvora koji šifru ima
  drop table if exists pg_temp._pp;
  create temp table _pp on commit drop as
    select distinct on (f.code) f.code, coalesce(f.bereich, g.bereich) as bereich,
           coalesce(f.meta ->> 'schwierigkeit', st.stufe, 'mittel') as stufe, f.untergruppe as basis,
           coalesce(f.kurzliste, false) as kurz, false as uzeto
      from public.katalog_fragen f
      left join public.katalog_gruppen g on g.edition = f.edition and g.kod = f.gruppe
      left join public.katalog_stufen st on st.kat_id = f.kat_id
     where f.edition = p_izdanje and f.razina = p_razina and f.aktiv and f.status = 'bereit'
     order by f.code, (f.zielgruppe = 'de-DE') desc, f.zielgruppe;
  delete from pg_temp._pp where bereich is null or not (bereich = any (c_bereiche));
  update pg_temp._pp set stufe = 'mittel' where stufe not in ('leicht', 'mittel', 'schwer');

  select min(x.n) into v_min
    from (select (select count(*) from pg_temp._pp p where p.bereich = a.b) as n from unnest(c_bereiche) a(b)) x;
  if v_min < p_dana then
    return jsonb_build_object('stanje', 'premalo', 'dana', v_min, 'slozeno', 0);
  end if;
  if v_ima > 0 then
    delete from public.pakete_plan where razina = p_razina and izdanje = p_izdanje;
  end if;

  -- višak po području ostaje nesložen: prvo kratke liste, zatim težina koje u zalihi ima previše
  delete from pg_temp._pp p
   using (select y.code, row_number() over (partition by y.bereich order by y.kurz, v.visak, random()) as rn
            from pg_temp._pp y
            join (select s.stufe, count(*) - p_dana * case s.stufe when 'schwer' then 1 when 'mittel' then 2 else 5 end as visak
                    from pg_temp._pp s group by s.stufe) v on v.stufe = y.stufe) x
   where x.code = p.code and x.rn > p_dana;

  -- redni brojevi dana nasumično: dani s kojim teškim pitanjem više ne stoje svi na početku
  v_red := array(select g from generate_series(1, p_dana) g order by random());
  for v_d in 1 .. p_dana loop
    -- koliko teških i srednjih danas: preostalo podijeljeno na preostale dane (višak se ne gomila na kraju);
    -- teška daju područja s najviše preostalih teških, srednja područja bez lakih ili s najviše srednjih
    v_tage := p_dana - v_d + 1;
    select ceil(count(*) filter (where stufe = 'schwer')::numeric / v_tage), ceil(count(*) filter (where stufe = 'mittel')::numeric / v_tage)
      into v_ns, v_nm
      from pg_temp._pp where not uzeto;
    select array_agg(y.bereich) into v_schwer
      from (select x.bereich
              from (select bereich, count(*) filter (where stufe = 'schwer') as s from pg_temp._pp where not uzeto group by bereich) x
             where x.s > 0
             order by x.s desc, random()
             limit v_ns) y;
    v_schwer := coalesce(v_schwer, '{}'::text[]);
    select array_agg(y.bereich) into v_mittel
      from (select x.bereich
              from (select bereich, count(*) filter (where stufe = 'mittel') as m, count(*) filter (where stufe = 'leicht') as l
                      from pg_temp._pp where not uzeto group by bereich) x
             where x.m > 0 and not (x.bereich = any (v_schwer))
             order by (x.l = 0) desc, x.m desc, random()
             limit v_nm) y;
    v_mittel := coalesce(v_mittel, '{}'::text[]);
    -- kratkih lista ima koliko i preostalih dana: danas jedna mora ući
    v_muss := (select count(*) from pg_temp._pp where not uzeto and kurz) >= v_tage;
    v_codes := '{}';
    v_basis := '{}';
    v_kurz := false;
    foreach v_b in array c_bereiche loop
      v_stufe := case when v_b = any (v_schwer) then 'schwer' when v_b = any (v_mittel) then 'mittel' else 'leicht' end;
      select p.code, p.basis, p.kurz into v_k
        from pg_temp._pp p
       where not p.uzeto and p.bereich = v_b
       order by case when v_kurz then p.kurz when v_muss then not p.kurz else false end,
                (p.stufe = v_stufe) desc,
                (case when v_stufe = 'mittel' then p.stufe = 'leicht' else p.stufe = 'mittel' end) desc,
                (p.basis is not null and p.basis = any (v_basis)),
                random()
       limit 1;
      v_codes := v_codes || v_k.code;
      if v_k.basis is not null then v_basis := v_basis || v_k.basis; end if;
      v_kurz := v_kurz or v_k.kurz;
      update pg_temp._pp set uzeto = true where code = v_k.code;
    end loop;
    insert into public.pakete_plan (razina, izdanje, nr, fragen) values (p_razina, p_izdanje, v_red[v_d], v_codes);
  end loop;

  return jsonb_build_object('stanje', 'slozeno', 'dana', v_min, 'slozeno', p_dana);
end;
$function$;
revoke all on function public.plan_slozi(text, text, integer, boolean) from public, anon, authenticated;

create or replace function public.admin_plan_slozi(p_razina text, p_izdanje text, p_dana integer default 20, p_iznova boolean default false)
 returns jsonb
 language plpgsql
 security definer
 set search_path to ''
 set statement_timeout to '60s'
as $function$
declare
  v jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  v := public.plan_slozi(p_razina, p_izdanje, p_dana, p_iznova);
  if v ->> 'stanje' = 'slozeno' then
    perform public.admin_protokoll_schreiben('pakete_plan', null, p_razina,
      jsonb_build_object('izdanje', p_izdanje, 'dana', p_dana, 'iznova', coalesce(p_iznova, false)));
  end if;
  return v;
end;
$function$;
revoke all on function public.admin_plan_slozi(text, text, integer, boolean) from public, anon;
grant execute on function public.admin_plan_slozi(text, text, integer, boolean) to authenticated;

commit;

-- Sprint 108-05 (Kresimir 27. 12. 2026): rute bez datuma – svaki plan ruta (karta, ili zemlja koja vozi na karti IR lige) ima svoje rute
-- numerirane 1, 2, 3 …, kao paketi. Datum ruta dobiva tek u rasporedu (rute_plan ostaje zapis „koji je dan dobio koju rutu“).
--
-- 1. rute.plan + rute.nr: kojem planu ruta pripada i njezin redni broj. Postojeće rute iz rasporeda ostaju: redni broj po prvom datumu
--    (1 … 30); karte s rutama bez rasporeda (US, CA, AU) po šifri rute. Ostale stare rute (izvan rasporeda) ostaju nenumerirane.
-- 2. rute_niz_upisati(plan, rute): nove rute generatora dobivaju sljedeće brojeve (zove Edge fahrt „rute_niz“).
-- 3. rute_slobodne(plan, n): numerirane rute koje još nemaju datum – „Složi rute“ po datumu uzima najprije njih, tek ostatak generira.
-- 4. rute_plan_tag: ruta koja dobije datum, a nema broj (ručna ruta, ruta generirana po datumu), dobiva sljedeći broj svog plana.
-- 5. admin_rute_pregled(): po planu broj numeriranih ruta, koliko ih je slobodno i ima li karta mrežu (Sadržaj › Paketi, stupac Rute).
begin;
set local lock_timeout = '3s';

alter table public.rute add column if not exists plan text, add column if not exists nr integer;
alter table public.rute drop constraint if exists rute_plan_nr_check;
alter table public.rute add constraint rute_plan_nr_check check ((plan is null) = (nr is null));
create unique index if not exists rute_plan_nr on public.rute (plan, nr) where nr is not null;
comment on column public.rute.plan is '108-05: plan ruta kojem ruta pripada (karta ili zemlja na karti IR lige); null = stara ruta izvan niza';
comment on column public.rute.nr is '108-05: redni broj rute u planu (bez datuma); datum dobiva u rute_plan';

-- postojeće rute iz rasporeda: redni broj po prvom datumu
update public.rute r set plan = x.karta, nr = x.nr
  from (select y.karta, y.ruta, row_number() over (partition by y.karta order by y.prvi, y.ruta)::int as nr
          from (select distinct on (p.ruta) p.karta, p.ruta, min(p.datum) over (partition by p.karta, p.ruta) as prvi
                  from public.rute_plan p order by p.ruta, p.datum) y) x
 where r.kod = x.ruta and r.nr is null;

-- karte s rutama, a bez rasporeda (US, CA, AU): po šifri rute; ne karte na tuđoj mreži (MT, IS, LU) ni karte domaćini
update public.rute r set plan = r.karta, nr = x.nr
  from (select u.kod, row_number() over (partition by u.karta order by u.kod)::int as nr
          from public.rute u
          join public.karte k on k.kod = u.karta
         where k.nac_karta is null
           and not exists (select 1 from public.karte g where g.nac_karta = k.kod)
           and not exists (select 1 from public.rute z where z.karta = u.karta and z.nr is not null)) x
 where r.kod = x.kod and r.nr is null;

-- 2. nove rute u niz plana (redoslijed kao u p_rute)
create or replace function public.rute_niz_upisati(p_plan text, p_rute text[])
 returns integer
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_plan text := upper(p_plan);
  v_mapa text := public.plan_mapa(p_plan);
  v_nr int;
  v_kod text;
  v_n int := 0;
begin
  perform pg_advisory_xact_lock(hashtext('rute_niz|' || v_plan));
  v_nr := coalesce((select max(r.nr) from public.rute r where r.plan = v_plan), 0);
  foreach v_kod in array coalesce(p_rute, '{}'::text[]) loop
    update public.rute r set plan = v_plan, nr = v_nr + 1 where r.kod = v_kod and r.karta = v_mapa and r.nr is null;
    if found then v_nr := v_nr + 1; v_n := v_n + 1; end if;
  end loop;
  return v_n;
end;
$function$;
revoke all on function public.rute_niz_upisati(text, text[]) from public, anon, authenticated;
grant execute on function public.rute_niz_upisati(text, text[]) to service_role;

-- 3. numerirane rute plana bez datuma, redom
create or replace function public.rute_slobodne(p_plan text, p_n integer default 400)
 returns text[]
 language sql
 stable security definer
 set search_path to ''
as $function$
  select coalesce(array_agg(x.kod order by x.nr), '{}'::text[])
    from (select r.kod, r.nr from public.rute r
           where r.plan = upper(p_plan) and r.nr is not null
             and not exists (select 1 from public.rute_plan p where p.ruta = r.kod)
           order by r.nr
           limit greatest(coalesce(p_n, 0), 0)) x;
$function$;
revoke all on function public.rute_slobodne(text, integer) from public, anon, authenticated;
grant execute on function public.rute_slobodne(text, integer) to service_role;

-- 4. ruta koja dobije datum ulazi u niz plana (ako još nema broj)
create or replace function public.rute_plan_tag(p_karta text, p_datum date, p_ruta text)
 returns text
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_karta text := upper(p_karta);
  v_o record;
begin
  if not exists (select 1 from public.rute r where r.kod = p_ruta and r.karta = public.plan_mapa(v_karta)) then return 'ruta_andere_karta'; end if;
  if exists (select 1 from public.daily_offers o join public.igre i on i.kod = o.igra
              where coalesce(i.zemlja, i.karta) = v_karta and o.game_date = p_datum
                and exists (select 1 from public.journeys j where j.daily_offer_id = o.id)) then
    return 'gesperrt';
  end if;
  insert into public.rute_plan (karta, datum, ruta) values (v_karta, p_datum, p_ruta)
  on conflict (karta, datum) do update set ruta = excluded.ruta;
  -- 108-05: redni broj u nizu plana
  if exists (select 1 from public.rute r where r.kod = p_ruta and r.nr is null) then
    perform pg_advisory_xact_lock(hashtext('rute_niz|' || v_karta));
    update public.rute r
       set plan = v_karta, nr = coalesce((select max(x.nr) from public.rute x where x.plan = v_karta), 0) + 1
     where r.kod = p_ruta and r.nr is null;
  end if;
  for v_o in
    select o.igra, o.paket from public.daily_offers o join public.igre i on i.kod = o.igra
     where coalesce(i.zemlja, i.karta) = v_karta and o.game_date = p_datum
  loop
    perform public.raspored_tag(v_o.igra, p_datum, p_ruta, v_o.paket, true);
  end loop;
  return 'ok';
end;
$function$;

-- 5. pregled po planu (76 karata, male tablice)
create or replace function public.admin_rute_pregled()
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object(
             'plan', k.kod,
             'mapa', coalesce(k.nac_karta, k.kod),
             'rute', (select count(*) from public.rute r where r.plan = k.kod and r.nr is not null),
             'slobodno', (select count(*) from public.rute r where r.plan = k.kod and r.nr is not null
                             and not exists (select 1 from public.rute_plan p where p.ruta = r.kod)),
             'mreza', exists (select 1 from public.netz_orte o where o.karta = coalesce(k.nac_karta, k.kod) and o.aktiv),
             'igra', exists (select 1 from public.igre i where upper(coalesce(i.zemlja, i.karta)) = k.kod)) order by k.kod)
      from public.karte k), '[]'::jsonb);
end;
$function$;
revoke all on function public.admin_rute_pregled() from public, anon;
grant execute on function public.admin_rute_pregled() to authenticated;

commit;

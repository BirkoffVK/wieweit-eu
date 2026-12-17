-- Sprint 95-01 (Kresimir 17. 12. 2026): ruta se slaže jednom po KARTI i DATUMU, neovisno o jeziku (plan karte `rute_plan`).
-- Dva gumba u adminu: „Obriši rute“ (admin_rute_obrisati) i „Složi rute“ (Edge fahrt `rute` s od / dana / pregazi → rute_plan_datumi,
-- rute_plan_upisati). Dan bez rute (nakon brisanja) = ruta null, status draft – igra ga ne nudi dok ne dobije rutu. Pitanja (paketi) se ne diraju.
-- Raspored (tage_erzeugen, admin_raspored_anwenden, admin_raspored_tag) uzima rutu iz plana; bez rute u planu = 'keine_ruta' (bez zalihe).
begin;

create table if not exists public.rute_plan (
  karta text not null references public.karte (kod) on update cascade on delete cascade,
  datum date not null,
  ruta  text not null references public.rute (kod) on update cascade on delete cascade,
  primary key (karta, datum)
);
alter table public.rute_plan enable row level security; -- samo preko funkcija
revoke all on public.rute_plan from anon, authenticated;
create index if not exists rute_plan_ruta on public.rute_plan (ruta);
create index if not exists daily_offers_ruta on public.daily_offers (ruta);
create index if not exists journeys_ruta on public.journeys (ruta);

-- prijenos: sadašnja ruta dana (dan s vožnjama ima prednost)
insert into public.rute_plan (karta, datum, ruta)
select distinct on (i.karta, o.game_date) i.karta, o.game_date, o.ruta
  from public.daily_offers o join public.igre i on i.kod = o.igra
 order by i.karta, o.game_date, (exists (select 1 from public.journeys j where j.daily_offer_id = o.id)) desc, o.igra
on conflict do nothing;

-- dan bez rute (nakon „Obriši rute“)
alter table public.daily_offers alter column ruta drop not null;

-- ---------- stanje za admin ----------
create or replace function public.admin_rute_stanje(p_karta text)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare
  v_karta text := upper(p_karta);
  v_heute date;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  v_heute := coalesce((select min(public.game_today(i.kod)) from public.igre i where i.karta = v_karta), public.game_today());
  return jsonb_build_object(
    'rute', (select count(*) from public.rute r where r.karta = v_karta),
    'heute', v_heute,
    'plan_od', (select min(p.datum) from public.rute_plan p where p.karta = v_karta),
    'plan_do', (select max(p.datum) from public.rute_plan p where p.karta = v_karta),
    'plan_dana', (select count(*) from public.rute_plan p where p.karta = v_karta),
    'plan_od_danas', (select count(*) from public.rute_plan p where p.karta = v_karta and p.datum >= v_heute));
end;
$$;
revoke all on function public.admin_rute_stanje(text) from public, anon;
grant execute on function public.admin_rute_stanje(text) to authenticated;

-- ---------- gumb 1: Obriši rute ----------
-- sve rute karte; ostaju samo rute dana s vožnjama. Dani bez vožnji ostaju bez rute (draft), pitanja ostaju.
create or replace function public.admin_rute_obrisati(p_karta text)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v_karta text := upper(p_karta);
  v_dana int;
  v_rute int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  update public.daily_offers o set ruta = null, status = 'draft', updated_at = now()
   where o.ruta is not null
     and o.igra in (select i.kod from public.igre i where i.karta = v_karta)
     and not exists (select 1 from public.journeys j where j.daily_offer_id = o.id);
  get diagnostics v_dana = row_count;
  delete from public.rute_plan p
   where p.karta = v_karta
     and not exists (select 1 from public.daily_offers o join public.igre i on i.kod = o.igra
                      where i.karta = v_karta and o.game_date = p.datum and o.ruta = p.ruta);
  delete from public.rute r
   where r.karta = v_karta
     and not exists (select 1 from public.daily_offers o where o.ruta = r.kod)
     and not exists (select 1 from public.journeys j where j.ruta = r.kod);
  get diagnostics v_rute = row_count;
  perform public.admin_protokoll_schreiben('rute_obrisane', null, v_karta, jsonb_build_object('rute', v_rute, 'dana', v_dana));
  return jsonb_build_object('rute', v_rute, 'dana', v_dana);
end;
$$;
revoke all on function public.admin_rute_obrisati(text) from public, anon;
grant execute on function public.admin_rute_obrisati(text) to authenticated;

-- ---------- gumb 2: Složi rute (Edge fahrt `rute`) ----------
-- datumi od p_od (p_dana dana) koji trebaju novu rutu: nikad datum s vožnjama; bez p_pregazi ni datum koji već ima rutu u planu
create or replace function public.rute_plan_datumi(p_karta text, p_od date, p_dana int, p_pregazi boolean default false)
returns date[]
language sql stable security definer set search_path = '' as $$
  select coalesce(array_agg(d::date order by d), '{}')
    from generate_series(p_od::timestamp, (p_od + greatest(least(coalesce(p_dana, 1), 400), 1) - 1)::timestamp, interval '1 day') d
   where not exists (select 1 from public.daily_offers o join public.igre i on i.kod = o.igra
                      where i.karta = upper(p_karta) and o.game_date = d::date
                        and exists (select 1 from public.journeys j where j.daily_offer_id = o.id))
     and (coalesce(p_pregazi, false)
          or not exists (select 1 from public.rute_plan p where p.karta = upper(p_karta) and p.datum = d::date));
$$;

-- jedan datum: ruta u plan karte + na dan svih igara karte (paket dana ostaje). Datum s vožnjama se ne mijenja.
create or replace function public.rute_plan_tag(p_karta text, p_datum date, p_ruta text)
returns text
language plpgsql security definer set search_path = '' as $$
declare
  v_karta text := upper(p_karta);
  v_o record;
begin
  if not exists (select 1 from public.rute r where r.kod = p_ruta and r.karta = v_karta) then return 'ruta_andere_karta'; end if;
  if exists (select 1 from public.daily_offers o join public.igre i on i.kod = o.igra
              where i.karta = v_karta and o.game_date = p_datum
                and exists (select 1 from public.journeys j where j.daily_offer_id = o.id)) then
    return 'gesperrt';
  end if;
  insert into public.rute_plan (karta, datum, ruta) values (v_karta, p_datum, p_ruta)
  on conflict (karta, datum) do update set ruta = excluded.ruta;
  for v_o in
    select o.igra, o.paket from public.daily_offers o join public.igre i on i.kod = o.igra
     where i.karta = v_karta and o.game_date = p_datum
  loop
    perform public.raspored_tag(v_o.igra, p_datum, p_ruta, v_o.paket, true);
  end loop;
  return 'ok';
end;
$$;

-- niz: p_datumi[i] dobiva p_rute[i]
create or replace function public.rute_plan_upisati(p_karta text, p_datumi date[], p_rute text[])
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v_i int;
  v_st text;
  v_erg jsonb := '{}'::jsonb;
begin
  for v_i in 1 .. least(coalesce(cardinality(p_datumi), 0), coalesce(cardinality(p_rute), 0)) loop
    v_st := public.rute_plan_tag(p_karta, p_datumi[v_i], p_rute[v_i]);
    v_erg := jsonb_set(v_erg, array[v_st], to_jsonb(coalesce((v_erg ->> v_st)::int, 0) + 1));
  end loop;
  return v_erg; -- npr. {"ok": 14}
end;
$$;
revoke all on function public.rute_plan_datumi(text, date, int, boolean), public.rute_plan_tag(text, date, text),
                       public.rute_plan_upisati(text, date[], text[]) from public, anon, authenticated;

-- ---------- raspored: ruta iz plana ----------
create or replace function public.tage_erzeugen(p_spiel text default null, p_ab date default null, p_bis date default null, p_ersetzen boolean default false)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v_igra text := coalesce(p_spiel, public.standard_spiel());
  v_karta text := (select i.karta from public.igre i where i.kod = coalesce(p_spiel, public.standard_spiel()));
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
      begin
        v_p := public.raspored_paket_fuer(v_igra, v_d, v_paket);
      exception when others then
        v_p := null;
      end;
      v_st := case when v_ruta is null then 'keine_ruta' when v_p is null then 'kein_paket'
                   else public.raspored_tag(v_igra, v_d, v_ruta, v_p, p_ersetzen) end;
      if v_ruta is not null and v_p is not null then v_paket := v_p; end if; -- paket se troši samo kad dan nastane
    end if;
    v_erg := jsonb_set(v_erg, array[v_st], to_jsonb(coalesce((v_erg ->> v_st)::int, 0) + 1));
    v_d := v_d + 1;
  end loop;
  return v_erg; -- npr. {"neu": 30, "vorhanden": 1}
end;
$$;

create or replace function public.admin_raspored_anwenden(p_igra text, p_ab date, p_tage integer, p_rute text[] default null, p_pakete text[] default null, p_ersetzen boolean default false)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v_n int;
  v_st text;
  v_ruta text;
  v_paket text;
  v_karta text := (select karta from public.igre where kod = p_igra);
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
  if coalesce(cardinality(p_pakete), 0) = 0 then
    v_erg := public.tage_erzeugen(p_igra, p_ab, p_ab + p_tage - 1, coalesce(p_ersetzen, false));
  else
    -- 95-01: ruta uvijek iz plana karte (p_rute se više ne koristi)
    select o.paket into v_paket from public.daily_offers o where o.igra = p_igra and o.game_date < p_ab order by o.game_date desc limit 1;
    for v_n in 0 .. p_tage - 1 loop
      v_ruta := (select p.ruta from public.rute_plan p where p.karta = v_karta and p.datum = p_ab + v_n);
      v_paket := case when v_zaj then public.zajednicki_paket(p_igra, p_ab + v_n)
                      else coalesce(p_pakete[1 + v_n % greatest(cardinality(p_pakete), 1)], public.raspored_naechstes_paket(p_igra, v_paket)) end;
      v_st := case when v_ruta is null then 'keine_ruta' else public.raspored_tag(p_igra, p_ab + v_n, v_ruta, v_paket, coalesce(p_ersetzen, false)) end;
      v_erg := jsonb_set(v_erg, array[v_st], to_jsonb(coalesce((v_erg ->> v_st)::int, 0) + 1));
    end loop;
  end if;
  perform public.admin_protokoll_schreiben('raspored', null, p_igra,
    jsonb_build_object('ab', p_ab, 'tage', p_tage, 'pakete', p_pakete, 'ersetzen', coalesce(p_ersetzen, false)) || v_erg);
  return v_erg;
end;
$$;

-- jedan dan: nova ruta vrijedi za datum na cijeloj karti (sve igre); paket samo za ovu igru. Dan s vožnjama se ne mijenja.
create or replace function public.admin_raspored_tag(p_igra text, p_datum date, p_ruta text default null, p_paket text default null)
returns text
language plpgsql security definer set search_path = '' as $$
declare
  v_o public.daily_offers;
  v_karta text := (select karta from public.igre where kod = p_igra);
  v_ruta text;
  v_st text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if v_karta is null then return 'keine_igra'; end if;
  select * into v_o from public.daily_offers where igra = p_igra and game_date = p_datum;
  if v_o.id is not null and exists (select 1 from public.journeys j where j.daily_offer_id = v_o.id) then
    v_st := 'gesperrt';
  else
    if p_ruta is not null then
      v_st := public.rute_plan_tag(v_karta, p_datum, p_ruta);
      if v_st = 'ok' then v_st := null; end if;
    end if;
    if v_st is null then
      v_ruta := (select p.ruta from public.rute_plan p where p.karta = v_karta and p.datum = p_datum);
      v_st := case when v_ruta is null then 'keine_ruta'
                   else public.raspored_tag(p_igra, p_datum, v_ruta, coalesce(p_paket, v_o.paket, public.raspored_naechstes_paket(p_igra)), true) end;
    end if;
  end if;
  perform public.admin_protokoll_schreiben('raspored_tag', null, p_igra,
    jsonb_build_object('datum', p_datum, 'ruta', p_ruta, 'paket', p_paket, 'status', v_st));
  return v_st;
end;
$$;

-- raspored u adminu: i dan bez rute
create or replace function public.admin_raspored(p_igra text, p_ab date default null, p_bis date default null)
returns jsonb
language sql stable security definer set search_path = '' as $$
  select case when public.is_admin() then coalesce(jsonb_agg(jsonb_build_object(
           'datum', o.game_date, 'tag', o.day_no, 'ruta', o.ruta, 'paket', o.paket, 'von', r.von, 'ziel', r.ziel, 'km', r.km, 'status', o.status,
           'fahrten', (select count(*) from public.journeys j where j.daily_offer_id = o.id and j.superseded_at is null)) order by o.game_date), '[]'::jsonb) end
    from public.daily_offers o left join public.rute r on r.kod = o.ruta
   where o.igra = p_igra and o.game_date >= coalesce(p_ab, '-infinity'::date) and o.game_date <= coalesce(p_bis, 'infinity'::date);
$$;

-- spremnost igre: rute = datumi plana od danas (prije: broj ruta karte)
do $$
declare v text;
begin
  v := pg_get_functiondef('public.admin_igra_spremnost(text)'::regprocedure);
  v := replace(v, 'select count(*) into v_rute from public.rute where karta = i.karta;',
                  'select count(*) into v_rute from public.rute_plan where karta = i.karta and datum >= public.game_today(i.kod); /* 95-01 */');
  if v not like '%95-01%' then raise exception 'admin_igra_spremnost: zamjena nije uspjela'; end if;
  execute v;
end $$;

-- kružno uzimanje rute iz zalihe više ne postoji
drop function if exists public.raspored_naechste_ruta(text, text);

commit;

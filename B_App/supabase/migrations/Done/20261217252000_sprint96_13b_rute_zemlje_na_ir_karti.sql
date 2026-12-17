-- Sprint 96-13b (Kresimir 17. 12. 2026): „treba složiti odvojene rute za iste dane da ne bude da voze isto … da se za te tri naprave
-- posebne rute na IR kartama“. Plan ruta (rute_plan.karta) nacionalne lige na karti IR lige = zemlja (MT, IS, LU); rute te zemlje su na
-- mreži IR karte (rute.karta = IR-APEN …). Igre plana: coalesce(igre.zemlja, igre.karta); mreža plana: plan_mapa (karte.nac_karta ili sama karta).

create or replace function public.plan_mapa(p_plan text)
returns text
language sql
stable
security definer
set search_path to ''
as $$
  select coalesce((select k.nac_karta from public.karte k where k.kod = upper(p_plan)), upper(p_plan));
$$;
grant execute on function public.plan_mapa(text) to authenticated, service_role;

CREATE OR REPLACE FUNCTION public.admin_rute_stanje(p_karta text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_karta text := upper(p_karta);
  v_mapa text := public.plan_mapa(p_karta);
  v_heute date;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  v_heute := coalesce((select min(public.game_today(i.kod)) from public.igre i where coalesce(i.zemlja, i.karta) = v_karta), public.game_today());
  return jsonb_build_object(
    'rute', (select count(*) from public.rute r where r.karta = v_mapa),
    'heute', v_heute,
    'plan_od', (select min(p.datum) from public.rute_plan p where p.karta = v_karta),
    'plan_do', (select max(p.datum) from public.rute_plan p where p.karta = v_karta),
    'plan_dana', (select count(*) from public.rute_plan p where p.karta = v_karta),
    'plan_od_danas', (select count(*) from public.rute_plan p where p.karta = v_karta and p.datum >= v_heute));
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_rute_obrisati(p_karta text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_karta text := upper(p_karta);
  v_mapa text := public.plan_mapa(p_karta);
  v_alt text[];
  v_dana int;
  v_rute int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  update public.daily_offers o set ruta = null, status = 'draft', updated_at = now()
   where o.ruta is not null
     and o.igra in (select i.kod from public.igre i where coalesce(i.zemlja, i.karta) = v_karta)
     and not exists (select 1 from public.journeys j where j.daily_offer_id = o.id);
  get diagnostics v_dana = row_count;
  with d as (
    delete from public.rute_plan p
     where p.karta = v_karta
       and not exists (select 1 from public.daily_offers o join public.igre i on i.kod = o.igra
                        where coalesce(i.zemlja, i.karta) = v_karta and o.game_date = p.datum and o.ruta = p.ruta)
    returning p.ruta)
  select array_agg(ruta) into v_alt from d;
  -- 96-13: plan zemlje na karti IR lige (MT na IR-APEN) briše samo svoje rute; nijedna ruta iz plana druge lige iste karte
  delete from public.rute r
   where r.karta = v_mapa
     and (v_mapa = v_karta or r.kod = any (coalesce(v_alt, '{}')))
     and not exists (select 1 from public.rute_plan p where p.ruta = r.kod)
     and not exists (select 1 from public.daily_offers o where o.ruta = r.kod)
     and not exists (select 1 from public.journeys j where j.ruta = r.kod);
  get diagnostics v_rute = row_count;
  perform public.admin_protokoll_schreiben('rute_obrisane', null, v_karta, jsonb_build_object('rute', v_rute, 'dana', v_dana));
  return jsonb_build_object('rute', v_rute, 'dana', v_dana);
end;
$function$;

CREATE OR REPLACE FUNCTION public.rute_plan_datumi(p_karta text, p_od date, p_dana integer, p_pregazi boolean DEFAULT false)
 RETURNS date[]
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select coalesce(array_agg(d::date order by d), '{}')
    from generate_series(p_od::timestamp, (p_od + greatest(least(coalesce(p_dana, 1), 400), 1) - 1)::timestamp, interval '1 day') d
   where not exists (select 1 from public.daily_offers o join public.igre i on i.kod = o.igra
                      where coalesce(i.zemlja, i.karta) = upper(p_karta) and o.game_date = d::date
                        and exists (select 1 from public.journeys j where j.daily_offer_id = o.id))
     and (coalesce(p_pregazi, false)
          or not exists (select 1 from public.rute_plan p where p.karta = upper(p_karta) and p.datum = d::date));
$function$;

CREATE OR REPLACE FUNCTION public.rute_plan_tag(p_karta text, p_datum date, p_ruta text)
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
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
  for v_o in
    select o.igra, o.paket from public.daily_offers o join public.igre i on i.kod = o.igra
     where coalesce(i.zemlja, i.karta) = v_karta and o.game_date = p_datum
  loop
    perform public.raspored_tag(v_o.igra, p_datum, p_ruta, v_o.paket, true);
  end loop;
  return 'ok';
end;
$function$;

CREATE OR REPLACE FUNCTION public.tage_erzeugen(p_spiel text DEFAULT NULL::text, p_ab date DEFAULT NULL::date, p_bis date DEFAULT NULL::date, p_ersetzen boolean DEFAULT false)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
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
$function$;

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
  v_karta text := (select coalesce(zemlja, karta) from public.igre where kod = p_igra); -- 96-13: plan ruta zemlje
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
$function$;

CREATE OR REPLACE FUNCTION public.admin_raspored_tag(p_igra text, p_datum date, p_ruta text DEFAULT NULL::text, p_paket text DEFAULT NULL::text)
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_o public.daily_offers;
  v_karta text := (select coalesce(zemlja, karta) from public.igre where kod = p_igra); -- 96-13: plan ruta zemlje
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
$function$;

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
  select count(*) into v_rute from public.rute_plan where karta = coalesce(i.zemlja, i.karta) and datum >= public.game_today(i.kod); /* 95-01 */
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

-- popis ruta plana: plan zemlje na karti IR lige pokazuje samo svoje rute (iz svog plana), inače sve rute karte
create or replace function public.admin_rute(p_karta text)
returns jsonb
language sql
stable
security definer
set search_path to ''
as $function$
  select case when public.is_admin() then coalesce(jsonb_agg(jsonb_build_object(
           'kod', r.kod, 'von', r.von, 'ziel', r.ziel, 'km', r.km, 'ueber', r.ueber, 'ids', r.ids, 'quelle', r.quelle) order by r.kod), '[]'::jsonb) end
    from public.rute r
   where r.karta = public.plan_mapa(p_karta)
     and (public.plan_mapa(p_karta) = upper(p_karta) or r.kod in (select p.ruta from public.rute_plan p where p.karta = upper(p_karta)));
$function$;

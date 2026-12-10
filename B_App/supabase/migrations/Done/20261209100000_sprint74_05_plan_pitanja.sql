-- Sprint 74-05 (9. 12. 2026, A_Doku/AC_Sprint/Sprint-74): Plan pitanja – čarobnjak u adminu (Inhalte › Plan igre).
-- Kresimir 9. 12.: „to sve mora biti pripremljeno u adminu i ja to moram moći klikati“; čarobnjak korak 1, 2, …
-- Plan = ciljna skupina + gotova izdanja (jedno ili više) + od datuma + broj dana. Od datuma se SVI postojeći budući dani te skupine slažu
-- iznova (do zadnjeg postojećeg dana ili dalje, ako je broj dana veći); danas i dan s vožnjama skupine ostaju. Trasa se ne dira.
-- Kad pitanja ponestane: novi krug istih izdanja, drugačije izmiješan. Izdanja ostaju upisana u skupini – noćno slaganje nastavlja s njima.
begin;

-- tag_erstellen: ostale skupine samo dopunjava (zamjena glavnog dana više ne miješa pitanja drugih skupina)
create or replace function public.tag_erstellen(p_spiel text, p_datum date, p_ersetzen boolean default false)
returns text
language plpgsql security definer set search_path = '' as $$
declare
  v_tr public.tag_trassen;
  v_offer bigint;
  v_neu bigint;
  v_paket text[];
  v_runde int;
  v_nr int;
  v_fragen jsonb;
  v_full jsonb;
  v_public jsonb;
  v_rules text;
  v_versuch int := 0;
  v_zg text;
  v_sp text;
  v_g record;
begin
  select zielgruppe into v_zg from public.spiele where id = p_spiel;
  if v_zg is null then return 'keine_zielgruppe'; end if;
  select sprache into v_sp from public.zielgruppen where id = v_zg;
  select * into v_tr from public.tag_trassen where spiel = p_spiel and datum = p_datum;
  if not found then return 'keine_trasse'; end if;

  select id into v_offer from public.daily_offers where country = p_spiel and game_date = p_datum;
  if v_offer is not null then
    if not p_ersetzen then return 'vorhanden'; end if;
    if exists (select 1 from public.journeys j where j.daily_offer_id = v_offer) then return 'gesperrt'; end if;
  end if;

  -- paket: Tag N = N-ti paket; nema ga → novi krug (s osvježenim težinama)
  loop
    select runde, nr, fragen into v_runde, v_nr, v_paket from public.tag_pakete
     where spiel = p_spiel and zielgruppe = v_zg order by runde, nr offset v_tr.tag - 1 limit 1;
    exit when v_paket is not null;
    v_versuch := v_versuch + 1;
    if v_versuch > 20 then raise exception 'nema paketa za Tag % (%)', v_tr.tag, p_spiel; end if;
    perform public.katalog_stufen_aktualisieren();
    perform public.pakete_erzeugen(p_spiel, v_zg);
  end loop;

  v_fragen := public.tag_fragen_bauen(v_paket, v_sp);
  if coalesce(jsonb_array_length(v_fragen), 0) <> 8 then
    raise exception 'Tag % (%): paket ima % pitanja s tekstom umjesto 8', v_tr.tag, p_spiel, coalesce(jsonb_array_length(v_fragen), 0);
  end if;

  v_full := jsonb_build_object('tag', v_tr.tag, 'format', 3, 'von', v_tr.von, 'ziel', v_tr.ziel, 'trasse', v_tr.trasse,
                               'trassen', jsonb_build_object(v_tr.von || '>' || v_tr.ziel, v_tr.trasse), 'fragen', v_fragen);
  v_public := jsonb_set(v_full, '{fragen}', public.tag_fragen_oeffentlich(v_fragen));

  select o.rules_version into v_rules from public.daily_offers o where o.country = p_spiel order by o.game_date desc limit 1;

  v_neu := public.upsert_day(jsonb_build_object(
    'country', p_spiel,
    'game_date', p_datum,
    'day_no', v_tr.tag,
    'stations', jsonb_build_array(v_tr.von, v_tr.ziel),
    'plan_version', left(md5(v_full::text), 12),
    'rules_version', coalesce(v_rules, 'db'),
    'status', 'published',
    'public_day', v_public,
    'full_day', v_full));

  perform public.tag_gruppe_speichern(v_neu, v_zg, v_runde, v_nr, v_paket, v_fragen);

  -- aktivne ostale skupine: samo ako za taj dan još nemaju pitanja (74-05)
  for v_g in select z.id from public.zielgruppen z where z.aktiv and z.id <> v_zg order by z.sortierung loop
    begin
      perform public.tag_gruppe_erstellen(p_spiel, p_datum, v_g.id, false);
    exception when others then
      raise warning 'tag_erstellen % %: skupina % – %', p_spiel, p_datum, v_g.id, sqlerrm;
    end;
  end loop;

  return case when v_offer is null then 'neu' else 'ersetzt' end;
end;
$$;

-- ---------- stanje za korak 1 i 2 ----------
-- skupine s gotovim izdanjem (i glavna skupina igre): izdanja u skupini, gotova izdanja s brojem pitanja, do kada su dani složeni,
-- razdoblja od danas (uzastopni dani s istim izdanjima, iz katalog_objave)
create or replace function public.admin_plan_stand(p_spiel text)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare
  v_heute date := public.game_today();
  v_haupt text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  select zielgruppe into v_haupt from public.spiele where id = p_spiel;
  return jsonb_build_object(
    'heute', v_heute,
    'haupt', v_haupt,
    'trassen_bis', (select max(datum) from public.tag_trassen where spiel = p_spiel),
    'tage_bis', (select max(game_date) from public.daily_offers where country = p_spiel),
    'gruppen', coalesce((
      select jsonb_agg(jsonb_build_object(
               'id', z.id, 'name', z.name, 'sprache', z.sprache, 'aktiv', z.aktiv, 'haupt', z.id = v_haupt,
               'izdanja', to_jsonb(z.izdanja),
               'fertig', coalesce((
                 select jsonb_agg(jsonb_build_object('edition', s.edition, 'name', e.name,
                          'fragen', (select count(*) from public.katalog_fragen_spiel k
                                      where k.zielgruppe = z.id and k.edition = s.edition and k.stufe in ('leicht', 'mittel', 'schwer')))
                          order by s.edition)
                   from public.katalog_izdanje_status s join public.katalog_editionen e on e.edition = s.edition
                  where s.zielgruppe = z.id and s.status = 'fertig'), '[]'::jsonb),
               'bis', (select max(o.game_date) from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
                        where o.country = p_spiel and g.zielgruppe = z.id),
               'abschnitte', coalesce((
                 with d as (
                   select k.datum, string_agg(distinct k.edition, '+' order by k.edition) as ed
                     from public.katalog_objave k
                    where k.spiel = p_spiel and k.zielgruppe = z.id and k.datum >= v_heute
                    group by k.datum
                 ), r as (
                   select datum, ed, datum - (row_number() over (partition by ed order by datum))::int as grp from d
                 )
                 select jsonb_agg(jsonb_build_object('von', x.von, 'bis', x.bis, 'izdanja', x.ed, 'tage', x.n) order by x.von)
                   from (select ed, grp, min(datum) as von, max(datum) as bis, count(*) as n from r group by ed, grp) x), '[]'::jsonb))
             order by (z.id = v_haupt) desc, z.sortierung, z.id)
        from public.zielgruppen z
       where z.id = v_haupt
          or exists (select 1 from public.katalog_izdanje_status s where s.zielgruppe = z.id and s.status = 'fertig')), '[]'::jsonb));
end;
$$;

-- ---------- izračun plana (zajednički za pregled i izvedbu) ----------
create or replace function public.plan_rechnen(p_spiel text, p_zielgruppe text, p_izdanja text[], p_ab date, p_tage int)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare
  v_heute date := public.game_today();
  v_haupt boolean;
  v_ab date;
  v_bis date;
  v_heute_bleibt boolean := false;
  v_fragen int;
  v_letzter date;
begin
  if p_ab is null or p_ab < v_heute then raise exception 'plan:ab_vergangen'; end if;
  if p_tage is null or p_tage < 1 or p_tage > 400 then raise exception 'plan:tage'; end if;
  if coalesce(cardinality(p_izdanja), 0) = 0 then raise exception 'plan:izdanja'; end if;
  if not exists (select 1 from public.zielgruppen where id = p_zielgruppe) then raise exception 'plan:skupina'; end if;
  if exists (select 1 from unnest(p_izdanja) e(ed)
              where not exists (select 1 from public.katalog_izdanje_status s
                                 where s.zielgruppe = p_zielgruppe and s.edition = e.ed and s.status = 'fertig')) then
    raise exception 'plan:nicht_fertig';
  end if;
  v_haupt := exists (select 1 from public.spiele where id = p_spiel and zielgruppe = p_zielgruppe);

  -- prvi dan ostaje ako već ima vožnji (glavna skupina: bilo koje vožnje dana; ostale: vožnje te skupine)
  v_ab := p_ab;
  if exists (select 1 from public.daily_offers o join public.journeys j on j.daily_offer_id = o.id
              where o.country = p_spiel and o.game_date = p_ab
                and (v_haupt or j.zielgruppe = p_zielgruppe)) then
    v_heute_bleibt := true;
    v_ab := p_ab + 1;
  end if;

  -- do: najmanje do zadnjeg postojećeg dana igre (ništa staro ne ostaje iza plana)
  select max(game_date) into v_letzter from public.daily_offers where country = p_spiel;
  v_bis := greatest(p_ab + p_tage - 1, coalesce(v_letzter, p_ab));

  select count(*) into v_fragen from public.katalog_fragen_spiel k
   where k.zielgruppe = p_zielgruppe and k.edition = any (p_izdanja) and k.stufe in ('leicht', 'mittel', 'schwer');

  return jsonb_build_object(
    'haupt', v_haupt,
    'ab', v_ab,
    'bis', v_bis,
    'tage', greatest(0, v_bis - v_ab + 1),
    'erster_bleibt', v_heute_bleibt,
    'ersetzt', (select count(*) from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
                 where o.country = p_spiel and g.zielgruppe = p_zielgruppe and o.game_date between v_ab and v_bis),
    'neu', (select count(*) from generate_series(v_ab, v_bis, interval '1 day') d(x)
             where not exists (select 1 from public.daily_offers o where o.country = p_spiel and o.game_date = d.x::date)),
    'ohne_trasse', (select count(*) from generate_series(v_ab, v_bis, interval '1 day') d(x)
                     where not exists (select 1 from public.tag_trassen t where t.spiel = p_spiel and t.datum = d.x::date)),
    'fragen', v_fragen,
    'tage_ohne_wdh', v_fragen / 8);
end;
$$;

create or replace function public.admin_plan_vorschau(p_spiel text, p_zielgruppe text, p_izdanja text[], p_ab date, p_tage int)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  return public.plan_rechnen(p_spiel, p_zielgruppe, p_izdanja, p_ab, p_tage);
end;
$$;

-- ---------- izvedba ----------
create or replace function public.admin_plan_anwenden(p_spiel text, p_zielgruppe text, p_izdanja text[], p_ab date, p_tage int)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v_p jsonb;
  v_ab date;
  v_bis date;
  v_start int;
  v_d date;
  v_st text;
  v_erg jsonb := '{}'::jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  v_p := public.plan_rechnen(p_spiel, p_zielgruppe, p_izdanja, p_ab, p_tage);
  v_ab := (v_p ->> 'ab')::date;
  v_bis := (v_p ->> 'bis')::date;

  -- izdanja skupine (vrijede i za noćno slaganje); skupina sudjeluje u igri
  update public.zielgruppen set izdanja = (select array_agg(distinct x order by x) from unnest(p_izdanja) x), aktiv = true
   where id = p_zielgruppe;

  if (v_p ->> 'haupt')::boolean then
    -- glavna skupina: Tag N = N-ti paket → paketi od prvog dana plana iznova, zatim dani (zamjena)
    select t.tag into v_start from public.tag_trassen t where t.spiel = p_spiel and t.datum = v_ab;
    if v_start is null then raise exception 'plan:keine_trasse'; end if;
    delete from public.tag_pakete p
     using (select runde, nr, row_number() over (order by runde, nr) as pos
              from public.tag_pakete where spiel = p_spiel and zielgruppe = p_zielgruppe) x
     where p.spiel = p_spiel and p.zielgruppe = p_zielgruppe and p.runde = x.runde and p.nr = x.nr and x.pos >= v_start;
    perform public.katalog_stufen_aktualisieren();
    perform public.pakete_erzeugen(p_spiel, p_zielgruppe);
    if v_ab <= v_bis then v_erg := public.tage_erzeugen(p_spiel, v_ab, v_bis, true); end if;
  else
    -- ostale skupine: buduća pitanja skupine van, neiskorišteni paketi iznova, zatim dan po dan
    delete from public.daily_offer_gruppe g
     using public.daily_offers o
     where o.id = g.daily_offer_id and o.country = p_spiel and g.zielgruppe = p_zielgruppe and o.game_date >= v_ab
       and not exists (select 1 from public.journeys j where j.daily_offer_id = o.id and j.zielgruppe = p_zielgruppe);
    delete from public.katalog_objave k where k.spiel = p_spiel and k.zielgruppe = p_zielgruppe and k.datum >= v_ab
       and not exists (select 1 from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
                        where o.country = p_spiel and o.game_date = k.datum and g.zielgruppe = p_zielgruppe);
    perform public.pakete_ersetzen(p_spiel, p_zielgruppe);
    v_d := v_ab;
    while v_d <= v_bis loop
      if exists (select 1 from public.daily_offers o where o.country = p_spiel and o.game_date = v_d) then
        v_st := public.tag_gruppe_erstellen(p_spiel, v_d, p_zielgruppe, false);
      else
        v_st := public.tag_erstellen(p_spiel, v_d, false); -- novi dan igre (trasa + glavna skupina + aktivne skupine)
      end if;
      v_erg := jsonb_set(v_erg, array[v_st], to_jsonb(coalesce((v_erg ->> v_st)::int, 0) + 1));
      v_d := v_d + 1;
    end loop;
  end if;

  perform public.admin_protokoll_schreiben('plan_angewendet', null, p_spiel || ' ' || p_zielgruppe,
    jsonb_build_object('izdanja', p_izdanja, 'ab', v_ab, 'bis', v_bis) || v_erg);
  return v_p || jsonb_build_object('ergebnis', v_erg);
end;
$$;

revoke all on function public.plan_rechnen(text, text, text[], date, int) from public, anon, authenticated;
revoke all on function public.tag_erstellen(text, date, boolean) from public, anon, authenticated;
revoke all on function public.admin_plan_stand(text) from public, anon;
revoke all on function public.admin_plan_vorschau(text, text, text[], date, int) from public, anon;
revoke all on function public.admin_plan_anwenden(text, text, text[], date, int) from public, anon;
grant execute on function public.admin_plan_stand(text) to authenticated;
grant execute on function public.admin_plan_vorschau(text, text, text[], date, int) to authenticated;
grant execute on function public.admin_plan_anwenden(text, text, text[], date, int) to authenticated;

commit;

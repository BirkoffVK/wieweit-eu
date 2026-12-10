-- Sprint 74-05e (9. 12. 2026, Kresimir: „čarobnjak ne uzima u obzir broj dana koji sam ja odredio … uvijek 31 dan“):
-- plan slaže TOČNO zadani broj dana od datuma (do = od + dana − 1; ako prvi dan ostaje zbog vožnji, i dalje N dana od sljedećeg).
-- Postojeći dani iza plana ostaju nepromijenjeni (pregled: „danach_bis“) – ne brišu se, jer dan glavne igre nosi trasu i pitanja ostalih skupina.
begin;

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
  v_bis := v_ab + p_tage - 1;

  -- zadnji postojeći dan skupine iza plana (ostaje nepromijenjen)
  select max(o.game_date) into v_letzter
    from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
   where o.country = p_spiel and g.zielgruppe = p_zielgruppe;

  select count(*) into v_fragen from public.katalog_fragen_spiel k
   where k.zielgruppe = p_zielgruppe and k.edition = any (p_izdanja) and k.stufe in ('leicht', 'mittel', 'schwer');

  return jsonb_build_object(
    'haupt', v_haupt,
    'ab', v_ab,
    'bis', v_bis,
    'tage', p_tage,
    'erster_bleibt', v_heute_bleibt,
    'danach_bis', case when v_letzter > v_bis then v_letzter end,
    'ersetzt', (select count(*) from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
                 where o.country = p_spiel and g.zielgruppe = p_zielgruppe and o.game_date between v_ab and v_bis),
    'neu', (select count(*) from generate_series(v_ab, v_bis, interval '1 day') d(x)
             where not exists (select 1 from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
                                where o.country = p_spiel and o.game_date = d.x::date and g.zielgruppe = p_zielgruppe)),
    'ohne_trasse', (select count(*) from generate_series(v_ab, v_bis, interval '1 day') d(x)
                     where not exists (select 1 from public.tag_trassen t where t.spiel = p_spiel and t.datum = d.x::date)),
    'fragen', v_fragen,
    'tage_ohne_wdh', v_fragen / 8);
end;
$$;

-- izvedba: ostale skupine brišu samo pitanja u razdoblju plana (od–do), ne sve buduće
create or replace function public.admin_plan_anwenden(p_spiel text, p_zielgruppe text, p_izdanja text[], p_ab date, p_tage int)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v_p jsonb;
  v_ab date;
  v_bis date;
  v_start int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  v_p := public.plan_rechnen(p_spiel, p_zielgruppe, p_izdanja, p_ab, p_tage);
  v_ab := (v_p ->> 'ab')::date;
  v_bis := (v_p ->> 'bis')::date;

  update public.zielgruppen set izdanja = (select array_agg(distinct x order by x) from unnest(p_izdanja) x), aktiv = true
   where id = p_zielgruppe;

  if (v_p ->> 'haupt')::boolean then
    -- glavna skupina: Tag N = N-ti paket → paketi od prvog dana plana iznova (dane zamjenjuje admin_plan_tage)
    select t.tag into v_start from public.tag_trassen t where t.spiel = p_spiel and t.datum = v_ab;
    if v_start is null then raise exception 'plan:keine_trasse'; end if;
    delete from public.tag_pakete p
     using (select runde, nr, row_number() over (order by runde, nr) as pos
              from public.tag_pakete where spiel = p_spiel and zielgruppe = p_zielgruppe) x
     where p.spiel = p_spiel and p.zielgruppe = p_zielgruppe and p.runde = x.runde and p.nr = x.nr and x.pos >= v_start;
    perform public.katalog_stufen_aktualisieren();
    perform public.pakete_erzeugen(p_spiel, p_zielgruppe);
  else
    delete from public.daily_offer_gruppe g
     using public.daily_offers o
     where o.id = g.daily_offer_id and o.country = p_spiel and g.zielgruppe = p_zielgruppe and o.game_date between v_ab and v_bis
       and not exists (select 1 from public.journeys j where j.daily_offer_id = o.id and j.zielgruppe = p_zielgruppe);
    delete from public.katalog_objave k where k.spiel = p_spiel and k.zielgruppe = p_zielgruppe and k.datum between v_ab and v_bis
       and not exists (select 1 from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
                        where o.country = p_spiel and o.game_date = k.datum and g.zielgruppe = p_zielgruppe);
    perform public.pakete_ersetzen(p_spiel, p_zielgruppe);
  end if;

  perform public.admin_protokoll_schreiben('plan_angewendet', null, p_spiel || ' ' || p_zielgruppe,
    jsonb_build_object('izdanja', p_izdanja, 'ab', v_ab, 'bis', v_bis));
  return v_p;
end;
$$;

commit;

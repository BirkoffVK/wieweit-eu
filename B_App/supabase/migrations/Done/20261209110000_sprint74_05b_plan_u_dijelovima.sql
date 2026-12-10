-- Sprint 74-05b (9. 12. 2026): Plan pitanja u dijelovima – admin poziv ima statement_timeout 8 s (uloga authenticated).
-- Izmjereno: težine (katalog_stufen_aktualisieren) 1,7 s, krug paketa de-DE 1,1 s, dan 0,05 s; plan 31 dan u jednom pozivu 8,2 s.
-- admin_plan_anwenden sada samo priprema (izdanja, brisanje budućeg, jedan krug paketa); dane slaže admin_plan_tage (čarobnjak ga zove po 7 dana).
begin;

create or replace function public.admin_plan_anwenden(p_spiel text, p_zielgruppe text, p_izdanja text[], p_ab date, p_tage int)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v_p jsonb;
  v_ab date;
  v_start int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  v_p := public.plan_rechnen(p_spiel, p_zielgruppe, p_izdanja, p_ab, p_tage);
  v_ab := (v_p ->> 'ab')::date;

  -- izdanja skupine (vrijede i za noćno slaganje); skupina sudjeluje u igri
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
    -- ostale skupine: buduća pitanja skupine van (osim dana s njezinim vožnjama), neiskorišteni paketi iznova
    delete from public.daily_offer_gruppe g
     using public.daily_offers o
     where o.id = g.daily_offer_id and o.country = p_spiel and g.zielgruppe = p_zielgruppe and o.game_date >= v_ab
       and not exists (select 1 from public.journeys j where j.daily_offer_id = o.id and j.zielgruppe = p_zielgruppe);
    delete from public.katalog_objave k where k.spiel = p_spiel and k.zielgruppe = p_zielgruppe and k.datum >= v_ab
       and not exists (select 1 from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
                        where o.country = p_spiel and o.game_date = k.datum and g.zielgruppe = p_zielgruppe);
    perform public.pakete_ersetzen(p_spiel, p_zielgruppe);
  end if;

  perform public.admin_protokoll_schreiben('plan_angewendet', null, p_spiel || ' ' || p_zielgruppe,
    jsonb_build_object('izdanja', p_izdanja, 'ab', v_ab, 'bis', v_p ->> 'bis'));
  return v_p;
end;
$$;

-- dani plana od–do (najviše 14 po pozivu): glavna skupina → dan iznova (zamjena); ostale → pitanja skupine (novi dan igre ako ga još nema)
create or replace function public.admin_plan_tage(p_spiel text, p_zielgruppe text, p_von date, p_bis date)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v_d date;
  v_st text;
  v_erg jsonb := '{}'::jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  if p_von is null or p_bis is null or p_bis < p_von or p_bis - p_von > 13 or p_von < public.game_today() then raise exception 'admin:zeitraum'; end if;
  if exists (select 1 from public.spiele where id = p_spiel and zielgruppe = p_zielgruppe) then
    return public.tage_erzeugen(p_spiel, p_von, p_bis, true);
  end if;
  v_d := p_von;
  while v_d <= p_bis loop
    if exists (select 1 from public.daily_offers o where o.country = p_spiel and o.game_date = v_d) then
      v_st := public.tag_gruppe_erstellen(p_spiel, v_d, p_zielgruppe, false);
    else
      v_st := public.tag_erstellen(p_spiel, v_d, false); -- novi dan igre (trasa + glavna skupina + aktivne skupine)
    end if;
    v_erg := jsonb_set(v_erg, array[v_st], to_jsonb(coalesce((v_erg ->> v_st)::int, 0) + 1));
    v_d := v_d + 1;
  end loop;
  return v_erg;
end;
$$;

revoke all on function public.admin_plan_tage(text, text, date, date) from public, anon;
grant execute on function public.admin_plan_tage(text, text, date, date) to authenticated;

commit;

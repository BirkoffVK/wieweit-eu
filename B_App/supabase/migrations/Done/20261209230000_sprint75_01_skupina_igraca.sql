-- Sprint 75-01 (9. 12. 2026, A_Doku/AC_Sprint/Sprint-75): ciljna skupina igrača za SADRŽAJ (sučelje se ne dira).
-- Izbornik „jezik pitanja“ nudi aktivne ciljne skupine (hr-HR, hr-DACH, de-DE …); profil (profiles.inhalt_sprache) prima skupinu.
-- Bez izbora: skupina iz jezika i države uređaja (hr-HR → hr-HR, hr-DE/AT/CH → hr-DACH, samo „hr“ → prva aktivna hr skupina);
-- jezik koji ne nudimo → en-GB (Kresimir 9. 12.: gost s jezikom koji ne nudimo dobiva engleski i bira jednu od ponuđenih kombinacija).
begin;

-- izbor igrača (bilo koja postojeća skupina) ima prednost; zatim jezici uređaja redom – samo aktivne skupine; inače en-GB
create or replace function public.zielgruppe_waehlen(p_wahl text, p_geraet text[])
returns text
language plpgsql stable security definer set search_path = '' as $$
declare
  v text;
  v_lang text;
  v_land text;
  v_zg text;
begin
  if p_wahl is not null and exists (select 1 from public.zielgruppen where id = p_wahl) then return p_wahl; end if;
  foreach v in array coalesce(p_geraet, '{}') loop
    v_lang := lower(split_part(replace(coalesce(v, ''), '_', '-'), '-', 1));
    v_land := upper(split_part(replace(coalesce(v, ''), '_', '-'), '-', 2));
    continue when v_lang !~ '^[a-z]{2}$';
    select id into v_zg from public.zielgruppen where aktiv and id = v_lang || '-' || v_land;
    if v_zg is not null then return v_zg; end if;
    if v_land in ('DE', 'AT', 'CH') then
      select id into v_zg from public.zielgruppen where aktiv and id = v_lang || '-DACH';
      if v_zg is not null then return v_zg; end if;
    end if;
    select id into v_zg from public.zielgruppen where aktiv and sprache = v_lang order by sortierung, id limit 1;
    if v_zg is not null then return v_zg; end if;
  end loop;
  return 'en-GB';
end;
$$;
grant execute on function public.zielgruppe_waehlen(text, text[]) to anon, authenticated;

-- profil: jezik pitanja = ciljna skupina (ili prazno = automatski); stari kodovi (hr-HR, de-DE …) su ujedno skupine
create or replace function public.inhalt_sprache_setzen(p_sprache text)
returns text
language plpgsql security definer set search_path = '' as $$
declare
  v text := nullif(btrim(coalesce(p_sprache, '')), '');
begin
  if (select auth.uid()) is null then raise exception 'profil:nicht_angemeldet'; end if;
  if v is not null and not exists (select 1 from public.zielgruppen where id = v) then raise exception 'profil:sprache_ungueltig'; end if;
  update public.profiles set inhalt_sprache = v where id = (select auth.uid());
  return v;
end;
$$;

-- igra: pitanja dana TOČNO te skupine (glavna skupina igre → prazno, njena pitanja su u public_day)
create or replace function public.tage_gruppe_zg(p_spiel text, p_zielgruppe text)
returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_agg(jsonb_build_object('tag', o.day_no, 'zielgruppe', g.zielgruppe, 'fragen', g.fragen) order by o.day_no), '[]'::jsonb)
    from public.daily_offers o
    join public.daily_offer_gruppe g on g.daily_offer_id = o.id and g.zielgruppe = p_zielgruppe
    join public.spiele s on s.id = o.country
   where o.country = p_spiel and o.status <> 'draft' and o.game_date <= public.game_today()
     and g.zielgruppe is distinct from s.zielgruppe;
$$;
revoke all on function public.tage_gruppe_zg(text, text) from public;
grant execute on function public.tage_gruppe_zg(text, text) to anon, authenticated;

commit;

-- Sprint 78-06 (Č6 Raspored+, B6, 10. 12. 2026): brisanje BUDUĆIH dana rasporeda bez vožnji (od datuma, najranije sutra u zoni karte).
-- Dani s vožnjama, današnji i prošli dani se nikad ne diraju. Stare admin_tage_erzeugen / admin_tage_loeschen (nekorištene od 77; brisanje je
-- brisalo i vožnje) → B_App/_arhiva/kod_2026-12-10/sql/admin_tage_erzeugen_loeschen.sql.
begin;

create or replace function public.admin_raspored_loeschen(p_igra text, p_ab date)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v_od date;
  v_weg int;
  v_fahrten int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.igre where kod = p_igra) then raise exception 'igra:nicht_gefunden'; end if;
  if p_ab is null then raise exception 'admin:zeitraum'; end if;
  v_od := greatest(p_ab, public.game_today(p_igra) + 1);
  select count(*) into v_fahrten from public.daily_offers o
   where o.igra = p_igra and o.game_date >= v_od and exists (select 1 from public.journeys j where j.daily_offer_id = o.id);
  with weg as (
    delete from public.daily_offers o
     where o.igra = p_igra and o.game_date >= v_od and not exists (select 1 from public.journeys j where j.daily_offer_id = o.id)
    returning o.id)
  select count(*) into v_weg from weg;
  perform public.admin_protokoll_schreiben('raspored_geloescht', null, p_igra, jsonb_build_object('ab', v_od, 'tage', v_weg, 'mit_fahrten', v_fahrten));
  return jsonb_build_object('ab', v_od, 'geloescht', v_weg, 'mit_fahrten', v_fahrten);
end;
$$;
revoke all on function public.admin_raspored_loeschen(text, date) from public, anon;
grant execute on function public.admin_raspored_loeschen(text, date) to authenticated;

drop function if exists public.admin_tage_loeschen(text, date, date, text);
drop function if exists public.admin_tage_erzeugen(text, date, date, boolean);

commit;

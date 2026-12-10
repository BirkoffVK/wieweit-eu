-- 78-06: arhivirano (nekorišteno od 77; brisanje je brisalo i vožnje) – zamjena: admin_raspored_loeschen
CREATE OR REPLACE FUNCTION public.admin_tage_loeschen(p_spiel text, p_ab date, p_bis date, p_bestaetigung text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_fahrten int;
  v_tage int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  if p_ab is null or p_bis is null or p_bis < p_ab or p_bis - p_ab > 400 then raise exception 'admin:zeitraum'; end if;
  if btrim(coalesce(p_bestaetigung, '')) <> p_ab::text then raise exception 'admin:bestaetigung_datum'; end if;

  -- vožnje (odgovori, događaji, prijave i oznake idu s njima – on delete cascade), zatim dani (statistike dana idu s njima)
  with weg as (
    delete from public.journeys j using public.daily_offers o
     where j.daily_offer_id = o.id and o.igra = p_spiel and o.game_date between p_ab and p_bis
    returning j.id)
  select count(*) into v_fahrten from weg;
  with weg as (
    delete from public.daily_offers o where o.igra = p_spiel and o.game_date between p_ab and p_bis returning o.id)
  select count(*) into v_tage from weg;

  perform public.admin_protokoll_schreiben('tage_geloescht', null, p_spiel,
    jsonb_build_object('ab', p_ab, 'bis', p_bis, 'tage', v_tage, 'fahrten', v_fahrten));
  return jsonb_build_object('tage', v_tage, 'fahrten', v_fahrten);
end;
$function$
;

CREATE OR REPLACE FUNCTION public.admin_tage_erzeugen(p_spiel text, p_ab date, p_bis date, p_ersetzen boolean DEFAULT false)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_erg jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  if p_ab is null or p_bis is null or p_bis < p_ab or p_bis - p_ab > 400 then raise exception 'admin:zeitraum'; end if;
  v_erg := public.tage_erzeugen(p_spiel, p_ab, p_bis, coalesce(p_ersetzen, false));
  perform public.admin_protokoll_schreiben('tage_erzeugt', null, p_spiel,
    jsonb_build_object('ab', p_ab, 'bis', p_bis, 'ersetzen', coalesce(p_ersetzen, false)) || v_erg);
  return v_erg;
end;
$function$
;

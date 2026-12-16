-- 87-14d (15. 12. 2026): igra kontinenta – javni dan nosi tekst pitanja na svim jezicima igre („l“: frage, grenzen; bez odgovora),
-- jer igra pitanje prikazuje iz javnog dana (web/lib/server.ts tageLaden). Odgovore na jeziku igrača gradi Edge (tag_fragen_izvor).
begin;

create or replace function public.tag_fragen_tekstovi(p_fragen jsonb, p_igra text)
 returns jsonb
 language sql
 stable security definer
 set search_path to ''
as $function$
  select coalesce(jsonb_agg(e || coalesce((
           select jsonb_build_object('l', jsonb_object_agg(m.key, jsonb_build_object('frage', t.frage, 'grenzen', coalesce(t.grenzen, ''))))
             from public.katalog_fragen fb
             cross join lateral jsonb_each(public.igra_izvori_jezika(p_igra)) m
             join public.katalog_fragen_text t on t.zielgruppe = m.value ->> 'quelle' and t.edition = m.value ->> 'izdanje'
                                              and t.code = fb.code and t.sprache = m.key and coalesce(btrim(t.frage), '') <> ''
            where fb.kat_id = e ->> 'id' and m.key <> (select jezik from public.igre where kod = p_igra)
           having count(*) > 0), '{}'::jsonb) order by i), '[]'::jsonb)
    from jsonb_array_elements(p_fragen) with ordinality x(e, i);
$function$;
revoke all on function public.tag_fragen_tekstovi(jsonb, text) from public, anon, authenticated;


CREATE OR REPLACE FUNCTION public.raspored_tag(p_igra text, p_datum date, p_ruta text, p_paket text, p_ersetzen boolean DEFAULT false)
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_i public.igre;
  v_r public.rute;
  v_p public.pakete;
  v_offer bigint;
  v_prvi date;
  v_tag int;
  v_trasse jsonb;
  v_fragen jsonb;
  v_full jsonb;
  v_public jsonb;
  v_rules text;
begin
  select * into v_i from public.igre where kod = p_igra;
  if not found then return 'keine_igra'; end if;
  select * into v_r from public.rute where kod = p_ruta;
  if not found then return 'keine_ruta'; end if;
  if v_r.karta <> v_i.karta then return 'ruta_andere_karta'; end if;
  select * into v_p from public.pakete where kod = p_paket;
  if not found then return 'kein_paket'; end if;
  if v_p.jezik <> v_i.jezik then return 'paket_anderer_jezik'; end if;

  select id into v_offer from public.daily_offers where igra = p_igra and game_date = p_datum;
  if v_offer is not null then
    if not p_ersetzen then return 'vorhanden'; end if;
    if exists (select 1 from public.journeys j where j.daily_offer_id = v_offer) then return 'gesperrt'; end if;
  end if;

  -- 87-14d: igra kontinenta bez „l“ ostalih jezika – Edge gradi jezik igrača iz njegova izvora (tag_fragen_izvor)
  v_fragen := public.tag_fragen_bauen(v_p.fragen, v_i.jezik,
                                      case when v_i.karta like 'KO-%' then '{}'::text[] else (public.igra_jezici(p_igra))[2:] end) /* 81-02 */;
  if coalesce(jsonb_array_length(v_fragen), 0) <> cardinality(v_p.fragen) then /* 87-08: 6 ili 8 */
    raise exception 'paket % (%): % pitanja s tekstom umjesto %', p_paket, v_i.jezik, coalesce(jsonb_array_length(v_fragen), 0), cardinality(v_p.fragen);
  end if;

  -- 87-14d: kontinent – tekst pitanja na svim jezicima igre (javni dan)
  if v_i.karta like 'KO-%' then v_fragen := public.tag_fragen_tekstovi(v_fragen, p_igra); end if;

  select least(min(game_date), p_datum) into v_prvi from public.daily_offers where igra = p_igra;
  v_tag := v_i.prvi_dan_nr + (p_datum - coalesce(v_prvi, p_datum));
  v_trasse := jsonb_build_object('ueber', to_jsonb(v_r.ueber), 'km', v_r.km, 'ids', to_jsonb(v_r.ids));
  v_full := jsonb_build_object('tag', v_tag, 'format', 3, 'igra', p_igra, 'ruta', v_r.kod, 'paket', v_p.kod,
                               'von', v_r.von, 'ziel', v_r.ziel, 'trasse', v_trasse,
                               'trassen', jsonb_build_object(v_r.von || '>' || v_r.ziel, v_trasse), 'fragen', v_fragen, 'jezici', to_jsonb(public.igra_jezici(p_igra)));
  v_public := jsonb_set(v_full, '{fragen}', public.tag_fragen_oeffentlich(v_fragen));

  select o.rules_version into v_rules from public.daily_offers o where o.igra = p_igra order by o.game_date desc limit 1;

  perform public.upsert_day(jsonb_build_object(
    'igra', p_igra,
    'game_date', p_datum,
    'day_no', -(p_datum - date '2000-01-01') - 1, -- privremeno; raspored_brojevi upisuje pravi broj
    'stations', jsonb_build_array(v_r.von, v_r.ziel),
    'ruta', v_r.kod,
    'paket', v_p.kod,
    'plan_version', left(md5(v_full::text), 12),
    'rules_version', coalesce(v_rules, 'db'),
    'status', 'published',
    'public_day', v_public,
    'full_day', v_full,
    'force', p_ersetzen));
  perform public.raspored_brojevi(p_igra);
  return case when v_offer is null then 'neu' else 'ersetzt' end;
end;
$function$;

commit;

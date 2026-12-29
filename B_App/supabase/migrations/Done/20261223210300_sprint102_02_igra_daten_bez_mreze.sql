-- Sprint 102-02 (Kresimir 23. 12. 2026: igra ne učitava kolodvore i veze koji ne sudjeluju u današnjoj vožnji).
-- IZVESTI TEK NAKON OBJAVE novog koda igre (web build + Worker): stara igra bez koordinata kolodvora ne radi.
-- Paket igre (igra_daten) više nema koordinata kolodvora ni veza – samo id, naziv, vrsta; vožnja ide po koridoru rute (102-01).
-- Na kraju nova verzija područja „karte“, da Worker i preglednici ne drže stari paket.
begin;

CREATE OR REPLACE FUNCTION public.igra_daten(p_igra text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select jsonb_build_object(
    'generiert', g.objavljeno,
    'spiel', (select x from jsonb_array_elements(public.igre_liste()) x where x ->> 'id' = i.kod),
    'spiele', public.igre_liste(),
    'domain', i.domain,
    'katalog_gruppen', coalesce((select jsonb_object_agg(kg.kod, kg.bereich) from public.katalog_gruppen kg
                                  where kg.ober is null and kg.edition = (select max(e.edition) from public.katalog_editionen e where e.status = 'aktiv')), '{}'::jsonb),
    'regeln', '{"seltenheit_min_fahrten": 50, "seltenheit_k": 100, "fragen_pro_tag": 8}'::jsonb || coalesce((select r.regeln from public.spiel_regeln r where r.spiel = i.kod), '{}'::jsonb),
    -- Sprint 102-02: bez koordinata i veza – samo nazivi (profil, statistika, nazivi osvojenih polja); vožnja ide po koridoru rute (tage_koridori)
    'netz', jsonb_build_object('orte', coalesce((select jsonb_agg(jsonb_build_object('id', o -> 'id', 'name', o -> 'name', 'typ', o -> 'typ') order by n)
                                         from jsonb_array_elements(g.netz -> 'orte') with ordinality t(o, n)), '[]'::jsonb),
                           'kanten', '[]'::jsonb),
    'felder', g.felder,
    'deutschland_km2', g.flaeche_km2,
    'klein', g.klein,
    'texte', coalesce((select jsonb_object_agg(x.ort, jsonb_build_object('gruss', x.gruss, 'text', x.text))
                         from public.netz_texte x join public.netz_orte o on o.karta = x.karta and o.id = x.ort and o.aktiv
                        where x.karta = k.kod and x.sprache = k.jezik and (x.gruss <> '' or x.text <> '')), '{}'::jsonb),
    'tage', '[]'::jsonb)
  from public.igre i
  join public.karte k on k.kod = i.karta
  join public.karta_geometrie g on g.karta = k.kod
  where i.kod = p_igra and i.aktiv;
$function$;

update public.inhalt_verzija set verzija = verzija + 1, geaendert = now() where bereich = 'karte';

commit;

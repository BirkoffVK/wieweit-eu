-- Sprint 78-00h1 (10. 12. 2026): podaci igre iz baze – isti oblik kao dosadašnje datoteke builda (public/daten/<igra>.json, karte_<igra>.json,
-- orte/<igra>_<jezik>.json). Worker ih poslužuje (/daten/igra/…, /daten/karta/…, /daten/orte/…, /daten/igre.json) pod ključem verzije;
-- igra ih učitava (78-00h2) – promjena igre, pravila, mreže ili tekstova kolodvora u adminu vidljiva bez builda.
begin;

-- popis aktivnih igara (izbor igre u igri) – isti oblik kao dosadašnji SPIELE_LISTE iz builda
create or replace function public.igre_liste()
returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object(
           'id', i.kod, 'name', i.naziv, 'kurz', coalesce(i.kurz, i.naziv), 'art', 'haupt', 'pfad', '/' || lower(k.kod) || '/', 'einstieg', i.einstieg,
           'start', '', 'sprache', coalesce(j.ui_sprache, i.jezik), 'zeitzone', k.zeitzone, 'land', k.kod,
           'karta', k.kod, 'jezik', i.jezik, 'prvi_dan_nr', i.prvi_dan_nr, 'quelle', i.quellen -> 0 ->> 'quelle'))
         order by i.reihenfolge, i.nr), '[]'::jsonb)
    from public.igre i join public.karte k on k.kod = i.karta join public.jezici j on j.kod = i.jezik
   where i.aktiv and k.aktiv;
$$;

-- jedna igra: postavke, popis igara, grupe kataloga, pravila, objavljena mreža karte, polja, manja mjesta, tekstovi kolodvora (izvorni jezik karte)
create or replace function public.igra_daten(p_igra text)
returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object(
    'generiert', g.objavljeno,
    'spiel', (select x from jsonb_array_elements(public.igre_liste()) x where x ->> 'id' = i.kod),
    'spiele', public.igre_liste(),
    'domain', i.domain,
    'katalog_gruppen', coalesce((select jsonb_object_agg(kg.kod, kg.bereich) from public.katalog_gruppen kg
                                  where kg.ober is null and kg.edition = (select max(e.edition) from public.katalog_editionen e where e.status = 'aktiv')), '{}'::jsonb),
    'regeln', '{"seltenheit_min_fahrten": 50, "seltenheit_k": 100, "fragen_pro_tag": 8}'::jsonb || coalesce((select r.regeln from public.spiel_regeln r where r.spiel = i.kod), '{}'::jsonb),
    'netz', g.netz,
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
$$;

-- obris karte (prikaz u igri i na stranicama Workera)
create or replace function public.karta_obris(p_karta text)
returns jsonb
language sql stable security definer set search_path = '' as $$
  select k.obris from public.karte k where k.kod = upper(p_karta) and k.aktiv;
$$;

-- nazivi kolodvora (egzonimi) i rečenice na jeziku sučelja – { "<kolodvor>": { n?, t? } } (dosad public/daten/orte/<igra>_<jezik>.json)
create or replace function public.orte_sprache(p_igra text, p_jezik text)
returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_object_agg(x.ort, jsonb_strip_nulls(jsonb_build_object('n', x.name, 't', nullif(x.text, '')))), '{}'::jsonb)
    from public.igre i
    join public.netz_texte x on x.karta = i.karta and x.sprache = lower(left(p_jezik, 2))
    join public.netz_orte o on o.karta = x.karta and o.id = x.ort and o.aktiv
   where i.kod = p_igra and (x.name is not null or x.text <> '');
$$;

grant execute on function public.igre_liste(), public.igra_daten(text), public.karta_obris(text), public.orte_sprache(text, text) to anon, authenticated;

commit;

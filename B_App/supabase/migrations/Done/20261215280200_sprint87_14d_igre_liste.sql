-- 87-14d (15. 12. 2026): igra kontinenta – putanja /ko-eu/ (bez -zaj; kontinent je uvijek zajednički) i laender (zemlje kontinenta, kao IR).
-- Izlaz za postojeće igre isti (nema igre na karti KO-).
begin;

CREATE OR REPLACE FUNCTION public.igre_liste()
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object(
           'id', i.kod, 'name', i.naziv, 'kurz', coalesce(i.kurz, i.naziv), 'art', 'haupt',
           'pfad', '/' || lower(k.kod) || case when i.razina = 'zajednicko' and k.kod not like 'KO-%' then '-zaj' else '' end || '/', 'einstieg', i.einstieg,
           'start', '', 'sprache', coalesce(j.ui_sprache, i.jezik), 'zeitzone', k.zeitzone, 'land', k.kod,
           'karta', k.kod, 'jezik', i.jezik, 'prvi_dan_nr', i.prvi_dan_nr, 'quelle', i.quellen -> 0 ->> 'quelle', 'razina', i.razina, 'znak', i.znak,
           'laender', case when i.razina = 'ir' or k.kod like 'KO-%' then to_jsonb(public.karta_laender(k.kod)) end,
           'sprachen', (select jsonb_agg(coalesce(js.ui_sprache, u.x) order by u.n)
                          from unnest(public.igra_jezici(i.kod)) with ordinality u(x, n)
                          left join public.jezici js on js.kod = u.x)))
         order by i.reihenfolge, i.nr), '[]'::jsonb)
    from public.igre i join public.karte k on k.kod = i.karta join public.jezici j on j.kod = i.jezik
   where i.aktiv and k.aktiv;
$function$;

commit;

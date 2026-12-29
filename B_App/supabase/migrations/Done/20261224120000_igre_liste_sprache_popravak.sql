-- 24. 12. 2026 (Kresimir: Hrvatska na „Danas“ i u zaglavlju s njemačkom zastavom): u 20261223240100 je komentar „-- …“ stajao usred
-- retka, pa su 'sprache', 'zeitzone' i 'land' ispali iz igre_liste. Igra je tada uzimala zamjenu flagge() = de-DE (zastava) i bez zone
-- karte. Ista funkcija, komentar u vlastitom retku. Nova verzija „igre“, da Worker i preglednici uzmu ispravan popis.
begin;

CREATE OR REPLACE FUNCTION public.igre_liste()
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object(
           'id', i.kod, 'name', i.naziv, 'kurz', coalesce(i.kurz, i.naziv), 'art', 'haupt',
           'pfad', '/' || lower(coalesce(i.zemlja, k.kod)) || case when i.razina = 'ko' and k.kod not like 'KO-%' then '-zaj' else '' end || '/', 'einstieg', i.einstieg,
           -- 23. 12. 2026: start = prvi dan rasporeda (prije prazno)
           'start', coalesce((select min(od.game_date)::text from public.daily_offers od where od.igra = i.kod), ''),
           'sprache', coalesce(j.ui_sprache, i.jezik), 'zeitzone', k.zeitzone, 'land', coalesce(i.zemlja, k.kod),
           'karta', k.kod, 'jezik', i.jezik, 'prvi_dan_nr', i.prvi_dan_nr, 'quelle', i.quellen -> 0 ->> 'quelle', 'razina', i.razina, 'znak', i.znak,
           'laender', case when i.razina = 'ir' or k.kod like 'KO-%' then to_jsonb(public.karta_laender(k.kod)) end,
           'sprachen', (select jsonb_agg(coalesce(js.ui_sprache, u.x) order by u.n)
                          from unnest(public.igra_jezici(i.kod)) with ordinality u(x, n)
                          left join public.jezici js on js.kod = u.x)))
         order by i.reihenfolge, i.nr), '[]'::jsonb)
    from public.igre i join public.karte k on k.kod = i.karta join public.jezici j on j.kod = i.jezik
   where i.aktiv and k.aktiv;
$function$;

update public.inhalt_verzija set verzija = verzija + 1, geaendert = now() where bereich = 'igre';

commit;

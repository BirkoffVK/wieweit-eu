-- Sprint 84-01 (12. 12. 2026, A_Doku/AC_Sprint/Done/Sprint-84/84_Sprint_Izbor_zemlje_i_jezika.md): jezik sučelja slijedi zemlju (igru).
-- Popis igara (Worker /daten/igre.json) dobiva `sprachen` = jezici sučelja igre (jezici.ui_sprache svih jezika sadržaja, redom igra_jezici):
-- igra s jednim jezikom → jedan (de-DE), Švicarska → de-CH, fr-CH, it-CH. Igra dopušta samo te jezike sučelja; izbor jezika samo kad ih je više.
create or replace function public.igre_liste()
returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object(
           'id', i.kod, 'name', i.naziv, 'kurz', coalesce(i.kurz, i.naziv), 'art', 'haupt', 'pfad', '/' || lower(k.kod) || '/', 'einstieg', i.einstieg,
           'start', '', 'sprache', coalesce(j.ui_sprache, i.jezik), 'zeitzone', k.zeitzone, 'land', k.kod,
           'karta', k.kod, 'jezik', i.jezik, 'prvi_dan_nr', i.prvi_dan_nr, 'quelle', i.quellen -> 0 ->> 'quelle',
           'sprachen', (select jsonb_agg(coalesce(js.ui_sprache, u.x) order by u.n)
                          from unnest(public.igra_jezici(i.kod)) with ordinality u(x, n)
                          left join public.jezici js on js.kod = u.x)))
         order by i.reihenfolge, i.nr), '[]'::jsonb)
    from public.igre i join public.karte k on k.kod = i.karta join public.jezici j on j.kod = i.jezik
   where i.aktiv and k.aktiv;
$$;

-- osvježi predmemoriju Workera i kopiju igre (novo polje u igre.json)
update public.inhalt_verzija set verzija = verzija + 1, geaendert = now() where bereich = 'igre';

select jsonb_path_query_array(public.igre_liste(), '$[*] ? (@.sprachen.size() > 1)') as vise_jezika;

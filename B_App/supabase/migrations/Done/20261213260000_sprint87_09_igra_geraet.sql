-- 87-09: prva igra novog uređaja je uvijek nacionalna (zajednička i Interrail dolaze kao druge dvije kartice – standardSpiele u igri).
do $$
declare v text; n text;
begin
  v := pg_get_functiondef('public.igra_fuer_geraet(text[])'::regprocedure);
  n := replace(v, 'order by (i.karta = v_land) desc, (i.jezik = v_jezik) desc, i.reihenfolge, i.nr limit 1;',
                  'order by (i.karta = v_land) desc, (coalesce(i.razina, ''nac'') = ''nac'') desc, (i.jezik = v_jezik) desc, i.reihenfolge, i.nr limit 1;');
  n := replace(n, 'where i.aktiv and k.aktiv and i.jezik = ''en'' order by i.reihenfolge, i.nr limit 1;',
                  'where i.aktiv and k.aktiv and i.jezik = ''en'' order by (coalesce(i.razina, ''nac'') = ''nac'') desc, i.reihenfolge, i.nr limit 1;');
  if n = v or n !~ 'razina, ''nac''\) = ''nac''\) desc, \(i.jezik' then raise exception '87-09: igra_fuer_geraet nije promijenjen'; end if;
  execute n;
end $$;

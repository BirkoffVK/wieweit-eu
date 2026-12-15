-- 87-09 (R8, Kresimir 13. 12. 2026: 6 pitanja na svim razinama, nacionalno odmah): paketi s brojem pitanja iz pravila (regeln.fragen_pro_tag, admin › Regeln).
-- < 8: 1 teško + 1 srednje + ostala područja lako (nasumično, različita područja) – kao zajednička vožnja; 8: kao prije (svako područje, 5 + 2 + 1).
-- Neiskorišteni paket s drugim brojem pitanja od pravila = neispravan (Pokretanje igre › 7 ga briše, zatim novi paketi).
do $$
declare v text; n text;
begin
  v := pg_get_functiondef('public.pakete_erzeugen_jezik(text, text, text, double precision)'::regprocedure);
  n := replace(v, E'  v_kurz boolean;\nbegin', E'  v_kurz boolean;\n  v_n int := least(8, greatest(4, coalesce((select (r.regeln ->> ''fragen_pro_tag'')::int from public.regeln r limit 1), 8)));\n  v_auswahl text[];\nbegin');
  n := replace(n, E'      continue when coalesce(cardinality(v_mittel), 0) < 2;\n',
                  E'      continue when coalesce(cardinality(v_mittel), 0) < 2;\n'
               || E'      -- 87-09 (R8): manje od 8 pitanja – 1 teško, 1 srednje, ostala područja lako (nasumično)\n'
               || E'      if v_n < 8 then\n'
               || E'        v_mittel := v_mittel[1:1];\n'
               || E'        v_auswahl := array[v_schwer, v_mittel[1]] || coalesce((select array_agg(x.b) from (select b from unnest(c_bereiche) b\n'
               || E'                       where b <> v_schwer and b <> v_mittel[1] order by random() limit v_n - 2) x), ''{}'');\n'
               || E'      else\n'
               || E'        v_auswahl := c_bereiche;\n'
               || E'      end if;\n');
  n := replace(n, '      foreach v_b in array c_bereiche loop', '      foreach v_b in array v_auswahl loop');
  if n = v or n !~ 'v_auswahl := c_bereiche' or n !~ 'foreach v_b in array v_auswahl' or n !~ 'v_n int :=' then
    raise exception '87-09: pakete_erzeugen_jezik nije promijenjen';
  end if;
  execute n;

  v := pg_get_functiondef('public.admin_pakete_neispravni(text)'::regprocedure);
  n := replace(v, '     where x.fehlt > 0), ''[]''::jsonb);',
                  '     where x.fehlt > 0 or x.anzahl <> v_n), ''[]''::jsonb);');
  n := replace(n, '''tage'', x.tage) order by x.kod)', '''tage'', x.tage, ''anzahl'', x.anzahl) order by x.kod)');
  n := replace(n, E'      from (select p.kod,\n', E'      from (select p.kod, cardinality(p.fragen) as anzahl,\n');
  n := replace(n, E'  v_i public.igre;\nbegin', E'  v_i public.igre;\n  v_n int := least(8, greatest(4, coalesce((select (r.regeln ->> ''fragen_pro_tag'')::int from public.regeln r limit 1), 8)));\nbegin');
  if n = v or n !~ 'x.anzahl <> v_n' or n !~ 'cardinality\(p.fragen\) as anzahl' then
    raise exception '87-09: admin_pakete_neispravni nije promijenjen';
  end if;
  execute n;
end $$;

-- zajednička igra (runde 0, paket iz plana) nije u krugu paketa – njezini paketi nisu „neispravni“ zbog broja
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.start_pk_neisp', 'de-DE', 'admin', to_jsonb('⚠️ {n} Pakete passen nicht mehr: Fragen gibt es nicht mehr, kein Text auf {jezik} oder nicht so viele Fragen wie in den Regeln – mit ihnen bricht der Spielplan ab bzw. der Tag hat die falsche Zahl.'::text), 'quelle'),
('admin.start_pk_neisp', 'en-GB', 'admin', to_jsonb('⚠️ {n} packages no longer fit: questions no longer exist, no text in {jezik}, or not as many questions as in the rules – the schedule stops or the day has the wrong number.'::text), 'import'),
('admin.start_pk_neisp', 'hr-HR', 'admin', to_jsonb('⚠️ {n} paketa više ne odgovara: pitanja više nema, nema teksta na {jezik} ili nemaju onoliko pitanja koliko kažu pravila – raspored na njima staje ili dan ima krivi broj pitanja.'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

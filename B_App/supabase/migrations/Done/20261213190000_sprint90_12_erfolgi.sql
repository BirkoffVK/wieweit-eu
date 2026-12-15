-- Sprint 90-12: Erfolgi i mnogo igara.
-- „Großer Tag“: prije „sve aktivne igre isti dan“ – s mnogo igara (IR, zajednička, varijante) nedostižno. Novo: sve MOJE vožnje dana
-- (igre iz meine_spiele(user), najmanje 2); u fortschritt_fahrt broji se samo vožnja u jednoj od mojih igara. Osvojeno ostaje.
-- „Regio-Reisender“ (Regio lige ukinute u Sprintu 60): nitko ga nije osvojio → aktiv = false.
do $$
declare v text; n text;
begin
  v := pg_get_functiondef('public.fortschritt_fahrt(uuid)'::regprocedure);
  n := replace(v, 'v_ligen integer; v_n integer;', 'v_ligen integer; v_n integer; v_meine text[];');
  n := replace(n, 'v_ligen := greatest((select count(*) from public.igre where aktiv)::int, 2);  -- 77-06c: aktivne igre',
                  'v_meine := public.meine_spiele(u);  -- 90-12: sve MOJE vožnje dana (najmanje 2 igre)
  v_ligen := coalesce(cardinality(v_meine), 0);');
  n := replace(n, 'where o2.game_date = o.game_date and not coalesce((q.hin_result->>''radar'')::boolean, false);',
                  'where o2.game_date = o.game_date and o2.igra = any (v_meine) and not coalesce((q.hin_result->>''radar'')::boolean, false);');
  n := replace(n, '''grosser_tag'', case when not v_radar and v_n = v_ligen then 1 end',
                  '''grosser_tag'', case when not v_radar and v_ligen >= 2 and o.igra = any (v_meine) and v_n = v_ligen then 1 end');
  if n = v or n !~ 'v_meine := public.meine_spiele' or n !~ 'o2.igra = any \(v_meine\)' or n !~ 'o.igra = any \(v_meine\)' then
    raise exception '90-12: fortschritt_fahrt nije promijenjen';
  end if;
  execute n;

  v := pg_get_functiondef('public.fortschritt_berechnen(uuid)'::regprocedure);
  n := replace(v, E'  v_ligen integer;\n  v_gmin integer;', E'  v_ligen integer;\n  v_meine text[];\n  v_gmin integer;');
  n := replace(n, 'v_ligen := greatest((select count(*) from public.igre where aktiv)::int, 2);  -- 77-06c: aktivne igre',
                  'v_meine := public.meine_spiele(p_user);  -- 90-12: sve MOJE vožnje dana (najmanje 2 igre)
  v_ligen := coalesce(cardinality(v_meine), 0);');
  n := replace(n, 'having count(distinct spiel) >= v_ligen) z)',
                  'having v_ligen >= 2 and count(distinct spiel) filter (where spiel = any (v_meine)) >= v_ligen) z)');
  if n = v or n !~ 'v_meine := public.meine_spiele' or n !~ 'filter \(where spiel = any \(v_meine\)\)' then
    raise exception '90-12: fortschritt_berechnen nije promijenjen';
  end if;
  execute n;
end $$;

-- tekst (osnova de u erfolg_familien, prijevodi u erfolg_texte; ostali jezici kroz Übersetzung)
update public.erfolg_familien set text = 'An einem Tag alle deine Spiele gefahren.', geaendert = now() where id = 'grosser_tag';
update public.erfolg_texte set text = 'Drove all your games in one day.' where familie = 'grosser_tag' and sprache = 'en-GB';
update public.erfolg_texte set text = 'Jednog dana odvožene sve tvoje igre.' where familie = 'grosser_tag' and sprache = 'hr-HR';

-- Regio-Reisender: nitko nije osvojio (provjera i ovdje) → isključen
update public.erfolg_familien set aktiv = false, geaendert = now()
 where id = 'regio_reisender' and not exists (select 1 from public.erfolg_stufen_erreicht where familie = 'regio_reisender');

update public.inhalt_verzija set verzija = verzija + 1, geaendert = now() where bereich = 'erfolge';

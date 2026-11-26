
-- kartica igrača (37-03): značke u novom obliku – ostalo nepromijenjeno
-- @@SPIELER_KARTE@@

-- ───────────────────────── admin: Erfolge, izvori Bahnpunkte, razine, zamjena ─────────────────────────
create or replace function public.admin_erfolge()
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'familien', coalesce((select jsonb_agg(jsonb_build_object(
                  'id', f.id, 'gruppe', f.gruppe, 'reihenfolge', f.reihenfolge, 'name', f.name, 'text', f.text, 'hinweis', f.hinweis,
                  'metrik', f.metrik, 'scope', f.scope, 'stufen', to_jsonb(f.stufen), 'punkte', to_jsonb(f.punkte),
                  'ikona', coalesce(nullif(f.ikona, ''), f.id), 'geheim', f.geheim, 'aktiv', f.aktiv, 'geaendert', f.geaendert,
                  'erreicht', (select jsonb_object_agg(s.stufe, s.n) from (select stufe, count(distinct user_id) as n
                                 from public.erfolg_stufen_erreicht x where x.familie = f.id group by stufe) s))
                  order by f.reihenfolge) from public.erfolg_familien f), '[]'::jsonb),
    'konfig', (select punkte from public.fortschritt_konfig where id = 1),
    'stufen_beispiel', (select jsonb_agg(jsonb_build_object('nr', n, 'ab', public.fs_stufe_ab(n)) order by n)
                          from unnest(array[2, 5, 10, 20, 30, 50, 75, 99]) n),
    'spieler', (select count(*) from public.fortschritt_stand where spiel = 'global'));
end;
$$;
revoke all on function public.admin_erfolge() from public, anon;
grant execute on function public.admin_erfolge() to authenticated;

-- jedna obitelj: name, text, hinweis, stufen [..], punkte [..], geheim, aktiv, reihenfolge
create or replace function public.admin_erfolg_setzen(p jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_id text := p->>'id';
  v_stufen numeric[];
  v_punkte integer[];
  i integer;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.erfolg_familien where id = v_id) then raise exception 'erfolg_unbekannt' using errcode = 'P0001'; end if;
  if p ? 'name' and length(btrim(coalesce(p->>'name', ''))) not between 1 and 60 then raise exception 'erfolg_name' using errcode = 'P0001'; end if;
  if p ? 'text' and length(btrim(coalesce(p->>'text', ''))) not between 1 and 200 then raise exception 'erfolg_text' using errcode = 'P0001'; end if;
  if p ? 'stufen' then
    begin
      select array_agg(x::numeric order by o) into v_stufen from jsonb_array_elements_text(p->'stufen') with ordinality t(x, o);
    exception when others then raise exception 'erfolg_stufen' using errcode = 'P0001';
    end;
    if v_stufen is null or cardinality(v_stufen) not between 1 and 8 then raise exception 'erfolg_stufen' using errcode = 'P0001'; end if;
    for i in 1 .. cardinality(v_stufen) loop
      if v_stufen[i] <= 0 or (i > 1 and v_stufen[i] <= v_stufen[i - 1]) then raise exception 'erfolg_stufen' using errcode = 'P0001'; end if;
    end loop;
  else
    select stufen into v_stufen from public.erfolg_familien where id = v_id;
  end if;
  if p ? 'punkte' then
    begin
      select array_agg(x::int order by o) into v_punkte from jsonb_array_elements_text(p->'punkte') with ordinality t(x, o);
    exception when others then raise exception 'erfolg_punkte' using errcode = 'P0001';
    end;
  else
    select punkte into v_punkte from public.erfolg_familien where id = v_id;
  end if;
  if v_punkte is null or cardinality(v_punkte) <> cardinality(v_stufen) or exists (select 1 from unnest(v_punkte) x where x < 0 or x > 10000) then
    raise exception 'erfolg_punkte' using errcode = 'P0001';
  end if;
  update public.erfolg_familien set
    name = coalesce(nullif(btrim(p->>'name'), ''), name),
    text = coalesce(nullif(btrim(p->>'text'), ''), text),
    hinweis = case when p ? 'hinweis' then nullif(btrim(p->>'hinweis'), '') else hinweis end,
    stufen = v_stufen, punkte = v_punkte,
    geheim = coalesce((p->>'geheim')::boolean, geheim),
    aktiv = coalesce((p->>'aktiv')::boolean, aktiv),
    reihenfolge = coalesce((p->>'reihenfolge')::int, reihenfolge),
    geaendert = now()
   where id = v_id;
  return public.admin_erfolge();
end;
$$;
revoke all on function public.admin_erfolg_setzen(jsonb) from public, anon;
grant execute on function public.admin_erfolg_setzen(jsonb) to authenticated;

-- izvor Bahnpunkte / razina / zamjena (samo postojeći ključevi)
create or replace function public.admin_bp_setzen(p_schluessel text, p_wert numeric)
returns jsonb
language plpgsql security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.fortschritt_konfig where id = 1 and punkte ? p_schluessel) then
    raise exception 'bp_unbekannt' using errcode = 'P0001';
  end if;
  if p_wert is null or p_wert < 0 or p_wert > 1000000
     or (p_schluessel = 'stufe_exponent' and (p_wert < 1 or p_wert > 3))
     or (p_schluessel in ('stufe_basis', 'fahrt_km_teiler', 'tausch_fahrschein', 'tausch_gruppe') and p_wert < 1)
     or (p_schluessel <> 'stufe_exponent' and p_wert <> round(p_wert)) then
    raise exception 'bp_wert' using errcode = 'P0001';
  end if;
  update public.fortschritt_konfig
     set punkte = punkte || jsonb_build_object(p_schluessel, case when p_schluessel = 'stufe_exponent' then to_jsonb(p_wert) else to_jsonb(p_wert::int) end),
         geladen = now()
   where id = 1;
  return public.admin_erfolge();
end;
$$;
revoke all on function public.admin_bp_setzen(text, numeric) from public, anon;
grant execute on function public.admin_bp_setzen(text, numeric) to authenticated;

-- nakon promjene: sve igrače ponovno izračunati
create or replace function public.admin_fortschritt_neu()
returns integer
language plpgsql security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return public.fortschritt_alle();
end;
$$;
revoke all on function public.admin_fortschritt_neu() from public, anon;
grant execute on function public.admin_fortschritt_neu() to authenticated;

-- ───────────────────────── punjenje (npm run supabase:erfolge) ─────────────────────────
-- p: {punkte:{…}, familien:[{id, gruppe, metrik, name, text, hinweis, scope, stufen[], punkte[], ikona, geheim, aktiv}],
--     felder:[{spiel, id, km2, bl}], ueberschreiben: bool}
-- bez „ueberschreiben“: dodaje samo nove obitelji i nove ključeve – ono što je podešeno u adminu ostaje
create or replace function public.erfolge_laden(p jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_ueber boolean := coalesce((p->>'ueberschreiben')::boolean, false);
  n_neu integer := 0;
  n_f integer := 0;
  x jsonb;
  i integer := 0;
  v_neu boolean;
begin
  if p ? 'punkte' then
    update public.fortschritt_konfig
       set punkte = case when v_ueber then punkte || (p->'punkte') else (p->'punkte') || punkte end, geladen = now()
     where id = 1;
  end if;
  for x in select * from jsonb_array_elements(coalesce(p->'familien', '[]'::jsonb)) loop
    i := i + 1;
    v_neu := not exists (select 1 from public.erfolg_familien where id = x->>'id');
    insert into public.erfolg_familien (id, gruppe, reihenfolge, name, text, hinweis, metrik, scope, stufen, punkte, ikona, geheim, aktiv)
    values (x->>'id', x->>'gruppe', i, x->>'name', x->>'text', x->>'hinweis', x->>'metrik', coalesce(x->>'scope', 'global'),
            (select array_agg(v::numeric order by o) from jsonb_array_elements_text(x->'stufen') with ordinality t(v, o)),
            (select array_agg(v::int order by o) from jsonb_array_elements_text(x->'punkte') with ordinality t(v, o)),
            nullif(x->>'ikona', ''), coalesce((x->>'geheim')::boolean, false), coalesce((x->>'aktiv')::boolean, true))
    on conflict (id) do update set gruppe = excluded.gruppe, reihenfolge = excluded.reihenfolge, name = excluded.name, text = excluded.text,
      hinweis = excluded.hinweis, metrik = excluded.metrik, scope = excluded.scope, stufen = excluded.stufen, punkte = excluded.punkte,
      ikona = excluded.ikona, geheim = excluded.geheim, aktiv = excluded.aktiv, geaendert = now()
     where v_ueber;
    if v_neu then n_neu := n_neu + 1; end if;
  end loop;
  if p ? 'felder' then
    delete from public.spiel_felder where spiel in (select distinct f->>'spiel' from jsonb_array_elements(p->'felder') f);
    insert into public.spiel_felder (spiel, id, km2, bl)
    select f->>'spiel', f->>'id', (f->>'km2')::numeric, f->>'bl' from jsonb_array_elements(p->'felder') f
     where exists (select 1 from public.spiele s where s.id = f->>'spiel');
    get diagnostics n_f = row_count;
  end if;
  return jsonb_build_object('familien', i, 'neu', n_neu, 'ueberschrieben', v_ueber, 'felder', n_f);
end;
$$;
revoke all on function public.erfolge_laden(jsonb) from public, anon, authenticated;
grant execute on function public.erfolge_laden(jsonb) to service_role;

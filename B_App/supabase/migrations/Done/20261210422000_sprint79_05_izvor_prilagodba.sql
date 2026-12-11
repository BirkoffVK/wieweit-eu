-- Sprint 79-05 (Kresimir 10. 12. 2026: „ja radim sam“; AI samo kao prompt za kopiranje): prijevod / prilagodba novog izvora pitanja u
-- čarobnjaku (Novi izvor pitanja › korak 5) – isto kao dosad _tmp/voznja_*/ (kopija → razlike T/R/A/N/X → primjena), bez skripti.
-- 1) admin_izvor_polaziste – tekstovi polaznog jezika postaju polazni tekst jezika izvora (hr → sr; en-GB → en-US već ima isti jezik).
-- 2) admin_izvor_paket – sljedeća neobrađena pitanja (tekst na jeziku izvora s qa '00') s aktivnim odgovorima, do ~N odgovora po paketu.
-- 3) admin_izvor_prilagodba_speichern – primjena odgovora KI-ja; obrađena pitanja i njihovi odgovori dobivaju qa 'ki' (= pregledano).
--    Novi odgovor (N): pv = percentil postojećih odgovora pitanja po razini 1–5 (90/70/50/25/10), pv_quelle 'schaetzung' (kao dodaj.py).

create or replace function public.admin_izvor_polaziste(p_izvor text, p_ed text, p_von text)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_sp text;
  n_f int;
  n_a int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select sprache into v_sp from public.zielgruppen where id = p_izvor;
  if v_sp is null then raise exception 'admin:izvor_fehlt'; end if;
  if p_von is null or p_von = v_sp then raise exception 'admin:sprache'; end if;
  insert into public.katalog_fragen_text (edition, zielgruppe, code, sprache, frage, grenzen, frage_quelle, version, qa, geaendert)
  select t.edition, t.zielgruppe, t.code, v_sp, t.frage, t.grenzen, t.frage_quelle, 1, '00', now()
    from public.katalog_fragen_text t
   where t.zielgruppe = p_izvor and t.edition = p_ed and t.sprache = p_von
  on conflict do nothing;
  get diagnostics n_f = row_count;
  insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, artikel, pv_monat, pv_quelle, pv_hinweis, pv_zeitraum, pv_excel, version, qa, geaendert)
  select t.edition, t.zielgruppe, t.code, v_sp, t.name, t.aliase, t.artikel, t.pv_monat, t.pv_quelle, t.pv_hinweis, t.pv_zeitraum, t.pv_excel, 1, '00', now()
    from public.katalog_antworten_text t
   where t.zielgruppe = p_izvor and t.edition = p_ed and t.sprache = p_von
  on conflict do nothing;
  get diagnostics n_a = row_count;
  perform public.admin_protokoll_schreiben('izvor', null, p_izvor || ' polazište', jsonb_build_object('izvor', p_izvor, 'ed', p_ed, 'von', p_von, 'fragen', n_f, 'antworten', n_a));
  return jsonb_build_object('fragen', n_f, 'antworten', n_a);
end;
$$;

create or replace function public.admin_izvor_paket(p_izvor text, p_ed text, p_odgovora int default 300)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_sp text;
  r record;
  out jsonb := '[]'::jsonb;
  n int := 0;
  ostalo int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select sprache into v_sp from public.zielgruppen where id = p_izvor;
  if v_sp is null then raise exception 'admin:izvor_fehlt'; end if;
  for r in
    select f.code, t.frage, f.geltung,
           coalesce((select jsonb_agg(jsonb_build_object('nr', split_part(a.code, '_', 2), 'name', x.name, 'aliase', coalesce(x.aliase, '{}')) order by a.code)
                       from public.katalog_antworten a
                       join public.katalog_antworten_text x on x.zielgruppe = a.zielgruppe and x.edition = a.edition and x.code = a.code and x.sprache = v_sp
                      where a.zielgruppe = f.zielgruppe and a.edition = f.edition and a.frage_code = f.code and a.aktiv and a.status = 'Aktivno'), '[]'::jsonb) ant
      from public.katalog_fragen f
      join public.katalog_fragen_text t on t.zielgruppe = f.zielgruppe and t.edition = f.edition and t.code = f.code and t.sprache = v_sp
     where f.zielgruppe = p_izvor and f.edition = p_ed and f.aktiv and coalesce(t.qa, '00') = '00'
     order by f.code
  loop
    exit when n > 0 and n + jsonb_array_length(r.ant) > greatest(coalesce(p_odgovora, 300), 20);
    out := out || jsonb_build_object('code', r.code, 'frage', r.frage, 'geltung', r.geltung, 'antworten', r.ant);
    n := n + jsonb_array_length(r.ant);
  end loop;
  select count(*) into ostalo
    from public.katalog_fragen f
    join public.katalog_fragen_text t on t.zielgruppe = f.zielgruppe and t.edition = f.edition and t.code = f.code and t.sprache = v_sp
   where f.zielgruppe = p_izvor and f.edition = p_ed and f.aktiv and coalesce(t.qa, '00') = '00';
  return jsonb_build_object('sprache', v_sp, 'fragen', out, 'ostalo', ostalo);
end;
$$;

-- p_stavke: [{ code, t?, sve?: [{nr, name, aliase[]}], r?: [{nr, name}], a?: [{nr, aliase[]}], n?: [{name, aliase[], razina}], x?: [nr] }]
create or replace function public.admin_izvor_prilagodba_speichern(p_izvor text, p_ed text, p_stavke jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_sp text;
  s jsonb;
  e jsonb;
  v_code text;
  v_ac text;
  v_nr int;
  v_pv int;
  st jsonb := jsonb_build_object('fragen', 0, 'texte', 0, 'namen', 0, 'aliase', 0, 'neu', 0, 'aus', 0);
  plus text[];
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select sprache into v_sp from public.zielgruppen where id = p_izvor;
  if v_sp is null then raise exception 'admin:izvor_fehlt'; end if;
  if jsonb_typeof(p_stavke) is distinct from 'array' then raise exception 'admin:izvor_paket'; end if;

  for s in select * from jsonb_array_elements(p_stavke) loop
    v_code := s ->> 'code';
    if not exists (select 1 from public.katalog_fragen where zielgruppe = p_izvor and edition = p_ed and code = v_code) then continue; end if;

    if length(btrim(coalesce(s ->> 't', ''))) between 3 and 400 then
      update public.katalog_fragen_text set frage = btrim(s ->> 't'), geaendert = now()
       where zielgruppe = p_izvor and edition = p_ed and code = v_code and sprache = v_sp;
      st := jsonb_set(st, '{texte}', to_jsonb((st ->> 'texte')::int + 1));
    end if;

    -- prijevod svega: naziv i aliasi svakog navedenog odgovora
    for e in select * from jsonb_array_elements(coalesce(s -> 'sve', '[]'::jsonb)) loop
      v_ac := v_code || '_' || (e ->> 'nr');
      update public.katalog_antworten_text
         set name = left(btrim(e ->> 'name'), 120),
             aliase = coalesce((select array_agg(distinct left(btrim(x), 120)) from jsonb_array_elements_text(coalesce(e -> 'aliase', '[]'::jsonb)) x where btrim(x) <> ''), '{}'),
             geaendert = now()
       where zielgruppe = p_izvor and edition = p_ed and code = v_ac and sprache = v_sp and length(btrim(coalesce(e ->> 'name', ''))) > 0;
      if found then st := jsonb_set(st, '{namen}', to_jsonb((st ->> 'namen')::int + 1)); end if;
    end loop;

    -- novi naziv (bliski jezik): stari naziv ostaje alias
    for e in select * from jsonb_array_elements(coalesce(s -> 'r', '[]'::jsonb)) loop
      v_ac := v_code || '_' || (e ->> 'nr');
      update public.katalog_antworten_text
         set aliase = (select array_agg(distinct x) from unnest(coalesce(aliase, '{}') || name) x where lower(x) <> lower(btrim(e ->> 'name'))),
             name = left(btrim(e ->> 'name'), 120), geaendert = now()
       where zielgruppe = p_izvor and edition = p_ed and code = v_ac and sprache = v_sp and length(btrim(coalesce(e ->> 'name', ''))) > 0
         and lower(name) <> lower(btrim(e ->> 'name'));
      if found then st := jsonb_set(st, '{namen}', to_jsonb((st ->> 'namen')::int + 1)); end if;
    end loop;

    -- dodatni aliasi
    for e in select * from jsonb_array_elements(coalesce(s -> 'a', '[]'::jsonb)) loop
      v_ac := v_code || '_' || (e ->> 'nr');
      select array_agg(left(btrim(x), 120)) into plus from jsonb_array_elements_text(coalesce(e -> 'aliase', '[]'::jsonb)) x where btrim(x) <> '';
      continue when plus is null;
      update public.katalog_antworten_text
         set aliase = (select array_agg(distinct x) from unnest(coalesce(aliase, '{}') || plus) x where lower(x) <> lower(name)), geaendert = now()
       where zielgruppe = p_izvor and edition = p_ed and code = v_ac and sprache = v_sp;
      if found then st := jsonb_set(st, '{aliase}', to_jsonb((st ->> 'aliase')::int + 1)); end if;
    end loop;

    -- odgovor koji za ovaj izvor ne vrijedi
    for e in select * from jsonb_array_elements(coalesce(s -> 'x', '[]'::jsonb)) loop
      update public.katalog_antworten set aktiv = false, status = 'Neaktivno', geaendert = now()
       where zielgruppe = p_izvor and edition = p_ed and code = v_code || '_' || (e #>> '{}');
      if found then st := jsonb_set(st, '{aus}', to_jsonb((st ->> 'aus')::int + 1)); end if;
    end loop;

    -- novi odgovori: šifra iza zadnje, pv po razini (percentil postojećih)
    for e in select * from jsonb_array_elements(coalesce(s -> 'n', '[]'::jsonb)) loop
      continue when length(btrim(coalesce(e ->> 'name', ''))) = 0;
      continue when exists (select 1 from public.katalog_antworten a join public.katalog_antworten_text x using (zielgruppe, edition, code)
                             where a.zielgruppe = p_izvor and a.edition = p_ed and a.frage_code = v_code and x.sprache = v_sp
                               and (lower(x.name) = lower(btrim(e ->> 'name')) or lower(btrim(e ->> 'name')) = any (select lower(y) from unnest(x.aliase) y)));
      select coalesce(max(nullif(split_part(code, '_', 2), '')::int), 0) + 1 into v_nr
        from public.katalog_antworten where zielgruppe = p_izvor and edition = p_ed and frage_code = v_code and split_part(code, '_', 2) ~ '^\d+$';
      select percentile_disc(case coalesce((e ->> 'razina')::int, 3) when 1 then 0.9 when 2 then 0.7 when 3 then 0.5 when 4 then 0.25 else 0.1 end)
               within group (order by x.pv_monat) into v_pv
        from public.katalog_antworten a join public.katalog_antworten_text x using (zielgruppe, edition, code)
       where a.zielgruppe = p_izvor and a.edition = p_ed and a.frage_code = v_code and a.aktiv and x.sprache = v_sp and x.pv_monat is not null;
      v_ac := v_code || '_' || lpad(v_nr::text, 3, '0');
      insert into public.katalog_antworten (edition, zielgruppe, code, frage_code, status, jackpot, neu, version, qa, aktiv, geaendert, quelle_sprache)
      values (p_ed, p_izvor, v_ac, v_code, 'Aktivno', false, true, 1, 'ki', true, now(), v_sp);
      insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, version, qa, geaendert)
      values (p_ed, p_izvor, v_ac, v_sp, left(btrim(e ->> 'name'), 120),
              coalesce((select array_agg(distinct left(btrim(x), 120)) from jsonb_array_elements_text(coalesce(e -> 'aliase', '[]'::jsonb)) x where btrim(x) <> ''), '{}'),
              coalesce(v_pv, 1000), 'schaetzung', 1, 'ki', now());
      st := jsonb_set(st, '{neu}', to_jsonb((st ->> 'neu')::int + 1));
    end loop;

    -- obrađeno = pregledano (i „=“ bez izmjena)
    update public.katalog_fragen_text set qa = 'ki', geaendert = now()
     where zielgruppe = p_izvor and edition = p_ed and code = v_code and sprache = v_sp and coalesce(qa, '00') = '00';
    update public.katalog_antworten_text x set qa = 'ki'
      from public.katalog_antworten a
     where a.zielgruppe = x.zielgruppe and a.edition = x.edition and a.code = x.code
       and a.zielgruppe = p_izvor and a.edition = p_ed and a.frage_code = v_code and x.sprache = v_sp and coalesce(x.qa, '00') = '00';
    st := jsonb_set(st, '{fragen}', to_jsonb((st ->> 'fragen')::int + 1));
  end loop;
  perform public.admin_protokoll_schreiben('izvor', null, p_izvor || ' prilagodba', jsonb_build_object('izvor', p_izvor, 'ed', p_ed) || st);
  return st;
end;
$$;

revoke all on function public.admin_izvor_polaziste(text, text, text) from public, anon;
revoke all on function public.admin_izvor_paket(text, text, int) from public, anon;
revoke all on function public.admin_izvor_prilagodba_speichern(text, text, jsonb) from public, anon;
grant execute on function public.admin_izvor_polaziste(text, text, text) to authenticated;
grant execute on function public.admin_izvor_paket(text, text, int) to authenticated;
grant execute on function public.admin_izvor_prilagodba_speichern(text, text, jsonb) to authenticated;

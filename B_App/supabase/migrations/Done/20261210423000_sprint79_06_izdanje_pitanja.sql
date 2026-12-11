-- Sprint 79-06 (Kresimir 10. 12. 2026: „ja radim sam“; AI samo kao prompt): nova pitanja u izdanje iz admina (čarobnjak Novo izdanje › Pitanja).
-- KI piše pitanja jedne podskupine (primjeri: postojeća pitanja te podskupine) s odgovorima i razinom učestalosti A–F (kao Editor KI:
-- A 20.000 · B 6.000 · C 2.000 · D 600 · E 150 · F 40 = pv_monat, pv_quelle 'schaetzung'). Pitanja nastaju neodobrena (freigabe = false, qa 'ki');
-- dalje Editor (odgovori, KI-pomoć) i odobrenje u čarobnjaku.

create or replace function public.admin_izdanje_pitanja_uvoz(p_izvor text, p_ed text, p_untergruppe text, p_pitanja jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_sp text;
  q jsonb;
  a jsonb;
  v_nr int;
  v_code text;
  v_i int;
  kodovi text[] := '{}';
  n_a int := 0;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select sprache into v_sp from public.zielgruppen where id = p_izvor;
  if v_sp is null then raise exception 'admin:izvor_fehlt'; end if;
  if not exists (select 1 from public.katalog_editionen where edition = p_ed) then raise exception 'izdanje:fehlt'; end if;
  if p_untergruppe !~ '^\d{2}\.\d{2}$' then raise exception 'admin:izvor_paket'; end if;
  if jsonb_typeof(p_pitanja) is distinct from 'array' or jsonb_array_length(p_pitanja) = 0 or jsonb_array_length(p_pitanja) > 20 then raise exception 'admin:izvor_paket'; end if;

  for q in select * from jsonb_array_elements(p_pitanja) loop
    continue when length(btrim(coalesce(q ->> 'frage', ''))) not between 5 and 300;
    -- šifra iza zadnje u podskupini (u svim izdanjima izvora – premještanje između izdanja ostaje bez sudara)
    select coalesce(max(nullif(split_part(code, '.', 3), '')::int), 0) + 1 into v_nr
      from public.katalog_fragen where zielgruppe = p_izvor and code like p_untergruppe || '.%' and split_part(code, '.', 3) ~ '^\d+$';
    v_code := p_untergruppe || '.' || lpad(v_nr::text, 2, '0');
    insert into public.katalog_fragen (edition, zielgruppe, code, kat_id, gruppe, untergruppe, status, freigabe, status_katalog, antworten_art,
                                       quelle, stand, entstanden, qa, aktiv, quelle_sprache)
    values (p_ed, p_izvor, v_code, 'kat_' || lower(replace(p_izvor, '-', '')) || '_e' || p_ed || '_' || replace(v_code, '.', '_'),
            split_part(p_untergruppe, '.', 1), p_untergruppe, 'bereit', false, 'Spremno', 'universal',
            'ki ' || current_date || ' ' || p_izvor, current_date::text, jsonb_build_object('skupina', p_izvor), 'ki', true, v_sp);
    insert into public.katalog_fragen_text (edition, zielgruppe, code, sprache, frage, grenzen, version, qa, geaendert)
    values (p_ed, p_izvor, v_code, v_sp, btrim(q ->> 'frage'), nullif(btrim(coalesce(q ->> 'grenzen', '')), ''), 1, 'ki', now());
    v_i := 0;
    for a in select * from jsonb_array_elements(coalesce(q -> 'antworten', '[]'::jsonb)) loop
      continue when length(btrim(coalesce(a ->> 'name', ''))) = 0;
      v_i := v_i + 1;
      insert into public.katalog_antworten (edition, zielgruppe, code, frage_code, status, jackpot, neu, version, qa, aktiv, geaendert, quelle_sprache)
      values (p_ed, p_izvor, v_code || '_' || lpad(v_i::text, 3, '0'), v_code, 'Aktivno', false, true, 1, 'ki', true, now(), v_sp)
      on conflict do nothing;
      insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, version, qa, geaendert)
      values (p_ed, p_izvor, v_code || '_' || lpad(v_i::text, 3, '0'), v_sp, left(btrim(a ->> 'name'), 120),
              coalesce((select array_agg(distinct left(btrim(x), 120)) from jsonb_array_elements_text(coalesce(a -> 'aliase', '[]'::jsonb)) x where btrim(x) <> ''), '{}'),
              case upper(coalesce(a ->> 'razina', 'C')) when 'A' then 20000 when 'B' then 6000 when 'C' then 2000 when 'D' then 600 when 'E' then 150 else 40 end,
              'schaetzung', 1, 'ki', now())
      on conflict do nothing;
      n_a := n_a + 1;
    end loop;
    kodovi := kodovi || v_code;
  end loop;
  perform public.admin_protokoll_schreiben('izvor', null, p_izvor || ' ed_' || p_ed || ' nova pitanja',
    jsonb_build_object('izvor', p_izvor, 'ed', p_ed, 'kodovi', kodovi, 'antworten', n_a));
  return jsonb_build_object('fragen', coalesce(array_length(kodovi, 1), 0), 'antworten', n_a, 'kodovi', kodovi);
end;
$$;
revoke all on function public.admin_izdanje_pitanja_uvoz(text, text, text, jsonb) from public, anon;
grant execute on function public.admin_izdanje_pitanja_uvoz(text, text, text, jsonb) to authenticated;

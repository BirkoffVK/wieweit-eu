-- Sprint 79 (Kresimir 11. 12. 2026: „prijevod radim izvana u drugoj sesiji – na točki 5 kvačica: prijevod je ispravan, idemo dalje“):
-- potvrda prijevoda izvora u čarobnjaku Novi izvor › korak 5. Kvačica: svi tekstovi jezika izvora (pitanja i odgovori) s qa '00' → 'mensch'
-- (= pregledano); bez kvačice: 'mensch' → '00'. Tekstovi na drugim jezicima i qa 'ki' / 'claude_1' se ne diraju.
create or replace function public.admin_izvor_prijevod_potvrdi(p_izvor text, p_ed text, p_ok boolean)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_sp text;
  n_f int;
  n_a int;
  v_von text := case when p_ok then '00' else 'mensch' end;
  v_na text := case when p_ok then 'mensch' else '00' end;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select sprache into v_sp from public.zielgruppen where id = p_izvor;
  if v_sp is null then raise exception 'admin:izvor_fehlt'; end if;
  update public.katalog_fragen_text set qa = v_na, geaendert = now()
   where zielgruppe = p_izvor and edition = p_ed and sprache = v_sp and coalesce(qa, '00') = v_von;
  get diagnostics n_f = row_count;
  update public.katalog_antworten_text set qa = v_na
   where zielgruppe = p_izvor and edition = p_ed and sprache = v_sp and coalesce(qa, '00') = v_von;
  get diagnostics n_a = row_count;
  perform public.admin_protokoll_schreiben('izvor', null, p_izvor || ' prijevod ' || case when p_ok then 'potvrđen' else 'otvoren' end,
    jsonb_build_object('izvor', p_izvor, 'ed', p_ed, 'fragen', n_f, 'antworten', n_a));
  return jsonb_build_object('fragen', n_f, 'antworten', n_a);
end;
$$;
revoke all on function public.admin_izvor_prijevod_potvrdi(text, text, boolean) from public, anon;
grant execute on function public.admin_izvor_prijevod_potvrdi(text, text, boolean) to authenticated;

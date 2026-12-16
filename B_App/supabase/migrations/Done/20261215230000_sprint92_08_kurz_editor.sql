-- Sprint 92-08 (odluke Kresimira 15. 12. 2026): razlikovne riječi (`kurz`) u Editoru › Katalog, po odgovoru (jezik skupine, kao naziv i aliasi).
-- Ručna izmjena postavlja kurz_rucno = true – generator (92-07) je više ne dira; p_kurz = null vraća odgovor generatoru
-- (kurz = null, kurz_rucno = false: igra računa sama do sljedećeg „Generiraj“).

create or replace function public.admin_ed_frage(p_zielgruppe text, p_edition text, p_code text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  v_sp text;
  v jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select sprache into v_sp from public.zielgruppen where id = p_zielgruppe;
  select jsonb_build_object(
           'zielgruppe', f.zielgruppe, 'sprache', v_sp, 'edition', f.edition, 'code', f.code, 'kat_id', f.kat_id, 'gruppe', f.gruppe,
           'frage', ft.frage, 'grenzen', ft.grenzen, 'geltung', f.geltung, 'art', f.antworten_art, 'status', f.status,
           'freigabe', f.freigabe, 'aktiv', f.aktiv, 'stufe', st.stufe, 'razina', f.razina,
           'antworten', coalesce((
             select jsonb_agg(jsonb_build_object('code', a.code, 'name', t.name, 'aliase', to_jsonb(coalesce(t.aliase, '{}')),
                                                 'pv', t.pv_monat, 'quelle', t.pv_quelle, 'aktiv', a.aktiv and a.status <> 'Neaktivno',
                                                 'neu', a.neu, 'jackpot', a.jackpot,
                                                 'kurz', to_jsonb(t.kurz), 'kurz_rucno', coalesce(t.kurz_rucno, false)) -- 92-08
                              order by a.code)
               from public.katalog_antworten a
               left join public.katalog_antworten_text t on t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = v_sp
              where a.edition = f.edition and a.zielgruppe = f.zielgruppe and a.frage_code = f.code), '[]'::jsonb))
    into v
    from public.katalog_fragen f
    left join public.katalog_fragen_text ft on ft.edition = f.edition and ft.zielgruppe = f.zielgruppe and ft.code = f.code and ft.sprache = v_sp
    left join public.katalog_stufen st on st.kat_id = f.kat_id
   where f.zielgruppe = p_zielgruppe and f.edition = p_edition and f.code = p_code;
  if v is null then raise exception 'editor:nicht_gefunden'; end if;
  return v;
end;
$$;

create or replace function public.admin_ed_antwort_kurz(p_zielgruppe text, p_edition text, p_code text, p_kurz text[])
returns void
language plpgsql security definer set search_path = ''
as $$
declare
  v_sp text;
  v_alt text[];
  v_neu text[] := case when p_kurz is null then null
                       else array(select distinct trim(x) from unnest(p_kurz) x where trim(x) <> '') end;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select sprache into v_sp from public.zielgruppen where id = p_zielgruppe;
  select kurz into v_alt from public.katalog_antworten_text
   where zielgruppe = p_zielgruppe and edition = p_edition and code = p_code and sprache = v_sp;
  if not found then raise exception 'editor:nicht_gefunden'; end if;
  update public.katalog_antworten_text
     set kurz = v_neu, kurz_rucno = p_kurz is not null, geaendert = now()
   where zielgruppe = p_zielgruppe and edition = p_edition and code = p_code and sprache = v_sp;
  perform public.admin_protokoll_schreiben('ed_kurz', null, p_zielgruppe || ' ' || p_edition || ' ' || p_code,
          jsonb_build_object('alt', v_alt, 'neu', v_neu));
end;
$$;

revoke all on function public.admin_ed_antwort_kurz(text, text, text, text[]) from public, anon;
grant execute on function public.admin_ed_antwort_kurz(text, text, text, text[]) to authenticated;

-- tekstovi admina (de-DE iz web/texte-admin/de-DE.json)
insert into public.ui_texte (bereich, schluessel, sprache, wert, qa) values
  ('admin', 'admin.ed_kurz', 'hr-HR', to_jsonb('Razlikovne'::text), 'import'),
  ('admin', 'admin.ed_kurz', 'en-GB', to_jsonb('Distinctive'::text), 'import'),
  ('admin', 'admin.ed_kurz_tipp', 'hr-HR', to_jsonb('Riječi na koje igra pita „Meinst du …?“ („Garda“ za „Lago di Garda“). Puni ih generator (Inhalte › Izdanja); ručno izmijenjeno ostaje (✋), ↺ vraća generatoru. Odvojiti s ;.'::text), 'import'),
  ('admin', 'admin.ed_kurz_tipp', 'en-GB', to_jsonb('Words on which the game asks “Did you mean …?” (“Garda” for “Lago di Garda”). Filled by the generator (Contents › Editions); manually changed stays (✋), ↺ returns it to the generator. Separate with ;.'::text), 'import'),
  ('admin', 'admin.ed_kurz_auto', 'hr-HR', to_jsonb('automatski'::text), 'import'),
  ('admin', 'admin.ed_kurz_auto', 'en-GB', to_jsonb('automatic'::text), 'import'),
  ('admin', 'admin.ed_kurz_rucno', 'hr-HR', to_jsonb('Ručno – generator ga ne mijenja'::text), 'import'),
  ('admin', 'admin.ed_kurz_rucno', 'en-GB', to_jsonb('Manual – the generator does not change it'::text), 'import'),
  ('admin', 'admin.ed_kurz_vrati', 'hr-HR', to_jsonb('Vrati generatoru'::text), 'import'),
  ('admin', 'admin.ed_kurz_vrati', 'en-GB', to_jsonb('Return to the generator'::text), 'import'),
  ('admin', 'admin.ed_kurz_vraceno', 'hr-HR', to_jsonb('{code}: razlikovne riječi opet automatski'::text), 'import'),
  ('admin', 'admin.ed_kurz_vraceno', 'en-GB', to_jsonb('{code}: distinctive words automatic again'::text), 'import')
on conflict do nothing;

-- Sprint 71-04b (Kresimir 7. 12. 2026): Editor › Katalog – kopiraj u skupinu, ukloni iz skupine (nakon 71-01b: šifra jedinstvena po skupini).
--   admin_ed_kopieren(zg, edition, codes[], ziel) – kopija pitanja u drugu skupinu: isto izdanje i šifre, svi tekstovi (svi jezici),
--       svi odgovori (i isključeni – šifre ostaju rezervirane) s tekstovima; bez odobrenja (freigabe false), qa 'neu'.
--       Pitanje koje ciljna skupina već ima (u bilo kojem izdanju) se preskače. Vraća {kopirano, preskoceno}.
--   admin_ed_entfernen(zg, edition, codes[]) – briše pitanje iz skupine (tekstovi i odgovori kaskadno). Samo ako šifra postoji i u
--       drugoj skupini (šifra nikad ne nestaje) i ako pitanje u toj skupini nikad nije bilo u igri ni u paketu.
begin;

create or replace function public.admin_ed_kopieren(p_zielgruppe text, p_edition text, p_codes text[], p_ziel text)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  v_neu text[];
  v_n int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_ziel is null or p_ziel = p_zielgruppe or not exists (select 1 from public.zielgruppen where id = p_ziel) then
    raise exception 'editor:skupina_nepoznata';
  end if;
  select array_agg(f.code) into v_neu
    from public.katalog_fragen f
   where f.zielgruppe = p_zielgruppe and f.edition = p_edition and f.code = any (coalesce(p_codes, '{}'))
     and not exists (select 1 from public.katalog_fragen x where x.zielgruppe = p_ziel and x.code = f.code);
  v_n := coalesce(cardinality(v_neu), 0);
  if v_n > 0 then
    insert into public.katalog_fragen (edition, zielgruppe, code, gruppe, untergruppe, bereich, typ, komplett, kurzliste, modus, status, freigabe,
                                       status_katalog, leichtigkeit, geltung, antworten_art, vorlage, quelle, stand, entstanden, meta, version, qa,
                                       aktiv, geaendert, quelle_sprache)
    select f.edition, p_ziel, f.code, f.gruppe, f.untergruppe, f.bereich, f.typ, f.komplett, f.kurzliste, f.modus, f.status, false,
           f.status_katalog, f.leichtigkeit, f.geltung, f.antworten_art, f.vorlage, f.quelle, f.stand, f.entstanden, f.meta, 1, 'neu',
           f.aktiv, now(), f.quelle_sprache
      from public.katalog_fragen f where f.zielgruppe = p_zielgruppe and f.edition = p_edition and f.code = any (v_neu);
    insert into public.katalog_fragen_text (edition, zielgruppe, code, sprache, frage, grenzen, frage_quelle, version, qa, geaendert)
    select t.edition, p_ziel, t.code, t.sprache, t.frage, t.grenzen, t.frage_quelle, 1, t.qa, now()
      from public.katalog_fragen_text t where t.zielgruppe = p_zielgruppe and t.edition = p_edition and t.code = any (v_neu);
    insert into public.katalog_antworten (edition, zielgruppe, code, frage_code, status, jackpot, neu, version, qa, aktiv, geaendert, quelle_sprache)
    select a.edition, p_ziel, a.code, a.frage_code, a.status, a.jackpot, a.neu, 1, a.qa, a.aktiv, now(), a.quelle_sprache
      from public.katalog_antworten a where a.zielgruppe = p_zielgruppe and a.edition = p_edition and a.frage_code = any (v_neu);
    insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, artikel, pv_monat, pv_quelle, pv_hinweis,
                                               pv_zeitraum, pv_excel, version, qa, geaendert)
    select t.edition, p_ziel, t.code, t.sprache, t.name, t.aliase, t.artikel, t.pv_monat, t.pv_quelle, t.pv_hinweis,
           t.pv_zeitraum, t.pv_excel, 1, t.qa, now()
      from public.katalog_antworten_text t
      join public.katalog_antworten a on a.edition = t.edition and a.zielgruppe = t.zielgruppe and a.code = t.code
     where a.zielgruppe = p_zielgruppe and a.edition = p_edition and a.frage_code = any (v_neu);
    perform public.admin_protokoll_schreiben('ed_kopie', null, p_zielgruppe || ' ' || p_edition || ' → ' || p_ziel,
            jsonb_build_object('codes', v_neu, 'n', v_n));
  end if;
  return jsonb_build_object('kopirano', v_n, 'preskoceno', coalesce(cardinality(p_codes), 0) - v_n);
end;
$$;

create or replace function public.admin_ed_entfernen(p_zielgruppe text, p_edition text, p_codes text[])
returns int
language plpgsql security definer set search_path = ''
as $$
declare
  v_code text;
  v_kat text;
  v_n int := 0;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  foreach v_code in array coalesce(p_codes, '{}') loop
    select kat_id into v_kat from public.katalog_fragen where zielgruppe = p_zielgruppe and edition = p_edition and code = v_code;
    if v_kat is null then raise exception 'editor:nicht_gefunden'; end if;
    if not exists (select 1 from public.katalog_fragen where code = v_code and zielgruppe <> p_zielgruppe) then
      raise exception 'editor:jedina_skupina';
    end if;
    if exists (select 1 from public.katalog_objave where zielgruppe = p_zielgruppe and edition = p_edition and code = v_code)
       or exists (select 1 from public.journey_answers where question_id = v_kat)
       or exists (select 1 from public.tag_pakete where v_kat = any (fragen)) then
      raise exception 'editor:u_igri';
    end if;
  end loop;
  delete from public.katalog_fragen where zielgruppe = p_zielgruppe and edition = p_edition and code = any (p_codes);
  get diagnostics v_n = row_count;
  if v_n > 0 then
    perform public.katalog_stufen_aktualisieren();
    perform public.admin_protokoll_schreiben('ed_entfernt', null, p_zielgruppe || ' ' || p_edition, jsonb_build_object('codes', p_codes, 'n', v_n));
  end if;
  return v_n;
end;
$$;

revoke all on function public.admin_ed_kopieren(text, text, text[], text) from public, anon;
revoke all on function public.admin_ed_entfernen(text, text, text[]) from public, anon;
grant execute on function public.admin_ed_kopieren(text, text, text[], text) to authenticated;
grant execute on function public.admin_ed_entfernen(text, text, text[]) to authenticated;

commit;
notify pgrst, 'reload schema';

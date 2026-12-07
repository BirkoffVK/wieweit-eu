-- Sprint 71-04a (Kresimir 7. 12. 2026): Editor › Katalog – skupne radnje nad označenim pitanjima.
--   admin_ed_umziehen(zg, edition, codes[], ziel) – pitanja (s tekstovima, odgovorima, objavama) u drugo izdanje; npr. izbor 5 od 7 za ed_02:
--                                                    ostala 2 → ed_01. Šifre ostaju; kat_id se mijenja (izdanje je u njemu), pa se sve veze
--                                                    prepisuju kao 20261207100300_ed02_D (povijest, statistika, paketi, dani, znanje igrača).
--   admin_ed_freigabe(zg, edition, codes[], freigabe) – odobrenje za više pitanja odjednom.
-- Strani ključevi na (edition, code) dobivaju ON UPDATE CASCADE: premještanje = jedan update izdanja pitanja.
-- Paketi pitanja se NE mijenjaju sami – nakon premještanja: Plan igre › Generator › „Zamijeni buduće pakete“.
begin;

-- 1) premještanje izdanja kaskadno
alter table public.katalog_fragen_text drop constraint katalog_fragen_text_edition_code_fkey,
  add constraint katalog_fragen_text_edition_code_fkey foreign key (edition, code) references public.katalog_fragen (edition, code) on delete cascade on update cascade;
alter table public.katalog_antworten drop constraint katalog_antworten_edition_frage_code_fkey,
  add constraint katalog_antworten_edition_frage_code_fkey foreign key (edition, frage_code) references public.katalog_fragen (edition, code) on delete cascade on update cascade;
alter table public.katalog_antworten_text drop constraint katalog_antworten_text_edition_code_fkey,
  add constraint katalog_antworten_text_edition_code_fkey foreign key (edition, code) references public.katalog_antworten (edition, code) on delete cascade on update cascade;
alter table public.katalog_objave drop constraint katalog_objave_edition_code_fkey,
  add constraint katalog_objave_edition_code_fkey foreign key (edition, code) references public.katalog_fragen (edition, code) on delete cascade on update cascade;

-- 2) sve veze na kat_id: staro → novo (samo interno, poziva admin_ed_umziehen)
create or replace function public.katalog_kat_id_umschreiben(p_alt text, p_neu text)
returns void
language plpgsql security definer set search_path = ''
as $$
begin
  if p_alt is null or p_neu is null or p_alt = p_neu then return; end if;
  update public.journey_answers       set question_id = p_neu where question_id = p_alt;
  update public.answer_daily_stats    set question_id = p_neu where question_id = p_alt;
  update public.answer_reviews        set question_id = p_neu where question_id = p_alt;
  update public.answer_rules          set question_id = p_neu where question_id = p_alt;
  update public.frage_zaehler         set question_id = p_neu where question_id = p_alt;
  update public.frage_zaehler_sprache set question_id = p_neu where question_id = p_alt;
  update public.gruppen_antworten     set frage_id    = p_neu where frage_id    = p_alt;
  delete from public.katalog_stufen where kat_id = p_alt;
  update public.tag_pakete set fragen = array_replace(fragen, p_alt, p_neu) where p_alt = any (fragen);
  update public.daily_offers        set public_day = replace(public_day::text, '"' || p_alt || '"', '"' || p_neu || '"')::jsonb where public_day::text like '%"' || p_alt || '"%';
  update public.daily_offer_content set full_day   = replace(full_day::text,   '"' || p_alt || '"', '"' || p_neu || '"')::jsonb where full_day::text   like '%"' || p_alt || '"%';
  update public.spieler_wissen      set listen     = replace(listen::text,     '"' || p_alt || '"', '"' || p_neu || '"')::jsonb where listen::text     like '%"' || p_alt || '"%';
end;
$$;
revoke all on function public.katalog_kat_id_umschreiben(text, text) from public, anon, authenticated;

-- 3) premjesti označena pitanja u drugo izdanje
create or replace function public.admin_ed_umziehen(p_zielgruppe text, p_edition text, p_codes text[], p_ziel text)
returns int
language plpgsql security definer set search_path = ''
as $$
declare
  v_code text;
  v_alt text;
  v_neu text;
  v_n int := 0;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_ziel is null or not exists (select 1 from public.katalog_editionen where edition = p_ziel) then raise exception 'editor:izdanje_nepoznato'; end if;
  if p_ziel = p_edition then return 0; end if;
  foreach v_code in array coalesce(p_codes, '{}') loop
    select kat_id into v_alt from public.katalog_fragen where zielgruppe = p_zielgruppe and edition = p_edition and code = v_code;
    if v_alt is null then raise exception 'editor:nicht_gefunden'; end if;
    update public.katalog_fragen set edition = p_ziel, version = version + 1, geaendert = now()
     where zielgruppe = p_zielgruppe and edition = p_edition and code = v_code
    returning kat_id into v_neu;
    perform public.katalog_kat_id_umschreiben(v_alt, v_neu);
    v_n := v_n + 1;
  end loop;
  if v_n > 0 then
    perform public.katalog_stufen_aktualisieren();
    perform public.admin_protokoll_schreiben('ed_umzug', null, p_zielgruppe || ' ' || p_edition || ' → ' || p_ziel,
            jsonb_build_object('codes', p_codes, 'n', v_n));
  end if;
  return v_n;
end;
$$;

-- 4) odobrenje za više pitanja
create or replace function public.admin_ed_freigabe(p_zielgruppe text, p_edition text, p_codes text[], p_freigabe boolean)
returns int
language plpgsql security definer set search_path = ''
as $$
declare
  v_n int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  update public.katalog_fragen set freigabe = p_freigabe, version = version + 1, geaendert = now()
   where zielgruppe = p_zielgruppe and edition = p_edition and code = any (coalesce(p_codes, '{}')) and freigabe is distinct from p_freigabe;
  get diagnostics v_n = row_count;
  if v_n > 0 then
    perform public.admin_protokoll_schreiben('ed_freigabe', null, p_zielgruppe || ' ' || p_edition,
            jsonb_build_object('codes', p_codes, 'freigabe', p_freigabe, 'n', v_n));
  end if;
  return v_n;
end;
$$;

revoke all on function public.admin_ed_umziehen(text, text, text[], text) from public, anon;
revoke all on function public.admin_ed_freigabe(text, text, text[], boolean) from public, anon;
grant execute on function public.admin_ed_umziehen(text, text, text[], text) to authenticated;
grant execute on function public.admin_ed_freigabe(text, text, text[], boolean) to authenticated;

commit;
notify pgrst, 'reload schema';

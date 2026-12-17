-- Sprint 98-02 (Kresimir 17. 12. 2026): snimka težine (katalog_stufen) osvježava se samo za izvor i izdanje koje se mijenja.
-- Staro: svaka igra / svako premještanje pitanja preračunalo je SVE izvore (≈ 17 s, puni prolaz kroz 3,1 mil. tekstova).
-- Cijela snimka (bez argumenata) ostaje za rijetku upotrebu. Zaključavanje: cijela = isključivo, po izvoru = dijeljeno + po izvoru.

create or replace function public.katalog_stufen_aktualisieren()
 returns integer
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_n int;
begin
  perform pg_advisory_xact_lock(hashtext('katalog_stufen'));
  delete from public.katalog_stufen where true;
  insert into public.katalog_stufen (kat_id, stufe) select kat_id, stufe from public.katalog_fragen_spiel;
  get diagnostics v_n = row_count;
  return v_n;
end;
$function$;

create or replace function public.katalog_stufen_aktualisieren(p_zielgruppe text, p_edition text)
 returns integer
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_n int;
begin
  perform pg_advisory_xact_lock_shared(hashtext('katalog_stufen'));
  perform pg_advisory_xact_lock(hashtext('katalog_stufen|' || p_zielgruppe || '|' || p_edition));
  delete from public.katalog_stufen s
   where s.kat_id in (select f.kat_id from public.katalog_fragen f where f.zielgruppe = p_zielgruppe and f.edition = p_edition)
      or not exists (select 1 from public.katalog_fragen f where f.kat_id = s.kat_id);
  insert into public.katalog_stufen (kat_id, stufe)
  select s.kat_id, s.stufe from public.katalog_fragen_spiel s where s.zielgruppe = p_zielgruppe and s.edition = p_edition;
  get diagnostics v_n = row_count;
  return v_n;
end;
$function$;

revoke all on function public.katalog_stufen_aktualisieren(text, text) from public, anon, authenticated;

create or replace function public.admin_pakete_igra(p_igra text)
 returns jsonb
 language plpgsql
 security definer
 set search_path to ''
 set statement_timeout to '120s'
as $function$
declare
  v_i public.igre;
  v_q jsonb;
  v_n int;
  v_out jsonb := '[]'::jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into v_i from public.igre where kod = p_igra;
  if not found then raise exception 'igra:nicht_gefunden'; end if;
  for v_q in select * from jsonb_array_elements(v_i.quellen) loop
    perform public.katalog_stufen_aktualisieren(v_q ->> 'quelle', v_q ->> 'izdanje');  -- 98-02: samo izvori igre
    v_n := public.pakete_erzeugen_jezik(v_i.jezik, v_q ->> 'quelle', v_q ->> 'izdanje', null, public.igra_razine(p_igra));
    v_out := v_out || jsonb_build_object('quelle', v_q ->> 'quelle', 'izdanje', v_q ->> 'izdanje', 'pakete', v_n);
  end loop;
  return jsonb_build_object('igra', p_igra, 'jezik', v_i.jezik, 'krugovi', v_out, 'razine', to_jsonb(public.igra_razine(p_igra)));
end;
$function$;

create or replace function public.admin_ed_umziehen(p_zielgruppe text, p_edition text, p_codes text[], p_ziel text)
 returns integer
 language plpgsql
 security definer
 set search_path to ''
as $function$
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
    perform public.katalog_stufen_aktualisieren(p_zielgruppe, p_edition);  -- 98-02: staro i novo izdanje tog izvora
    perform public.katalog_stufen_aktualisieren(p_zielgruppe, p_ziel);
    perform public.admin_protokoll_schreiben('ed_umzug', null, p_zielgruppe || ' ' || p_edition || ' → ' || p_ziel,
            jsonb_build_object('codes', p_codes, 'n', v_n));
  end if;
  return v_n;
end;
$function$;

create or replace function public.admin_ed_entfernen(p_zielgruppe text, p_edition text, p_codes text[])
 returns integer
 language plpgsql
 security definer
 set search_path to ''
as $function$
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
       or exists (select 1 from public.pakete where v_kat = any (fragen)) then
      raise exception 'editor:u_igri';
    end if;
  end loop;
  delete from public.katalog_fragen where zielgruppe = p_zielgruppe and edition = p_edition and code = any (p_codes);
  get diagnostics v_n = row_count;
  if v_n > 0 then
    perform public.katalog_stufen_aktualisieren(p_zielgruppe, p_edition);  -- 98-02: samo taj izvor (+ obrisani retci)
    perform public.admin_protokoll_schreiben('ed_entfernt', null, p_zielgruppe || ' ' || p_edition, jsonb_build_object('codes', p_codes, 'n', v_n));
  end if;
  return v_n;
end;
$function$;

grant execute on function public.katalog_stufen_aktualisieren(text, text) to service_role;

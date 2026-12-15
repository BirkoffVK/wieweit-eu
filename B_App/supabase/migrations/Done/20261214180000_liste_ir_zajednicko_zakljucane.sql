-- 14. 12. 2026 (Kresimir): IR i kontinentalne (zajedničke) liste – nakon objave izdanja (status 'fertig') učestalost je zaključana i nema novih odgovora.
-- Liste se prije objave produžuju (Gemini / ChatGPT, Kresimir); nacionalne liste dopunjuju igrači. Bodovanje ionako koristi samo učestalost s liste (45-P4).
create or replace function public.lista_zakljucana(p_zielgruppe text, p_edition text, p_frage_code text)
 returns boolean
 language sql
 stable security definer
 set search_path to ''
as $function$
  select exists (select 1 from public.katalog_fragen f
                  where f.zielgruppe = p_zielgruppe and f.edition = p_edition and f.code = p_frage_code
                    and f.razina is not null and f.razina not like 'nac:%')
     and exists (select 1 from public.katalog_izdanje_status s where s.zielgruppe = p_zielgruppe and s.edition = p_edition and s.status = 'fertig');
$function$;
revoke all on function public.lista_zakljucana(text, text, text) from public;
grant execute on function public.lista_zakljucana(text, text, text) to authenticated;

CREATE OR REPLACE FUNCTION public.admin_ed_antwort_neu(p_zielgruppe text, p_edition text, p_frage_code text, p_name text, p_aliase text[], p_pv integer, p_quelle text)
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_sp text;
  v_code text;
  v_name text := trim(coalesce(p_name, ''));
  v_al text[] := array(select distinct trim(x) from unnest(coalesce(p_aliase, '{}')) x where trim(x) <> '' and lower(trim(x)) <> lower(trim(coalesce(p_name, ''))));
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if v_name = '' then raise exception 'editor:name_leer'; end if;
  if not exists (select 1 from public.katalog_fragen where zielgruppe = p_zielgruppe and edition = p_edition and code = p_frage_code) then
    raise exception 'editor:nicht_gefunden';
  end if;
  if public.lista_zakljucana(p_zielgruppe, p_edition, p_frage_code) then raise exception 'editor:lista_zakljucana'; end if; -- 14. 12.
  select sprache into v_sp from public.zielgruppen where id = p_zielgruppe;
  if exists (select 1 from public.katalog_antworten a join public.katalog_antworten_text t on t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = v_sp
              where a.edition = p_edition and a.zielgruppe = p_zielgruppe and a.frage_code = p_frage_code
                and (lower(t.name) = any (select lower(y) from unnest(v_name || v_al) y)
                     or exists (select 1 from unnest(t.aliase) z where lower(z) = any (select lower(y) from unnest(v_name || v_al) y)))) then
    raise exception 'editor:duplikat';
  end if;
  -- sljedeći broj: nikad ponovno iskorišten (i isključeni odgovori zadržavaju svoje šifre); 71-01b: preko SVIH skupina – ista šifra = isti odgovor
  select p_frage_code || '_' || lpad((coalesce(max(substring(code from '_(\d+)$')::int), 0) + 1)::text, 3, '0')
    into v_code
    from public.katalog_antworten where frage_code = p_frage_code;
  insert into public.katalog_antworten (edition, code, frage_code, status, jackpot, neu, version, qa, aktiv, geaendert, quelle_sprache, zielgruppe)
  values (p_edition, v_code, p_frage_code, 'Aktivno', false, 'editor', 1, 'neu', true, now(), v_sp, p_zielgruppe);
  insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, version, qa, geaendert)
  values (p_edition, p_zielgruppe, v_code, v_sp, v_name, v_al, p_pv, nullif(p_quelle, ''), 1, 'neu', now());
  perform public.admin_protokoll_schreiben('ed_antwort_neu', null, p_zielgruppe || ' ' || p_edition || ' ' || v_code,
          jsonb_build_object('name', v_name, 'aliase', v_al, 'pv', p_pv, 'quelle', p_quelle));
  return v_code;
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_ed_antwort_speichern(p_zielgruppe text, p_edition text, p_code text, p_name text, p_aliase text[], p_pv integer, p_quelle text)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_sp text;
  v_fc text;
  v_alt jsonb;
  v_name text := trim(coalesce(p_name, ''));
  v_al text[] := array(select distinct trim(x) from unnest(coalesce(p_aliase, '{}')) x where trim(x) <> '' and lower(trim(x)) <> lower(trim(coalesce(p_name, ''))));
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if v_name = '' then raise exception 'editor:name_leer'; end if;
  select sprache into v_sp from public.zielgruppen where id = p_zielgruppe;
  select a.frage_code, jsonb_build_object('name', t.name, 'aliase', t.aliase, 'pv', t.pv_monat, 'quelle', t.pv_quelle)
    into v_fc, v_alt
    from public.katalog_antworten a
    left join public.katalog_antworten_text t on t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = v_sp
   where a.zielgruppe = p_zielgruppe and a.edition = p_edition and a.code = p_code;
  if v_fc is null then raise exception 'editor:nicht_gefunden'; end if;
  -- 14. 12. (Kresimir): IR i zajednička pitanja – učestalost zaključana nakon objave (naziv i aliasi smiju se ispravljati)
  if (v_alt ->> 'pv')::int is distinct from p_pv and public.lista_zakljucana(p_zielgruppe, p_edition, v_fc) then
    raise exception 'editor:lista_zakljucana';
  end if;
  -- isti naziv ili alias već kod drugog aktivnog odgovora istog pitanja
  if exists (select 1 from public.katalog_antworten a join public.katalog_antworten_text t on t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = v_sp
              where a.edition = p_edition and a.zielgruppe = p_zielgruppe and a.frage_code = v_fc and a.code <> p_code and a.aktiv and a.status <> 'Neaktivno'
                and (lower(t.name) = any (select lower(y) from unnest(v_name || v_al) y)
                     or exists (select 1 from unnest(t.aliase) z where lower(z) = any (select lower(y) from unnest(v_name || v_al) y)))) then
    raise exception 'editor:duplikat';
  end if;
  insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, pv_monat, pv_quelle, version, qa, geaendert)
  values (p_edition, p_zielgruppe, p_code, v_sp, v_name, v_al, p_pv, nullif(p_quelle, ''), 1, 'neu', now())
  on conflict (edition, zielgruppe, code, sprache) do update
     set name = excluded.name, aliase = excluded.aliase, pv_monat = excluded.pv_monat, pv_quelle = excluded.pv_quelle,
         version = public.katalog_antworten_text.version + 1, geaendert = now();
  -- pv je isti za sve jezike odgovora (pravilo: prepisuje se iz izvornog jezika)
  update public.katalog_antworten_text set pv_monat = p_pv, pv_quelle = nullif(p_quelle, ''), geaendert = now()
   where edition = p_edition and zielgruppe = p_zielgruppe and code = p_code and sprache <> v_sp;
  perform public.admin_protokoll_schreiben('ed_antwort', null, p_zielgruppe || ' ' || p_edition || ' ' || p_code,
          jsonb_build_object('alt', v_alt, 'neu', jsonb_build_object('name', v_name, 'aliase', v_al, 'pv', p_pv, 'quelle', p_quelle)));
end;
$function$;

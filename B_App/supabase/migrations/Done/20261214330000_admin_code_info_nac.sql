-- 87-11: admin_code_info prepoznaje i nacionalne šifre GG.PP.<ISO>nn (npr. 01.04.HR01) bez retka u inhalt_codes
CREATE OR REPLACE FUNCTION public.admin_code_info(p_code text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_code text := btrim(coalesce(p_code, ''));
  v_art  text;
  v_kod  text;
  v      jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select c.art into v_art from public.inhalt_codes c where c.code = v_code;
  if v_art is null then
    -- šifre koje registar ne vodi zasebno (npr. stari zapis) – po obliku
    v_art := case when v_code ~ '^\d{2}\.\d{2}\.([A-Z]{2})?\d{2}$' then 'katalog_frage'
                  when v_code ~ '^\d{2}\.\d{2}\.([A-Z]{2})?\d{2}_\d+$' then 'katalog_antwort'
                  when v_code ~ '^D-' then 'duell_frage'
                  when v_code ~ '^W-\d{2}-\d{4}$' then 'lern_begriff' end;
  end if;
  if v_art is null then raise exception 'admin:code_unbekannt'; end if;

  if v_art in ('katalog_frage', 'katalog_antwort') then
    v_kod := case when v_art = 'katalog_antwort' then split_part(v_code, '_', 1) else v_code end;
    select jsonb_agg(z order by z ->> 'ord', z ->> 'code', z ->> 'sprache') into v from (
      select jsonb_build_object('ord', '0', 'code', t.code, 'teil', 'frage', 'sprache', t.sprache, 'text', t.frage, 'zusatz', t.grenzen,
                                'qa', t.qa, 'edition', t.edition, 'zielgruppe', t.zielgruppe) z
        from public.katalog_fragen_text t where t.code = v_kod
      union all
      select jsonb_build_object('ord', '1', 'code', t.code, 'teil', 'antwort', 'sprache', t.sprache, 'text', t.name, 'zusatz', null,
                                'qa', t.qa, 'edition', t.edition, 'zielgruppe', t.zielgruppe)
        from public.katalog_antworten_text t
        join public.katalog_antworten a on a.edition = t.edition and a.zielgruppe = t.zielgruppe and a.code = t.code
       where (v_art = 'katalog_antwort' and t.code = v_code) or (v_art = 'katalog_frage' and a.frage_code = v_kod)
    ) x(z);
  elsif v_art in ('duell_frage', 'duell_option') then
    v_kod := case when v_art = 'duell_option' then (select o.frage_id from public.duell_optionen o where o.code = v_code) else v_code end;
    select jsonb_agg(z order by z ->> 'code', z ->> 'sprache') into v from (
      select jsonb_build_object('code', t.code, 'teil', 'frage', 'sprache', t.sprache, 'text', t.text, 'zusatz', null, 'qa', t.qa) z
        from public.duell_texte t where t.code = v_kod
      union all
      select jsonb_build_object('code', t.code, 'teil', case when o.richtig then 'richtig' else 'option' end, 'sprache', t.sprache,
                                'text', t.text, 'zusatz', t.erklaerung, 'qa', t.qa)
        from public.duell_optionen o join public.duell_texte t on t.code = o.code where o.frage_id = v_kod
    ) x(z);
  else
    v_kod := case v_art when 'lern_satz' then (select s.kod from public.lern_saetze s where s.satz_id = v_code limit 1)
                        when 'lern_frage' then (select f.kod from public.lern_fragen f where f.frage_id = v_code)
                        else v_code end;
    select jsonb_agg(z order by z ->> 'ord', z ->> 'code', z ->> 'sprache') into v from (
      select jsonb_build_object('ord', '0', 'code', w.kod, 'teil', 'wort', 'sprache', w.sprache, 'text', coalesce(w.anzeige, w.lema),
                                'zusatz', array_to_string(w.falsch, ' · '), 'qa', w.qa) z
        from public.lern_woerter w where w.kod = v_kod
      union all
      select jsonb_build_object('ord', '1', 'code', s.satz_id, 'teil', 'satz', 'sprache', s.sprache, 'text', s.satz,
                                'zusatz', (select string_agg(a ->> 'form', ' · ') from jsonb_array_elements(s.ablenker) a), 'qa', s.qa)
        from public.lern_saetze s where s.kod = v_kod
      union all
      select jsonb_build_object('ord', '2', 'code', t.frage_id, 'teil', 'beschreibung', 'sprache', t.sprache, 'text', t.text,
                                'zusatz', null, 'qa', t.qa)
        from public.lern_fragen f join public.lern_fragen_text t on t.frage_id = f.frage_id where f.kod = v_kod
    ) x(z);
  end if;

  if v is null then raise exception 'admin:code_unbekannt'; end if;
  return jsonb_build_object('code', v_code, 'art', v_art, 'zeilen', v);
end;
$function$
;

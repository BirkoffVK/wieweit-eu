-- Sprint 71-01b (Kresimir 7. 12. 2026): šifra pitanja i odgovora jedinstvena unutar ciljne skupine (preduvjet za 71-04b kopiranje u skupinu).
-- Skripta: supabase/alati/sprint71_01b.py (definicije funkcija iz baze). Jedna transakcija.
--   * zielgruppe i u tekstovima pitanja/odgovora i objavama; ključevi (edition, zielgruppe, code); kaskada pri brisanju i promjeni
--   * code_uidx po skupini; broj nove šifre odgovora globalan po pitanju (ista šifra = isti odgovor u svim skupinama)
--   * funkcije i pogledi spajaju i po skupini; kat_id funkcije traže pitanje po kat_id (nosi skupinu)
--   * Übersetzung: šifra jednom; upis u sve skupine s tom šifrom kojima jezik nedostaje (postojeći tekst se ne prepisuje)
--   * katalog_antwort_text(šifra, jezik[, kat_id]) – s pitanjem točna skupina, bez njega skupina na jeziku upita
begin;

-- 1) skupina u tekstovima i objavama (iz roditelja)
alter table public.katalog_fragen_text    add column if not exists zielgruppe text references public.zielgruppen (id);
alter table public.katalog_antworten_text add column if not exists zielgruppe text references public.zielgruppen (id);
alter table public.katalog_objave         add column if not exists zielgruppe text references public.zielgruppen (id);
update public.katalog_fragen_text t    set zielgruppe = f.zielgruppe from public.katalog_fragen f    where f.edition = t.edition and f.code = t.code and t.zielgruppe is null;
update public.katalog_antworten_text t set zielgruppe = a.zielgruppe from public.katalog_antworten a where a.edition = t.edition and a.code = t.code and t.zielgruppe is null;
update public.katalog_objave t         set zielgruppe = f.zielgruppe from public.katalog_fragen f    where f.edition = t.edition and f.code = t.code and t.zielgruppe is null;
alter table public.katalog_fragen_text    alter column zielgruppe set not null;
alter table public.katalog_antworten_text alter column zielgruppe set not null;
alter table public.katalog_objave         alter column zielgruppe set not null;

-- 2) ključevi sa skupinom
alter table public.katalog_fragen_text    drop constraint katalog_fragen_text_edition_code_fkey;
alter table public.katalog_antworten      drop constraint katalog_antworten_edition_frage_code_fkey;
alter table public.katalog_antworten_text drop constraint katalog_antworten_text_edition_code_fkey;
alter table public.katalog_objave         drop constraint katalog_objave_edition_code_fkey;
alter table public.katalog_fragen         drop constraint katalog_fragen_pkey,         add constraint katalog_fragen_pkey         primary key (edition, zielgruppe, code);
alter table public.katalog_antworten      drop constraint katalog_antworten_pkey,      add constraint katalog_antworten_pkey      primary key (edition, zielgruppe, code);
alter table public.katalog_fragen_text    drop constraint katalog_fragen_text_pkey,    add constraint katalog_fragen_text_pkey    primary key (edition, zielgruppe, code, sprache);
alter table public.katalog_antworten_text drop constraint katalog_antworten_text_pkey, add constraint katalog_antworten_text_pkey primary key (edition, zielgruppe, code, sprache);
alter table public.katalog_objave         drop constraint katalog_objave_pkey,         add constraint katalog_objave_pkey         primary key (edition, zielgruppe, code, spiel, tag);
alter table public.katalog_fragen_text    add constraint katalog_fragen_text_frage_fkey     foreign key (edition, zielgruppe, code)
  references public.katalog_fragen (edition, zielgruppe, code) on delete cascade on update cascade;
alter table public.katalog_antworten      add constraint katalog_antworten_frage_fkey       foreign key (edition, zielgruppe, frage_code)
  references public.katalog_fragen (edition, zielgruppe, code) on delete cascade on update cascade;
alter table public.katalog_antworten_text add constraint katalog_antworten_text_antwort_fkey foreign key (edition, zielgruppe, code)
  references public.katalog_antworten (edition, zielgruppe, code) on delete cascade on update cascade;
alter table public.katalog_objave         add constraint katalog_objave_frage_fkey          foreign key (edition, zielgruppe, code)
  references public.katalog_fragen (edition, zielgruppe, code) on delete cascade on update cascade;

-- 3) šifra jedinstvena unutar skupine
drop index if exists public.katalog_fragen_code_uidx;
drop index if exists public.katalog_antworten_code_uidx;
create unique index katalog_fragen_code_uidx    on public.katalog_fragen (zielgruppe, code);
create unique index katalog_antworten_code_uidx on public.katalog_antworten (zielgruppe, code);
drop index if exists public.katalog_antworten_frage;
drop index if exists public.katalog_antworten_frage_idx;
create index katalog_antworten_frage_idx on public.katalog_antworten (edition, zielgruppe, frage_code);
create index if not exists katalog_antworten_frage_code_idx on public.katalog_antworten (frage_code);

-- 4) redak bez skupine: skupina roditelja samo ako je jednoznačna (stari pozivi), inače greška
drop trigger if exists katalog_antworten_zielgruppe on public.katalog_antworten;
drop function if exists public.katalog_antworten_zielgruppe_setzen();
create or replace function public.katalog_zielgruppe_setzen()
returns trigger language plpgsql set search_path = ''
as $$
declare
  v text[];
begin
  if new.zielgruppe is null then
    if tg_table_name = 'katalog_antworten' then
      select array_agg(f.zielgruppe) into v from public.katalog_fragen f where f.edition = new.edition and f.code = new.frage_code;
    elsif tg_table_name = 'katalog_antworten_text' then
      select array_agg(a.zielgruppe) into v from public.katalog_antworten a where a.edition = new.edition and a.code = new.code;
    else
      select array_agg(f.zielgruppe) into v from public.katalog_fragen f where f.edition = new.edition and f.code = new.code;
    end if;
    if cardinality(v) > 1 then raise exception 'katalog: skupina nije jednoznačna (% %) – navedi zielgruppe', new.edition, new.code; end if;
    new.zielgruppe := v[1];
  end if;
  return new;
end;
$$;
create trigger katalog_zielgruppe before insert on public.katalog_antworten      for each row execute function public.katalog_zielgruppe_setzen();
create trigger katalog_zielgruppe before insert on public.katalog_antworten_text for each row execute function public.katalog_zielgruppe_setzen();
create trigger katalog_zielgruppe before insert on public.katalog_fragen_text    for each row execute function public.katalog_zielgruppe_setzen();
create trigger katalog_zielgruppe before insert on public.katalog_objave         for each row execute function public.katalog_zielgruppe_setzen();

-- 5) pogledi
create or replace view public.katalog_fragen_spiel as WITH top5 AS (
         SELECT a.edition,
            a.zielgruppe,
            a.frage_code AS code,
            (array_agg(t.pv_monat ORDER BY t.pv_monat DESC))[1:5] AS pv
           FROM (((katalog_antworten a
             JOIN katalog_fragen f0 ON (((f0.edition = a.edition) AND (f0.zielgruppe = a.zielgruppe) AND (f0.code = a.frage_code))))
             LEFT JOIN zielgruppen z ON ((z.id = f0.zielgruppe)))
             JOIN katalog_antworten_text t ON (((t.edition = a.edition) AND (t.zielgruppe = a.zielgruppe) AND (t.code = a.code) AND (t.sprache = COALESCE(z.sprache, 'de'::text)))))
          WHERE (t.pv_monat IS NOT NULL)
          GROUP BY a.edition, a.zielgruppe, a.frage_code
        ), rang AS (
         SELECT f_1.edition,
            f_1.zielgruppe,
            f_1.code,
            (((row_number() OVER (PARTITION BY f_1.zielgruppe, f_1.edition ORDER BY f_1.leichtigkeit DESC, COALESCE(p.pv[((cardinality(p.pv) / 2) + 1)], 0) DESC, f_1.code))::numeric - 0.5) / (count(*) OVER (PARTITION BY f_1.zielgruppe, f_1.edition))::numeric) AS p
           FROM (katalog_fragen f_1
             LEFT JOIN top5 p ON (((p.edition = f_1.edition) AND (p.zielgruppe = f_1.zielgruppe) AND (p.code = f_1.code))))
          WHERE ((f_1.leichtigkeit IS NOT NULL) AND (f_1.status = 'bereit'::text) AND f_1.freigabe AND f_1.aktiv)
        )
 SELECT f.kat_id,
    f.edition,
    f.code,
    COALESCE(f.bereich, g.bereich) AS bereich,
    COALESCE((f.meta ->> 'schwierigkeit'::text),
        CASE
            WHEN (r.p IS NULL) THEN 'mittel'::text
            WHEN (r.p < (4.0 / (7)::numeric)) THEN 'leicht'::text
            WHEN (r.p < (6.0 / (7)::numeric)) THEN 'mittel'::text
            ELSE 'schwer'::text
        END) AS stufe,
    f.untergruppe AS basis,
    f.kurzliste,
    COALESCE(f.typ, 'geschlossen'::text) AS typ,
    f.zielgruppe
   FROM ((katalog_fragen f
     LEFT JOIN katalog_gruppen g ON (((g.edition = f.edition) AND (g.kod = f.gruppe))))
     LEFT JOIN rang r ON (((r.edition = f.edition) AND (r.zielgruppe = f.zielgruppe) AND (r.code = f.code))))
  WHERE ((f.status = 'bereit'::text) AND f.freigabe AND f.aktiv);
create or replace view public.katalog_antworten_spiel as WITH a AS (
         SELECT a_1.edition,
            a_1.zielgruppe,
            a_1.frage_code,
            a_1.code,
            a_1.jackpot,
            t.name,
            t.aliase,
            t.pv_monat,
            sum(t.pv_monat) OVER (PARTITION BY a_1.edition, a_1.zielgruppe, a_1.frage_code) AS summe
           FROM (katalog_antworten a_1
             JOIN katalog_antworten_text t ON (((t.edition = a_1.edition) AND (t.zielgruppe = a_1.zielgruppe) AND (t.code = a_1.code) AND (t.sprache = 'de'::text))))
          WHERE ((a_1.status <> 'Neaktivno'::text) AND a_1.aktiv)
        )
 SELECT edition,
    frage_code,
    code,
    name,
    aliase,
    jackpot,
        CASE
            WHEN ((pv_monat IS NULL) OR (COALESCE(summe, (0)::bigint) <= 0)) THEN 0.95
            ELSE round((LEAST((0.95)::double precision, GREATEST((0.05)::double precision, ((1)::double precision - ((ln(((1)::numeric + ((100.0 * (pv_monat)::numeric) / (summe)::numeric))))::double precision / ln((101)::double precision))))))::numeric, 3)
        END AS seltenheit,
    zielgruppe
   FROM a;

-- 6) funkcije
-- admin_code_info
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
    v_art := case when v_code ~ '^\d{2}\.\d{2}\.\d{2}$' then 'katalog_frage'
                  when v_code ~ '^\d{2}\.\d{2}\.\d{2}_\d+$' then 'katalog_antwort'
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
$function$;

-- admin_ed_antwort_neu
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

-- admin_ed_antwort_speichern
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

-- admin_ed_frage
CREATE OR REPLACE FUNCTION public.admin_ed_frage(p_zielgruppe text, p_edition text, p_code text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_sp text;
  v jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select sprache into v_sp from public.zielgruppen where id = p_zielgruppe;
  select jsonb_build_object(
           'zielgruppe', f.zielgruppe, 'sprache', v_sp, 'edition', f.edition, 'code', f.code, 'kat_id', f.kat_id, 'gruppe', f.gruppe,
           'frage', ft.frage, 'grenzen', ft.grenzen, 'geltung', f.geltung, 'art', f.antworten_art, 'status', f.status,
           'freigabe', f.freigabe, 'aktiv', f.aktiv, 'stufe', st.stufe,
           'antworten', coalesce((
             select jsonb_agg(jsonb_build_object('code', a.code, 'name', t.name, 'aliase', to_jsonb(coalesce(t.aliase, '{}')),
                                                 'pv', t.pv_monat, 'quelle', t.pv_quelle, 'aktiv', a.aktiv and a.status <> 'Neaktivno',
                                                 'neu', a.neu, 'jackpot', a.jackpot)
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
$function$;

-- admin_ed_frage_speichern
CREATE OR REPLACE FUNCTION public.admin_ed_frage_speichern(p_zielgruppe text, p_edition text, p_code text, p_frage text, p_grenzen text, p_geltung text, p_art text, p_freigabe boolean)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_sp text;
  v_alt jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if coalesce(trim(p_frage), '') = '' then raise exception 'editor:frage_leer'; end if;
  select sprache into v_sp from public.zielgruppen where id = p_zielgruppe;
  select jsonb_build_object('frage', ft.frage, 'grenzen', ft.grenzen, 'geltung', f.geltung, 'art', f.antworten_art, 'freigabe', f.freigabe)
    into v_alt
    from public.katalog_fragen f
    left join public.katalog_fragen_text ft on ft.edition = f.edition and ft.zielgruppe = f.zielgruppe and ft.code = f.code and ft.sprache = v_sp
   where f.zielgruppe = p_zielgruppe and f.edition = p_edition and f.code = p_code;
  if v_alt is null then raise exception 'editor:nicht_gefunden'; end if;
  update public.katalog_fragen
     set geltung = nullif(trim(p_geltung), ''), antworten_art = nullif(trim(p_art), ''), freigabe = coalesce(p_freigabe, freigabe),
         version = version + 1, geaendert = now()
   where zielgruppe = p_zielgruppe and edition = p_edition and code = p_code;
  insert into public.katalog_fragen_text (edition, zielgruppe, code, sprache, frage, grenzen, frage_quelle, version, qa, geaendert)
  values (p_edition, p_zielgruppe, p_code, v_sp, trim(p_frage), nullif(trim(p_grenzen), ''), 'editor', 1, 'neu', now())
  on conflict (edition, zielgruppe, code, sprache) do update
     set frage = excluded.frage, grenzen = excluded.grenzen, version = public.katalog_fragen_text.version + 1, geaendert = now();
  perform public.admin_protokoll_schreiben('ed_frage', null, p_zielgruppe || ' ' || p_edition || ' ' || p_code,
          jsonb_build_object('alt', v_alt, 'neu', jsonb_build_object('frage', p_frage, 'grenzen', p_grenzen, 'geltung', p_geltung, 'art', p_art, 'freigabe', p_freigabe)));
end;
$function$;

-- admin_ed_fragen
CREATE OR REPLACE FUNCTION public.admin_ed_fragen(p_zielgruppe text, p_edition text DEFAULT NULL::text, p_gruppe text DEFAULT NULL::text, p_suche text DEFAULT NULL::text, p_status text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_sp text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select sprache into v_sp from public.zielgruppen where id = p_zielgruppe;
  return coalesce((
    select jsonb_agg(jsonb_build_object(
             'edition', f.edition, 'code', f.code, 'gruppe', f.gruppe, 'frage', ft.frage,
             'geltung', f.geltung, 'art', f.antworten_art, 'freigabe', f.freigabe, 'aktiv', f.aktiv,
             'antworten', x.aktiv, 'inaktiv', x.inaktiv, 'ohne_pv', x.ohne_pv, 'stufe', st.stufe)
           order by f.code)
      from public.katalog_fragen f
      left join public.katalog_fragen_text ft on ft.edition = f.edition and ft.zielgruppe = f.zielgruppe and ft.code = f.code and ft.sprache = v_sp
      left join public.katalog_stufen st on st.kat_id = f.kat_id
      cross join lateral (
        select count(*) filter (where a.aktiv and a.status <> 'Neaktivno') as aktiv,
               count(*) filter (where not a.aktiv or a.status = 'Neaktivno') as inaktiv,
               count(*) filter (where a.aktiv and a.status <> 'Neaktivno' and (t.pv_monat is null or t.pv_monat <= 1)) as ohne_pv
          from public.katalog_antworten a
          left join public.katalog_antworten_text t on t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = v_sp
         where a.edition = f.edition and a.zielgruppe = f.zielgruppe and a.frage_code = f.code) x
     where f.zielgruppe = p_zielgruppe
       and (p_edition is null or p_edition = '' or f.edition = p_edition)
       and (p_gruppe is null or p_gruppe = '' or f.gruppe = p_gruppe)
       and (p_suche is null or p_suche = '' or f.code ilike p_suche || '%' or ft.frage ilike '%' || p_suche || '%')
       and (p_status is null or p_status = ''
            or (p_status = 'freigabe' and f.freigabe) or (p_status = 'ohne_freigabe' and not f.freigabe)
            or (p_status = 'ohne_pv' and x.ohne_pv > 0) or (p_status = 'wenige' and x.aktiv < 25))), '[]'::jsonb);
end;
$function$;

-- admin_fragen_uebersicht
CREATE OR REPLACE FUNCTION public.admin_fragen_uebersicht(p_sprache text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'sprache', p_sprache,
    'duell', coalesce((
      select jsonb_agg(jsonb_build_object(
               'gruppe', g.kod, 'name', g.name, 'bereich', g.bereich,
               'aktiv', coalesce(d.aktiv, 0), 'nie', coalesce(d.nie, 0), 'leicht', coalesce(d.leicht, 0), 'mittel', coalesce(d.mittel, 0),
               'schwer', coalesce(d.schwer, 0), 'master', coalesce(m.n, 0)) order by g.kod)
        from public.katalog_gruppen g
        left join (select f.thema,
                          count(*) filter (where f.aktiv) as aktiv,
                          count(*) filter (where f.aktiv and f.gespielt = 0) as nie,
                          count(*) filter (where f.aktiv and f.schwierigkeit = 'leicht') as leicht,
                          count(*) filter (where f.aktiv and f.schwierigkeit = 'mittel') as mittel,
                          count(*) filter (where f.aktiv and f.schwierigkeit = 'schwer') as schwer
                     from public.duell_fragen f
                     join public.duell_texte t on t.code = f.id and t.sprache = p_sprache
                    where not f.test
                    group by f.thema) d on d.thema = g.kod
        left join (select f.thema, count(*) as n from public.duell_fragen f
                    where f.aktiv and not f.test group by f.thema) m on m.thema = g.kod
       where g.edition = '01' and g.ober is null), '[]'::jsonb),
    'katalog', coalesce((
      select jsonb_agg(jsonb_build_object(
               'gruppe', g.kod, 'name', g.name, 'bereich', g.bereich,
               'fragen', coalesce(k.fragen, 0), 'bereit', coalesce(k.bereit, 0), 'text', coalesce(k.text, 0),
               'antworten', coalesce(a.antworten, 0), 'antworten_text', coalesce(a.text, 0)) order by g.kod)
        from public.katalog_gruppen g
        left join (select f.gruppe,
                          count(*) as fragen,
                          count(*) filter (where f.status = 'bereit' and f.freigabe and f.aktiv) as bereit,
                          count(*) filter (where exists (select 1 from public.katalog_fragen_text t
                                                          where t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code and t.sprache = p_sprache)) as text
                     from public.katalog_fragen f
                    group by f.gruppe) k on k.gruppe = g.kod
        -- 63-07a: aktivni odgovori i koliko ih ima tekst na ovom jeziku
        left join (select f.gruppe,
                          count(*) as antworten,
                          count(*) filter (where exists (select 1 from public.katalog_antworten_text t
                                                          where t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = p_sprache)) as text
                     from public.katalog_antworten a
                     join public.katalog_fragen f on f.edition = a.edition and f.zielgruppe = a.zielgruppe and f.code = a.frage_code
                    where a.aktiv and a.status <> 'Neaktivno' and f.aktiv
                    group by f.gruppe) a on a.gruppe = g.kod
       where g.edition = '01' and g.ober is null), '[]'::jsonb),
    'lernen', coalesce((
      select jsonb_agg(jsonb_build_object(
               'linie', b.podrucje, 'begriffe', b.n,
               'woerter', (select count(*) from public.lern_woerter w join public.lern_begriffe x on x.kod = w.kod
                            where x.podrucje = b.podrucje and x.aktiv and w.aktiv and w.sprache = p_sprache),
               'saetze', (select count(*) from public.lern_saetze s join public.lern_begriffe x on x.kod = s.kod
                           where x.podrucje = b.podrucje and x.aktiv and s.aktiv and s.sprache = p_sprache),
               'beschreibungen', (select count(*) from public.lern_fragen_text ft join public.lern_fragen f on f.frage_id = ft.frage_id
                                   join public.lern_begriffe x on x.kod = f.kod
                                   where x.podrucje = b.podrucje and x.aktiv and ft.aktiv and ft.sprache = p_sprache)) order by b.podrucje)
        from (select podrucje, count(*) as n from public.lern_begriffe where aktiv group by podrucje) b), '[]'::jsonb));
end;
$function$;

-- admin_uebersetzen_offen
CREATE OR REPLACE FUNCTION public.admin_uebersetzen_offen(p_art text, p_sprache text, p_limit integer DEFAULT 200, p_nach text DEFAULT NULL::text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_lim int := greatest(1, least(coalesce(p_limit, 200), 1000));
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_sprache is null or p_sprache !~ '^[a-z]{2}$' then raise exception 'admin:sprache'; end if;

  if p_art = 'katalog_antwort' then
    -- po pitanju (pitanje jednom kao naslov); cijela pitanja dok se ne skupi ~limit odgovora
    -- 71-01b: šifra jednom i kad je u više skupina (izvor: de-DE prednost); upis ide u sve skupine kojima jezik nedostaje
    return coalesce((
      select jsonb_agg(jsonb_build_object(
               'code', q.code, 'frage', q.texte,
               'antworten', q.antworten) order by q.code)
        from (
          select q0.*, sum(q0.n) over (order by q0.code) as kum
            from (
              select distinct on (f.code) f.code,
                     (select jsonb_object_agg(t.sprache, t.frage) from public.katalog_fragen_text t
                       where t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code and t.sprache in ('de', 'hr', 'en')) as texte,
                     o.antworten, o.n
                from public.katalog_fragen f
                cross join lateral (
                  select count(*) as n,
                         jsonb_agg(jsonb_build_object('code', a.code,
                           'texte', (select jsonb_object_agg(t.sprache, t.name) from public.katalog_antworten_text t
                                      where t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache in ('de', 'hr', 'en')))
                           order by a.code) as antworten
                    from public.katalog_antworten a
                   where a.edition = f.edition and a.zielgruppe = f.zielgruppe and a.frage_code = f.code and a.aktiv and a.status <> 'Neaktivno'
                     and not exists (select 1 from public.katalog_antworten_text t
                                      where t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = p_sprache)) o
               where f.aktiv and o.n > 0 and (p_nach is null or f.code > p_nach)
               order by f.code, (f.zielgruppe = 'de-DE') desc, f.zielgruppe) q0) q
       where q.kum - q.n < v_lim), '[]'::jsonb);

  elsif p_art = 'katalog_frage' then
    return coalesce((
      select jsonb_agg(jsonb_build_object('code', x.code, 'texte', x.texte) order by x.code)
        from (select distinct on (f.code) f.code,
                     (select jsonb_object_agg(t.sprache, jsonb_build_object('frage', t.frage, 'grenzen', t.grenzen))
                        from public.katalog_fragen_text t
                       where t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code and t.sprache in ('de', 'hr', 'en')) as texte
                from public.katalog_fragen f
               where f.aktiv and (p_nach is null or f.code > p_nach)
                 and not exists (select 1 from public.katalog_fragen_text t
                                  where t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code and t.sprache = p_sprache)
               order by f.code, (f.zielgruppe = 'de-DE') desc, f.zielgruppe limit v_lim) x), '[]'::jsonb);

  elsif p_art = 'duell' then
    -- limit = broj pitanja (svako s 4 odgovora i objašnjenjima)
    return coalesce((
      select jsonb_agg(jsonb_build_object(
               'code', x.id, 'typ', x.typ,
               'texte', (select jsonb_object_agg(t.sprache, t.text) from public.duell_texte t
                          where t.code = x.id and t.sprache in ('de', 'hr', 'en')),
               'optionen', (select jsonb_agg(jsonb_build_object('code', o.code, 'richtig', o.richtig,
                              'texte', (select jsonb_object_agg(t.sprache, jsonb_build_object('text', t.text, 'erklaerung', t.erklaerung))
                                          from public.duell_texte t where t.code = o.code and t.sprache in ('de', 'hr', 'en')))
                              order by o.nr)
                              from public.duell_optionen o where o.frage_id = x.id)) order by x.id)
        from (select d.id, d.typ from public.duell_fragen d
               where d.aktiv and not d.test and (p_nach is null or d.id > p_nach)
                 and not exists (select 1 from public.duell_texte t where t.code = d.id and t.sprache = p_sprache)
               order by d.id limit least(v_lim, 200)) x), '[]'::jsonb);
  end if;
  raise exception 'admin:art';
end;
$function$;

-- admin_uebersetzen_stand
CREATE OR REPLACE FUNCTION public.admin_uebersetzen_stand(p_sprache text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'katalog_antwort', (select jsonb_build_object('gesamt', count(*),
                          'fertig', count(*) filter (where exists (select 1 from public.katalog_antworten_text t
                                                                    where t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = p_sprache)))
                          from public.katalog_antworten a
                          join public.katalog_fragen f on f.edition = a.edition and f.zielgruppe = a.zielgruppe and f.code = a.frage_code
                         where a.aktiv and a.status <> 'Neaktivno' and f.aktiv),
    'katalog_frage', (select jsonb_build_object('gesamt', count(*),
                        'fertig', count(*) filter (where exists (select 1 from public.katalog_fragen_text t
                                                                  where t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code and t.sprache = p_sprache)))
                        from public.katalog_fragen f where f.aktiv),
    'duell', (select jsonb_build_object('gesamt', count(*),
                'fertig', count(*) filter (where exists (select 1 from public.duell_texte t where t.code = d.id and t.sprache = p_sprache)))
                from public.duell_fragen d where d.aktiv and not d.test),
    'lernen', (select jsonb_build_object('gesamt', count(*),
                 'fertig', count(*) filter (where exists (select 1 from public.lern_woerter w where w.kod = b.kod and w.sprache = p_sprache)))
                 from public.lern_begriffe b where b.aktiv),
    -- 64-03c: rečenice kolodvora (izvor = tekst na jeziku igre)
    'netz', (select jsonb_build_object('gesamt', count(*),
               'fertig', count(*) filter (where exists (select 1 from public.netz_texte z
                                                         where z.spiel = x.spiel and z.ort = x.ort and z.sprache = p_sprache and z.text <> '')))
               from public.netz_texte x
               join public.spiele s on s.id = x.spiel
               join public.netz_orte o on o.spiel = x.spiel and o.id = x.ort and o.aktiv
              where x.sprache = left(s.sprache, 2) and x.text <> ''));
end;
$function$;

-- admin_uebersetzung_speichern
CREATE OR REPLACE FUNCTION public.admin_uebersetzung_speichern(p_art text, p_sprache text, p_zeilen jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  n int := 0;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_sprache is null or p_sprache !~ '^[a-z]{2}$' then raise exception 'admin:sprache'; end if;

  if p_art = 'katalog_antwort' then
    -- 71-01b: u sve skupine s tom šifrom kojima jezik nedostaje (prilagođeni tekst druge skupine se ne prepisuje)
    insert into public.katalog_antworten_text as t (edition, zielgruppe, code, sprache, name, qa)
    select a.edition, a.zielgruppe, a.code, p_sprache, btrim(z ->> 'text'), 'ki'
      from jsonb_array_elements(p_zeilen) z
      join public.katalog_antworten a on a.code = z ->> 'code'
     where coalesce(btrim(z ->> 'text'), '') <> ''
    on conflict (edition, zielgruppe, code, sprache) do nothing;
    get diagnostics n = row_count;
  elsif p_art = 'katalog_frage' then
    insert into public.katalog_fragen_text as t (edition, zielgruppe, code, sprache, frage, grenzen, qa)
    select f.edition, f.zielgruppe, f.code, p_sprache, btrim(z ->> 'text'), nullif(btrim(coalesce(z ->> 'erklaerung', '')), ''), 'ki'
      from jsonb_array_elements(p_zeilen) z
      join public.katalog_fragen f on f.code = z ->> 'code'
     where coalesce(btrim(z ->> 'text'), '') <> ''
    on conflict (edition, zielgruppe, code, sprache) do nothing;
    get diagnostics n = row_count;
  elsif p_art = 'duell' then
    insert into public.duell_texte as t (code, sprache, text, erklaerung, qa)
    select z ->> 'code', p_sprache, btrim(z ->> 'text'), nullif(btrim(coalesce(z ->> 'erklaerung', '')), ''), 'ki'
      from jsonb_array_elements(p_zeilen) z
     where coalesce(btrim(z ->> 'text'), '') <> ''
       and (exists (select 1 from public.duell_fragen d where d.id = z ->> 'code')
            or exists (select 1 from public.duell_optionen o where o.code = z ->> 'code'))
    on conflict (code, sprache) do update set text = excluded.text, erklaerung = excluded.erklaerung, qa = 'ki', version = t.version + 1, geaendert = now();
    get diagnostics n = row_count;
  else
    raise exception 'admin:art';
  end if;
  perform public.admin_protokoll_schreiben('uebersetzt', null, p_art, jsonb_build_object('sprache', p_sprache, 'n', n));
  return jsonb_build_object('gespeichert', n);
end;
$function$;

-- fragen_texte
CREATE OR REPLACE FUNCTION public.fragen_texte(p_ids text[], p_sprache text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  select coalesce(jsonb_object_agg(q.id, jsonb_strip_nulls(jsonb_build_object('frage', t.frage, 'grenzen', t.grenzen))), '{}'::jsonb)
    from unnest(coalesce(p_ids, '{}')) as q (id)
    join public.katalog_fragen f on f.kat_id = q.id
    join public.katalog_fragen_text t on t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code and t.sprache = left(p_sprache, 2)
   where cardinality(p_ids) <= 2000;
$function$;

-- katalog_antwort_kod
CREATE OR REPLACE FUNCTION public.katalog_antwort_kod(p_question text, p_name text, p_sprache text DEFAULT 'de'::text)
 RETURNS text
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select a.code
    from public.katalog_fragen f
    join public.katalog_antworten a on a.edition = f.edition and a.zielgruppe = f.zielgruppe and a.frage_code = f.code
    join public.katalog_antworten_text t on t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = p_sprache
   where f.kat_id = p_question
     and (t.name = p_name or p_name = any (t.aliase))
   order by (t.name = p_name) desc
   limit 1;
$function$;

-- katalog_antwort_neu
CREATE OR REPLACE FUNCTION public.katalog_antwort_neu(p_question text, p_name text, p_upis text, p_sprache text DEFAULT 'de'::text)
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_ed text;
  v_zg text;
  v_fc text;
  v_kod text;
  v_nr int;
begin
  if p_question is null or coalesce(btrim(p_name), '') = '' then return null; end if;
  select f.edition, f.zielgruppe, f.code into v_ed, v_zg, v_fc from public.katalog_fragen f where f.kat_id = p_question;
  if v_fc is null then return null; end if;
  -- 1. već postoji (naziv ili alias, na jeziku upisa)
  v_kod := public.katalog_antwort_kod(p_question, p_name, p_sprache);
  if v_kod is not null then return v_kod; end if;
  -- 2. sljedeća slobodna šifra preko svih skupina (ista šifra = isti odgovor); zaključavanje po pitanju
  perform pg_advisory_xact_lock(hashtext('katalog_antwort:' || v_fc));
  select coalesce(max(nullif(substring(a.code from '_(\d+)$'), '')::int), 0) + 1 into v_nr
    from public.katalog_antworten a where a.frage_code = v_fc;
  v_kod := v_fc || '_' || lpad(v_nr::text, 3, '0');
  insert into public.katalog_antworten (edition, zielgruppe, code, frage_code, status, jackpot, neu, aktiv, quelle_sprache)
  values (v_ed, v_zg, v_kod, v_fc, 'Aktivno', false, 'spieler', true, p_sprache);
  insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, pv_quelle, qa)
  values (v_ed, v_zg, v_kod, p_sprache, btrim(p_name),
          case when p_upis is not null and lower(btrim(p_upis)) <> lower(btrim(p_name)) then array[btrim(p_upis)] else '{}' end,
          'spieler', 'neu');
  return v_kod;
end;
$function$;

-- katalog_frage_text
CREATE OR REPLACE FUNCTION public.katalog_frage_text(p_question text, p_sprache text)
 RETURNS text
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select t.frage
    from public.katalog_fragen f
    join public.katalog_fragen_text t on t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code and t.sprache = p_sprache
   where p_question is not null and f.kat_id = p_question;
$function$;

-- katalog_kod_der_frage
CREATE OR REPLACE FUNCTION public.katalog_kod_der_frage(p_question text, p_kod text)
 RETURNS boolean
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select exists (
    select 1 from public.katalog_fragen f
      join public.katalog_antworten a on a.edition = f.edition and a.zielgruppe = f.zielgruppe and a.frage_code = f.code
     where f.kat_id = p_question and a.code = p_kod);
$function$;

-- tag_erstellen
CREATE OR REPLACE FUNCTION public.tag_erstellen(p_spiel text, p_datum date, p_ersetzen boolean DEFAULT false)
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_tr public.tag_trassen;
  v_offer bigint;
  v_paket text[];
  v_fragen jsonb;
  v_oeffentlich jsonb;
  v_full jsonb;
  v_public jsonb;
  v_rules text;
  v_versuch int := 0;
  v_zg text;
  v_sp text;
begin
  select zielgruppe into v_zg from public.spiele where id = p_spiel;
  if v_zg is null then return 'keine_zielgruppe'; end if;
  select sprache into v_sp from public.zielgruppen where id = v_zg;
  select * into v_tr from public.tag_trassen where spiel = p_spiel and datum = p_datum;
  if not found then return 'keine_trasse'; end if;

  select id into v_offer from public.daily_offers where country = p_spiel and game_date = p_datum;
  if v_offer is not null then
    if not p_ersetzen then return 'vorhanden'; end if;
    if exists (select 1 from public.journeys j where j.daily_offer_id = v_offer) then return 'gesperrt'; end if;
  end if;

  -- paket: Tag N = N-ti paket; nema ga → novi krug (s osvježenim težinama)
  loop
    select fragen into v_paket from public.tag_pakete where spiel = p_spiel and zielgruppe = v_zg order by runde, nr offset v_tr.tag - 1 limit 1;
    exit when v_paket is not null;
    v_versuch := v_versuch + 1;
    if v_versuch > 20 then raise exception 'nema paketa za Tag % (%)', v_tr.tag, p_spiel; end if;
    perform public.katalog_stufen_aktualisieren();
    perform public.pakete_erzeugen(p_spiel, v_zg);
  end loop;

  -- pitanja redom iz paketa; odgovori po rijetkosti (kao build-data: { n, a, s, j }) – rijetkost samo nad odgovorima toga pitanja
  select jsonb_agg(
           jsonb_build_object(
             'id', f.kat_id,
             'frage', ft.frage,
             'grenzen', coalesce(ft.grenzen, ''),
             'typ', coalesce(f.typ, 'geschlossen'),
             'bereich', coalesce(f.bereich, g.bereich),
             'schwierigkeit', coalesce(st.stufe, 'mittel'),
             'antworten', coalesce((
               select jsonb_agg(jsonb_strip_nulls(jsonb_build_object('k', x.code, 'n', x.name, 'a', to_jsonb(x.aliase), 's', x.s,
                                                                     'j', case when x.jackpot then 1 end))
                                order by x.s, x.name)
                 from (select a.code, t.name, t.aliase, a.jackpot,
                              case when t.pv_monat is null or coalesce(sum(t.pv_monat) over (), 0) <= 0 then 0.95
                                   else round(least(0.95, greatest(0.05, 1 - ln(1 + 100.0 * t.pv_monat / sum(t.pv_monat) over ()) / ln(101)))::numeric, 3)
                              end as s
                         from public.katalog_antworten a
                         join public.katalog_antworten_text t on t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = v_sp
                        where a.edition = f.edition and a.zielgruppe = f.zielgruppe and a.frage_code = f.code and a.status <> 'Neaktivno' and a.aktiv) x), '[]'::jsonb))
           order by k.i)
    into v_fragen
    from unnest(v_paket) with ordinality k(kat_id, i)
    join public.katalog_fragen f on f.kat_id = k.kat_id
    join public.katalog_fragen_text ft on ft.edition = f.edition and ft.zielgruppe = f.zielgruppe and ft.code = f.code and ft.sprache = v_sp
    left join public.katalog_gruppen g on g.edition = f.edition and g.kod = f.gruppe
    left join public.katalog_stufen st on st.kat_id = f.kat_id;
  if coalesce(jsonb_array_length(v_fragen), 0) <> 8 then
    raise exception 'Tag % (%): paket ima % pitanja s tekstom umjesto 8', v_tr.tag, p_spiel, coalesce(jsonb_array_length(v_fragen), 0);
  end if;

  -- javni dio: bez popisa odgovora, samo broj odgovora
  -- 61-03e: prazan popis antworten ostaje (kao dosad u buildu: antworten [] + anzahl_antworten) – ekran pitanja ga očekuje
  select jsonb_agg(x || jsonb_build_object('antworten', '[]'::jsonb, 'anzahl_antworten', jsonb_array_length(x -> 'antworten')) order by i)
    into v_oeffentlich
    from jsonb_array_elements(v_fragen) with ordinality e(x, i);

  -- oblik dana Sprinta 60 (format 3); trassen = premosnica za SQL funkcije koje još čitaju "von>ziel" (do 61-05)
  v_full := jsonb_build_object('tag', v_tr.tag, 'format', 3, 'von', v_tr.von, 'ziel', v_tr.ziel, 'trasse', v_tr.trasse,
                               'trassen', jsonb_build_object(v_tr.von || '>' || v_tr.ziel, v_tr.trasse), 'fragen', v_fragen);
  v_public := jsonb_set(v_full, '{fragen}', v_oeffentlich);

  -- verzija pravila: kao zadnji dan te igre (pravila se ne mijenjaju s danom)
  select o.rules_version into v_rules from public.daily_offers o where o.country = p_spiel order by o.game_date desc limit 1;

  perform public.upsert_day(jsonb_build_object(
    'country', p_spiel,
    'game_date', p_datum,
    'day_no', v_tr.tag,
    'stations', jsonb_build_array(v_tr.von, v_tr.ziel),
    'plan_version', left(md5(v_full::text), 12),
    'rules_version', coalesce(v_rules, 'db'),
    'status', 'published',
    'public_day', v_public,
    'full_day', v_full));

  -- kada je pitanje bilo u igri
  delete from public.katalog_objave where spiel = p_spiel and tag = v_tr.tag;
  insert into public.katalog_objave (edition, zielgruppe, code, spiel, tag, datum)
  select f.edition, f.zielgruppe, f.code, p_spiel, v_tr.tag, p_datum
    from unnest(v_paket) k(kat_id) join public.katalog_fragen f on f.kat_id = k.kat_id
  on conflict do nothing;

  return case when v_offer is null then 'neu' else 'ersetzt' end;
end;
$function$;

-- tag_sprache_texte
CREATE OR REPLACE FUNCTION public.tag_sprache_texte(p_offer bigint, p_sprache text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
  with tag as (
    select c.full_day from public.daily_offer_content c where c.daily_offer_id = p_offer
  ), fragen as (
    select f ->> 'id' as id, f -> 'antworten' as antworten from tag, jsonb_array_elements(coalesce(tag.full_day -> 'fragen', '[]'::jsonb)) f
  ), kods as (
    select distinct fragen.id as q, a ->> 'k' as k from fragen, jsonb_array_elements(coalesce(fragen.antworten, '[]'::jsonb)) a where a ->> 'k' is not null
  )
  select jsonb_build_object(
    'fragen', public.fragen_texte((select array_agg(id) from fragen), p_sprache),
    'antworten', coalesce((select jsonb_object_agg(x.code, jsonb_build_object('name', x.name, 'aliase', to_jsonb(x.aliase)))
                             from (select distinct on (t.code) t.code, t.name, t.aliase
                                     from kods
                                     join public.katalog_fragen f on f.kat_id = kods.q
                                     join public.katalog_antworten_text t on t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = kods.k
                                    where t.sprache = left(p_sprache, 2)
                                    order by t.code) x), '{}'::jsonb)
  );
$function$;

drop function if exists public.katalog_antwort_text(text, text);
create or replace function public.katalog_antwort_text(p_kod text, p_sprache text, p_question text default null)
returns text
language sql stable security definer set search_path = ''
as $function$
  select t.name
    from public.katalog_antworten_text t
    left join public.zielgruppen z on z.id = t.zielgruppe
    left join public.katalog_fragen f on f.kat_id = p_question
   where p_kod is not null and t.code = p_kod and t.sprache = p_sprache
     and (p_question is null or (t.edition = f.edition and t.zielgruppe = f.zielgruppe))
   order by (z.sprache = p_sprache) desc nulls last, t.edition desc
   limit 1;
$function$;
revoke all on function public.katalog_antwort_text(text, text, text) from public, anon, authenticated;
grant execute on function public.katalog_antwort_text(text, text, text) to service_role;

commit;
notify pgrst, 'reload schema';
select public.katalog_stufen_aktualisieren() as stufen;

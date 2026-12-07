-- Sprint 71-02 (Kresimir 7. 12. 2026): admin › Editor › Katalog – pregled i uređivanje pitanja i odgovora po ciljnoj skupini.
-- Svi admini smiju uređivati (odluka 7. 12.). Svaka izmjena ide u admin_protokoll (ed_*). Tekst = jezik skupine (zielgruppen.sprache).
--   admin_ed_optionen()                    – skupine, izdanja (s brojem pitanja po skupini), grupe
--   admin_ed_fragen(zg, edition, gruppe, suche, status) – popis pitanja s brojem odgovora i kvalitetom (bez pv, isključeni)
--   admin_ed_frage(zg, edition, code)      – pitanje s tekstom i svim odgovorima
--   admin_ed_frage_speichern(...)          – tekst, granice, K1 (geltung), K2 (antworten_art), odobrenje
--   admin_ed_antwort_speichern(...)        – naziv, aliasi, pv (+ izvor); pv vrijedi za sve jezike odgovora
--   admin_ed_antwort_aktiv(...)            – isključi / uključi (šifra ostaje zauvijek)
--   admin_ed_antwort_neu(...)              – novi odgovor, nova šifra (sljedeći broj nakon najvećeg, i isključenih)
begin;

create or replace function public.admin_ed_optionen()
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'zielgruppen', coalesce((select jsonb_agg(jsonb_build_object('id', z.id, 'name', z.name, 'sprache', z.sprache,
                                 'fragen', (select count(*) from public.katalog_fragen f where f.zielgruppe = z.id),
                                 'izdanja', coalesce((select jsonb_agg(jsonb_build_object('edition', x.edition, 'fragen', x.n) order by x.edition)
                                                        from (select f.edition, count(*) n from public.katalog_fragen f where f.zielgruppe = z.id group by f.edition) x), '[]'::jsonb))
                               order by z.sortierung, z.id) from public.zielgruppen z), '[]'::jsonb),
    'editionen', coalesce((select jsonb_agg(jsonb_build_object('edition', e.edition, 'name', e.name) order by e.edition) from public.katalog_editionen e), '[]'::jsonb),
    'gruppen', coalesce((select jsonb_agg(jsonb_build_object('kod', g.kod, 'name', g.name) order by g.kod)
                           from public.katalog_gruppen g where g.edition = '01' and g.ober is null), '[]'::jsonb));
end;
$$;

create or replace function public.admin_ed_fragen(p_zielgruppe text, p_edition text default null, p_gruppe text default null,
                                                  p_suche text default null, p_status text default null)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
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
      left join public.katalog_fragen_text ft on ft.edition = f.edition and ft.code = f.code and ft.sprache = v_sp
      left join public.katalog_stufen st on st.kat_id = f.kat_id
      cross join lateral (
        select count(*) filter (where a.aktiv and a.status <> 'Neaktivno') as aktiv,
               count(*) filter (where not a.aktiv or a.status = 'Neaktivno') as inaktiv,
               count(*) filter (where a.aktiv and a.status <> 'Neaktivno' and (t.pv_monat is null or t.pv_monat <= 1)) as ohne_pv
          from public.katalog_antworten a
          left join public.katalog_antworten_text t on t.edition = a.edition and t.code = a.code and t.sprache = v_sp
         where a.edition = f.edition and a.frage_code = f.code) x
     where f.zielgruppe = p_zielgruppe
       and (p_edition is null or p_edition = '' or f.edition = p_edition)
       and (p_gruppe is null or p_gruppe = '' or f.gruppe = p_gruppe)
       and (p_suche is null or p_suche = '' or f.code ilike p_suche || '%' or ft.frage ilike '%' || p_suche || '%')
       and (p_status is null or p_status = ''
            or (p_status = 'freigabe' and f.freigabe) or (p_status = 'ohne_freigabe' and not f.freigabe)
            or (p_status = 'ohne_pv' and x.ohne_pv > 0) or (p_status = 'wenige' and x.aktiv < 25))), '[]'::jsonb);
end;
$$;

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
           'freigabe', f.freigabe, 'aktiv', f.aktiv, 'stufe', st.stufe,
           'antworten', coalesce((
             select jsonb_agg(jsonb_build_object('code', a.code, 'name', t.name, 'aliase', to_jsonb(coalesce(t.aliase, '{}')),
                                                 'pv', t.pv_monat, 'quelle', t.pv_quelle, 'aktiv', a.aktiv and a.status <> 'Neaktivno',
                                                 'neu', a.neu, 'jackpot', a.jackpot)
                              order by a.code)
               from public.katalog_antworten a
               left join public.katalog_antworten_text t on t.edition = a.edition and t.code = a.code and t.sprache = v_sp
              where a.edition = f.edition and a.frage_code = f.code), '[]'::jsonb))
    into v
    from public.katalog_fragen f
    left join public.katalog_fragen_text ft on ft.edition = f.edition and ft.code = f.code and ft.sprache = v_sp
    left join public.katalog_stufen st on st.kat_id = f.kat_id
   where f.zielgruppe = p_zielgruppe and f.edition = p_edition and f.code = p_code;
  if v is null then raise exception 'editor:nicht_gefunden'; end if;
  return v;
end;
$$;

create or replace function public.admin_ed_frage_speichern(p_zielgruppe text, p_edition text, p_code text, p_frage text, p_grenzen text,
                                                           p_geltung text, p_art text, p_freigabe boolean)
returns void
language plpgsql security definer set search_path = ''
as $$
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
    left join public.katalog_fragen_text ft on ft.edition = f.edition and ft.code = f.code and ft.sprache = v_sp
   where f.zielgruppe = p_zielgruppe and f.edition = p_edition and f.code = p_code;
  if v_alt is null then raise exception 'editor:nicht_gefunden'; end if;
  update public.katalog_fragen
     set geltung = nullif(trim(p_geltung), ''), antworten_art = nullif(trim(p_art), ''), freigabe = coalesce(p_freigabe, freigabe),
         version = version + 1, geaendert = now()
   where zielgruppe = p_zielgruppe and edition = p_edition and code = p_code;
  insert into public.katalog_fragen_text (edition, code, sprache, frage, grenzen, frage_quelle, version, qa, geaendert)
  values (p_edition, p_code, v_sp, trim(p_frage), nullif(trim(p_grenzen), ''), 'editor', 1, 'neu', now())
  on conflict (edition, code, sprache) do update
     set frage = excluded.frage, grenzen = excluded.grenzen, version = public.katalog_fragen_text.version + 1, geaendert = now();
  perform public.admin_protokoll_schreiben('ed_frage', null, p_zielgruppe || ' ' || p_edition || ' ' || p_code,
          jsonb_build_object('alt', v_alt, 'neu', jsonb_build_object('frage', p_frage, 'grenzen', p_grenzen, 'geltung', p_geltung, 'art', p_art, 'freigabe', p_freigabe)));
end;
$$;

create or replace function public.admin_ed_antwort_speichern(p_zielgruppe text, p_edition text, p_code text, p_name text, p_aliase text[],
                                                             p_pv int, p_quelle text)
returns void
language plpgsql security definer set search_path = ''
as $$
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
    left join public.katalog_antworten_text t on t.edition = a.edition and t.code = a.code and t.sprache = v_sp
   where a.zielgruppe = p_zielgruppe and a.edition = p_edition and a.code = p_code;
  if v_fc is null then raise exception 'editor:nicht_gefunden'; end if;
  -- isti naziv ili alias već kod drugog aktivnog odgovora istog pitanja
  if exists (select 1 from public.katalog_antworten a join public.katalog_antworten_text t on t.edition = a.edition and t.code = a.code and t.sprache = v_sp
              where a.edition = p_edition and a.frage_code = v_fc and a.code <> p_code and a.aktiv and a.status <> 'Neaktivno'
                and (lower(t.name) = any (select lower(y) from unnest(v_name || v_al) y)
                     or exists (select 1 from unnest(t.aliase) z where lower(z) = any (select lower(y) from unnest(v_name || v_al) y)))) then
    raise exception 'editor:duplikat';
  end if;
  insert into public.katalog_antworten_text (edition, code, sprache, name, aliase, pv_monat, pv_quelle, version, qa, geaendert)
  values (p_edition, p_code, v_sp, v_name, v_al, p_pv, nullif(p_quelle, ''), 1, 'neu', now())
  on conflict (edition, code, sprache) do update
     set name = excluded.name, aliase = excluded.aliase, pv_monat = excluded.pv_monat, pv_quelle = excluded.pv_quelle,
         version = public.katalog_antworten_text.version + 1, geaendert = now();
  -- pv je isti za sve jezike odgovora (pravilo: prepisuje se iz izvornog jezika)
  update public.katalog_antworten_text set pv_monat = p_pv, pv_quelle = nullif(p_quelle, ''), geaendert = now()
   where edition = p_edition and code = p_code and sprache <> v_sp;
  perform public.admin_protokoll_schreiben('ed_antwort', null, p_zielgruppe || ' ' || p_edition || ' ' || p_code,
          jsonb_build_object('alt', v_alt, 'neu', jsonb_build_object('name', v_name, 'aliase', v_al, 'pv', p_pv, 'quelle', p_quelle)));
end;
$$;

create or replace function public.admin_ed_antwort_aktiv(p_zielgruppe text, p_edition text, p_code text, p_aktiv boolean)
returns void
language plpgsql security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  update public.katalog_antworten
     set aktiv = p_aktiv, status = case when p_aktiv then 'Aktivno' else 'Neaktivno' end, version = version + 1, geaendert = now()
   where zielgruppe = p_zielgruppe and edition = p_edition and code = p_code;
  if not found then raise exception 'editor:nicht_gefunden'; end if;
  perform public.admin_protokoll_schreiben(case when p_aktiv then 'ed_antwort_an' else 'ed_antwort_aus' end, null,
          p_zielgruppe || ' ' || p_edition || ' ' || p_code, '{}'::jsonb);
end;
$$;

create or replace function public.admin_ed_antwort_neu(p_zielgruppe text, p_edition text, p_frage_code text, p_name text, p_aliase text[],
                                                       p_pv int, p_quelle text)
returns text
language plpgsql security definer set search_path = ''
as $$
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
  if exists (select 1 from public.katalog_antworten a join public.katalog_antworten_text t on t.edition = a.edition and t.code = a.code and t.sprache = v_sp
              where a.edition = p_edition and a.frage_code = p_frage_code
                and (lower(t.name) = any (select lower(y) from unnest(v_name || v_al) y)
                     or exists (select 1 from unnest(t.aliase) z where lower(z) = any (select lower(y) from unnest(v_name || v_al) y)))) then
    raise exception 'editor:duplikat';
  end if;
  -- sljedeći broj: nikad ponovno iskorišten (i isključeni odgovori zadržavaju svoje šifre)
  select p_frage_code || '_' || lpad((coalesce(max(substring(code from '_(\d+)$')::int), 0) + 1)::text, 3, '0')
    into v_code
    from public.katalog_antworten where frage_code = p_frage_code;
  insert into public.katalog_antworten (edition, code, frage_code, status, jackpot, neu, version, qa, aktiv, geaendert, quelle_sprache, zielgruppe)
  values (p_edition, v_code, p_frage_code, 'Aktivno', false, 'editor', 1, 'neu', true, now(), v_sp, p_zielgruppe);
  insert into public.katalog_antworten_text (edition, code, sprache, name, aliase, pv_monat, pv_quelle, version, qa, geaendert)
  values (p_edition, v_code, v_sp, v_name, v_al, p_pv, nullif(p_quelle, ''), 1, 'neu', now());
  perform public.admin_protokoll_schreiben('ed_antwort_neu', null, p_zielgruppe || ' ' || p_edition || ' ' || v_code,
          jsonb_build_object('name', v_name, 'aliase', v_al, 'pv', p_pv, 'quelle', p_quelle));
  return v_code;
end;
$$;

revoke all on function public.admin_ed_optionen() from public, anon;
revoke all on function public.admin_ed_fragen(text, text, text, text, text) from public, anon;
revoke all on function public.admin_ed_frage(text, text, text) from public, anon;
revoke all on function public.admin_ed_frage_speichern(text, text, text, text, text, text, text, boolean) from public, anon;
revoke all on function public.admin_ed_antwort_speichern(text, text, text, text, text[], int, text) from public, anon;
revoke all on function public.admin_ed_antwort_aktiv(text, text, text, boolean) from public, anon;
revoke all on function public.admin_ed_antwort_neu(text, text, text, text, text[], int, text) from public, anon;
grant execute on function public.admin_ed_optionen() to authenticated;
grant execute on function public.admin_ed_fragen(text, text, text, text, text) to authenticated;
grant execute on function public.admin_ed_frage(text, text, text) to authenticated;
grant execute on function public.admin_ed_frage_speichern(text, text, text, text, text, text, text, boolean) to authenticated;
grant execute on function public.admin_ed_antwort_speichern(text, text, text, text, text[], int, text) to authenticated;
grant execute on function public.admin_ed_antwort_aktiv(text, text, text, boolean) to authenticated;
grant execute on function public.admin_ed_antwort_neu(text, text, text, text, text[], int, text) to authenticated;

commit;
notify pgrst, 'reload schema';

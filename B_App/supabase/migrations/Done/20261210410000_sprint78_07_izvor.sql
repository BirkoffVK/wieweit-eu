-- Sprint 78-07 (Č3 Novi izvor pitanja, B3, B4, B10; 10. 12. 2026): sve što nije model – novi izvor, kandidati geografije (pravilo 11 metode
-- prijevoda), skupna kopija iz polaznog izvora (qa = '00', bez odobrenja), skupno odobrenje, stanje izvora. Prijevod / prilagodba i dalje u chatu
-- po metodi prijevoda (Haiku batch + Claude pregled).
begin;

-- B10: zielgruppen = IZVOR pitanja; „aktiv“ i „izdanja“ zamijenio je igre.quellen (77) – stupci uklonjeni
do $m$
begin
  execute replace(pg_get_functiondef('public.admin_izdanja_pregled'::regproc),
    '''aktiv'', z.aktiv',
    '''aktiv'', exists (select 1 from public.igre i, jsonb_array_elements(coalesce(i.quellen, ''[]''::jsonb)) q where q ->> ''quelle'' = z.id)');
end $m$;
alter table public.zielgruppen drop column if exists aktiv, drop column if exists izdanja;
comment on table public.zielgruppen is '78-07: izvori pitanja (jezik teksta + područje); koje izvore igra uzima: igre.quellen';

-- B3a: novi izvor (npr. en-US: jezik teksta en, područje US)
create or replace function public.admin_izvor_neu(p_id text, p_sprache text, p_gebiet text, p_name text)
returns jsonb
language plpgsql security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_id !~ '^[a-z]{2}-[A-Z]{2,4}$' then raise exception 'izvor:kod' using errcode = 'P0001'; end if;
  if p_sprache !~ '^[a-z]{2}$' then raise exception 'izvor:sprache' using errcode = 'P0001'; end if;
  if exists (select 1 from public.zielgruppen where id = p_id) then raise exception 'izvor:postoji' using errcode = 'P0001'; end if;
  insert into public.zielgruppen (id, sprache, gebiet, name, sortierung)
  values (p_id, p_sprache, upper(coalesce(nullif(btrim(p_gebiet), ''), split_part(p_id, '-', 2))), coalesce(nullif(btrim(p_name), ''), p_id),
          (select coalesce(max(sortierung), 0) + 1 from public.zielgruppen));
  perform public.admin_protokoll_schreiben('izvor_neu', null, p_id, jsonb_build_object('sprache', p_sprache, 'gebiet', p_gebiet, 'name', p_name));
  return (select to_jsonb(z) from public.zielgruppen z where z.id = p_id);
end;
$$;

-- pokriva li geltung pitanja područje izvora (welt, kontinent:EU za europska područja, land:/laender:/region:DACH)
create or replace function public.izvor_geltung_passt(p_geltung text, p_gebiet text)
returns boolean
language sql immutable set search_path = '' as $$
  select case
    when coalesce(p_geltung, '') in ('', 'welt') then true
    when p_geltung like 'kontinent:%' then p_gebiet not in ('US', 'CA', 'AU', 'NZ', 'MX', 'BR', 'AR', 'CL', 'CO', 'PE')
    when p_geltung = 'region:DACH' then p_gebiet in ('DE', 'AT', 'CH', 'DACH')
    when p_geltung like 'land:%' then split_part(p_geltung, ':', 2) = p_gebiet or (p_gebiet = 'DACH' and split_part(p_geltung, ':', 2) in ('DE', 'AT', 'CH'))
    when p_geltung like 'laender:%' then p_gebiet = any (string_to_array(split_part(p_geltung, ':', 2), ','))
                                      or (p_gebiet = 'DACH' and string_to_array(split_part(p_geltung, ':', 2), ',') && array['DE', 'AT', 'CH'])
    else true end;
$$;

-- B3b: kandidati za izostavljanje (pravilo 11): grupe 01, 02, 05 i pitanja čiji geltung ne pokriva područje novog izvora.
-- predlog = true kad geltung ne pokriva područje (zadano označeno); samo grupa → za pregled.
create or replace function public.admin_izvor_geografija(p_von text, p_edition text, p_ziel text)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare v_gebiet text; v_sp text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select gebiet into v_gebiet from public.zielgruppen where id = p_ziel;
  select sprache into v_sp from public.zielgruppen where id = p_von;
  return coalesce((select jsonb_agg(jsonb_build_object(
            'code', f.code, 'gruppe', f.gruppe, 'geltung', f.geltung,
            'frage', (select t.frage from public.katalog_fragen_text t where t.zielgruppe = f.zielgruppe and t.edition = f.edition and t.code = f.code
                       order by (t.sprache = v_sp) desc limit 1),
            'antworten', (select count(*) from public.katalog_antworten a where a.zielgruppe = f.zielgruppe and a.edition = f.edition and a.frage_code = f.code and a.aktiv),
            'predlog', not public.izvor_geltung_passt(f.geltung, v_gebiet)) order by f.code)
          from public.katalog_fragen f
         where f.zielgruppe = p_von and f.edition = p_edition and f.aktiv
           and (f.gruppe in ('01', '02', '05') or not public.izvor_geltung_passt(f.geltung, v_gebiet))), '[]'::jsonb);
end;
$$;

-- B3c: skupna kopija izdanja u novi izvor (bez p_ohne i bez pitanja koja već postoje); qa = '00' (prvi prijevod), bez odobrenja
create or replace function public.admin_izvor_kopieren(p_von text, p_edition text, p_ziel text, p_ohne text[] default '{}')
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare v_neu text[]; v_vorh int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_ziel = p_von or not exists (select 1 from public.zielgruppen where id = p_ziel) then raise exception 'editor:skupina_nepoznata'; end if;
  select array_agg(f.code) into v_neu from public.katalog_fragen f
   where f.zielgruppe = p_von and f.edition = p_edition and f.aktiv and not (f.code = any (coalesce(p_ohne, '{}')))
     and not exists (select 1 from public.katalog_fragen x where x.zielgruppe = p_ziel and x.code = f.code);
  select count(*) into v_vorh from public.katalog_fragen f
   where f.zielgruppe = p_von and f.edition = p_edition and f.aktiv and exists (select 1 from public.katalog_fragen x where x.zielgruppe = p_ziel and x.code = f.code);
  if coalesce(cardinality(v_neu), 0) > 0 then
    insert into public.katalog_fragen (edition, zielgruppe, code, gruppe, untergruppe, bereich, typ, komplett, kurzliste, modus, status, freigabe,
                                       status_katalog, leichtigkeit, geltung, antworten_art, vorlage, quelle, stand, entstanden, meta, version, qa,
                                       aktiv, geaendert, quelle_sprache)
    select f.edition, p_ziel, f.code, f.gruppe, f.untergruppe, f.bereich, f.typ, f.komplett, f.kurzliste, f.modus, f.status, false,
           f.status_katalog, f.leichtigkeit, f.geltung, f.antworten_art, f.vorlage, f.quelle, f.stand, f.entstanden, f.meta, 1, '00',
           f.aktiv, now(), f.quelle_sprache
      from public.katalog_fragen f where f.zielgruppe = p_von and f.edition = p_edition and f.code = any (v_neu);
    insert into public.katalog_fragen_text (edition, zielgruppe, code, sprache, frage, grenzen, frage_quelle, version, qa, geaendert)
    select t.edition, p_ziel, t.code, t.sprache, t.frage, t.grenzen, t.frage_quelle, 1, '00', now()
      from public.katalog_fragen_text t where t.zielgruppe = p_von and t.edition = p_edition and t.code = any (v_neu);
    insert into public.katalog_antworten (edition, zielgruppe, code, frage_code, status, jackpot, neu, version, qa, aktiv, geaendert, quelle_sprache)
    select a.edition, p_ziel, a.code, a.frage_code, a.status, a.jackpot, a.neu, 1, '00', a.aktiv, now(), a.quelle_sprache
      from public.katalog_antworten a where a.zielgruppe = p_von and a.edition = p_edition and a.frage_code = any (v_neu);
    insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, artikel, pv_monat, pv_quelle, pv_hinweis,
                                               pv_zeitraum, pv_excel, version, qa, geaendert)
    select t.edition, p_ziel, t.code, t.sprache, t.name, t.aliase, t.artikel, t.pv_monat, t.pv_quelle, t.pv_hinweis, t.pv_zeitraum, t.pv_excel, 1, '00', now()
      from public.katalog_antworten_text t
      join public.katalog_antworten a on a.edition = t.edition and a.zielgruppe = t.zielgruppe and a.code = t.code
     where a.zielgruppe = p_von and a.edition = p_edition and a.frage_code = any (v_neu);
  end if;
  perform public.admin_protokoll_schreiben('izvor_kopie', null, p_von || ' ' || p_edition || ' → ' || p_ziel,
          jsonb_build_object('kopirano', coalesce(cardinality(v_neu), 0), 'izostavljeno', p_ohne, 'vec_postoji', v_vorh));
  return jsonb_build_object('kopirano', coalesce(cardinality(v_neu), 0), 'izostavljeno', coalesce(cardinality(p_ohne), 0), 'vec_postoji', v_vorh);
end;
$$;

-- B4: skupno odobrenje izdanja izvora (po želji samo jedna grupa); samo pitanja s tekstom na jeziku izvora
create or replace function public.admin_ed_freigabe_skupno(p_zielgruppe text, p_edition text, p_gruppe text default null, p_freigabe boolean default true)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare v_sp text; v_n int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select sprache into v_sp from public.zielgruppen where id = p_zielgruppe;
  with x as (
    update public.katalog_fragen f set freigabe = coalesce(p_freigabe, true), geaendert = now()
     where f.zielgruppe = p_zielgruppe and f.edition = p_edition and f.aktiv and f.freigabe is distinct from coalesce(p_freigabe, true)
       and (p_gruppe is null or f.gruppe = p_gruppe)
       and (not coalesce(p_freigabe, true) or exists (select 1 from public.katalog_fragen_text t where t.zielgruppe = f.zielgruppe and t.edition = f.edition
                                                         and t.code = f.code and t.sprache = v_sp and coalesce(t.frage, '') <> ''))
    returning 1)
  select count(*) into v_n from x;
  perform public.admin_protokoll_schreiben('ed_freigabe_skupno', null, p_zielgruppe || ' ' || p_edition,
          jsonb_build_object('gruppe', p_gruppe, 'freigabe', coalesce(p_freigabe, true), 'n', v_n));
  return jsonb_build_object('n', v_n);
end;
$$;

-- stanje izvora za čarobnjak: po izdanju pitanja, tekst na jeziku izvora, pregledano (qa ≠ '00'), odobreno, po grupi neodobreno,
-- nazivi grupa, status Vožnje i Duela, duel-pitanja, igre koje ga uzimaju / mogu uzeti
create or replace function public.admin_izvor_stand(p_id text)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare z public.zielgruppen; v_jezik text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into z from public.zielgruppen where id = p_id;
  if z.id is null then raise exception 'izvor:nepoznat' using errcode = 'P0001'; end if;
  v_jezik := public.duell_quelle_jezik(z.id);
  return jsonb_build_object(
    'izvor', to_jsonb(z), 'jezik', v_jezik,
    'izdanja', coalesce((select jsonb_agg(jsonb_build_object(
        'edition', e.edition,
        'fragen', (select count(*) from public.katalog_fragen f where f.zielgruppe = z.id and f.edition = e.edition and f.aktiv),
        'mit_text', (select count(*) from public.katalog_fragen f where f.zielgruppe = z.id and f.edition = e.edition and f.aktiv
                       and exists (select 1 from public.katalog_fragen_text t where t.zielgruppe = f.zielgruppe and t.edition = f.edition and t.code = f.code and t.sprache = z.sprache and coalesce(t.frage, '') <> '')),
        'pregledano', (select count(*) from public.katalog_fragen f where f.zielgruppe = z.id and f.edition = e.edition and f.aktiv
                       and exists (select 1 from public.katalog_fragen_text t where t.zielgruppe = f.zielgruppe and t.edition = f.edition and t.code = f.code and t.sprache = z.sprache and coalesce(t.qa, '00') <> '00')),
        'odobreno', (select count(*) from public.katalog_fragen f where f.zielgruppe = z.id and f.edition = e.edition and f.aktiv and f.freigabe),
        'neodobreno_po_grupi', coalesce((select jsonb_object_agg(g.gruppe, g.n) from (select f.gruppe, count(*) n from public.katalog_fragen f
                                  where f.zielgruppe = z.id and f.edition = e.edition and f.aktiv and not f.freigabe group by f.gruppe) g), '{}'::jsonb),
        'status', coalesce((select s.status from public.katalog_izdanje_status s where s.zielgruppe = z.id and s.edition = e.edition), 'in_arbeit'),
        'duel_status', coalesce((select s.status from public.duell_izdanje_status s where s.zielgruppe = z.id and s.edition = e.edition), 'in_arbeit'),
        'duel', (select count(*) from public.duell_fragen d where d.zielgruppe = z.id and d.edition = e.edition and d.aktiv))
        order by e.edition)
      from (select distinct edition from public.katalog_fragen where zielgruppe = z.id
            union select distinct edition from public.duell_fragen where zielgruppe = z.id and edition is not null) e), '[]'::jsonb),
    'gruppen_namen', (select count(*) from public.gruppen_namen g where g.zielgruppe = z.id and coalesce(g.name, '') <> ''),
    'igre', coalesce((select jsonb_agg(jsonb_build_object('kod', i.kod, 'naziv', i.naziv, 'aktiv', i.aktiv,
              'koristi', exists (select 1 from jsonb_array_elements(coalesce(i.quellen, '[]'::jsonb)) q where q ->> 'quelle' = z.id)) order by i.reihenfolge, i.nr)
            from public.igre i where i.jezik = v_jezik), '[]'::jsonb)
  );
end;
$$;

revoke all on function public.admin_izvor_neu(text, text, text, text), public.admin_izvor_geografija(text, text, text),
  public.admin_izvor_kopieren(text, text, text, text[]), public.admin_ed_freigabe_skupno(text, text, text, boolean), public.admin_izvor_stand(text) from public, anon;
grant execute on function public.admin_izvor_neu(text, text, text, text), public.admin_izvor_geografija(text, text, text),
  public.admin_izvor_kopieren(text, text, text, text[]), public.admin_ed_freigabe_skupno(text, text, text, boolean), public.admin_izvor_stand(text) to authenticated;

commit;

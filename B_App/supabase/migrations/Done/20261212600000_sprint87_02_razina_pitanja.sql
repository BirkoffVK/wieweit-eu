-- Sprint 87-02 (12. 12. 2026): razina pitanja Vožnje – u kojoj se vožnji pitanje pojavljuje.
-- Vrijednosti: 'zajednicko' (ista pitanja 1:1 na svim kartama i jezicima) · 'ir:<šifra regije>' (npr. ir:IR-DACH, regije 87-03) ·
-- 'nac:<ISO 3166-1>' (nacionalna vožnja jedne države, npr. nac:HR). `geltung` (K1) ostaje opis gdje leže odgovori.
-- Početno punjenje: šifre u svim skupinama (156) → zajednicko, osim 4 koja spominju „svoju“ zemlju (ostaju nacionalna dok se ne napišu
-- neutralno); ostalo → nac:<gebiet skupine>. Novi redak bez razine (kopija u skupinu, novi izvor, uvoz) dobiva je okidačem.

alter table public.katalog_fragen add column if not exists razina text;

alter table public.katalog_fragen drop constraint if exists katalog_fragen_razina_chk;
alter table public.katalog_fragen add constraint katalog_fragen_razina_chk
  check (razina is null or razina ~ '^(zajednicko|ir:IR-[A-Z0-9-]+|nac:[A-Z]{2})$');

comment on column public.katalog_fragen.razina is
  'Sprint 87-02: vožnja u kojoj se pitanje pojavljuje – zajednicko | ir:<IR-šifra> | nac:<ISO>; uređuje se u Editor › Katalog';

-- početno punjenje
with sve as (
  select f.code
    from public.katalog_fragen f
   group by f.code
  having count(distinct f.zielgruppe) = (select count(distinct zielgruppe) from public.katalog_fragen)
)
update public.katalog_fragen f
   set razina = case
                  when f.code in (select code from sve) and f.code not in ('02.02.10', '05.06.08', '18.03.03', '03.03.10') then 'zajednicko'
                  else 'nac:' || z.gebiet
                end
  from public.zielgruppen z
 where z.id = f.zielgruppe and f.razina is null and z.gebiet ~ '^[A-Z]{2}$';

-- novi redak: ista razina kao ta šifra drugdje (zajednicko / ir), inače nacionalna zemlja skupine
create or replace function public.katalog_fragen_razina_auto()
returns trigger
language plpgsql
set search_path to ''
as $$
begin
  if new.razina is null then
    select f.razina into new.razina
      from public.katalog_fragen f
     where f.code = new.code and f.razina is not null and f.razina not like 'nac:%'
     limit 1;
    if new.razina is null then
      select 'nac:' || z.gebiet into new.razina from public.zielgruppen z where z.id = new.zielgruppe and z.gebiet ~ '^[A-Z]{2}$';
    end if;
  end if;
  return new;
end;
$$;

drop trigger if exists katalog_fragen_razina on public.katalog_fragen;
create trigger katalog_fragen_razina before insert on public.katalog_fragen
  for each row execute function public.katalog_fragen_razina_auto();

-- Editor › Katalog: pitanje vraća razinu
create or replace function public.admin_ed_frage(p_zielgruppe text, p_edition text, p_code text)
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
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

-- spremanje s razinom (novi parametar → stara funkcija se briše)
drop function if exists public.admin_ed_frage_speichern(text, text, text, text, text, text, text, boolean);
create or replace function public.admin_ed_frage_speichern(p_zielgruppe text, p_edition text, p_code text, p_frage text, p_grenzen text,
                                                           p_geltung text, p_art text, p_freigabe boolean, p_razina text default null)
 returns void
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_sp text;
  v_alt jsonb;
  v_razina text := nullif(trim(p_razina), '');
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if coalesce(trim(p_frage), '') = '' then raise exception 'editor:frage_leer'; end if;
  if v_razina is not null and v_razina !~ '^(zajednicko|ir:IR-[A-Z0-9-]+|nac:[A-Z]{2})$' then raise exception 'editor:razina'; end if;
  select sprache into v_sp from public.zielgruppen where id = p_zielgruppe;
  select jsonb_build_object('frage', ft.frage, 'grenzen', ft.grenzen, 'geltung', f.geltung, 'art', f.antworten_art, 'freigabe', f.freigabe,
                            'razina', f.razina)
    into v_alt
    from public.katalog_fragen f
    left join public.katalog_fragen_text ft on ft.edition = f.edition and ft.zielgruppe = f.zielgruppe and ft.code = f.code and ft.sprache = v_sp
   where f.zielgruppe = p_zielgruppe and f.edition = p_edition and f.code = p_code;
  if v_alt is null then raise exception 'editor:nicht_gefunden'; end if;
  update public.katalog_fragen
     set geltung = nullif(trim(p_geltung), ''), antworten_art = nullif(trim(p_art), ''), freigabe = coalesce(p_freigabe, freigabe),
         razina = coalesce(v_razina, razina), version = version + 1, geaendert = now()
   where zielgruppe = p_zielgruppe and edition = p_edition and code = p_code;
  insert into public.katalog_fragen_text (edition, zielgruppe, code, sprache, frage, grenzen, frage_quelle, version, qa, geaendert)
  values (p_edition, p_zielgruppe, p_code, v_sp, trim(p_frage), nullif(trim(p_grenzen), ''), 'editor', 1, 'neu', now())
  on conflict (edition, zielgruppe, code, sprache) do update
     set frage = excluded.frage, grenzen = excluded.grenzen, version = public.katalog_fragen_text.version + 1, geaendert = now();
  perform public.admin_protokoll_schreiben('ed_frage', null, p_zielgruppe || ' ' || p_edition || ' ' || p_code,
          jsonb_build_object('alt', v_alt, 'neu', jsonb_build_object('frage', p_frage, 'grenzen', p_grenzen, 'geltung', p_geltung, 'art', p_art,
                                                                     'freigabe', p_freigabe, 'razina', v_razina)));
end;
$function$;
revoke all on function public.admin_ed_frage_speichern(text, text, text, text, text, text, text, boolean, text) from public;
grant execute on function public.admin_ed_frage_speichern(text, text, text, text, text, text, text, boolean, text) to authenticated;

-- popis: razina u retku + filtar po razini ('zajednicko' | 'ir' | 'nac' | točna vrijednost)
drop function if exists public.admin_ed_fragen(text, text, text, text, text);
create or replace function public.admin_ed_fragen(p_zielgruppe text, p_edition text default null, p_gruppe text default null,
                                                  p_suche text default null, p_status text default null, p_razina text default null)
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
declare
  v_sp text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select sprache into v_sp from public.zielgruppen where id = p_zielgruppe;
  return coalesce((
    select jsonb_agg(jsonb_build_object(
             'edition', f.edition, 'code', f.code, 'gruppe', f.gruppe, 'frage', ft.frage,
             'geltung', f.geltung, 'art', f.antworten_art, 'freigabe', f.freigabe, 'aktiv', f.aktiv,
             'antworten', x.aktiv, 'inaktiv', x.inaktiv, 'ohne_pv', x.ohne_pv, 'stufe', st.stufe, 'razina', f.razina)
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
       and (p_razina is null or p_razina = '' or f.razina = p_razina or f.razina like p_razina || ':%')
       and (p_status is null or p_status = ''
            or (p_status = 'freigabe' and f.freigabe) or (p_status = 'ohne_freigabe' and not f.freigabe)
            or (p_status = 'ohne_pv' and x.ohne_pv > 0) or (p_status = 'wenige' and x.aktiv < 25))), '[]'::jsonb);
end;
$function$;
revoke all on function public.admin_ed_fragen(text, text, text, text, text, text) from public;
grant execute on function public.admin_ed_fragen(text, text, text, text, text, text) to authenticated;

-- opcije editora: ponuđene razine (zajednicko, nac:<zemlja svake skupine>, sve već upisane – 87-03 dodaje IR regije)
create or replace function public.admin_ed_optionen()
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'zielgruppen', coalesce((select jsonb_agg(jsonb_build_object('id', z.id, 'name', z.name, 'sprache', z.sprache, 'gebiet', z.gebiet,
                                 'fragen', (select count(*) from public.katalog_fragen f where f.zielgruppe = z.id),
                                 'izdanja', coalesce((select jsonb_agg(jsonb_build_object('edition', x.edition, 'fragen', x.n) order by x.edition)
                                                        from (select f.edition, count(*) n from public.katalog_fragen f where f.zielgruppe = z.id group by f.edition) x), '[]'::jsonb))
                               order by z.sortierung, z.id) from public.zielgruppen z), '[]'::jsonb),
    'editionen', coalesce((select jsonb_agg(jsonb_build_object('edition', e.edition, 'name', e.name) order by e.edition) from public.katalog_editionen e), '[]'::jsonb),
    'gruppen', coalesce((select jsonb_agg(jsonb_build_object('kod', g.kod) order by g.kod) from public.inhalt_gruppen g where g.ober is null), '[]'::jsonb),
    'namen', coalesce((select jsonb_object_agg(x.zielgruppe, x.m) from (select n.zielgruppe, jsonb_object_agg(n.kod, n.name) as m
                                                                         from public.gruppen_namen n group by n.zielgruppe) x), '{}'::jsonb),
    'razine', coalesce((select jsonb_agg(r order by r <> 'zajednicko', r) from (
                          select 'zajednicko' as r
                          union select 'nac:' || z.gebiet from public.zielgruppen z where z.gebiet ~ '^[A-Z]{2}$'
                          union select f.razina from public.katalog_fragen f where f.razina is not null) x), '[]'::jsonb));
end;
$function$;

-- tekstovi admina
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($$admin.ed_ebene$$, $$de-DE$$, $$admin$$, to_jsonb($$Fahrt$$::text), $$quelle$$),
($$admin.ed_ebene$$, $$en-GB$$, $$admin$$, to_jsonb($$Drive$$::text), $$import$$),
($$admin.ed_ebene$$, $$hr-HR$$, $$admin$$, to_jsonb($$Vožnja$$::text), $$import$$),
($$admin.ed_ebene_alle$$, $$de-DE$$, $$admin$$, to_jsonb($$alle$$::text), $$quelle$$),
($$admin.ed_ebene_alle$$, $$en-GB$$, $$admin$$, to_jsonb($$all$$::text), $$import$$),
($$admin.ed_ebene_alle$$, $$hr-HR$$, $$admin$$, to_jsonb($$sve$$::text), $$import$$),
($$admin.ed_ebene_zaj$$, $$de-DE$$, $$admin$$, to_jsonb($$gemeinsam$$::text), $$quelle$$),
($$admin.ed_ebene_zaj$$, $$en-GB$$, $$admin$$, to_jsonb($$shared$$::text), $$import$$),
($$admin.ed_ebene_zaj$$, $$hr-HR$$, $$admin$$, to_jsonb($$zajedničko$$::text), $$import$$),
($$admin.ed_ebene_ir$$, $$de-DE$$, $$admin$$, to_jsonb($$Interrail$$::text), $$quelle$$),
($$admin.ed_ebene_ir$$, $$en-GB$$, $$admin$$, to_jsonb($$Interrail$$::text), $$import$$),
($$admin.ed_ebene_ir$$, $$hr-HR$$, $$admin$$, to_jsonb($$Interrail$$::text), $$import$$),
($$admin.ed_ebene_nac$$, $$de-DE$$, $$admin$$, to_jsonb($$national$$::text), $$quelle$$),
($$admin.ed_ebene_nac$$, $$en-GB$$, $$admin$$, to_jsonb($$national$$::text), $$import$$),
($$admin.ed_ebene_nac$$, $$hr-HR$$, $$admin$$, to_jsonb($$nacionalno$$::text), $$import$$),
($$admin.ed_ebene_info$$, $$de-DE$$, $$admin$$, to_jsonb($$In welcher Fahrt die Frage kommt: gemeinsam (alle Karten und Sprachen 1:1), Interrail-Region oder national (ein Land).$$::text), $$quelle$$),
($$admin.ed_ebene_info$$, $$en-GB$$, $$admin$$, to_jsonb($$Which drive the question appears in: shared (all maps and languages 1:1), Interrail region or national (one country).$$::text), $$import$$),
($$admin.ed_ebene_info$$, $$hr-HR$$, $$admin$$, to_jsonb($$U kojoj vožnji dolazi pitanje: zajedničko (sve karte i jezici 1:1), Interrail regija ili nacionalno (jedna zemlja).$$::text), $$import$$),
($$admin.ed_fehler_razina$$, $$de-DE$$, $$admin$$, to_jsonb($$Ungültige Fahrt-Ebene.$$::text), $$quelle$$),
($$admin.ed_fehler_razina$$, $$en-GB$$, $$admin$$, to_jsonb($$Invalid drive level.$$::text), $$import$$),
($$admin.ed_fehler_razina$$, $$hr-HR$$, $$admin$$, to_jsonb($$Neispravna razina vožnje.$$::text), $$import$$)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

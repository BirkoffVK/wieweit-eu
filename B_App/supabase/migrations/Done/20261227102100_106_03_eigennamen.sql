-- Sprint 106-03: izvorni nazivi jezika i zemalja (izbornici: Ελλάδα, Hrvatska, Français) iz baze umjesto Intl.DisplayNames (Chrome i Worker
-- nemaju podatke za sve jezike: „Mazedonisch“, „AM“, „Irish“). Bez novih tekstova za održavanje – slaže se iz postojećih izvora:
--   eigen.sprache.<jezik sučelja>       jezici.naziv
--   eigen.land.<ZEMLJA>_<jezik sučelja> land.<ZEMLJA> na tom jeziku (nacionalne igre × njihovi jezici)
--   eigen.land.<ZEMLJA>                 land.<ZEMLJA> na (prvom) jeziku te zemlje
-- Dodaje se paketu de-DE (rezerva svih jezika: igra i Worker ga uvijek učitaju).
create or replace function public.ui_eigennamen()
returns jsonb language sql stable security definer set search_path to ''
as $f$
  with spr as (select s.code, s.basis from public.ui_sprachen s where s.spiel),
  tekst as (select t.schluessel, t.sprache, t.wert from public.ui_texte t where t.bereich = 'spiel' and t.aktiv and t.schluessel like 'land.%'),
  -- naziv zemlje na jeziku: jezik → osnova → osnova osnove
  naziv as (
    select right(k.schluessel, 2) land, s.code,
           coalesce((select t.wert from tekst t where t.schluessel = k.schluessel and t.sprache = s.code),
                    (select t.wert from tekst t where t.schluessel = k.schluessel and t.sprache = s.basis),
                    (select t.wert from tekst t join public.ui_sprachen b on b.code = s.basis where t.schluessel = k.schluessel and t.sprache = b.basis)) wert
      from (select distinct schluessel from tekst where schluessel ~ '^land\.[A-Z]{2}$') k cross join spr s),
  igre as (select x ->> 'land' land, x ->> 'sprache' glavni, x -> 'sprachen' sprachen
             from jsonb_array_elements(to_jsonb(public.igre_liste())) x where coalesce(x ->> 'razina', 'nac') = 'nac'),
  parovi as (select distinct i.land, l.code from igre i cross join lateral jsonb_array_elements_text(i.sprachen) l(code)),
  jez as (select distinct on (j.ui_sprache) j.ui_sprache code, j.naziv from public.jezici j where j.ui_sprache is not null order by j.ui_sprache, j.reihenfolge),
  -- glavni jezik zemlje: jezik igre, inače jezik s oznakom te zemlje (en-US → US)
  glavni as (select distinct on (n.land) n.land, n.wert from naziv n left join igre i on i.land = n.land
              where n.wert is not null and (n.code = i.glavni or split_part(n.code, '-', 2) = n.land)
              order by n.land, (n.code = i.glavni) desc nulls last, n.code),
  sve as (
    select 'eigen.sprache.' || code k, to_jsonb(naziv) w from jez
    union all select 'eigen.land.' || n.land || '_' || n.code, n.wert from parovi p join naziv n on n.land = p.land and n.code = p.code where n.wert is not null
    union all select 'eigen.land.' || land, wert from glavni)
  select coalesce(jsonb_object_agg(k, w), '{}'::jsonb) from sve;
$f$;
revoke all on function public.ui_eigennamen() from public, anon, authenticated;

create or replace function public.ui_texte_sprache(p_sprache text)
returns jsonb language sql stable security definer set search_path to ''
as $function$
  select case when exists (select 1 from public.ui_sprachen s where s.code = p_sprache) or p_sprache = 'de-DE' then
    coalesce((select jsonb_build_object('_basis', s.basis) from public.ui_sprachen s where s.code = p_sprache and s.basis is not null), '{}'::jsonb)
    || case when p_sprache = 'de-DE' then public.ui_eigennamen() else '{}'::jsonb end -- 106-03: izvorni nazivi
    || coalesce((select jsonb_object_agg(t.schluessel, t.wert order by t.schluessel)
                   from public.ui_texte t where t.bereich = 'spiel' and t.aktiv and t.sprache = p_sprache), '{}'::jsonb)
  end;
$function$;

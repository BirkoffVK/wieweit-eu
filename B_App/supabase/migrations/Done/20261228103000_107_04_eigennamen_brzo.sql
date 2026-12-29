-- Sprint 107-04 (27. 12. 2026): ui_texte_sprache('de-DE') trajala je 1,6-2,0 s jer je ui_eigennamen (106-03) za svaku zemlju i jezik tražila
-- naziv podupitom. Isti rezultat (usporedba md5, 150 naziva), 0,09 s.
create or replace function public.ui_eigennamen()
returns jsonb
language sql stable security definer set search_path = ''
as $$
with spr as (select s.code, s.basis, b.basis as basis2 from public.ui_sprachen s left join public.ui_sprachen b on b.code = s.basis where s.spiel),
  tekst as materialized (select t.schluessel, t.sprache, t.wert from public.ui_texte t where t.bereich = 'spiel' and t.aktiv and t.schluessel like 'land.%'),
  -- naziv zemlje na jeziku: jezik → osnova → osnova osnove (107-04: spoj umjesto podupita po retku – 1,6 s → 0,1 s)
  naziv as materialized (
    select right(k.schluessel, 2) land, s.code, coalesce(t1.wert, t2.wert, t3.wert) wert
      from (select distinct schluessel from tekst where schluessel ~ '^land\.[A-Z]{2}$') k cross join spr s
      left join tekst t1 on t1.schluessel = k.schluessel and t1.sprache = s.code
      left join tekst t2 on t2.schluessel = k.schluessel and t2.sprache = s.basis
      left join tekst t3 on t3.schluessel = k.schluessel and t3.sprache = s.basis2),
  igre as materialized (select x ->> 'land' land, x ->> 'sprache' glavni, x -> 'sprachen' sprachen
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
$$;

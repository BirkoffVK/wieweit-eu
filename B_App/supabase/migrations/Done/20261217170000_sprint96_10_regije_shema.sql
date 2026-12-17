-- Sprint 96-10 (Kresimir 17. 12. 2026): Statistika › Karta – popis „osvojeno po područjima“ na IR kartama po SLUŽBENIM višim regijama
-- (NUTS-1/2/3 ili službene nacionalne regije), ne po ~100 jedinica s obrisa. Kolodvor IR karte → regija (Wikidata QID); naziv regije na jeziku
-- sučelja igrača (Wikidata), inače en, inače prvi postojeći. Karte bez zapisa (nacionalne, KO-EU po državama) ostaju kao prije.
-- Podaci: 20261217170100_sprint96_10_regije_podaci.sql (alat B_App/_tmp/regije_ir/regije.py).
begin;

create table if not exists public.statistik_regije (
  qid text primary key,
  nazivi jsonb not null default '{}'::jsonb -- jezik (de, hr, sr = latinica …) → naziv
);
create table if not exists public.statistik_regije_orte (
  karta text not null references public.karte (kod) on update cascade on delete cascade,
  ort text not null,
  regija text not null references public.statistik_regije (qid) on update cascade,
  primary key (karta, ort)
);
alter table public.statistik_regije enable row level security;
alter table public.statistik_regije_orte enable row level security;
revoke all on public.statistik_regije, public.statistik_regije_orte from anon, authenticated;

create or replace function public.statistik_regija_naziv(p_qid text, p_user uuid)
returns text
language sql stable security definer set search_path = '' as $$
  select case when p_qid is null then null else
    (select coalesce(r.nazivi ->> split_part(coalesce(public.ui_sprache_von(p_user), 'en'), '-', 1), r.nazivi ->> 'en',
                     (select x.value from jsonb_each_text(r.nazivi) x order by x.key limit 1), r.qid)
       from public.statistik_regije r where r.qid = p_qid) end;
$$;
revoke all on function public.statistik_regija_naziv(text, uuid) from public, anon, authenticated;

-- meine_statistik: popis po regiji (IR), uz naziv; bez zapisa kao prije (bl jedinice)
do $$
declare v text;
begin
  v := pg_get_functiondef('public.meine_statistik(text)'::regprocedure);
  v := replace(v,
$a$           'laender', coalesce((select jsonb_agg(jsonb_build_object('bl', b.bl, 'proz', b.proz) order by b.proz desc, b.bl)
                                  from (select f.bl, round(100.0 * coalesce(sum(f.km2) filter (where f.id in (select id from ids)), 0) / nullif(sum(f.km2), 0), 1) as proz
                                          from f where f.bl is not null group by f.bl) b), '[]'::jsonb))$a$,
$b$           'laender', coalesce((select jsonb_agg(jsonb_build_object('bl', b.bl, 'name', b.name, 'proz', b.proz) order by b.proz desc, b.bl)
                                  from (select coalesce(rg.regija, f.bl) as bl, /* 96-10 */ max(public.statistik_regija_naziv(rg.regija, v_uid)) as name,
                                               round(100.0 * coalesce(sum(f.km2) filter (where f.id in (select id from ids)), 0) / nullif(sum(f.km2), 0), 1) as proz
                                          from f left join public.statistik_regije_orte rg on rg.karta = f.karta and rg.ort = f.id
                                         where coalesce(rg.regija, f.bl) is not null group by coalesce(rg.regija, f.bl)) b), '[]'::jsonb))$b$);
  if v not like '%96-10%' then raise exception 'meine_statistik: zamjena nije uspjela'; end if;
  execute v;
end $$;

commit;

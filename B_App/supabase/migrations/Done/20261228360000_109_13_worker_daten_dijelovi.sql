-- Sprint 109 (28. 12. 2026): sadržaj Workera u dijelovima. Prije je svaki novi izolat Workera čitao cijelu snimku odjednom (22,6 MB), a upit
-- javnog ključa smije trajati 3 s, pa ga je baza znala prekinuti (57014). Dijelovi: kern (igre, kolodvori, slike, veze, veličine karata),
-- jezik:<jezik> (nazivi i rečenice kolodvora), karta:<KARTA> (obrisi). worker_daten() ostaje (stari Worker i rezerva novoga).
begin;
create table if not exists public.worker_daten_dijelovi (
  kljuc text primary key,
  v     text not null,
  daten jsonb not null
);
comment on table public.worker_daten_dijelovi is '109: dijelovi snimke worker_daten_snimka za Worker; puni worker_daten_osvjezi()';
alter table public.worker_daten_dijelovi enable row level security;
revoke all on public.worker_daten_dijelovi from public, anon, authenticated;

create or replace function public.worker_daten_dijelovi_slozi()
 returns void language sql security definer set search_path to ''
as $function$
  with s as materialized (select x.v, x.daten from public.worker_daten_snimka x where x.id = 1),
  t as materialized (
    select 'kern' as kljuc, s.v,
           (s.daten - 'orteSprachen' - 'karten') || jsonb_build_object('karten',
             (select coalesce(jsonb_object_agg(k.key, jsonb_build_object('w', k.value -> 'w', 'h', k.value -> 'h', 'box', k.value -> 'box')), '{}'::jsonb)
                from jsonb_each(s.daten -> 'karten') k)) as daten
      from s
    union all
    select 'jezik:' || j.key, s.v, j.value from s cross join lateral jsonb_each(s.daten -> 'orteSprachen') j
    union all
    select 'karta:' || k.key, s.v, jsonb_build_object('laender', k.value -> 'laender', 'seen', k.value -> 'seen')
      from s cross join lateral jsonb_each(s.daten -> 'karten') k
  )
  insert into public.worker_daten_dijelovi (kljuc, v, daten) select t.kljuc, t.v, t.daten from t
  on conflict (kljuc) do update set v = excluded.v, daten = excluded.daten;
$function$;
revoke all on function public.worker_daten_dijelovi_slozi() from public, anon, authenticated;

-- jedan dio + _v (njegova verzija); nepoznat ključ = null
create or replace function public.worker_daten_dio(p_kljuc text)
 returns jsonb language sql stable security definer set search_path to ''
as $function$
  select d.daten || jsonb_build_object('_v', d.v) from public.worker_daten_dijelovi d where d.kljuc = p_kljuc;
$function$;
revoke all on function public.worker_daten_dio(text) from public;
grant execute on function public.worker_daten_dio(text) to anon, authenticated;

create or replace function public.worker_daten_osvjezi(p_sila boolean default false)
 returns text language plpgsql security definer set search_path to ''
as $function$
declare
  v_v text;
  v_stari text;
begin
  -- isti ključ kao Worker (inhalt.ts): verzije područja karte, igre, regeln spojene točkom
  select string_agg(coalesce((select iv.verzija from public.inhalt_verzija iv where iv.bereich = u.b), 0)::text, '.' order by u.n)
    into v_v from unnest(array['karte', 'igre', 'regeln']) with ordinality u(b, n);
  select s.v into v_stari from public.worker_daten_snimka s where s.id = 1;
  if not p_sila and v_stari is not distinct from v_v then return 'isto ' || v_v; end if;
  insert into public.worker_daten_snimka (id, v, daten, izracunato) values (1, v_v, public.worker_daten_izracun(), now())
  on conflict (id) do update set v = excluded.v, daten = excluded.daten, izracunato = excluded.izracunato;
  perform public.worker_daten_dijelovi_slozi(); -- 109
  return 'novo ' || v_v;
end;
$function$;

select public.worker_daten_dijelovi_slozi();
commit;

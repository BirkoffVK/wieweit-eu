-- Sprint 102-01 (Kresimir 23. 12. 2026: „kolodvori i veze koji ne sudjeluju u današnjoj vožnji potpuno nestaju; igra ih ni ne učitava“).
-- Koridor rute: kolodvori dovoljno blizu trase da mogu biti najbliži nekoj njezinoj točki (+ veze trase). Igra s koridorom računa polja
-- uz trasu (najbliži kolodvor, web/lib/felder.ts feldBei) ISTO kao s cijelom mrežom:
--   r = najveća udaljenost točke trase od njoj najbližeg kolodvora (uzorci na najviše 1 jedinicu karte + korak uzorka);
--   kolodvor koji je najbliži nekoj točki trase leži najviše r od trase → koridor = svi kolodvori unutar r od trase.
-- Samo dodaje (stupac, funkcije, zakazani posao) – igra se ne mijenja dok se ne objavi novi kod (102-03).
begin;

alter table public.rute add column if not exists koridor jsonb; -- { h: hash mreže, o: [[id, x, y]], k: [[a, b, km]] veze trase redom }

create or replace function public.ruta_koridor_izracun(p_karta text, p_ids text[])
 returns jsonb
 language sql
 stable security definer
 set search_path to ''
as $function$
  with g as materialized (select k.netz, k.netz_hash from public.karta_geometrie k where k.karta = p_karta),
  o as materialized (  -- kolodvori objavljene mreže (x, y kao u mreži – igra ih dobiva nepromijenjene)
    select x ->> 'id' as id, x -> 'x' as xj, x -> 'y' as yj, (x ->> 'x')::float8 as x, (x ->> 'y')::float8 as y
      from g cross join lateral jsonb_array_elements(g.netz -> 'orte') x
  ),
  t as materialized (select u.nr, o.id, o.x, o.y from unnest(p_ids) with ordinality u(id, nr) join o on o.id = u.id),
  seg as materialized (  -- dionice trase (igra: position() je pravac između kolodvora)
    select a.nr, a.id as a, b.id as b, a.x as x1, a.y as y1, b.x - a.x as dx, b.y - a.y as dy, (b.x - a.x) ^ 2 + (b.y - a.y) ^ 2 as l2
      from t a join t b on b.nr = a.nr + 1
  ),
  uz as materialized (  -- točke na trasi, razmak najviše 1 jedinica karte
    select s.x1 + s.dx * i / m.n as px, s.y1 + s.dy * i / m.n as py, sqrt(s.l2) / m.n as korak
      from seg s cross join lateral (select greatest(1, ceil(sqrt(s.l2)))::int as n) m
      cross join lateral generate_series(0, m.n) i
  ),
  r as materialized (  -- polumjer koridora
    select max(sqrt(d.d2) + u.korak) + 1e-6 as r
      from uz u cross join lateral (select min((o.x - u.px) ^ 2 + (o.y - u.py) ^ 2) as d2 from o) d
  ),
  kor as (
    select o.id, o.xj, o.yj from o cross join r
     where o.id = any (p_ids)
        or exists (select 1 from seg s
                    cross join lateral (select case when s.l2 = 0 then 0 else greatest(0, least(1, ((o.x - s.x1) * s.dx + (o.y - s.y1) * s.dy) / s.l2)) end as tt) q
                    where (o.x - (s.x1 + q.tt * s.dx)) ^ 2 + (o.y - (s.y1 + q.tt * s.dy)) ^ 2 <= r.r ^ 2)
  ),
  kan as (  -- km veza trase iz mreže (igra: pfadAusIds; bez veze igra uzima ravnu udaljenost)
    select s.nr, e from seg s cross join g
     cross join lateral (select e from jsonb_array_elements(g.netz -> 'kanten') e
                          where (e ->> 0 = s.a and e ->> 1 = s.b) or (e ->> 0 = s.b and e ->> 1 = s.a) limit 1) k
  )
  select jsonb_build_object(
    'h', g.netz_hash,
    'o', coalesce((select jsonb_agg(jsonb_build_array(kor.id, kor.xj, kor.yj) order by kor.id) from kor), '[]'::jsonb),
    'k', coalesce((select jsonb_agg(kan.e order by kan.nr) from kan), '[]'::jsonb))
  from g;
$function$;
revoke all on function public.ruta_koridor_izracun(text, text[]) from public, anon, authenticated;

-- zakazani posao: rute bez koridora ili sa starim hashom (nakon „Objavi mrežu“), samo one u rasporedu, najprije dani najbliži danas
create or replace function public.rute_koridor_osvjezi(p_limit int default 120)
 returns int
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_n int;
begin
  with kand as (
    select r.kod
      from public.rute r join public.karta_geometrie g on g.karta = r.karta
     where (r.koridor is null or r.koridor ->> 'h' is distinct from g.netz_hash)
       and exists (select 1 from public.daily_offers d where d.ruta = r.kod)
     order by (select min(abs(d.game_date - current_date)) from public.daily_offers d where d.ruta = r.kod)
     limit p_limit
  )
  update public.rute r set koridor = public.ruta_koridor_izracun(r.karta, r.ids) from kand where r.kod = kand.kod;
  get diagnostics v_n = row_count;
  return v_n;
end;
$function$;
revoke all on function public.rute_koridor_osvjezi(int) from public, anon, authenticated;

-- igra: koridori ruta svojih dana { ruta: koridor }; ruta bez koridora (tek složena) za dane do sutra izračuna se odmah
create or replace function public.tage_koridori(p_igra text)
 returns jsonb
 language sql
 stable security definer
 set search_path to ''
as $function$
  select coalesce(jsonb_object_agg(y.kod, y.k) filter (where y.k is not null), '{}'::jsonb)
    from (select r.kod, coalesce(r.koridor, case when x.d <= current_date + 1 then public.ruta_koridor_izracun(r.karta, r.ids) end) as k
            from (select d.ruta, min(d.game_date) as d from public.daily_offers d where d.igra = p_igra and d.ruta is not null group by d.ruta) x
            join public.rute r on r.kod = x.ruta) y;
$function$;
grant execute on function public.tage_koridori(text) to anon, authenticated;

select cron.unschedule('wieweit-rute-koridor') where exists (select 1 from cron.job where jobname = 'wieweit-rute-koridor');
select cron.schedule('wieweit-rute-koridor', '* * * * *', $job$ select public.rute_koridor_osvjezi(); $job$);

commit;

-- Sprint 102-05 (23. 12. 2026): provjera – kolodvori koridora moraju zadržati redoslijed mreže. Točka točno na pola puta između dva
-- kolodvora (jednako blizu) igra daje prvom u popisu (feldBei, strogo <); abecedni redoslijed davao je granicu polja 0,0001 km drukčije.
-- Nakon izmjene svi koridori iznova (zakazani posao ih puni; ovdje ručno do kraja).
begin;

create or replace function public.ruta_koridor_izracun(p_karta text, p_ids text[])
 returns jsonb
 language sql
 stable security definer
 set search_path to ''
as $function$
  with g as materialized (select k.netz, k.netz_hash from public.karta_geometrie k where k.karta = p_karta),
  o as materialized (  -- kolodvori objavljene mreže (x, y kao u mreži – igra ih dobiva nepromijenjene)
    select x ->> 'id' as id, x -> 'x' as xj, x -> 'y' as yj, (x ->> 'x')::float8 as x, (x ->> 'y')::float8 as y, x.nr
      from g cross join lateral jsonb_array_elements(g.netz -> 'orte') with ordinality x(x, nr)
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
    select o.id, o.xj, o.yj, o.nr from o cross join r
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
    'o', coalesce((select jsonb_agg(jsonb_build_array(kor.id, kor.xj, kor.yj) order by kor.nr) from kor), '[]'::jsonb),
    'k', coalesce((select jsonb_agg(kan.e order by kan.nr) from kan), '[]'::jsonb))
  from g;
$function$;

update public.rute set koridor = null where koridor is not null;

commit;

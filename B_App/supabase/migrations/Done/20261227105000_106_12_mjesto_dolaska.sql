-- Sprint 106-12 A (P1): isto mjesto dolaska svugdje – zadnji kolodvor trase do kojeg je vlak stvarno stigao (pravilo 73-02),
-- ne kolodvor polja u kojem je stao. Spremljeni rezultati vožnji (hin_result) se ne mijenjaju; računa se pri čitanju iz koridora rute.
create or replace function public.ruta_stigao(p_ruta text, p_km numeric, p_inace text)
returns text language sql stable security definer set search_path to '' as $$
  with r as (select x.ids, coalesce(x.koridor, public.ruta_koridor_izracun(x.karta, x.ids)) as k from public.rute x where x.kod = p_ruta),
  s as (select u.id, u.nr, lag(u.id) over (order by u.nr) as prije from r, unnest(r.ids) with ordinality u(id, nr)),
  d as (select s.id, s.nr, s.prije,
               (select (e->>2)::numeric from r, jsonb_array_elements(r.k->'k') e
                 where (e->>0 = s.id and e->>1 = s.prije) or (e->>1 = s.id and e->>0 = s.prije) limit 1) as km
          from s),
  z as (select id, nr, bool_or(prije is not null and km is null) over () as rupa, sum(coalesce(km, 0)) over (order by nr) as km from d)
  select coalesce((select z.id from z where not z.rupa and z.km <= coalesce(p_km, 0) + 0.01 order by z.nr desc limit 1), p_inace);
$$;
revoke all on function public.ruta_stigao(text, numeric, text) from public, anon, authenticated;

do $m$
declare v text; n text;
begin
  v := pg_get_functiondef('public.spieler_karte(uuid)'::regprocedure);
  n := replace(v, $a$'station', j.hin_result->>'station'$a$, $b$'station', public.ruta_stigao(coalesce(j.ruta, o.ruta), (j.hin_result->>'km')::numeric, j.hin_result->>'station')$b$);
  if n = v then raise exception 'spieler_karte: mjesto nije nađeno'; end if;
  execute n;
  v := pg_get_functiondef('public.liga_tabelle(uuid,date,text)'::regprocedure);
  n := replace(v, $a$(array_agg(v.hin_result->>'station'))[1]$a$, $b$public.ruta_stigao((array_agg(v.ruta_o))[1], (array_agg((v.hin_result->>'km')::numeric))[1], (array_agg(v.hin_result->>'station'))[1])$b$);
  if n = v then raise exception 'liga_tabelle: mjesto nije nađeno'; end if;
  v := n;
  n := replace(v, 'select j.*, coalesce((j.hin_result', 'select j.*, coalesce(j.ruta, o.ruta) as ruta_o, coalesce((j.hin_result');
  if n = v then raise exception 'liga_tabelle: ruta nije nađena'; end if;
  execute n;
end $m$;

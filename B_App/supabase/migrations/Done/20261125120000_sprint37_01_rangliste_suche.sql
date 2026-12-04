-- Sprint 37-01 (dopuna 25. 11. 2026, zahtjev Kresimira): ljestvica – traženje igrača po imenu (p_suche).
-- Stara funkcija s jednim argumentom se zamjenjuje (dvije verzije zbunile bi PostgREST).
drop function if exists public.duell_rangliste(uuid);

-- ljestvica: svi igrači (prijavljeni, od rangliste_min završenih duela) ili jedna Freundesliga (članovi s barem 1 duelom)
create or replace function public.duell_rangliste(p_liga uuid default null, p_suche text default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  v_min integer := coalesce((public.duell_konst()->>'rangliste_min')::int, 10);
  v_suche text := nullif(lower(btrim(coalesce(p_suche, ''))), '');
begin
  if char_length(v_suche) < 2 then v_suche := null; end if;
  if p_liga is null and not public.ist_angemeldet(v_uid) then
    return jsonb_build_object('gast', true);
  end if;
  if p_liga is not null and not exists (select 1 from public.liga_mitglieder m where m.liga_id = p_liga and m.user_id = v_uid) then
    raise exception 'duell_rangliste_kein_mitglied' using errcode = 'P0001';
  end if;
  return (
    with kand as (
      select w.user_id, w.rating from public.duell_wertung w
       where case when p_liga is null
                  then w.duelle >= v_min
                       and exists (select 1 from auth.users au where au.id = w.user_id and not au.is_anonymous and au.email is not null)
                  else w.duelle >= 1
                       and exists (select 1 from public.liga_mitglieder m where m.liga_id = p_liga and m.user_id = w.user_id) end),
    r as (select kand.user_id, kand.rating, rank() over (order by kand.rating desc)::int as platz from kand),
    -- traženje po imenu (bez znakova LIKE): do 20 pogodaka s pravim mjestom; bez traženja top 10
    sicht as ((select r.*, public.anzeige_name(r.user_id) as name from r
                where v_suche is null order by r.platz, r.user_id limit 10)
              union all
              (select r.*, public.anzeige_name(r.user_id) as name from r
                where v_suche is not null and position(v_suche in lower(public.anzeige_name(r.user_id))) > 0))
    select jsonb_build_object(
      'liste', coalesce((select jsonb_agg(jsonb_build_object('platz', x.platz, 'name', x.name,
                                                             'rating', x.rating, 'ich', x.user_id = v_uid) order by x.platz, x.user_id)
                           from (select * from sicht order by sicht.platz, sicht.user_id limit case when v_suche is null then 10 else 20 end) x), '[]'::jsonb),
      'suche', v_suche is not null,
      'ich', (select jsonb_build_object('platz', r.platz, 'rating', r.rating) from r where r.user_id = v_uid),
      'gesamt', (select count(*) from r),
      'min', v_min,
      'ligen', (select coalesce(jsonb_agg(jsonb_build_object('id', l.id, 'name', l.name) order by l.name), '[]'::jsonb)
                  from public.ligen l join public.liga_mitglieder m on m.liga_id = l.id
                 where m.user_id = v_uid and l.archiviert_at is null))
  );
end;
$$;
revoke all on function public.duell_rangliste(uuid, text) from public, anon;
grant execute on function public.duell_rangliste(uuid, text) to authenticated;

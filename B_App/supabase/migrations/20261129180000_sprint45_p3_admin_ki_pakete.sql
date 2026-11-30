-- Sprint 45-P3 (odluke Kresimira 29. 11. 2026): admin ne povlači cijeli red za pregled samo da bi ga prebrojao.
--   admin_ki_pakete(p_spiel)            – „laka funkcija“: samo BROJEVI otvorenih odgovora bez KI-prijedloga, po ligi i pitanju
--   admin_ki_paket(p_liga, von, bis, n) – redci JEDNOG paketa za prompt (najviše n, najprije s najviše igrača)
--   admin_pending_count(p_spiel)        – dozvola admina se provjerava jednom, ne za svaki redak
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

-- ---------- brojevi po paketu ----------
create or replace function public.admin_ki_pakete(p_spiel text)
returns table (spiel text, pos smallint, n integer)
language plpgsql
stable
security definer
set search_path = ''
as $$
begin
  if not public.is_admin() or not public.admin_spiel_erlaubt(p_spiel) then raise exception 'nur für Admin'; end if;
  return query
  select o.country, m.pos, count(*)::integer
    from public.answer_reviews r
    join public.daily_offers o on o.id = r.daily_offer_id
    join public.spiele s on s.id = o.country and coalesce(s.haupt, s.id) = p_spiel
    cross join lateral (
      select e.position as pos
        from public.answer_entries e
       where e.review_id = r.id
       order by e.id
       limit 1
    ) m
   where r.status = 'pending' and r.vorschlag is null
   group by o.country, m.pos;
end;
$$;

-- ---------- redci jednog paketa (za prompt) ----------
create or replace function public.admin_ki_paket(p_liga text, p_von integer, p_bis integer, p_limit integer default 50)
returns table (
  id bigint,
  daily_offer_id bigint,
  game_date date,
  question_id text,
  sample text,
  varianten text[],
  spieler integer,
  anzahl integer
)
language plpgsql
stable
security definer
set search_path = ''
as $$
begin
  if not public.is_admin() or not public.admin_spiel_erlaubt(p_liga) then raise exception 'nur für Admin'; end if;
  return query
  select r.id, r.daily_offer_id, o.game_date, r.question_id, r.sample,
         array(select distinct e2.raw_text from public.answer_entries e2 where e2.review_id = r.id limit 5),
         s.spieler, s.anzahl
    from public.answer_reviews r
    join public.daily_offers o on o.id = r.daily_offer_id and o.country = p_liga
    cross join lateral (
      select e.position as pos
        from public.answer_entries e
       where e.review_id = r.id
       order by e.id
       limit 1
    ) m
    cross join lateral (
      select count(*)::integer as anzahl, count(distinct j.owner_id)::integer as spieler
        from public.answer_entries e
        join public.journeys j on j.id = e.journey_id
       where e.review_id = r.id and j.superseded_at is null
    ) s
   where r.status = 'pending' and r.vorschlag is null
     and m.pos between coalesce(p_von, 1) and coalesce(p_bis, 99)
   order by s.spieler desc, s.anzahl desc, r.first_entered_at
   limit greatest(1, least(coalesce(p_limit, 50), 200));
end;
$$;

-- ---------- broj otvorenih (navigacija) ----------
-- Izvor: 20261129110000_sprint44_06_admin_sprache_spiel.sql – isti rezultat; dozvoljene igre se čitaju jednom iz admins (prije: funkcija po retku).
create or replace function public.admin_pending_count(p_spiel text default null)
returns integer
language plpgsql
stable
security definer
set search_path = ''
as $$
declare
  v_spiele text[];
  v_alle boolean;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select a.spiele, a.spiele is null into v_spiele, v_alle from public.admins a where a.user_id = (select auth.uid());
  if not found then return 0; end if;
  return (select count(*)::integer
            from public.answer_reviews r
            join public.daily_offers o on o.id = r.daily_offer_id
            join public.spiele s on s.id = o.country
           where r.status = 'pending'
             and (v_alle or coalesce(s.haupt, s.id) = any (v_spiele))
             and (p_spiel is null or coalesce(s.haupt, s.id) = p_spiel));
end;
$$;

revoke execute on function public.admin_ki_pakete(text), public.admin_ki_paket(text, integer, integer, integer) from public, anon;
grant execute on function public.admin_ki_pakete(text), public.admin_ki_paket(text, integer, integer, integer) to authenticated, service_role;

-- ---------- „Alle neu berechnen“ ukinut (odluka Kresimira 29. 11. 2026) ----------
-- Gumb je uklonjen iz admina; funkcija ostaje u bazi, ali je admin više ne može pozvati (cijela baza se nikad ne preračunava).
revoke execute on function public.admin_fortschritt_neu(integer, integer) from public, anon, authenticated;

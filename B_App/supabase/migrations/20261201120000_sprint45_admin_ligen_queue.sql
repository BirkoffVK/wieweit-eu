-- Sprint 45 (ispravak, nalaz Kresimira 30. 11. 2026: broj uz „Inhalte“ 2134, paketi KI-Prüfunga 1319).
-- Uz prijave bez upisa (…110000) još dva uzroka:
--   1. Regio lige su u public.spiele označene aktiv = false. Admin je popis liga čitao izravno iz tablice, a pravilo pristupa (spiele_lesen) daje
--      samo aktivne retke → KI-Prüfung nije pokazivao pakete Regio liga (785 prijava), Bestand nije pokazivao Regio lige.
--      → admin_ligen(): sve lige koje admin smije (i neaktivne), preko funkcije; admin_bestand bez uvjeta aktiv (+ polje aktiv).
--      Stanje „aktiv“ u igri se NE mijenja – to je odluka Kresimira.
--   2. „Für dich“ po zadanom traži prijave od jučer; prijave s prijedlogom KI-ja (KI nije bio siguran) starije od toga nisu se vidjele nigdje (9).
--      → admin_queue: prijava koja čeka i ima prijedlog KI-ja uvijek je na popisu.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create or replace function public.admin_ligen()
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (select coalesce(jsonb_agg(jsonb_build_object('id', s.id, 'name', s.name, 'art', s.art, 'haupt', s.haupt, 'aktiv', s.aktiv)
                                    order by s.reihenfolge, s.id), '[]'::jsonb)
            from public.spiele s where public.admin_spiel_erlaubt(s.id));
end;
$$;
revoke all on function public.admin_ligen() from public, anon;
grant execute on function public.admin_ligen() to authenticated, service_role;

-- Izvor: 20261201100000_sprint45_02d_admin_bestand.sql (admin_bestand) – doslovna kopija; bez uvjeta s.aktiv, dodano polje aktiv.
create or replace function public.admin_bestand(p_spiel text default null)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  v_heute date := public.game_today();
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'heute', v_heute,
    'spiele', coalesce((
      select jsonb_agg(jsonb_build_object(
               'id', s.id, 'name', s.name, 'art', s.art, 'aktiv', s.aktiv,
               'plan_bis', (select max(o.game_date) from public.daily_offers o where o.country = s.id and o.status <> 'draft'),
               'tage_voraus', (select count(*) from public.daily_offers o where o.country = s.id and o.status <> 'draft' and o.game_date > v_heute),
               'entwuerfe', (select count(*) from public.daily_offers o where o.country = s.id and o.status = 'draft' and o.game_date >= v_heute),
               'tage_gesamt', (select count(*) from public.daily_offers o where o.country = s.id and o.status <> 'draft'),
               'naechste', coalesce((select jsonb_agg(jsonb_build_object('datum', x.game_date, 'tag', x.day_no, 'stationen', to_jsonb(x.stations),
                                                                       'status', x.status::text) order by x.game_date)
                                      from (select o.game_date, o.day_no, o.stations, o.status from public.daily_offers o
                                             where o.country = s.id and o.game_date >= v_heute
                                             order by o.game_date limit 10) x), '[]'::jsonb),
               'duell', coalesce((select jsonb_agg(jsonb_build_object('bereich', d.bereich, 'aktiv', d.aktiv, 'test', d.test, 'nie', d.nie) order by d.bereich)
                                   from (select f.bereich,
                                                count(*) filter (where f.aktiv and not f.test) as aktiv,
                                                count(*) filter (where f.test) as test,
                                                count(*) filter (where f.aktiv and not f.test and f.gespielt = 0) as nie
                                           from public.duell_fragen f where f.liga = s.id group by f.bereich) d), '[]'::jsonb))
             order by s.reihenfolge, s.id)
        from public.spiele s
       -- 45 (30. 11. 2026): i lige koje u igri nisu aktivne – sadržaj i prijave postoje i za njih
       where public.admin_spiel_erlaubt(s.id)
         and (p_spiel is null or p_spiel = '' or public.spiel_haupt(s.id) = p_spiel)), '[]'::jsonb),
    -- trajne odluke o odgovorima (vrijede i kad se pitanje vrati)
    'regeln', coalesce((select jsonb_object_agg(x.kind, x.n) from (select r.kind::text as kind, count(*) as n from public.answer_rules r group by 1) x), '{}'::jsonb));
end;
$$;

-- Izvor: 20261129110000_sprint44_06_admin_sprache_spiel.sql (admin_queue) – doslovna kopija (isti potpis i stupci) + uvjet za prijave s prijedlogom KI-ja.
create or replace function public.admin_queue(p_status text default 'pending', p_from date default null, p_limit integer default 200, p_spiel text default null)
returns table (
  id bigint,
  daily_offer_id bigint,
  spiel text,
  game_date date,
  question_id text,
  richtung public.direction,
  "position" smallint,
  normalized text,
  sample text,
  varianten text[],
  status public.review_status,
  canonical text,
  lustig boolean,
  auto boolean,
  decided_via text,
  vorschlag text,
  vorschlag_antwort text,
  vorschlag_sicher boolean,
  vorschlag_lustig boolean,
  vorschlag_grund text,
  anzahl integer,
  spieler integer,
  preracun integer,
  first_entered_at timestamptz,
  decided_at timestamptz
)
language plpgsql
stable
security definer
set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return query
  select r.id, r.daily_offer_id, o.country, o.game_date, r.question_id, m.direction, m.pos,
         r.normalized, r.sample,
         array(select distinct e2.raw_text from public.answer_entries e2 where e2.review_id = r.id limit 5),
         r.status, r.canonical, r.lustig, r.auto, r.decided_via,
         r.vorschlag, r.vorschlag_antwort, r.vorschlag_sicher, r.vorschlag_lustig, r.vorschlag_grund,
         s.anzahl, s.spieler, public.recalc_impact(r.id),
         r.first_entered_at, r.decided_at
    from public.answer_reviews r
    join public.daily_offers o on o.id = r.daily_offer_id
    cross join lateral (
      select e.direction, e.position as pos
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
   where (p_status is null
          or (p_status = 'erledigt' and r.status <> 'pending')
          or (p_status <> 'erledigt' and r.status = p_status::public.review_status))
     -- 45 (30. 11. 2026): prijava koja čeka i već ima prijedlog KI-ja uvijek je na popisu, bez obzira na datum –
     -- KI nije bio siguran pa je čovjek mora riješiti; inače bi starija od „ab Datum“ zauvijek ostala nevidljiva
     and (p_from is null or o.game_date >= p_from or (r.status = 'pending' and r.vorschlag is not null))
    and public.admin_spiel_erlaubt(o.country)
    and (p_spiel is null or public.spiel_haupt(o.country) = p_spiel)
   order by s.spieler desc, r.first_entered_at
   limit greatest(1, least(coalesce(p_limit, 200), 2000));
end;
$$;

-- provjera: admin → Inhalte › Antworten: redovi paketa i za Regio lige (zbroj otvorenih = broj uz „Inhalte“ minus prijave s prijedlogom KI-ja);
--   „Für dich“ pokazuje 9 prijava s prijedlogom KI-ja; Inhalte › Bestand pokazuje i Regio lige (oznaka „nicht aktiv“).

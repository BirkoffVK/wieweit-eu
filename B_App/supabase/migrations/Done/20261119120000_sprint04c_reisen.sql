-- Wie weit? – Sprint 04c: javni podaci za stranice Reisen i „Tagesstand“ (usporedba s ostalima nakon vožnje)
-- Pokretanje: Supabase → SQL Editor → zalijepiti cijelu datoteku → Run (jednom, nakon 04a).
--
-- Odluke Kresimira (19. 11. 2026, A_Doku/AC_Sprint/04_…, toč. 2, 6, 13, 14, 16):
-- - javno samo zbirni podaci; nikad tko je gdje putovao
-- - dan je javan tek kad je zatvoren (od 00:15 sljedećeg dana – isto kao game_date_open / 04b); danas i budućnost: ništa
-- - pragovi (reisen_konst): statistika dana od 20 službenih vožnji · ćelija presjeka ispod 5 → "<5"
--   · igračev tekst (priznat moderacijom) javno od 3 igrača ili kad je u stalnom popisu (dauerhaft)
--   · postoci uz odgovore od 50 vožnji po pitanju i smjeru (kao rijetkost, regeln.yaml seltenheit_min_fahrten)
-- - javno samo 5 najčešćih odgovora po pitanju (najmanje vrijede); rijetki nikad
-- - „Schwerste Frage“: pitanje s najmanjim udjelom vožnji s ijednim priznatim odgovorom
-- - histogram rezultata u koracima od 5 % (posebno Hin i Rück; geblitzt odvojeno), računa se uživo iz vožnji
-- Funkcije reisen_* smiju zvati svi (anon ključ – Cloudflare Worker, Sprint 04f); tagesstand samo server (fahrt).

-- ───────────────────────── konstante ─────────────────────────
create or replace function public.reisen_konst()
returns jsonb
language sql
immutable
set search_path = ''
as $$ select '{"min_tag": 20, "min_zelle": 5, "min_spieler": 3, "min_prozent": 50, "top": 5, "bin": 5}'::jsonb $$;

-- dan je javan: prošao je i zatvoren (00:15 sljedećeg dana po Europe/Berlin)
create or replace function public.reisen_offen(p_datum date)
returns boolean
language sql
stable
set search_path = ''
as $$ select p_datum is not null and p_datum < public.game_today() and not public.game_date_open(p_datum) $$;

-- ćelija presjeka: ispod praga samo "<5"
create or replace function public.reisen_zelle(p_n bigint)
returns jsonb
language sql
immutable
set search_path = ''
as $$
  select case when coalesce(p_n, 0) < (public.reisen_konst() ->> 'min_zelle')::int
              then to_jsonb('<' || (public.reisen_konst() ->> 'min_zelle'))
              else to_jsonb(p_n) end
$$;

-- broj službenih vožnji dana
create or replace function public.reisen_fahrten(p_offer bigint)
returns integer
language sql
stable
security definer
set search_path = ''
as $$ select count(*)::integer from public.journeys where daily_offer_id = p_offer and superseded_at is null $$;

-- ───────────────────────── histogram i usporedba ─────────────────────────
-- p_dir: 'hin' | 'rueck'; {n, radar, avg, max, bins[20]} – bins po 5 % rezultata (proz), geblitzt nije u binovima
create or replace function public.reisen_histogramm(p_offer bigint, p_dir text)
returns jsonb
language sql
stable
security definer
set search_path = ''
as $$
  with w as (
    select coalesce((r ->> 'radar')::boolean, false) as radar, (r ->> 'proz')::numeric as proz
      from (
        select case when p_dir = 'rueck' then j.rueck_result else j.hin_result end as r
          from public.journeys j
         where j.daily_offer_id = p_offer and j.superseded_at is null
      ) x
     where r is not null
  )
  select jsonb_build_object(
    'n', (select count(*) from w),
    'radar', (select count(*) from w where radar),
    'avg', (select round(avg(proz), 1) from w where not radar),
    'max', (select round(max(proz), 1) from w where not radar),
    'bins', (select jsonb_agg(coalesce(c.n, 0) order by g.i)
               from generate_series(0, 19) g(i)
               left join (
                 select least(19, greatest(0, floor(proz / 5)))::int as i, count(*) as n
                   from w where not radar and proz is not null group by 1
               ) c on c.i = g.i))
$$;

-- igračev rezultat prema ostalima: hinter (manje ili geblitzt), vor (više), gleich (isto, uključujući njega)
create or replace function public.reisen_vergleich(p_offer bigint, p_dir text, p_proz numeric, p_radar boolean)
returns jsonb
language sql
stable
security definer
set search_path = ''
as $$
  with w as (
    select coalesce((r ->> 'radar')::boolean, false) as radar, (r ->> 'proz')::numeric as proz
      from (
        select case when p_dir = 'rueck' then j.rueck_result else j.hin_result end as r
          from public.journeys j
         where j.daily_offer_id = p_offer and j.superseded_at is null
      ) x
     where r is not null
  )
  select case when p_proz is null or coalesce(p_radar, false) then '{}'::jsonb
         else jsonb_build_object(
           'hinter', (select count(*) from w where radar or proz < round(p_proz, 2)),
           'vor', (select count(*) from w where not radar and proz > round(p_proz, 2)),
           'gleich', (select count(*) from w where not radar and proz = round(p_proz, 2)))
         end
$$;

-- ───────────────────────── Tagesstand (igra, nakon vožnje; uživo) ─────────────────────────
-- poziva Edge Function „fahrt“ (akcija tagesstand) s igračevim rezultatom; histogram i usporedba tek od min_tag vožnji
create or replace function public.tagesstand(p_offer bigint, p_hin numeric, p_hin_radar boolean, p_rueck numeric, p_rueck_radar boolean)
returns jsonb
language plpgsql
stable
security definer
set search_path = ''
as $$
declare
  v_min integer := (public.reisen_konst() ->> 'min_tag')::int;
  v_n integer := public.reisen_fahrten(p_offer);
  v_h jsonb;
  v_r jsonb;
begin
  if v_n >= v_min then
    v_h := public.reisen_histogramm(p_offer, 'hin') || public.reisen_vergleich(p_offer, 'hin', p_hin, p_hin_radar);
    v_r := public.reisen_histogramm(p_offer, 'rueck');
    if (v_r ->> 'n')::int >= v_min then
      v_r := v_r || public.reisen_vergleich(p_offer, 'rueck', p_rueck, p_rueck_radar);
    else
      v_r := jsonb_build_object('n', (v_r ->> 'n')::int);
    end if;
  end if;
  return jsonb_build_object('fahrten', v_n, 'min', v_min, 'hin', v_h, 'rueck', v_r, 'stand', now());
end;
$$;

-- ───────────────────────── pitanja dana s javnim podacima ─────────────────────────
-- svih 8+8 pitanja dana i lokalna pitanja koja su se pojavila; bez popisa odgovora (samo broj);
-- top: 5 najčešćih priznatih (s našeg popisa, dauerhaft ili od min_spieler igrača), postotak od min_prozent vožnji
create or replace function public.reisen_fragen(p_offer bigint, p_mit_stat boolean)
returns jsonb
language sql
stable
security definer
set search_path = ''
as $$
  with k as (select public.reisen_konst() as c),
  tag as (select c.full_day as d from public.daily_offer_content c where c.daily_offer_id = p_offer),
  basis as (
    select 'hin'::text as dir, t.ord::int as pos, t.q, false as lokal
      from tag, jsonb_array_elements(coalesce(tag.d -> 'hin', '[]'::jsonb)) with ordinality as t(q, ord)
    union all
    select 'rueck', t.ord::int, t.q, false
      from tag, jsonb_array_elements(coalesce(tag.d -> 'rueck', '[]'::jsonb)) with ordinality as t(q, ord)
  ),
  lokal as (
    select distinct on (a.direction, a.question_id) a.direction::text as dir, a.position::int as pos,
           public.frage_aus_tag(p_offer, a.question_id) as q, true as lokal
      from public.journey_answers a
      join public.journeys j on j.id = a.journey_id
     where j.daily_offer_id = p_offer and j.superseded_at is null
       and not exists (select 1 from basis b where b.dir = a.direction::text and b.q ->> 'id' = a.question_id)
     order by a.direction, a.question_id, a.position
  ),
  alle as (select * from basis union all select * from lokal where q is not null),
  quote as (
    select a.direction::text as dir, a.question_id, count(*)::int as n_total,
           count(*) filter (where a.canonical is not null)::int as treffer
      from public.journey_answers a
      join public.journeys j on j.id = a.journey_id
     where j.daily_offer_id = p_offer and j.superseded_at is null
     group by 1, 2
  )
  select coalesce(jsonb_agg(
    jsonb_build_object(
      'richtung', al.dir,
      'position', al.pos,
      'lokal', al.lokal,
      'id', al.q ->> 'id',
      'frage', al.q ->> 'frage',
      'grenzen', al.q ->> 'grenzen',
      'bereich', al.q ->> 'bereich',
      'schwierigkeit', al.q ->> 'schwierigkeit',
      'ort', al.q ->> 'ort',
      'anzahl_antworten', jsonb_array_length(coalesce(al.q -> 'antworten', '[]'::jsonb)),
      'fahrten', coalesce(qu.n_total, 0),
      'treffer', case when p_mit_stat then qu.treffer end,
      'treffer_prozent', case when p_mit_stat and qu.n_total >= (k.c ->> 'min_prozent')::int
                              then round(100.0 * qu.treffer / qu.n_total, 1) end,
      'top', case when p_mit_stat then (
        select coalesce(jsonb_agg(jsonb_build_object(
                 'antwort', s.canonical,
                 'prozent', case when s.n_total >= (k.c ->> 'min_prozent')::int then round(100 * s.share, 1) end)
               order by s.n desc, s.canonical), '[]'::jsonb)
          from (
            select st.*
              from public.answer_daily_stats st
             where st.daily_offer_id = p_offer
               and st.direction::text = al.dir
               and st.question_id = al.q ->> 'id'
               and (
                 exists (select 1 from jsonb_array_elements(coalesce(al.q -> 'antworten', '[]'::jsonb)) x
                          where x ->> 'n' = st.canonical)
                 or exists (select 1 from public.answer_rules ru
                             where ru.question_id = st.question_id and ru.kind = 'dauerhaft' and ru.canonical = st.canonical)
                 or st.n >= (k.c ->> 'min_spieler')::int)
             order by st.n desc, st.canonical
             limit (k.c ->> 'top')::int
          ) s) end)
    order by (al.dir = 'rueck'), al.pos, al.lokal), '[]'::jsonb)
    from alle al
    cross join k
    left join quote qu on qu.dir = al.dir and qu.question_id = al.q ->> 'id'
$$;

-- najteže pitanje: najmanji udio priznatih odgovora, samo pitanja s barem min_tag vožnji
create or replace function public.reisen_schwerste(p_fragen jsonb)
returns jsonb
language sql
immutable
set search_path = ''
as $$
  select f - 'top'
    from jsonb_array_elements(coalesce(p_fragen, '[]'::jsonb)) f
   where (f ->> 'fahrten')::int >= (public.reisen_konst() ->> 'min_tag')::int
     and f ->> 'treffer' is not null
   order by (f ->> 'treffer')::numeric / (f ->> 'fahrten')::numeric, (f ->> 'fahrten')::int desc
   limit 1
$$;

-- ───────────────────────── javna stranica dana: /de/reisen/YYYY-MM-DD ─────────────────────────
-- null = dan ne postoji, još nije zatvoren ili nije objavljen (Worker → 404)
create or replace function public.reisen_tag(p_datum date)
returns jsonb
language plpgsql
stable
security definer
set search_path = ''
as $$
declare
  v_o public.daily_offers;
  v_n integer;
  v_ok boolean;
  v_fragen jsonb;
  v_stat jsonb;
  v_stand timestamptz;
begin
  if not public.reisen_offen(p_datum) then return null; end if;
  select * into v_o from public.daily_offers
   where country = 'de' and game_date = p_datum and status = 'published';
  if not found then return null; end if;

  v_n := public.reisen_fahrten(v_o.id);
  v_ok := v_n >= (public.reisen_konst() ->> 'min_tag')::int;
  v_fragen := public.reisen_fragen(v_o.id, v_ok);
  select computed_at into v_stand from public.daily_summary where daily_offer_id = v_o.id;

  if v_ok then
    select jsonb_build_object(
             'rueck', count(*) filter (where j.rueck_result is not null),
             'meister', public.reisen_zelle(count(*) filter (where (j.rueck_result ->> 'meister')::boolean)),
             'radar_hin', public.reisen_zelle(count(*) filter (where (j.hin_result ->> 'radar')::boolean)),
             'radar_rueck', public.reisen_zelle(count(*) filter (where (j.rueck_result ->> 'radar')::boolean)),
             'richtungen', (select coalesce(jsonb_object_agg(x.r, public.reisen_zelle(x.n)), '{}'::jsonb)
                              from (select j2.origin || '>' || j2.destination as r, count(*) as n
                                      from public.journeys j2
                                     where j2.daily_offer_id = v_o.id and j2.superseded_at is null
                                     group by 1) x),
             'hin', public.reisen_histogramm(v_o.id, 'hin'),
             'rueck_hist', case when count(*) filter (where j.rueck_result is not null) >= (public.reisen_konst() ->> 'min_tag')::int
                                then public.reisen_histogramm(v_o.id, 'rueck') end)
      into v_stat
      from public.journeys j
     where j.daily_offer_id = v_o.id and j.superseded_at is null;
  end if;

  return jsonb_build_object(
    'datum', p_datum,
    'tag', v_o.day_no,
    'stationen', to_jsonb(v_o.stations),
    'trassen', v_o.public_day -> 'trassen',
    'endgueltig', p_datum < public.game_today() - 1,  -- od dana +2 se više ništa ne preračunava
    'stand', coalesce(v_stand, now()),
    'fahrten', v_n,
    'statistik_ok', v_ok,
    'statistik', v_stat,
    'fragen', v_fragen,
    'schwerste', case when v_ok then public.reisen_schwerste(v_fragen) end,
    'vortag', (select max(o2.game_date) from public.daily_offers o2
                where o2.country = 'de' and o2.status = 'published' and o2.game_date < p_datum),
    'folgetag', (select min(o2.game_date) from public.daily_offers o2
                  where o2.country = 'de' and o2.status = 'published' and o2.game_date > p_datum
                    and public.reisen_offen(o2.game_date)),
    'konst', public.reisen_konst()
  );
end;
$$;

-- ───────────────────────── arhiva: svi javni dani (arhiva, sitemap) ─────────────────────────
-- p_monat 'YYYY-MM' ili null = svi; index = dovoljno vožnji za indeksiranje (inače noindex)
create or replace function public.reisen_archiv(p_monat text default null)
returns jsonb
language sql
stable
security definer
set search_path = ''
as $$
  select coalesce(jsonb_agg(jsonb_build_object(
           'datum', x.game_date,
           'tag', x.day_no,
           'stationen', to_jsonb(x.stations),
           'fahrten', case when x.n >= (public.reisen_konst() ->> 'min_tag')::int then x.n end,
           'index', x.n >= (public.reisen_konst() ->> 'min_tag')::int)
         order by x.game_date desc), '[]'::jsonb)
    from (
      select o.game_date, o.day_no, o.stations, public.reisen_fahrten(o.id) as n
        from public.daily_offers o
       where o.country = 'de' and o.status = 'published'
         and public.reisen_offen(o.game_date)
         and (p_monat is null or to_char(o.game_date, 'YYYY-MM') = p_monat)
    ) x
$$;

-- ───────────────────────── početna /de/reisen ─────────────────────────
create or replace function public.reisen_uebersicht()
returns jsonb
language plpgsql
stable
security definer
set search_path = ''
as $$
declare
  v_heute public.daily_offers;
  v_gestern date;
  v_g jsonb;
begin
  select * into v_heute from public.daily_offers
   where country = 'de' and status = 'published' and game_date = public.game_today();

  select max(o.game_date) into v_gestern from public.daily_offers o
   where o.country = 'de' and o.status = 'published' and public.reisen_offen(o.game_date);
  v_g := public.reisen_tag(v_gestern);

  return jsonb_build_object(
    'heute', case when v_heute.id is not null then
               jsonb_build_object('datum', v_heute.game_date, 'tag', v_heute.day_no, 'stationen', to_jsonb(v_heute.stations)) end,
    'gestern', case when v_g is not null then
                 jsonb_build_object('datum', v_g -> 'datum', 'tag', v_g -> 'tag', 'stationen', v_g -> 'stationen',
                                    'fahrten', case when (v_g ->> 'statistik_ok')::boolean then v_g -> 'fahrten' end,
                                    'statistik_ok', v_g -> 'statistik_ok', 'schwerste', v_g -> 'schwerste') end,
    'letzte', (select coalesce(jsonb_agg(e order by e ->> 'datum' desc), '[]'::jsonb)
                 from (select e from jsonb_array_elements(public.reisen_archiv(null)) e limit 7) z),
    'monate', (select coalesce(jsonb_agg(jsonb_build_object('monat', m.monat, 'tage', m.n) order by m.monat desc), '[]'::jsonb)
                 from (select to_char(o.game_date, 'YYYY-MM') as monat, count(*) as n
                         from public.daily_offers o
                        where o.country = 'de' and o.status = 'published' and public.reisen_offen(o.game_date)
                        group by 1) m),
    'konst', public.reisen_konst()
  );
end;
$$;

-- ───────────────────────── prava ─────────────────────────
-- pomoćne funkcije koje čitaju vožnje: samo server
revoke execute on function public.reisen_fahrten(bigint), public.reisen_histogramm(bigint, text),
  public.reisen_vergleich(bigint, text, numeric, boolean), public.tagesstand(bigint, numeric, boolean, numeric, boolean),
  public.reisen_fragen(bigint, boolean)
  from public, anon, authenticated;
grant execute on function public.reisen_fahrten(bigint), public.reisen_histogramm(bigint, text),
  public.reisen_vergleich(bigint, text, numeric, boolean), public.tagesstand(bigint, numeric, boolean, numeric, boolean),
  public.reisen_fragen(bigint, boolean)
  to service_role;

-- javno (anon ključ: Cloudflare Worker): samo zbirni podaci zatvorenih dana
grant execute on function public.reisen_konst(), public.reisen_offen(date), public.reisen_zelle(bigint),
  public.reisen_schwerste(jsonb), public.reisen_tag(date), public.reisen_archiv(text), public.reisen_uebersicht()
  to anon, authenticated, service_role;

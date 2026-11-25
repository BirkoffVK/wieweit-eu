-- Sprint 37-03 (odluke Kresimira 25. 11. 2026): kartica igrača (svuda ista), izazov na duel svima, skrivanje detaljne statistike.
-- Dokument: A_Doku/AC_Sprint/37-03_Sprint_Kartica_igraca.md

alter table public.profiles add column if not exists statistik_privat boolean not null default false;

create or replace function public.statistik_privat_einstellen(p_an boolean)
returns boolean
language sql security definer set search_path = public
as $$
  update public.profiles set statistik_privat = coalesce(p_an, false) where id = (select auth.uid())
  returning statistik_privat;
$$;
revoke all on function public.statistik_privat_einstellen(boolean) from public, anon;
grant execute on function public.statistik_privat_einstellen(boolean) to authenticated;

-- kartica igrača: server reže po razini onoga tko gleda (gast/konto/abo), po blizini (zajednička liga ili duel) i po privatnosti
create or replace function public.spieler_karte(p_user uuid)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  k jsonb := public.duell_konst();
  pr public.profiles;
  v_abo boolean;
  v_stufe text;
  v_liga boolean;
  v_nah boolean;
  v_privat boolean;
  v_ich boolean;
begin
  if v_uid is null then raise exception 'spieler_karte_ohne_sitzung' using errcode = 'P0001'; end if;
  select * into pr from public.profiles where id = p_user;
  if pr.id is null then raise exception 'spieler_karte_unbekannt' using errcode = 'P0001'; end if;
  v_ich := p_user = v_uid;
  v_abo := public.recht(v_uid, 'premium');
  v_stufe := case when v_abo then 'abo' when public.ist_angemeldet(v_uid) then 'konto' else 'gast' end;
  v_liga := v_ich or exists (select 1 from public.liga_mitglieder m1
                               join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id
                               join public.ligen l on l.id = m1.liga_id and l.archiviert_at is null
                              where m1.user_id = v_uid and m2.user_id = p_user);
  v_nah := v_liga or exists (select 1 from public.duelle d
                              where (d.spieler_a = v_uid and d.spieler_b = p_user) or (d.spieler_a = p_user and d.spieler_b = v_uid));
  v_privat := coalesce(pr.statistik_privat, false) and not v_ich;
  return jsonb_build_object(
    'user', p_user,
    'name', public.anzeige_name(p_user),
    'ich', v_ich,
    'gast', not public.ist_angemeldet(p_user),
    'sicht', v_stufe,
    'stufe', public.fs_stufe(public.fs_summe(p_user)) - 'naechste',
    'abzeichen', coalesce((select jsonb_agg(jsonb_build_object('emoji', er.emoji, 'name', er.name) order by t.o)
                             from unnest(pr.abzeichen) with ordinality t(x, o)
                             join public.erfolge er on er.id = split_part(t.x, '@', 1)), '[]'::jsonb),
    'duell', coalesce((select jsonb_build_object('rating', w.rating, 'duelle', w.duelle, 'siege', w.siege, 'remis', w.remis, 'niederlagen', w.niederlagen)
                         from public.duell_wertung w where w.user_id = p_user),
                      jsonb_build_object('rating', (k->>'elo_start')::int, 'duelle', 0, 'siege', 0, 'remis', 0, 'niederlagen', 0)),
    'ligen', case when v_liga and not v_ich then coalesce((
               select jsonb_agg(jsonb_build_object('id', l.id, 'name', l.name) order by l.name)
                 from public.ligen l
                 join public.liga_mitglieder m1 on m1.liga_id = l.id and m1.user_id = v_uid
                 join public.liga_mitglieder m2 on m2.liga_id = l.id and m2.user_id = p_user
                where l.archiviert_at is null), '[]'::jsonb) else '[]'::jsonb end,
    'blockiert', exists (select 1 from public.blockiert b where b.user_id = v_uid and b.blockiert = p_user),
    'duell_offen', (select d.id from public.duelle d
                     where d.status in ('angefragt', 'angebot', 'laeuft')
                       and least(d.spieler_a, d.spieler_b) = least(v_uid, p_user) and greatest(d.spieler_a, d.spieler_b) = greatest(v_uid, p_user)
                     limit 1),
    -- Konto i Abo
    'bahnpunkte', case when v_stufe <> 'gast' then public.fs_summe(p_user) end,
    'heimat', case when v_stufe <> 'gast' and v_nah then coalesce(nullif(pr.heimat_ort, ''), pr.heimat_station) end,
    'heimat_station', case when v_stufe <> 'gast' and v_nah and coalesce(pr.heimat_ort, '') = '' then pr.heimat_station end,
    'h2h', case when v_stufe <> 'gast' and not v_ich then
             (select jsonb_build_object('s', count(*) filter (where b.erg = 's'), 'r', count(*) filter (where b.erg = 'r'),
                                        'n', count(*) filter (where b.erg = 'n'))
                from public.duell_beendete(v_uid) b where b.gegner = p_user) end,
    'heute', case when v_stufe <> 'gast' and v_liga then
               (select jsonb_build_object('von', j.origin, 'nach', j.destination, 'station', j.hin_result->>'station',
                                          'km', (j.hin_result->>'km')::numeric, 'radar', coalesce((j.hin_result->>'radar')::boolean, false),
                                          'proz', case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else (j.hin_result->>'proz')::numeric end)
                  from public.daily_offers o
                  join public.journeys j on j.daily_offer_id = o.id and j.owner_id = p_user and j.superseded_at is null
                 where o.country = 'de' and o.game_date = public.game_today() limit 1) end,
    -- samo Abo, osim ako je igrač sakrio detaljnu statistiku
    'privat', v_privat and v_stufe = 'abo',
    'details', case when v_stufe = 'abo' and not v_privat then jsonb_build_object(
                 'fahrten', (select count(*) from public.journeys j where j.owner_id = p_user and j.superseded_at is null and j.hin_result is not null),
                 'schnitt', (select round(avg(case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else (j.hin_result->>'proz')::numeric end), 1)
                               from public.journeys j where j.owner_id = p_user and j.superseded_at is null and j.hin_result is not null),
                 'beste', (select max((j.hin_result->>'proz')::numeric) from public.journeys j
                            where j.owner_id = p_user and j.superseded_at is null and not coalesce((j.hin_result->>'radar')::boolean, false)),
                 'treffer', (select case when count(*) > 0 then round((count(*) filter (where a.richtig))::numeric / count(*), 3) end
                               from public.duell_antworten a where a.user_id = p_user and a.richtig is not null),
                 'thema', (select jsonb_build_object('bereich', t.bereich, 'n', t.n, 'r', t.r) from public.duell_themen_stat(p_user) t
                            where t.n >= 6 order by t.r::numeric / t.n desc, t.n desc limit 1)) end
  );
end;
$$;
revoke all on function public.spieler_karte(uuid) from public, anon;
grant execute on function public.spieler_karte(uuid) to authenticated;

-- izazov svakom igraču (ostalo nepromijenjeno)
create or replace function public.duell_herausfordern(p_user uuid)
returns uuid
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  v_liga uuid;
  v_id uuid;
begin
  perform public.duell_ablauf();
  if p_user is null or p_user = v_uid then
    raise exception 'Gegen dich selbst kannst du nicht spielen.' using errcode = 'P0001';
  end if;
  select m1.liga_id into v_liga
    from public.liga_mitglieder m1
    join public.liga_mitglieder m2 on m2.liga_id = m1.liga_id and m2.user_id = p_user
    join public.ligen l on l.id = m1.liga_id and l.archiviert_at is null
   where m1.user_id = v_uid
   order by l.name limit 1;
  -- Sprint 37-03 (odluka Kresimira 25. 11. 2026): izazov svakom igraču – zajednička liga više nije uvjet (upisuje se ako postoji)
  if not exists (select 1 from public.profiles where id = p_user) then
    raise exception 'Diesen Fahrgast gibt es nicht.' using errcode = 'P0001';
  end if;
  if public.duell_blockiert(v_uid, p_user) then
    raise exception 'Mit diesem Fahrgast ist kein Duell möglich.' using errcode = 'P0001';
  end if;
  if not coalesce((public.duell_konst()->>'gaeste')::boolean, false) and not public.ist_angemeldet(p_user) then
    raise exception 'Dieser Mitspieler hat noch kein Konto – Duelle gibt es nur mit Konto.' using errcode = 'P0001';
  end if;
  if exists (select 1 from public.duelle
              where status in ('angefragt', 'angebot', 'laeuft')
                and least(spieler_a, spieler_b) = least(v_uid, p_user) and greatest(spieler_a, spieler_b) = greatest(v_uid, p_user)) then
    raise exception 'Mit diesem Mitspieler läuft schon ein Duell.' using errcode = 'P0001';
  end if;
  perform public.duell_grenze_pruefen(v_uid);
  -- 23. 11. 2026: izazivač odmah igra cijeli duel; protivnik dobiva izazov tek kad izazivač završi (status angefragt)
  insert into public.duelle (art, liga_id, spieler_a, spieler_b, status, am_zug, frist)
  values ('liga', v_liga, v_uid, p_user, 'laeuft', v_uid,
          now() + make_interval(hours => (public.duell_konst()->>'frist_h')::int))
  returning id into v_id;
  perform public.duell_runde_vorbereiten(v_id, 1);
  return v_id;
end;
$$;

-- ljestvica: redak ima i user (kartica igrača) – ostalo nepromijenjeno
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
      'liste', coalesce((select jsonb_agg(jsonb_build_object('platz', x.platz, 'user', x.user_id, 'name', x.name,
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

-- protivnik u duelu: bez najjače teme kad je igrač sakrio detaljnu statistiku – ostalo nepromijenjeno
create or replace function public.duell_profil(p_user uuid default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  v_ziel uuid := coalesce(p_user, v_uid);
  k jsonb := public.duell_konst();
  v_min integer := coalesce((k->>'rangliste_min')::int, 10);
  v_max_punkte integer := (k->>'runden')::int * (k->>'fragen_pro_runde')::int;
  v_wertung jsonb;
  v_rating integer;
  v_duelle integer;
  v_stufe text;
  v_abo boolean;
  v_serie integer := 0;
  v_serie_max integer := 0;
  v_platz integer;
  e record;
begin
  select w.rating, w.duelle into v_rating, v_duelle from public.duell_wertung w where w.user_id = v_ziel;
  v_rating := coalesce(v_rating, (k->>'elo_start')::int);
  v_duelle := coalesce(v_duelle, 0);
  v_wertung := coalesce((select jsonb_build_object('rating', w.rating, 'duelle', w.duelle, 'siege', w.siege,
                                                    'remis', w.remis, 'niederlagen', w.niederlagen)
                           from public.duell_wertung w where w.user_id = v_ziel),
                        jsonb_build_object('rating', v_rating, 'duelle', 0, 'siege', 0, 'remis', 0, 'niederlagen', 0));

  -- kartica protivnika
  if v_ziel <> v_uid then
    if not exists (select 1 from public.duelle d
                    where (d.spieler_a = v_uid and d.spieler_b = v_ziel) or (d.spieler_a = v_ziel and d.spieler_b = v_uid)) then
      raise exception 'duell_profil_kein_zugriff' using errcode = 'P0001';
    end if;
    return jsonb_build_object(
      'fremd', true,
      'wertung', v_wertung,
      'thema', case when coalesce((select pr.statistik_privat from public.profiles pr where pr.id = v_ziel), false) then null else
               (select jsonb_build_object('bereich', t.bereich, 'n', t.n, 'r', t.r)
                  from public.duell_themen_stat(v_ziel) t where t.n >= 6
                 order by t.r::numeric / t.n desc, t.n desc limit 1) end,
      'h2h', (select jsonb_build_object('s', count(*) filter (where b.erg = 's'), 'r', count(*) filter (where b.erg = 'r'),
                                        'n', count(*) filter (where b.erg = 'n'))
                from public.duell_beendete(v_uid) b where b.gegner = v_ziel));
  end if;

  v_abo := public.recht(v_uid, 'premium');
  v_stufe := case when v_abo then 'abo' when public.ist_angemeldet(v_uid) then 'konto' else 'gast' end;
  if v_stufe = 'gast' then
    return jsonb_build_object('stufe', v_stufe, 'wertung', v_wertung);
  end if;

  -- serija pobjeda (remi i poraz prekidaju)
  for e in select b.erg from public.duell_beendete(v_uid) b order by b.beendet loop
    if e.erg = 's' then v_serie := v_serie + 1; else v_serie := 0; end if;
    v_serie_max := greatest(v_serie_max, v_serie);
  end loop;

  -- mjesto na ljestvici svih igrača (samo po rangu; jednaki rang = isto mjesto)
  if v_duelle >= v_min then
    select 1 + count(*) into v_platz
      from public.duell_wertung w join auth.users au on au.id = w.user_id
     where w.duelle >= v_min and not au.is_anonymous and au.email is not null and w.rating > v_rating;
  end if;

  return jsonb_build_object(
    'stufe', v_stufe,
    'wertung', v_wertung,
    'platz', v_platz,
    'rangliste_fehlt', greatest(0, v_min - v_duelle),
    'quote', (select case when count(*) > 0 then round((count(*) filter (where a.richtig))::numeric / count(*), 3) end
                from public.duell_antworten a where a.user_id = v_uid and a.richtig is not null),
    'zeit_ms', (select round(avg(a.zeit_ms))::int from public.duell_antworten a
                 where a.user_id = v_uid and a.antwort is not null and a.zeit_ms is not null),
    'serie', v_serie,
    'serie_max', v_serie_max,
    'rating_max', greatest(v_rating, coalesce((select max(b.nachher) from public.duell_beendete(v_uid) b), v_rating)),
    'perfekt', (select count(*) from (select 1 from public.duell_antworten a where a.user_id = v_uid
                                       group by a.duell_id, a.runde having count(*) filter (where a.richtig) = (k->>'fragen_pro_runde')::int) x),
    'perfekt_duelle', (select count(*) from public.duell_beendete(v_uid) b where b.punkte = v_max_punkte),
    -- krivulja: rang prije prvog duela u prozoru, zatim poslije svakog (Konto 30, Abo do 500)
    'verlauf', (select case when count(*) = 0 then '[]'::jsonb
                            else jsonb_build_array((array_agg(x.vorher order by x.beendet))[1])
                                 || jsonb_agg(x.nachher order by x.beendet) end
                  from (select b.vorher, b.nachher, b.beendet from public.duell_beendete(v_uid) b
                         where b.vorher is not null and b.nachher is not null
                         order by b.beendet desc limit case when v_abo then 500 else 30 end) x),
    -- teme: Konto najjača i najslabija (od 6 odgovora), Abo sve
    'themen', case when v_abo then
                (select coalesce(jsonb_agg(jsonb_build_object('bereich', t.bereich, 'n', t.n, 'r', t.r)
                                           order by t.r::numeric / t.n desc, t.n desc), '[]'::jsonb)
                   from public.duell_themen_stat(v_uid) t)
              else
                (select coalesce(jsonb_agg(jsonb_build_object('bereich', y.bereich, 'n', y.n, 'r', y.r)
                                           order by y.q desc), '[]'::jsonb)
                   from (select distinct on (z.bereich) z.* from (
                           (select t.*, t.r::numeric / t.n as q from public.duell_themen_stat(v_uid) t where t.n >= 6
                             order by q desc, t.n desc limit 1)
                           union all
                           (select t.*, t.r::numeric / t.n as q from public.duell_themen_stat(v_uid) t where t.n >= 6
                             order by q asc, t.n desc limit 1)) z) y)
              end,
    -- protivnici (od 3 završena duela za Lieblings-/Angstgegner); Abo: svi s omjerom
    'gegner', (with g as (
                 select b.gegner as user_id, count(*) filter (where b.erg = 's')::int as s,
                        count(*) filter (where b.erg = 'r')::int as r, count(*) filter (where b.erg = 'n')::int as n
                   from public.duell_beendete(v_uid) b where b.gegner is not null group by b.gegner),
               l as (select g.user_id from g where g.s + g.r + g.n >= 3 and g.s > g.n order by g.s - g.n desc, g.s desc limit 1),
               a as (select g.user_id from g where g.s + g.r + g.n >= 3 and g.n > g.s order by g.n - g.s desc, g.n desc limit 1)
               select coalesce(jsonb_agg(jsonb_build_object(
                        'user', g.user_id, 'name', public.anzeige_name(g.user_id), 's', g.s, 'r', g.r, 'n', g.n,
                        'rolle', case when g.user_id in (select user_id from l) then 'lieblings'
                                      when g.user_id in (select user_id from a) then 'angst' end)
                        order by (g.user_id in (select user_id from l)) desc, (g.user_id in (select user_id from a)) desc,
                                 g.s + g.r + g.n desc), '[]'::jsonb)
                 from (select g.* from g
                        where v_abo or g.user_id in (select user_id from l) or g.user_id in (select user_id from a)
                        order by g.s + g.r + g.n desc limit 50) g)
  );
end;
$$;

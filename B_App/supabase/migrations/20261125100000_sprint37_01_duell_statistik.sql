-- Sprint 37-01 (odluka Kresimira 25. 11. 2026): Duell – statistika, ljestvica i razine (Gast · Konto · Abo).
-- Nema novih tablica ni stupaca: sve se računa iz duelle, duell_runden, duell_antworten i duell_wertung.
-- Server odlučuje o razini i vraća samo ono što razina smije vidjeti. Dokument: A_Doku/AC_Sprint/37-01_Sprint_Duell_Statistik.md

-- konstanta rangliste_min (ostalo nepromijenjeno)
create or replace function public.duell_konst()
returns jsonb
language sql immutable
as $$
  select jsonb_build_object(
    'runden', 5, 'fragen_pro_runde', 3,
    'sekunden', 20, 'toleranz_s', 3,
    'zeitlimit', true,                                    -- odluka Kresimira 23. 11. 2026 (2.): 20 s po pitanju, bez odgovora = netočno
    'frist_h', 24,
    'online_s', 15, 'bestaetigen_s', 30, 'warten_s', 60,
    'wiederholung_tage', 60,
    'gleichzeitig', 5, 'gleichzeitig_premium', 5,        -- pretplata: odluka u fazi pretplate
    'offen_max', 1,
    'gaeste', true,                                       -- odluka Kresimira 23. 11. 2026: dueli i za goste (prekidač)
    'elo_start', 1000, 'k_neu', 32, 'k', 16, 'k_grenze', 20,
    'rangliste_min', 10,                                  -- Sprint 37-01: ljestvica svih igrača od 10 završenih duela (ne mijenja rang)
    'stat_min', 50, 'stat_zu_leicht', 0.97, 'stat_zu_schwer', 0.05,
    'bereiche', jsonb_build_array('geografie', 'natur', 'essen', 'sport', 'kultur', 'wissenschaft', 'alltag', 'offen', 'regional')
  );
$$;

-- završeni dueli jednog igrača, iz njegove perspektive (pomoćna, samo za funkcije ispod)
create or replace function public.duell_beendete(p_user uuid)
returns table (id uuid, gegner uuid, erg text, vorher integer, nachher integer, punkte integer, beendet timestamptz)
language sql stable security definer set search_path = public
as $$
  select d.id, public.duell_gegner(d, p_user),
         case when d.ergebnis = 'remis' then 'r' when (d.ergebnis = 'a') = (d.spieler_a = p_user) then 's' else 'n' end,
         case when d.spieler_a = p_user then d.elo_a_vorher else d.elo_b_vorher end,
         case when d.spieler_a = p_user then d.elo_a_nachher else d.elo_b_nachher end,
         (case when d.spieler_a = p_user then d.punkte_a else d.punkte_b end)::integer,
         d.beendet
    from public.duelle d
   where (d.spieler_a = p_user or d.spieler_b = p_user) and d.status = 'beendet' and d.ergebnis is not null;
$$;
revoke all on function public.duell_beendete(uuid) from public, anon, authenticated;

-- točnost po temi (tema = izabrano područje runde)
create or replace function public.duell_themen_stat(p_user uuid)
returns table (bereich text, n integer, r integer)
language sql stable security definer set search_path = public
as $$
  select ru.bereich, count(*)::integer, (count(*) filter (where a.richtig))::integer
    from public.duell_antworten a
    join public.duell_runden ru on ru.duell_id = a.duell_id and ru.nr = a.runde
   where a.user_id = p_user and a.richtig is not null and ru.bereich is not null
   group by ru.bereich;
$$;
revoke all on function public.duell_themen_stat(uuid) from public, anon, authenticated;

-- profil: vlastiti (p_user null) ili protivnika (samo ako ste igrali barem jedan duel)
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
      'thema', (select jsonb_build_object('bereich', t.bereich, 'n', t.n, 'r', t.r)
                  from public.duell_themen_stat(v_ziel) t where t.n >= 6
                 order by t.r::numeric / t.n desc, t.n desc limit 1),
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
revoke all on function public.duell_profil(uuid) from public, anon;
grant execute on function public.duell_profil(uuid) to authenticated;

-- ljestvica: svi igrači (prijavljeni, od rangliste_min završenih duela) ili jedna Freundesliga (članovi s barem 1 duelom)
create or replace function public.duell_rangliste(p_liga uuid default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  v_min integer := coalesce((public.duell_konst()->>'rangliste_min')::int, 10);
begin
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
    r as (select kand.user_id, kand.rating, rank() over (order by kand.rating desc)::int as platz from kand)
    select jsonb_build_object(
      'liste', coalesce((select jsonb_agg(jsonb_build_object('platz', x.platz, 'name', public.anzeige_name(x.user_id),
                                                             'rating', x.rating, 'ich', x.user_id = v_uid) order by x.platz, x.user_id)
                           from (select * from r order by r.platz, r.user_id limit 10) x), '[]'::jsonb),
      'ich', (select jsonb_build_object('platz', r.platz, 'rating', r.rating) from r where r.user_id = v_uid),
      'gesamt', (select count(*) from r),
      'min', v_min,
      'ligen', (select coalesce(jsonb_agg(jsonb_build_object('id', l.id, 'name', l.name) order by l.name), '[]'::jsonb)
                  from public.ligen l join public.liga_mitglieder m on m.liga_id = l.id
                 where m.user_id = v_uid and l.archiviert_at is null))
  );
end;
$$;
revoke all on function public.duell_rangliste(uuid) from public, anon;
grant execute on function public.duell_rangliste(uuid) to authenticated;

-- meine_duelle: Abo vidi sve završene duele (do 200), ostali 30 dana (do 60) – ostalo nepromijenjeno
create or replace function public.meine_duelle()
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_uid uuid := public.duell_uid();
  k jsonb := public.duell_konst();
  v_abo boolean := public.recht(public.duell_uid(), 'premium');
begin
  perform public.duell_ablauf();
  return jsonb_build_object(
    'grenzen', public.duell_grenzen(v_uid),
    'wertung', coalesce((select jsonb_build_object('rating', w.rating, 'duelle', w.duelle, 'siege', w.siege,
                                                    'remis', w.remis, 'niederlagen', w.niederlagen)
                           from public.duell_wertung w where w.user_id = v_uid),
                        jsonb_build_object('rating', (k->>'elo_start')::int, 'duelle', 0, 'siege', 0, 'remis', 0, 'niederlagen', 0)),
    'dran', (select count(*) from public.duelle d
              where (d.spieler_a = v_uid or d.spieler_b = v_uid) and d.status in ('angefragt', 'laeuft', 'offen')
                and d.am_zug = v_uid),
    'suche', exists (select 1 from public.duell_suche where user_id = v_uid),
    'duelle', coalesce((
      select jsonb_agg(jsonb_build_object(
        'id', d.id, 'art', d.art, 'status', d.status, 'runde', d.runde,
        'liga', (select name from public.ligen where id = d.liga_id),
        'gegner', case when public.duell_gegner(d, v_uid) is null then null
                       else jsonb_build_object('user', public.duell_gegner(d, v_uid), 'name', public.anzeige_name(public.duell_gegner(d, v_uid))) end,
        'dran', d.am_zug = v_uid and d.status in ('angefragt', 'laeuft', 'offen'),
        'schritt', public.duell_schritt(d, v_uid)->>'schritt',
        'frist', d.frist,
        'punkte_ich', case when d.spieler_a = v_uid then d.punkte_a else d.punkte_b end,
        'punkte_gegner', case when d.status = 'beendet' then case when d.spieler_a = v_uid then d.punkte_b else d.punkte_a end end,
        'ergebnis', case when d.ergebnis is null then null when d.ergebnis = 'remis' then 'remis'
                         when (d.ergebnis = 'a') = (d.spieler_a = v_uid) then 'sieg' else 'niederlage' end,
        'elo_diff', case when d.spieler_a = v_uid then d.elo_a_nachher - d.elo_a_vorher else d.elo_b_nachher - d.elo_b_vorher end,
        'erstellt', d.erstellt, 'beendet', d.beendet
      ) order by (d.am_zug = v_uid) desc nulls last, d.status in ('angefragt', 'angebot', 'offen', 'laeuft') desc,
                 coalesce(d.beendet, d.erstellt) desc)
        from (select * from public.duelle x
               where (x.spieler_a = v_uid or x.spieler_b = v_uid)
                 and (x.status in ('angefragt', 'offen', 'laeuft')
                      or (x.status in ('beendet', 'abgelaufen', 'abgelehnt', 'zurueckgezogen') and (v_abo or x.beendet > now() - interval '30 days')))
               order by coalesce(x.beendet, x.erstellt) desc limit case when v_abo then 200 else 60 end) d
    ), '[]'::jsonb));
end;
$$;

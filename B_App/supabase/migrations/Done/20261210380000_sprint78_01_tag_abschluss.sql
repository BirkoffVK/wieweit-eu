-- Sprint 78-01 (10. 12. 2026, Kresimir: noćni poslovi u jedan satni posao po igri – Amerike, Rusija, Australija): dan se zatvara po zoni igre.
-- fortschritt_nacht / wissen_nacht: „jučer“ po zoni igre (idempotentno – tablice *_tag_fertig), pa smiju raditi svaki sat;
-- statistik_nacht: dan se zaključuje tek kad je prošao u SVIM aktivnim igrama (najraniji „danas“). Obavijest o odgovorima: prag + vrijeme u postavkama.
begin;

-- najraniji „danas“ među aktivnim igrama (dan je za sve prošao tek kad je prošao i ondje)
create or replace function public.igre_heute_min()
returns date
language sql stable security definer set search_path = '' as $$
  select coalesce(min(public.game_today(i.kod)), public.game_today()) from public.igre i where i.aktiv;
$$;

CREATE OR REPLACE FUNCTION public.fortschritt_nacht()
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  pk jsonb := (select punkte from public.fortschritt_konfig where id = 1);
  v_heute date := public.game_today();
  v_min integer;
  o record;
  u uuid;
  v_anz integer := 0;
begin
  if pk is null then return 0; end if;
  v_min := coalesce((pk->>'min_fahrten_tag')::int, 10);
  create temp table if not exists _fn (user_id uuid, wolf integer, selten integer, bester integer) on commit drop;
  create temp table if not exists _fl (liga_id uuid, user_id uuid) on commit drop;
  create temp table if not exists _fa (user_id uuid, spiel text, ref text, am timestamptz) on commit drop;

  for o in
    select d.id, d.igra, d.game_date from public.daily_offers d
     where d.game_date < public.game_today(d.igra) and d.game_date >= public.game_today(d.igra) - 3 -- 78-01: jučer po zoni igre
       and not exists (select 1 from public.fortschritt_tag_fertig f where f.daily_offer_id = d.id)
     order by d.game_date, d.igra
  loop
    truncate _fn;
    truncate _fl;
    if (select count(*) from public.journeys q where q.daily_offer_id = o.id and q.superseded_at is null) >= v_min then
      insert into _fn (user_id, wolf, selten, bester)
      with fahrten as (select q.id, q.owner_id, coalesce((q.hin_result->>'proz')::numeric, 0) as proz,
                              coalesce((q.hin_result->>'radar')::boolean, false) as radar
                         from public.journeys q where q.daily_offer_id = o.id and q.superseded_at is null),
           cnt as (select a.question_id, a.answer_index, count(distinct f.owner_id) as n
                     from public.journey_answers a join fahrten f on f.id = a.journey_id
                    where a.direction = 'hin' and a.answer_index is not null
                    group by 1, 2),
           mine as (select f.owner_id, c.n
                      from fahrten f
                      join public.journey_answers a on a.journey_id = f.id and a.direction = 'hin' and a.answer_index is not null
                      join cnt c on c.question_id = a.question_id and c.answer_index = a.answer_index
                     where not f.radar)
      select f.owner_id,
             (exists (select 1 from mine m where m.owner_id = f.owner_id and m.n = 1))::int,
             (exists (select 1 from mine m where m.owner_id = f.owner_id and m.n = (select min(c2.n) from cnt c2)))::int,
             (f.proz > 0 and f.proz >= (select max(f2.proz) from fahrten f2 where not f2.radar))::int
        from fahrten f
       where not f.radar;
    end if;

    -- pobjeda dana u Freundesligi: barem 3 člana su vozila, najbolji postotak (bez radara)
    insert into _fl (liga_id, user_id)
    with f as (select m.liga_id, q.owner_id,
                      coalesce((q.hin_result->>'radar')::boolean, false) as radar, coalesce((q.hin_result->>'proz')::numeric, 0) as proz
                 from public.ligen l
                 join public.liga_mitglieder m on m.liga_id = l.id
                 join public.journeys q on q.owner_id = m.user_id and q.daily_offer_id = o.id and q.superseded_at is null
                where l.archiviert_at is null and public.liga_spiel(l.id) = o.igra),
         t as (select liga_id, count(*) as n, max(proz) filter (where not radar) as mx from f group by 1)
    select f.liga_id, f.owner_id from f join t on t.liga_id = f.liga_id
     where not f.radar and t.n >= 3 and f.proz = t.mx and f.proz > 0;

    update public.fortschritt_stand st
       set werte = st.werte || jsonb_build_object(
             'einsamer_wolf', coalesce((st.werte->>'einsamer_wolf')::int, 0) + x.wolf,
             'seltenste', coalesce((st.werte->>'seltenste')::int, 0) + x.selten,
             'tagesbester', coalesce((st.werte->>'tagesbester')::int, 0) + x.bester),
           aktualisiert = now()
      from (select user_id, sum(wolf)::int as wolf, sum(selten)::int as selten, sum(bester)::int as bester from _fn group by 1) x
     where st.user_id = x.user_id and st.spiel = 'global' and x.wolf + x.selten + x.bester > 0;
    update public.fortschritt_stand st
       set werte = st.werte || jsonb_build_object('liga_tagessiege', coalesce((st.werte->>'liga_tagessiege')::int, 0) + x.n), aktualisiert = now()
      from (select user_id, count(*)::int as n from _fl group by 1) x
     where st.user_id = x.user_id and st.spiel = 'global';
    if coalesce((pk->>'liga_tagessieg')::int, 0) > 0 then
      insert into public.punkte_buchungen (user_id, spiel, quelle, ref, punkte, am)
      select fl.user_id, o.igra, 'liga', fl.liga_id || ':' || o.game_date, (pk->>'liga_tagessieg')::int,
             (o.game_date + time '23:00') at time zone public.spiel_zone(o.igra)
        from _fl fl
      on conflict (user_id, spiel, quelle, ref) do nothing;
    end if;

    for u in select user_id from _fn where wolf + selten + bester > 0 union select user_id from _fl loop
      begin
        perform public.fs_stufen(u);
      exception when others then
        perform public.fs_fehler(u, 'nacht ' || o.id, sqlerrm);
      end;
      v_anz := v_anz + 1;
    end loop;
    insert into public.fortschritt_tag_fertig (daily_offer_id) values (o.id) on conflict do nothing;
  end loop;

  -- priznati predloženi odgovori (kandidat igrača koji je admin / KI prihvatio) – dani v_heute − 2 i − 1, svaki samo jednom
  truncate _fa;
  insert into _fa (user_id, spiel, ref, am)
  select j.owner_id, d.igra, j.id || ':' || a.position, coalesce(j.hin_completed_at, now())
    from public.daily_offers d
    join public.journeys j on j.daily_offer_id = d.id and j.superseded_at is null
    join public.journey_answers a on a.journey_id = j.id
   where d.game_date >= v_heute - 2 and d.game_date < v_heute
     and a.candidate_no is not null and not a.candidate_auto
     and exists (select 1 from public.answer_entries e join public.answer_reviews rv on rv.id = e.review_id
                  where e.journey_id = a.journey_id and e.direction = a.direction and e.position = a.position
                    and e.attempt_no = a.candidate_no and rv.status in ('heute', 'dauerhaft', 'alias'))
     and not exists (select 1 from public.fortschritt_gezaehlt g
                      where g.user_id = j.owner_id and g.art = 'antwort' and g.ref = j.id || ':' || a.position);
  insert into public.fortschritt_gezaehlt (user_id, art, ref)
  select user_id, 'antwort', ref from _fa on conflict do nothing;
  update public.fortschritt_stand st
     set werte = st.werte || jsonb_build_object('antworten_anerkannt', coalesce((st.werte->>'antworten_anerkannt')::int, 0) + x.n), aktualisiert = now()
    from (select user_id, count(*)::int as n from _fa group by 1) x
   where st.user_id = x.user_id and st.spiel = 'global';
  if coalesce((pk->>'antwort_anerkannt')::int, 0) > 0 then
    insert into public.punkte_buchungen (user_id, spiel, quelle, ref, punkte, am)
    select user_id, spiel, 'antwort', ref, (pk->>'antwort_anerkannt')::int, am from _fa
    on conflict (user_id, spiel, quelle, ref) do nothing;
  end if;
  for u in select distinct user_id from _fa loop
    begin
      perform public.fs_stufen(u);
    exception when others then
      perform public.fs_fehler(u, 'nacht antwort', sqlerrm);
    end;
    v_anz := v_anz + 1;
  end loop;

  return v_anz;
end;
$function$;

CREATE OR REPLACE FUNCTION public.wissen_nacht()
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare
  v_heute date := public.game_today();
  v_anz integer := 0;
  o record;
  r record;
begin
  for o in
    select d.id from public.daily_offers d
     where d.game_date < public.game_today(d.igra) and d.game_date >= public.game_today(d.igra) - 3 -- 78-01: jučer po zoni igre
       and exists (select 1 from public.daily_summary ds where ds.daily_offer_id = d.id and ds.final)
       and not exists (select 1 from public.wissen_tag_fertig f where f.daily_offer_id = d.id)
     order by d.game_date, d.igra
  loop
    for r in select j.id, j.owner_id from public.journeys j where j.daily_offer_id = o.id and j.superseded_at is null order by j.id loop
      begin
        perform public.wissen_nacht_fahrt(r.id);
        v_anz := v_anz + 1;
      exception when others then
        perform public.fs_fehler(r.owner_id, 'wissen nacht ' || r.id, sqlerrm);
      end;
    end loop;
    insert into public.wissen_tag_fertig (daily_offer_id) values (o.id) on conflict do nothing;
  end loop;
  return v_anz;
end;
$function$;

CREATE OR REPLACE FUNCTION public.statistik_nacht()
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  d date;
begin
  for d in select generate_series(public.igre_heute_min() - 2, public.igre_heute_min() - 1, interval '1 day')::date loop
    perform public.statistik_tag_schliessen(d);
    perform public.statistik_fahrzeuge_berechnen(d);
  end loop;
  perform public.partner_abschliessen();
end;
$function$;

-- obavijest o novim odgovorima (Kresimir 10. 12.: samo kad se nakupi, najviše jednom dnevno) – podesivo u adminu (Postavke)
insert into public.fahrschein_einstellungen (schluessel, wert, hinweis, typ, bereich, reihenfolge, standard) values
  ('mail_antworten_schwelle', '20', 'E-Mail an den Admin erst ab so vielen offenen Antworten (0 = nie)', 'zahl', 'betrieb', 1, '20'),
  ('mail_antworten_zeit', '09:00', 'Uhrzeit (Europe/Berlin) – höchstens eine E-Mail pro Tag', 'zeit', 'betrieb', 2, '09:00')
on conflict (schluessel) do nothing;

-- otvoreni odgovori po igri (pregled za moderaciju igra po igra i za e-poštu)
create or replace function public.antworten_offen_pro_igra()
returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_object_agg(x.igra, x.n order by x.igra), '{}'::jsonb) from (
    select o.igra, count(*) n from public.answer_reviews r join public.daily_offers o on o.id = r.daily_offer_id
     where r.status = 'pending' group by o.igra) x;
$$;
revoke all on function public.antworten_offen_pro_igra() from public, anon;
grant execute on function public.antworten_offen_pro_igra() to authenticated, service_role;

-- jedan satni posao „zatvaranje dana“ umjesto četiri noćna: bodovi/Erfolgi, znanje, statistika dana, raspored 15 dana unaprijed (po igri).
-- Ostaje pauziran dok Kresimir ne objavi novi kod (Edge, igra) – uključuje se u 78-01b.
select cron.unschedule(jobid) from cron.job where jobname in ('wieweit-fortschritt-nacht', 'wieweit-statistik-nacht', 'wieweit-wissen-nacht', 'wieweit-tage-erzeugen');
select cron.schedule('wieweit-tag-abschluss', '15 * * * *', $c$
  select public.fortschritt_nacht();
  select public.wissen_nacht();
  select public.statistik_nacht();
  select public.tage_erzeugen(i.kod, public.game_today(i.kod), public.game_today(i.kod) + 15) from public.igre i where i.aktiv;
$c$);
select cron.alter_job(jobid, active := false) from cron.job where jobname = 'wieweit-tag-abschluss';

commit;

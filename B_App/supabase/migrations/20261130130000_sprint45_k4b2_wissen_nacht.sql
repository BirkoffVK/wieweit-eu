-- Sprint 45-K4b2 (odluka Kresimira 29. 11. 2026: brojači): Statistik igrača – brojke koje ovise o drugim igračima, jednom noću.
-- „Nur du“ (odgovor koji je taj dan dao samo igrač), „seltenste“ (najrjeđi odgovori) i prosječni udio istog odgovora ovise o svim vožnjama dana –
-- pri kraju vožnje nemaju smisla (prvi igrač dana je uvijek „jedini“). Zato: noćni prolaz za ZATVOREN dan s konačnom statistikom
-- (daily_summary.final), svaki dan samo jednom (wissen_tag_fertig). Današnja vožnja se u tim pločicama pojavi sutra (odluka: smije kasniti).
-- Upisuje u isti redak spieler_wissen (K4b1):
--   werte:  einzig (broj), share_n, share_s (zbroj udjela → prosjek = share_s / share_n pri čitanju)
--   listen: einzig (zadnjih 30: d, antwort, frage), seltenste (10 najrjeđih: d, frage, antwort, share)
-- Čita samo odgovore vožnji tog JEDNOG dana i njegov answer_daily_stats. Kasnija moderacija ih ne mijenja (kao Rarität u Erfolgima).
-- Čitanje (meine_statistik) se NE mijenja – to je K4c.
-- Punjenje iz povijesti u ovoj migraciji (svi zatvoreni dani). Ponovno pokretanje: noćne brojke se brišu i pune iznova (ostalo u retku ostaje).
-- Preduvjet: K4b1 (…20261130120000) izveden.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run.

create table if not exists public.wissen_tag_fertig (
  daily_offer_id bigint primary key references public.daily_offers (id) on delete cascade,
  am timestamptz not null default now()
);
alter table public.wissen_tag_fertig enable row level security;
revoke all on table public.wissen_tag_fertig from public, anon, authenticated;
comment on table public.wissen_tag_fertig is '45-K4b2: zatvoreni dani koje je noćni prolaz Statistike obradio (nijedan dvaput)';

-- jedna vožnja zatvorenog dana: udjeli njezinih priznatih odgovora → brojači i liste igrača
create or replace function public.wissen_nacht_fahrt(p_journey uuid)
returns void
language plpgsql security definer set search_path = public
as $$
declare
  v_user uuid;
  v_liga text;
  v_a jsonb;          -- priznati odgovori vožnje s udjelom dana, zadnje pitanje prvo
  v_delta jsonb;
  v_li jsonb;
  v_einzig jsonb;
  v_selten jsonb;
begin
  select q.owner_id, q.country, jsonb_agg(q.z order by q.pos desc)
    into v_user, v_liga, v_a
    from (
      select jj.owner_id, o.country, a.position as pos,
             jsonb_build_object(
               'd', o.game_date, 'antwort', a.canonical,
               'frage', coalesce((select e->>'frage' from jsonb_array_elements(o.public_day->'hin') e where e->>'id' = a.question_id limit 1),
                                 o.public_day->'routenfragen'->a.question_id->>'frage', a.question_id),
               'share', st.share, 'gleich', st.n) as z
        from public.journey_answers a
        join public.journeys jj on jj.id = a.journey_id
        join public.daily_offers o on o.id = jj.daily_offer_id
        left join public.answer_daily_stats st
          on st.daily_offer_id = o.id and st.direction = 'hin' and st.question_id = a.question_id and st.canonical = a.canonical
       where a.journey_id = p_journey and a.direction = 'hin' and a.canonical is not null and jj.superseded_at is null
    ) q
   group by q.owner_id, q.country;
  if v_a is null or v_user is null then return; end if;

  select jsonb_build_object(
           'einzig', count(*) filter (where (x->>'gleich')::int = 1),
           'share_n', count(*) filter (where x->>'share' is not null),
           'share_s', coalesce(sum((x->>'share')::numeric), 0))
    into v_delta
    from jsonb_array_elements(v_a) x;

  select jsonb_agg(jsonb_build_object('d', u.e->>'d', 'antwort', u.e->>'antwort', 'frage', u.e->>'frage') order by u.i)
    into v_einzig
    from jsonb_array_elements(v_a) with ordinality u(e, i) where (u.e->>'gleich')::int = 1;
  select jsonb_agg(jsonb_build_object('d', u.e->>'d', 'frage', u.e->>'frage', 'antwort', u.e->>'antwort', 'share', (u.e->>'share')::numeric) order by u.i)
    into v_selten
    from jsonb_array_elements(v_a) with ordinality u(e, i) where u.e->>'share' is not null;

  select w.listen into v_li from public.spieler_wissen w where w.user_id = v_user and w.spiel = v_liga for update;
  v_li := coalesce(v_li, '{}'::jsonb);
  v_li := jsonb_strip_nulls(v_li || jsonb_build_object(
    'einzig', (select jsonb_agg(t.e order by t.i) from (
                 select u.e, u.i from jsonb_array_elements(coalesce(v_einzig, '[]'::jsonb) || coalesce(v_li->'einzig', '[]'::jsonb)) with ordinality u(e, i)
                  order by u.i limit 30) t),
    'seltenste', (select jsonb_agg(t.e order by t.sh asc, t.tag desc, t.i) from (
                    select u.e, u.i, (u.e->>'share')::numeric as sh, u.e->>'d' as tag
                      from jsonb_array_elements(coalesce(v_selten, '[]'::jsonb) || coalesce(v_li->'seltenste', '[]'::jsonb)) with ordinality u(e, i)
                     order by 3 asc, 4 desc, 2 limit 10) t)));

  insert into public.spieler_wissen as w (user_id, spiel, werte, listen)
  values (v_user, v_liga, v_delta, v_li)
  on conflict (user_id, spiel) do update set
    werte = public.jsonb_plus(w.werte, excluded.werte),
    listen = excluded.listen,
    aktualisiert = now();
end;
$$;

-- noćni prolaz: zatvoreni dani s konačnom statistikom koji još nisu obrađeni (u pravilu jučerašnji); vraća broj obrađenih vožnji
create or replace function public.wissen_nacht()
returns integer
language plpgsql security definer set search_path = public
as $$
declare
  v_heute date := public.game_today();
  v_anz integer := 0;
  o record;
  r record;
begin
  for o in
    select d.id from public.daily_offers d
     where d.game_date < v_heute and d.game_date >= v_heute - 3
       and exists (select 1 from public.daily_summary ds where ds.daily_offer_id = d.id and ds.final)
       and not exists (select 1 from public.wissen_tag_fertig f where f.daily_offer_id = d.id)
     order by d.game_date, d.country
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
$$;

revoke all on function public.wissen_nacht_fahrt(uuid), public.wissen_nacht() from public, anon, authenticated;

-- ---------- prijelaz (jednom): svi zatvoreni dani ----------
set statement_timeout = '15min';
update public.spieler_wissen
   set werte = werte - 'einzig' - 'share_n' - 'share_s',
       listen = listen - 'einzig' - 'seltenste';
delete from public.wissen_tag_fertig;
do $$
declare
  r record;
begin
  for r in select j.id
             from public.journeys j
             join public.daily_offers o on o.id = j.daily_offer_id
            where j.superseded_at is null and o.game_date < public.game_today()
            order by o.game_date, j.hin_completed_at nulls last, j.id
  loop
    begin
      perform public.wissen_nacht_fahrt(r.id);
    exception when others then
      perform public.fs_fehler(null, 'wissen nacht nachholen ' || r.id, sqlerrm);
    end;
  end loop;
end;
$$;
insert into public.wissen_tag_fertig (daily_offer_id)
select d.id from public.daily_offers d where d.game_date < public.game_today()
on conflict do nothing;
reset statement_timeout;

-- raspored: svake noći u 23:45 UTC (nakon fortschritt_nacht 23:20 i statistik_nacht 23:35); ponovno pokretanje zamjenjuje raspored istog imena
select cron.schedule('wieweit-wissen-nacht', '45 23 * * *', $job$ select public.wissen_nacht(); $job$);

-- provjera:
-- 1. (mora dati 0 redaka) „nur du“ po igraču i ligi = izračun iz odgovora zatvorenih dana
--   select coalesce(w.user_id, x.owner_id) as igrac, coalesce(w.spiel, x.country) as spiel, (w.werte->>'einzig')::int as einzig, x.soll
--     from public.spieler_wissen w
--     full join (select j.owner_id, o.country, count(*)::int as soll
--                  from public.journey_answers a
--                  join public.journeys j on j.id = a.journey_id
--                  join public.daily_offers o on o.id = j.daily_offer_id
--                  join public.answer_daily_stats st
--                    on st.daily_offer_id = o.id and st.direction = 'hin' and st.question_id = a.question_id and st.canonical = a.canonical
--                 where a.direction = 'hin' and j.superseded_at is null and o.game_date < public.game_today() and st.n = 1
--                 group by 1, 2) x on x.owner_id = w.user_id and x.country = w.spiel
--    where coalesce((w.werte->>'einzig')::int, 0) is distinct from coalesce(x.soll, 0);
-- 2. raspored:  select jobname, schedule, active from cron.job where jobname like 'wieweit-%' order by jobname;
-- 3. sutra ujutro:  select * from public.wissen_tag_fertig order by am desc limit 6;   (novi retci oko 23:45 UTC)
-- greške:  select * from public.fortschritt_fehler order by id desc limit 5;

-- Sprint 63-08 (odluka Kresimira 5. 12. 2026: Supabase je jedini izvor istine): Inhalte › Bestand – rezerva Kataloga iz BAZE,
-- ne više iz datoteke bestand.json (admin ju je pri buildu slagao iz content/katalog).
--   admin_bestand – po igri i 'katalog': pitanja u Katalogu, spremna (bereit + freigabe + aktiv) po težini (katalog_stufen),
--                   paketi pitanja (tag_pakete) i koliko ih još nije potrošeno – dan N uzima paket N (tag_erstellen), pa je
--                   svaki slobodan paket jedan dan više
-- Izvor ostatka funkcije: Done/20261201120000_sprint45_admin_ligen_queue.sql (nepromijenjeno).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create or replace function public.admin_bestand(p_spiel text default null)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  v_heute date := public.game_today();
  v_katalog jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  -- Katalog (jedan za glavnu igru; po igri kad stigne drugi jezik / druga karta)
  select jsonb_build_object(
           'gesamt', count(*) filter (where f.aktiv),
           'bereit', count(*) filter (where f.aktiv and f.status = 'bereit' and f.freigabe),
           'je_stufe', coalesce((select jsonb_object_agg(x.stufe, x.n) from (
                         select coalesce(s.stufe, 'mittel') as stufe, count(*) as n
                           from public.katalog_fragen k left join public.katalog_stufen s on s.kat_id = k.kat_id
                          where k.aktiv and k.status = 'bereit' and k.freigabe group by 1) x), '{}'::jsonb))
    into v_katalog
    from public.katalog_fragen f;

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
                                           from public.duell_fragen f where f.liga = s.id group by f.bereich) d), '[]'::jsonb),
               -- 63-08: rezerva iz baze
               'katalog', v_katalog || jsonb_build_object(
                            'pakete', (select count(*) from public.tag_pakete p where p.spiel = s.id),
                            'pakete_frei', greatest(0, (select count(*) from public.tag_pakete p where p.spiel = s.id)
                                                       - coalesce((select max(o.day_no) from public.daily_offers o
                                                                    where o.country = s.id and o.status <> 'draft'), 0))))
             order by s.reihenfolge, s.id)
        from public.spiele s
       where public.admin_spiel_erlaubt(s.id)
         and (p_spiel is null or p_spiel = '' or public.spiel_haupt(s.id) = p_spiel)), '[]'::jsonb),
    'regeln', coalesce((select jsonb_object_agg(x.kind, x.n) from (select r.kind::text as kind, count(*) as n from public.answer_rules r group by 1) x), '{}'::jsonb));
end;
$$;

notify pgrst, 'reload schema';

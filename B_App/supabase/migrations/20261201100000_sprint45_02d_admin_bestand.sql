-- Sprint 45-02d (plan 45-02; makete odobrene 29. 11. 2026): admin – Inhalte › Bestand: stanje sadržaja po igri. Samo čitanje.
-- Iz baze: plan dana (do kojeg datuma je objavljeno, koliko dana unaprijed, nacrti, sljedećih 10 dana), duel-pitanja po području
-- (aktivna, testna, još nikad odigrana) i broj trajnih odluka o odgovorima.
-- Rezerva Kataloga (pitanja spremna za plan) NIJE u bazi – živi u content/katalog (YAML); admin je čita iz datoteke koju priprema
-- admin-app/scripts/vorbereiten.mjs (public/daten/bestand.json). Uređivanje sadržaja ostaje u editoru (Sprint 46).
-- Ništa teško: daily_offers i duell_fragen su male tablice (sadržaj, ne ovise o broju igrača).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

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
               'id', s.id, 'name', s.name, 'art', s.art,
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
       where s.aktiv and public.admin_spiel_erlaubt(s.id)
         and (p_spiel is null or p_spiel = '' or public.spiel_haupt(s.id) = p_spiel)), '[]'::jsonb),
    -- trajne odluke o odgovorima (vrijede i kad se pitanje vrati)
    'regeln', coalesce((select jsonb_object_agg(x.kind, x.n) from (select r.kind::text as kind, count(*) as n from public.answer_rules r group by 1) x), '{}'::jsonb));
end;
$$;

revoke all on function public.admin_bestand(text) from public, anon;
grant execute on function public.admin_bestand(text) to authenticated, service_role;

-- provjera: u adminu Inhalte › Bestand (u SQL Editoru funkcija javlja „nur für Admin“).

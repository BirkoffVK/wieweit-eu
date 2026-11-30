-- Sprint 45-02b (plan 45-02; makete odobrene 29. 11. 2026): admin – Spieler › Suche: traženje i kartica igrača. Samo čitanje.
-- admin_spieler_suche(tekst): Spitzname (početak imena), Gast-broj (cijeli ili zadnjih 6 znamenki, i u obliku „Gast-123456“), cijela e-pošta,
--   ili ID igrača; najviše 20 pogodaka. Traženje ide po indeksu (bez prolaska kroz sve igrače) – zato početak imena i cijela e-pošta.
-- admin_spieler(igrač): kartica – ime, prijava, Heimat, jezik i igre, Stufe i Bahnpunkte, prava (Abo / proba), Fahrscheine, duel, lige,
--   blokade među igračima, zadnje vožnje. Brojke iz brojača (K1 … K4): fortschritt_stand, punkte_stand, duell_wertung, spieler_wissen, aktiv_tag –
--   povijest se ne zbraja; čitaju se samo zadnje vožnje igrača (10).
-- Radnje nad igračem (blokada, dodjela Fahrscheina, preimenovanje, DSGVO) i dnevnik radnji: 45-02c.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

-- početak imena preko indeksa (LIKE 'abc%' treba text_pattern_ops); Gast-broj po zadnjih 6 znamenki (tako ga igra prikazuje)
create index if not exists profiles_spitzname_praefix on public.profiles (lower(spitzname) text_pattern_ops) where spitzname is not null;
create index if not exists profiles_fahrgast_kurz on public.profiles (right(fahrgast_nr, 6));

create or replace function public.admin_spieler_suche(p_text text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  v_t text := btrim(coalesce(p_text, ''));
  v_ziffern text;
  v_muster text;
  v_ids uuid[] := '{}';
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if char_length(v_t) < 3 then return '[]'::jsonb; end if;

  if v_t ~* '^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$' then
    v_ids := array(select p.id from public.profiles p where p.id = v_t::uuid);
  elsif position('@' in v_t) > 0 then
    v_ids := array(select u.id from auth.users u where u.email = lower(v_t) limit 20);
  else
    v_muster := replace(replace(replace(lower(v_t), '\', '\\'), '%', '\%'), '_', '\_') || '%';
    v_ids := array(select p.id from public.profiles p
                    where p.spitzname is not null and lower(p.spitzname) like v_muster
                    order by lower(p.spitzname) limit 20);
    if v_t ~* '^(fahrgast-|gast-)?[0-9]{4,12}$' then
      v_ziffern := regexp_replace(v_t, '[^0-9]', '', 'g');
      v_ids := v_ids || array(select p.id from public.profiles p
                               where p.fahrgast_nr = v_ziffern or right(p.fahrgast_nr, 6) = right(v_ziffern, 6)
                               limit 20);
    end if;
  end if;

  return (
    select coalesce(jsonb_agg(jsonb_build_object(
             'id', p.id, 'name', public.anzeige_name(p.id), 'spitzname', p.spitzname, 'fahrgast_nr', p.fahrgast_nr,
             'email', u.email, 'angemeldet', coalesce(not u.is_anonymous and u.email is not null, false),
             'seit', p.created_at, 'zuletzt', (select max(a.datum) from public.aktiv_tag a where a.user_id = p.id))
           order by lower(coalesce(p.spitzname, 'zzz')), p.fahrgast_nr), '[]'::jsonb)
      from public.profiles p
      left join auth.users u on u.id = p.id
     where p.id = any (v_ids));
end;
$$;

create or replace function public.admin_spieler(p_user uuid)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  p public.profiles;
  v_email text;
  v_anonym boolean;
  v_summe integer;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into p from public.profiles where id = p_user;
  if not found then return null; end if;
  select u.email, u.is_anonymous into v_email, v_anonym from auth.users u where u.id = p_user;
  v_summe := public.fs_summe(p_user);

  return jsonb_build_object(
    'id', p.id,
    'name', public.anzeige_name(p.id),
    'spitzname', p.spitzname,
    'fahrgast_nr', p.fahrgast_nr,
    'email', v_email,
    'angemeldet', coalesce(not v_anonym and v_email is not null, false),
    'tester', public.ist_tester(p.id),
    'seit', p.created_at,
    'zuletzt_aktiv', (select max(a.datum) from public.aktiv_tag a where a.user_id = p.id),
    'aktive_tage', (select count(*) from public.aktiv_tag a where a.user_id = p.id and a.spiel = 'alle'),
    'heimat', jsonb_build_object('station', p.heimat_station, 'ort', p.heimat_ort, 'region', p.heimat_region),
    'ui_sprache', p.ui_sprache,
    'spiele', to_jsonb(p.spiele),
    'zeitzone', p.zeitzone,
    -- Stufe i Bahnpunkte (brojač punkte_stand)
    'bahnpunkte', v_summe,
    'guthaben', public.fs_guthaben(p_user),
    'stufe', public.fs_stufe(v_summe) - 'naechste',
    -- prava: sve što je upisano (Abo iz webhooka, proba, test), najnovije prvo
    'premium', public.recht(p_user, 'premium'),
    'rechte', coalesce((select jsonb_agg(jsonb_build_object('key', e.entitlement_key, 'status', e.status, 'quelle', e.source,
                                                           'von', e.starts_at, 'bis', e.ends_at) order by e.starts_at desc)
                          from public.entitlements e where e.user_id = p_user), '[]'::jsonb),
    -- Fahrscheine koje još vrijede
    'fahrscheine', (select jsonb_build_object(
                      'frei', coalesce(sum(f.rest) filter (where f.art = 'frei' and not f.gruppe), 0),
                      'abo', coalesce(sum(f.rest) filter (where f.art = 'abo' and not f.gruppe), 0),
                      'paket', coalesce(sum(f.rest) filter (where f.art = 'paket' and not f.gruppe), 0),
                      'gruppe', coalesce(sum(f.rest) filter (where f.gruppe), 0))
                      from public.fahrscheine f
                     where f.user_id = p_user and f.rest > 0 and (f.gueltig_bis is null or f.gueltig_bis > now())),
    -- vožnje: zbrojevi iz brojača Erfolga (sve lige zajedno), odgovori iz brojača Statistike
    'fahrten', (select jsonb_build_object('fahrten', st.werte -> 'fahrten', 'km', st.werte -> 'km', 'ziele', st.werte -> 'ziele',
                                          'raketen', st.werte -> 'raketen', 'geblitzt', st.werte -> 'geblitzt')
                  from public.fortschritt_stand st where st.user_id = p_user and st.spiel = 'global'),
    'antworten', (select jsonb_build_object('gesamt', coalesce(sum((w.werte ->> 'gesamt')::numeric), 0),
                                            'richtig', coalesce(sum((w.werte ->> 'richtig')::numeric), 0))
                    from public.spieler_wissen w where w.user_id = p_user),
    'letzte_fahrten', coalesce((select jsonb_agg(jsonb_build_object('datum', z.game_date, 'spiel', z.country, 'von', z.origin, 'nach', z.destination,
                                                                   'km', z.km, 'proz', z.proz, 'radar', z.radar, 'ende', z.ende) order by z.ende desc nulls last)
                                  from (select o.game_date, o.country, j.origin, j.destination,
                                               (j.hin_result ->> 'km')::numeric as km, (j.hin_result ->> 'proz')::numeric as proz,
                                               coalesce((j.hin_result ->> 'radar')::boolean, false) as radar, j.hin_completed_at as ende
                                          from public.journeys j
                                          join public.daily_offers o on o.id = j.daily_offer_id
                                         where j.owner_id = p_user and j.superseded_at is null
                                         order by j.hin_completed_at desc nulls last
                                         limit 10) z), '[]'::jsonb),
    'duell', (select jsonb_build_object('rating', dw.rating, 'duelle', dw.duelle, 'siege', dw.siege, 'remis', dw.remis, 'niederlagen', dw.niederlagen)
                from public.duell_wertung dw where dw.user_id = p_user),
    'ligen', coalesce((select jsonb_agg(jsonb_build_object('id', l.id, 'name', l.name, 'spiel', l.basis_spiel, 'besitzer', m.rolle = 'besitzer',
                                                          'mitglieder', (select count(*) from public.liga_mitglieder m2 where m2.liga_id = l.id),
                                                          'seit', m.beigetreten_at) order by l.name)
                         from public.liga_mitglieder m
                         join public.ligen l on l.id = m.liga_id and l.archiviert_at is null
                        where m.user_id = p_user), '[]'::jsonb),
    -- blokade među igračima (jednosmjerno): koliko ih je igrač blokirao i koliko je njih blokiralo njega
    'blockiert', jsonb_build_object(
       'von_ihm', (select count(*) from public.blockiert b where b.user_id = p_user),
       'von_anderen', (select count(*) from public.blockiert b where b.blockiert = p_user)));
end;
$$;

revoke all on function public.admin_spieler_suche(text), public.admin_spieler(uuid) from public, anon;
grant execute on function public.admin_spieler_suche(text), public.admin_spieler(uuid) to authenticated, service_role;

-- provjera: u adminu Spieler › Suche (u SQL Editoru funkcije javljaju „nur für Admin“).

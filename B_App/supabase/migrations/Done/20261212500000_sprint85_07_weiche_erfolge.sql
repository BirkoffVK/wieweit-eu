-- Sprint 85-07 (12. 12. 2026): Skretnica – Erfolgi (Done/Sprint-85/47 odj. 8a), napredak igrača, vrsta duela u popisu, profil i ljestvica po Elu Skretnice.
-- Postojeći Duell-Erfolgi broje oba duela (duelle, duell_siege, duell_remis, niz pobjeda); „Perfektes Duell“ (15 / 15) i „Aufholjagd“ samo klasični,
-- Elo klasičnog duela (duell_elo_max) samo klasični. Nove metrike: weiche_duelle, weiche_siege, weiche_best (najviše točnih), weiche_fehlerfrei
-- (bez greške uz najmanje 15 točnih), beide_gleise (isti dan pobjeda u Klassisch i u Weiche).
begin;

create or replace function public.fortschritt_duell(p_duell uuid, p_user uuid)
returns void
language plpgsql security definer set search_path = 'public' as $$
declare
  pk jsonb := (select punkte from public.fortschritt_konfig where id = 1);
  d public.duelle;
  ws public.weiche_spiel;
  v_a boolean; v_sieg boolean; v_remis boolean; v_ich integer; v_elo integer; v_auf boolean; v_p integer;
  v_weiche boolean;
  v_tag text;
  z jsonb;
begin
  if pk is null or p_user is null or not exists (select 1 from public.profiles where id = p_user) then return; end if;
  select * into d from public.duelle where id = p_duell;
  if not found or d.status <> 'beendet' then return; end if;
  v_weiche := d.variante = 'weiche';
  v_a := d.spieler_a = p_user;
  v_sieg := (d.ergebnis = 'a' and v_a) or (d.ergebnis = 'b' and not v_a);
  v_remis := d.ergebnis = 'remis';
  v_ich := case when v_a then d.punkte_a else d.punkte_b end;
  v_elo := case when v_a then d.elo_a_nachher else d.elo_b_nachher end;
  v_auf := not v_weiche and v_sieg
    and (select count(*) from public.duell_antworten a where a.duell_id = d.id and a.user_id = p_user and a.runde <= 3 and a.richtig)
      < (select count(*) from public.duell_antworten a where a.duell_id = d.id and a.user_id <> p_user and a.runde <= 3 and a.richtig);
  if v_weiche then select * into ws from public.weiche_spiel where duell_id = d.id and user_id = p_user; end if;

  perform public.fs_plus(p_user, 'global', jsonb_strip_nulls(jsonb_build_object(
    'duelle', 1,
    'duell_siege', case when v_sieg then 1 end,
    'duell_remis', case when v_remis then 1 end,
    'duell_perfekt', case when not v_weiche and v_ich >= 15 then 1 end,
    'aufholjagd', case when v_auf then 1 end,
    'weiche_duelle', case when v_weiche then 1 end,
    'weiche_siege', case when v_weiche and v_sieg then 1 end,
    'weiche_fehlerfrei', case when v_weiche and coalesce(ws.fehler_n, 1) = 0 and coalesce(ws.richtig_n, 0) >= 15 then 1 end)));
  -- niz pobjeda (oba duela), najviši Elo (klasični), najbolji rezultat Skretnice
  update public.fortschritt_stand st
     set zustand = st.zustand || jsonb_build_object('duell_serie_akt', case when v_sieg then coalesce((st.zustand->>'duell_serie_akt')::int, 0) + 1 else 0 end),
         werte = st.werte || jsonb_build_object(
           'duell_serie_max', greatest(coalesce((st.werte->>'duell_serie_max')::int, 0),
                                       case when v_sieg then coalesce((st.zustand->>'duell_serie_akt')::int, 0) + 1 else 0 end),
           'duell_elo_max', greatest(coalesce((st.werte->>'duell_elo_max')::int, 0), case when v_weiche then 0 else coalesce(v_elo, 0) end),
           'weiche_best', greatest(coalesce((st.werte->>'weiche_best')::int, 0), case when v_weiche then coalesce(ws.richtig_n, 0) else 0 end))
   where st.user_id = p_user and st.spiel = 'global';

  -- „Beide Gleise“: isti dan pobjeda u obje vrste (dan po zoni igre)
  if v_sieg then
    v_tag := ((coalesce(d.beendet, now())) at time zone public.standard_zone())::date::text;
    update public.fortschritt_stand st
       set zustand = st.zustand || jsonb_build_object(case when v_weiche then 'sieg_w_tag' else 'sieg_k_tag' end, v_tag)
     where st.user_id = p_user and st.spiel = 'global'
    returning st.zustand into z;
    if z ->> 'sieg_w_tag' = v_tag and z ->> 'sieg_k_tag' = v_tag then
      perform public.fs_plus(p_user, 'global', jsonb_build_object('beide_gleise', 1));
    end if;
  end if;

  v_p := case when v_sieg then coalesce((pk->>'duell_sieg')::int, 0) when v_remis then coalesce((pk->>'duell_remis')::int, 0)
              else coalesce((pk->>'duell_niederlage')::int, 0) end;
  if v_p > 0 then
    insert into public.punkte_buchungen (user_id, spiel, quelle, ref, punkte, am)
    values (p_user, 'global', 'duell', d.id::text, v_p, coalesce(d.beendet, now()))
    on conflict (user_id, spiel, quelle, ref) do nothing;
  end if;
  perform public.fs_stufen(p_user);
end;
$$;

-- Erfolgi (47 odj. 8a) – njemački u obitelji, en / hr u erfolg_texte; ostali jezici kroz Übersetzung (do tada njemački)
insert into public.erfolg_familien (id, gruppe, reihenfolge, name, text, metrik, scope, stufen, punkte, geheim, aktiv, sammlung) values
('weichensteller', 'duell', 12, 'Weichensteller', '{n} Weiche-Duelle gewonnen.', 'weiche_siege', 'global', '{1,5,15,30,60,120,250,500}', '{5,10,20,30,50,75,100,150}', false, true, null),
('schnellzug', 'duell', 13, 'Schnellzug', '{n} richtige Antworten in einer Weiche.', 'weiche_best', 'global', '{15,20,25,30,35,40,45,50}', '{5,10,20,30,50,75,100,150}', false, true, null),
('fehlerfrei', 'duell', 14, 'Fehlerfrei', '{n}-mal Weiche ohne Fehler (mindestens 15 richtig).', 'weiche_fehlerfrei', 'global', '{1,3,10,25,50,100,200,400}', '{5,10,20,30,50,75,100,150}', false, true, null),
('erste_weiche', 'geheim', 123, 'Erste Weiche', 'Dein erstes Weiche-Duell.', 'weiche_duelle', 'global', '{1}', '{0}', false, true, 'andenken'),
('beide_gleise', 'geheim', 124, 'Beide Gleise', 'Am selben Tag ein klassisches Duell und eine Weiche gewonnen.', 'beide_gleise', 'global', '{1}', '{0}', false, true, 'andenken')
on conflict (id) do update set gruppe = excluded.gruppe, reihenfolge = excluded.reihenfolge, name = excluded.name, text = excluded.text,
  metrik = excluded.metrik, stufen = excluded.stufen, punkte = excluded.punkte, sammlung = excluded.sammlung, aktiv = true;

insert into public.erfolg_texte (familie, sprache, name, text) values
('weichensteller', 'en-GB', 'Pointsman', 'Won {n} Switch duels.'),
('weichensteller', 'hr-HR', 'Skretničar', '{n} dobivenih Skretnica.'),
('schnellzug', 'en-GB', 'Express', '{n} right answers in one Switch.'),
('schnellzug', 'hr-HR', 'Brzi vlak', '{n} točnih odgovora u jednoj Skretnici.'),
('fehlerfrei', 'en-GB', 'Flawless', '{n} Switch duels without a mistake (at least 15 right).'),
('fehlerfrei', 'hr-HR', 'Bez greške', '{n} Skretnica bez greške (najmanje 15 točnih).'),
('erste_weiche', 'en-GB', 'First Switch', 'Your first Switch duel.'),
('erste_weiche', 'hr-HR', 'Prva skretnica', 'Tvoja prva Skretnica.'),
('beide_gleise', 'en-GB', 'Both Tracks', 'Won a classic duel and a Switch on the same day.'),
('beide_gleise', 'hr-HR', 'Oba kolosijeka', 'Isti dan dobiven klasični duel i Skretnica.')
on conflict (familie, sprache) do update set name = excluded.name, text = excluded.text, geaendert = now();

-- profil Skretnice (Duell › Statistik, prekidač Weiche): Elo, duelli, najbolji rezultat, prosjek točnih, točnost
create or replace function public.weiche_profil()
returns jsonb
language plpgsql stable security definer set search_path = 'public' as $$
declare
  v_uid uuid := public.duell_uid();
  kd jsonb := public.duell_konst();
begin
  return jsonb_build_object(
    'wertung', coalesce((select jsonb_build_object('rating', w.rating, 'duelle', w.duelle, 'siege', w.siege, 'remis', w.remis, 'niederlagen', w.niederlagen)
                           from public.weiche_wertung w where w.user_id = v_uid),
                        jsonb_build_object('rating', (kd->>'elo_start')::int, 'duelle', 0, 'siege', 0, 'remis', 0, 'niederlagen', 0)),
    'best', (select max(s.richtig_n) from public.weiche_spiel s join public.duelle d on d.id = s.duell_id
              where s.user_id = v_uid and s.fertig is not null and d.variante = 'weiche'),
    'schnitt', (select round(avg(s.richtig_n), 1) from public.weiche_spiel s where s.user_id = v_uid and s.fertig is not null),
    'quote', (select round(count(*) filter (where a.richtig)::numeric / nullif(count(*), 0), 3) from public.weiche_antworten a where a.user_id = v_uid),
    'rangliste', coalesce((select jsonb_agg(jsonb_build_object('platz', x.platz, 'name', public.anzeige_name(x.user_id), 'rating', x.rating, 'ich', x.user_id = v_uid) order by x.platz)
                             from (select w.user_id, w.rating, rank() over (order by w.rating desc) platz from public.weiche_wertung w
                                    where w.duelle >= (kd->>'rangliste_min')::int) x
                            where x.platz <= 10 or x.user_id = v_uid), '{}'::jsonb),
    'rangliste_min', (kd->>'rangliste_min')::int);
end;
$$;
revoke all on function public.weiche_profil() from public, anon;
grant execute on function public.weiche_profil() to authenticated;

commit;

-- Wie weit? – Sprint 37-08 (odluke Kresimira 26. 11. 2026): proslava Erfolga i javna stranica Erfolga.
--   - proslava: najviše JEDNA dnevno – najviša nova razina, ostale kao „+N weitere“; i za razine iz duela, grupnog izazova i
--     noćnog preračuna (pri sljedećem otvaranju igre). Baza pamti do kada je igrač vidio nove razine i dan zadnje proslave.
--   - javna stranica /de/erfolge/ (Worker): svi Erfolgi, razine, „x % der Spieler“ – samo zbirni podaci, bez podataka o igraču.
-- Dokument: A_Doku/AC_Sprint/37-08_Sprint_Proslava_Erfolge_Seite.md. Pokretanje: SQL Editor → Run (nakon 37-07b). Idempotentno.

alter table public.profiles add column if not exists erfolge_gesehen timestamptz;  -- nove razine nakon ovoga čekaju proslavu
alter table public.profiles add column if not exists proslava_tag date;            -- dan zadnje proslave (najviše 1 dnevno)
-- postojeće razine (testni podaci, preračun) ne slave se naknadno
update public.profiles set erfolge_gesehen = now() where erfolge_gesehen is null;

-- ───────────────────────── nove razine za proslavu ─────────────────────────
-- haupt = najviša nova razina (Erfolg prije stavke zbirke, viša razina, više Bahnpunkte, novija); weitere = ostale nove;
-- feiern = danas još nije bilo proslave; bis = vrijeme najnovije – šalje se natrag u erfolge_gefeiert.
create or replace function public.erfolge_neu()
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_seit timestamptz;
  v_tag date;
  r record;
  v_n integer;
  v_bis timestamptz;
begin
  if v_uid is null then return null; end if;
  select coalesce(erfolge_gesehen, '-infinity'::timestamptz), proslava_tag into v_seit, v_tag from public.profiles where id = v_uid;
  if not found then return null; end if;
  select count(*), max(am) into v_n, v_bis
    from (select x.familie, x.stufe, max(x.am) as am
            from public.erfolg_stufen_erreicht x join public.erfolg_familien f on f.id = x.familie and f.aktiv
           where x.user_id = v_uid and x.am > v_seit
           group by x.familie, x.stufe) n;
  if v_n = 0 then return jsonb_build_object('feiern', false, 'anzahl', 0); end if;
  select f.id, f.name, f.text, f.text_eins, f.gruppe, coalesce(nullif(f.ikona, ''), f.id) as ikona, f.sammlung,
         n.stufe, case when f.sammlung is null then f.stufen[n.stufe] end as prag
    into r
    from (select x.familie, x.stufe, max(x.am) as am
            from public.erfolg_stufen_erreicht x
           where x.user_id = v_uid and x.am > v_seit
           group by x.familie, x.stufe) n
    join public.erfolg_familien f on f.id = n.familie and f.aktiv
   order by (f.sammlung is null) desc, n.stufe desc, coalesce(f.punkte[n.stufe], 0) desc, n.am desc
   limit 1;
  return jsonb_build_object(
    'feiern', v_tag is distinct from public.game_today(),
    'anzahl', v_n,
    'bis', v_bis,
    'haupt', jsonb_build_object(
      'id', r.id, 'name', r.name, 'gruppe', r.gruppe, 'ikona', r.ikona,
      'teil', r.sammlung is not null,
      -- stavka zbirke: stranica zbirke; inače stranica Erfolga
      'seite', coalesce(r.sammlung, r.id),
      'stufe', case when r.sammlung is null then r.stufe end,
      'prag', r.prag,
      'text', case when r.sammlung is not null then r.text
                   when r.prag = 1 and r.text_eins is not null then r.text_eins
                   else r.text end));
end;
$$;
revoke all on function public.erfolge_neu() from public, anon;
grant execute on function public.erfolge_neu() to authenticated;

-- proslava prikazana: razine do p_bis su viđene, danas više nema proslave
create or replace function public.erfolge_gefeiert(p_bis timestamptz)
returns void
language sql volatile security definer set search_path = public
as $$
  update public.profiles
     set erfolge_gesehen = greatest(coalesce(erfolge_gesehen, '-infinity'::timestamptz), least(coalesce(p_bis, now()), now())),
         proslava_tag = public.game_today()
   where id = (select auth.uid());
$$;
revoke all on function public.erfolge_gefeiert(timestamptz) from public, anon;
grant execute on function public.erfolge_gefeiert(timestamptz) to authenticated;

-- ───────────────────────── javna stranica Erfolga ─────────────────────────
-- samo zbirni podaci: katalog i udio igrača po razini (igrači = imaju barem jednu vožnju ili duel). Tajne stavke bez imena i teksta.
create or replace function public.erfolge_oeffentlich()
returns jsonb
language sql stable security definer set search_path = public
as $$
  with spieler as (
    select greatest(count(*), 1)::numeric as n from public.fortschritt_stand
     where spiel = 'global' and coalesce((werte->>'fahrten')::int, 0) + coalesce((werte->>'duelle')::int, 0) > 0
  ), anteil as (
    select x.familie, x.stufe, round(100.0 * count(distinct x.user_id) / (select n from spieler), 1) as p
      from public.erfolg_stufen_erreicht x group by x.familie, x.stufe
  )
  select jsonb_build_object(
    'familien', coalesce((
      select jsonb_agg(jsonb_build_object(
               'id', f.id, 'gruppe', f.gruppe, 'name', f.name, 'text', f.text, 'text_eins', f.text_eins,
               'ikona', coalesce(nullif(f.ikona, ''), f.id), 'stufen', to_jsonb(f.stufen), 'punkte', to_jsonb(f.punkte),
               'anteil', (select jsonb_object_agg(a.stufe, a.p) from anteil a where a.familie = f.id),
               'teile', case when exists (select 1 from public.erfolg_familien t where t.sammlung = f.id and t.aktiv) then (
                          select jsonb_agg(jsonb_build_object(
                                   'id', t.id, 'ikona', case when t.geheim then 'geheim' else coalesce(nullif(t.ikona, ''), t.id) end,
                                   'geheim', t.geheim,
                                   'name', case when t.geheim then null else t.name end,
                                   'text', case when t.geheim then null else t.text end,
                                   'hinweis', case when t.geheim then t.hinweis end,
                                   'anteil', coalesce((select a.p from anteil a where a.familie = t.id and a.stufe = 1), 0))
                                 order by t.geheim, t.reihenfolge)
                            from public.erfolg_familien t where t.sammlung = f.id and t.aktiv) end)
             order by f.reihenfolge)
        from public.erfolg_familien f where f.aktiv and f.sammlung is null), '[]'::jsonb));
$$;
revoke all on function public.erfolge_oeffentlich() from public;
grant execute on function public.erfolge_oeffentlich() to anon, authenticated;

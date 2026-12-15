-- 87-09b (odluka Kresimira 12. 12.: „ljestvica zajednička i ukupna, i po igri, i po IR ligi – samo filtar / sortiranje“): Freundesliga › Heute
-- uz igru lige i ključeve 'razina:zajednicko', 'razina:ir' (vožnja svakog člana u bilo kojoj igri te razine – najbolji postotak; igrači iz raznih
-- zemalja voze ista pitanja na svojoj karti) i 'ukupno' (zbroj postotaka svih vožnji dana, broj vožnji). Ključevi se nude kad postoji aktivna igra razine.
create or replace function public.liga_tabelle(p_liga uuid, p_datum date DEFAULT NULL::date, p_spiel text DEFAULT NULL::text)
returns jsonb
language plpgsql
stable security definer
set search_path to 'public'
as $function$
declare
  v_uid uuid := (select auth.uid());
  l public.ligen;
  v_heute date;
  v_datum date;
  v_spiel text;
  v_spiele text[];
  v_zbir boolean;
begin
  select * into l from public.ligen where id = p_liga and archiviert_at is null;
  if l.id is null or not exists (select 1 from public.liga_mitglieder where liga_id = p_liga and user_id = v_uid) then
    raise exception 'liga:kein_zugang' using errcode = 'P0001';
  end if;
  v_spiel := coalesce(nullif(p_spiel, ''), l.basis_spiel);
  v_zbir := v_spiel like 'razina:%' or v_spiel = 'ukupno';
  v_heute := public.game_today(case when v_zbir then l.basis_spiel else v_spiel end);
  v_datum := coalesce(p_datum, v_heute);
  if v_datum > v_heute then raise exception 'liga:tag_zukunft' using errcode = 'P0001'; end if;
  if v_datum < v_heute - 1 and not public.recht(v_uid, 'premium') then
    raise exception 'liga:aeltere_abo' using errcode = 'P0001';
  end if;
  -- Sprint 37-02: igra lige; 87-09b: + zajednička, Interrail, ukupno (kad postoji aktivna igra te razine)
  v_spiele := array[l.basis_spiel]
    || case when exists (select 1 from public.igre where aktiv and razina = 'zajednicko') then array['razina:zajednicko'] else '{}' end
    || case when exists (select 1 from public.igre where aktiv and razina = 'ir') then array['razina:ir'] else '{}' end
    || case when exists (select 1 from public.igre where aktiv and razina <> 'nac') then array['ukupno'] else '{}' end;
  if not (v_spiel = any (v_spiele)) then
    raise exception 'liga_spiel_nicht_offen' using errcode = 'P0001';
  end if;
  return jsonb_build_object(
    'liga', jsonb_build_object('id', l.id, 'name', l.name, 'basis', l.basis_spiel),
    'spiel', v_spiel,
    'spiele', to_jsonb(v_spiele),
    'datum', v_datum,
    'heute', v_heute,
    'premium', public.recht(v_uid, 'premium'),
    'ich_besitzer', l.besitzer = v_uid,
    'zeilen', coalesce((
      select jsonb_agg(z order by (z->>'gefahren')::boolean desc, (z->>'radar')::boolean, (z->>'proz')::numeric desc nulls last,
                       (z->>'km2')::numeric desc nulls last, z->>'name')
      from (
        select jsonb_build_object(
          'user', m.user_id,
          'name', public.anzeige_name(m.user_id),
          'ich', m.user_id = v_uid,
          'besitzer', m.rolle = 'besitzer',
          'gast', not public.ist_angemeldet(m.user_id),
          'gefahren', f.n > 0,
          'radar', coalesce(f.radar, false),
          'proz', f.proz,
          'km2', f.km2,
          'km', f.km,
          'station', f.station,
          'von', f.von,
          'nach', f.nach,
          'fahrten', case when v_zbir then f.n end
        ) as z
        from public.liga_mitglieder m
        left join lateral (
          -- vožnje člana toga dana u izabranoj igri / razini (blokiranog člana vidi samo on sam)
          with v as (
            select j.*, coalesce((j.hin_result->>'radar')::boolean, false) as rd,
                   case when coalesce((j.hin_result->>'radar')::boolean, false) then 0 else (j.hin_result->>'proz')::numeric end as pz
              from public.daily_offers o
              join public.igre i on i.kod = o.igra
              join public.journeys j on j.daily_offer_id = o.id and j.owner_id = m.user_id and j.superseded_at is null
             where o.game_date = v_datum
               and (m.user_id = v_uid or public.sperre_stufe(m.user_id) is null)
               and case when v_spiel = 'ukupno' then true
                        when v_spiel like 'razina:%' then i.razina = substr(v_spiel, 8)
                        else o.igra = v_spiel end
          )
          select count(*)::int as n,
                 case when v_spiel = 'ukupno' then sum(v.pz) else max(v.pz) end as proz,
                 case when v_spiel = 'ukupno' then bool_and(v.rd) else (array_agg(v.rd order by v.pz desc nulls last))[1] end as radar,
                 case when v_spiel = 'ukupno' then sum((v.hin_result->>'km2')::numeric) else (array_agg((v.hin_result->>'km2')::numeric order by v.pz desc nulls last))[1] end as km2,
                 case when v_zbir then null else (array_agg((v.hin_result->>'km')::numeric))[1] end as km,
                 case when v_zbir then null else (array_agg(v.hin_result->>'station'))[1] end as station,
                 case when v_zbir then null else (array_agg(v.origin))[1] end as von,
                 case when v_zbir then null else (array_agg(v.destination))[1] end as nach
            from v
        ) f on true
        where m.liga_id = p_liga
      ) t
    ), '[]'::jsonb)
  );
end;
$function$;

insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($$ligen.ukupno$$, $$de-DE$$, $$spiel$$, to_jsonb($$Gesamt$$::text), $$quelle$$),
($$ligen.ukupno$$, $$en-GB$$, $$spiel$$, to_jsonb($$Total$$::text), $$import$$),
($$ligen.ukupno$$, $$hr-HR$$, $$spiel$$, to_jsonb($$Ukupno$$::text), $$import$$),
($$ligen.fahrten_n$$, $$de-DE$$, $$spiel$$, to_jsonb($${n} Fahrten$$::text), $$quelle$$),
($$ligen.fahrten_n$$, $$en-GB$$, $$spiel$$, to_jsonb($${n} rides$$::text), $$import$$),
($$ligen.fahrten_n$$, $$hr-HR$$, $$spiel$$, to_jsonb($${n} vožnje$$::text), $$import$$)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

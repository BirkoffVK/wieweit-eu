-- Wie weit? – Sprint 37-08b (odluka Kresimira 27. 11. 2026): proslava ostaje nešto posebno – „+N weitere“ otvara drugi dijalog
-- s popisom svih novih Erfolga (ne običnu stranicu Erfolge).
--   - erfolge_neu() vraća i 'liste': po jedan redak po Erfolgu / stavci zbirke – najviša nova razina, istim redom kao glavna
--     (Erfolg prije stavke zbirke, viša razina, više Bahnpunkte, novija); najviše 40 redaka.
--   - 'anzahl' = broj novih Erfolga i stavki (prije: broj novih razina – nakon preračuna npr. 8 razina istog Erfolga = 8).
-- Dokument: A_Doku/AC_Sprint/37-08_Sprint_Proslava_Erfolge_Seite.md, odj. 8. Pokretanje: SQL Editor → Run (nakon 37-09). Idempotentno.

create or replace function public.erfolge_neu()
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_uid uuid := (select auth.uid());
  v_seit timestamptz;
  v_tag date;
  v_n integer;
  v_bis timestamptz;
  v_liste jsonb;
begin
  if v_uid is null then return null; end if;
  select coalesce(erfolge_gesehen, '-infinity'::timestamptz), proslava_tag into v_seit, v_tag from public.profiles where id = v_uid;
  if not found then return null; end if;

  with neu as (            -- po Erfolgu najviša nova razina i vrijeme
    select x.familie, max(x.stufe) as stufe, max(x.am) as am
      from public.erfolg_stufen_erreicht x
     where x.user_id = v_uid and x.am > v_seit
     group by x.familie
  ), z as (
    select f.id, f.name, f.gruppe, coalesce(nullif(f.ikona, ''), f.id) as ikona, f.sammlung,
           n.stufe, n.am, case when f.sammlung is null then f.stufen[n.stufe] end as prag,
           case when f.sammlung is not null then f.text
                when f.sammlung is null and f.stufen[n.stufe] = 1 and f.text_eins is not null then f.text_eins
                else f.text end as text,
           row_number() over (order by (f.sammlung is null) desc, n.stufe desc, coalesce(f.punkte[n.stufe], 0) desc, n.am desc, f.id) as nr
      from neu n join public.erfolg_familien f on f.id = n.familie and f.aktiv
  )
  select count(*), max(am),
         coalesce(jsonb_agg(jsonb_build_object(
           'id', id, 'name', name, 'gruppe', gruppe, 'ikona', ikona,
           'teil', sammlung is not null,
           'seite', coalesce(sammlung, id),            -- stavka zbirke: stranica zbirke; inače stranica Erfolga
           'stufe', case when sammlung is null then stufe end,
           'prag', prag, 'text', text) order by nr) filter (where nr <= 40), '[]'::jsonb)
    into v_n, v_bis, v_liste
    from z;

  if coalesce(v_n, 0) = 0 then return jsonb_build_object('feiern', false, 'anzahl', 0); end if;
  return jsonb_build_object(
    'feiern', v_tag is distinct from public.game_today(),
    'anzahl', v_n,
    'bis', v_bis,
    'haupt', v_liste -> 0,
    'liste', v_liste);
end;
$$;
revoke all on function public.erfolge_neu() from public, anon;
grant execute on function public.erfolge_neu() to authenticated;

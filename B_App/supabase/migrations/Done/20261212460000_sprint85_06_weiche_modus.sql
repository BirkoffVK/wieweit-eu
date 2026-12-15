-- Sprint 85-06: duelle.modus je NOT NULL – Skretnica „ganz“ (asinkrono), ne null (nalaz probe 12. 12.)
-- izazivač pretvara svoj novi duel u Skretnicu (prije prvog odgovora); 3 različita područja
create or replace function public.weiche_starten(p_duell uuid, p_bereiche text[])
returns jsonb
language plpgsql security definer set search_path = 'public' as $$
declare
  v_uid uuid := public.duell_uid();
  k jsonb := public.weiche_konst();
  d public.duelle;
  v_b text[];
begin
  perform public.duell_ablauf();
  select * into d from public.duelle where id = p_duell for update;
  if d.id is null or d.spieler_a is distinct from v_uid then
    raise exception 'duell:gibt_es_nicht' using errcode = 'P0001';
  end if;
  if d.variante <> 'klassisch' or d.status not in ('laeuft', 'offen') or d.am_zug is distinct from v_uid
     or exists (select 1 from public.duell_antworten a where a.duell_id = p_duell) then
    raise exception 'duell:weiche_nicht' using errcode = 'P0001';
  end if;
  v_b := array(select distinct x from unnest(coalesce(p_bereiche, '{}')) x
                where x in (select jsonb_array_elements_text(k->'bereiche')));
  if cardinality(v_b) <> (k->>'bereiche_wahl')::int then
    raise exception 'duell:weiche_bereiche' using errcode = 'P0001';
  end if;
  delete from public.duell_runden where duell_id = p_duell;          -- pripremljena 1. runda klasičnog duela (bez odgovora)
  update public.duelle set variante = 'weiche', weiche_bereiche = v_b, modus = 'ganz', runde = 1 where id = p_duell;   -- uvijek asinkrono (47 W11)
  perform public.weiche_niz_bauen(p_duell);
  return public.weiche_zug(p_duell, null);
end;
$$;
revoke all on function public.weiche_starten(uuid, text[]) from public, anon;
grant execute on function public.weiche_starten(uuid, text[]) to authenticated;


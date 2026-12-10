-- Sprint 74-06b (9. 12. 2026, Kresimir: „gdje ja vidim koje rute su složene za koji dan?“): popis ruta po danima za admin › Rute.
-- Po danu: Dan, datum, polazište, cilj, svi kolodvori redom (trasse.ids), km, postoji li dan igre i koliko je vožnji.
begin;

create or replace function public.admin_trassen_liste(p_spiel text, p_ab date, p_tage int default 30)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  if p_ab is null or p_tage is null or p_tage < 1 or p_tage > 100 then raise exception 'admin:zeitraum'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object(
             'tag', t.tag, 'datum', t.datum, 'von', t.von, 'ziel', t.ziel,
             'ids', coalesce(t.trasse -> 'ids', '[]'::jsonb), 'km', (t.trasse ->> 'km')::numeric,
             'tag_da', o.id is not null,
             'fahrten', (select count(*) from public.journeys j where j.daily_offer_id = o.id))
           order by t.datum)
      from public.tag_trassen t
      left join public.daily_offers o on o.country = t.spiel and o.game_date = t.datum
     where t.spiel = p_spiel and t.datum between p_ab and p_ab + p_tage - 1), '[]'::jsonb);
end;
$$;

revoke all on function public.admin_trassen_liste(text, date, int) from public, anon;
grant execute on function public.admin_trassen_liste(text, date, int) to authenticated;

commit;

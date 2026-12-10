-- Sprint 78 (ispravak nakon deploya 10. 12. 2026): admin_bestand traje ~9 s (admin poziv ima 8 s) → Danas i „Raspored za sve aktivne igre“
-- padali su bez poruke. Lagana zamjena samo s onim što te stranice trebaju, po igri: do kada je raspored, slobodni paketi (iza paketa
-- zadnjeg dana, izvori igre), aktivna duel-pitanja na jeziku igre. Isti oblik kao dosad (spiele[].plan_bis, katalog.pakete_frei, duell[].aktiv).
begin;

create or replace function public.admin_vorrat()
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'heute', public.game_today(),
    'spiele', coalesce((select jsonb_agg(jsonb_build_object(
        'id', i.kod, 'name', i.naziv, 'aktiv', i.aktiv,
        'plan_bis', (select max(o.game_date) from public.daily_offers o where o.igra = i.kod and o.ruta is not null and o.paket is not null),
        'katalog', jsonb_build_object('pakete_frei', (
            select count(*) from public.pakete p
             where p.jezik = i.jezik
               and exists (select 1 from jsonb_to_recordset(coalesce(i.quellen, '[]'::jsonb)) q(quelle text, izdanje text) where q.quelle = p.quelle and q.izdanje = p.izdanje)
               and p.kod > coalesce((select o.paket from public.daily_offers o where o.igra = i.kod and o.paket is not null order by o.game_date desc limit 1), ''))),
        'duell', jsonb_build_array(jsonb_build_object('aktiv', (select count(*) from public.duell_fragen d where d.aktiv and not coalesce(d.test, false) and d.sprache = i.jezik))))
        order by i.reihenfolge, i.nr)
      from public.igre i where public.admin_spiel_erlaubt(i.kod)), '[]'::jsonb));
end;
$$;
revoke all on function public.admin_vorrat() from public, anon;
grant execute on function public.admin_vorrat() to authenticated;

commit;

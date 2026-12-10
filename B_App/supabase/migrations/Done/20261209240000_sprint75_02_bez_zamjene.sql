-- Sprint 75-02 (9. 12. 2026, Kresimir: „to se ne smije desiti – ako nema pitanja igra treba pokazati prepoznati jezik“): bez zamjene.
-- Skupina igrača bez pitanja za dan NE dobiva prijevod glavne skupine – igra pokazuje poruku, admin vidi upozorenje.
begin;

-- igra: { haupt: je li skupina glavna skupina igre (pitanja iz public_day), tage: pitanja dana te skupine }
drop function if exists public.tage_gruppe_zg(text, text);
create or replace function public.tage_gruppe_zg(p_spiel text, p_zielgruppe text)
returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object(
    'haupt', exists (select 1 from public.spiele s where s.id = p_spiel and s.zielgruppe = p_zielgruppe),
    'tage', coalesce((
      select jsonb_agg(jsonb_build_object('tag', o.day_no, 'zielgruppe', g.zielgruppe, 'fragen', g.fragen) order by o.day_no)
        from public.daily_offers o
        join public.daily_offer_gruppe g on g.daily_offer_id = o.id and g.zielgruppe = p_zielgruppe
        join public.spiele s on s.id = o.country
       where o.country = p_spiel and o.status <> 'draft' and o.game_date <= public.game_today()
         and g.zielgruppe is distinct from s.zielgruppe), '[]'::jsonb));
$$;
revoke all on function public.tage_gruppe_zg(text, text) from public;
grant execute on function public.tage_gruppe_zg(text, text) to anon, authenticated;

-- admin (Stanje igre): aktivne skupine koje nisu glavna – dani od danas do zadnjeg dana igre bez vlastitih pitanja
create or replace function public.admin_gruppen_luecken(p_spiel text)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object('zielgruppe', x.id, 'name', x.name, 'tage', x.n, 'ab', x.ab) order by x.sortierung)
      from (select z.id, z.name, z.sortierung, count(*) as n, min(o.game_date) as ab
              from public.zielgruppen z
              join public.daily_offers o on o.country = p_spiel and o.game_date >= public.game_today()
              join public.spiele s on s.id = p_spiel
             where z.aktiv and z.id is distinct from s.zielgruppe
               and not exists (select 1 from public.daily_offer_gruppe g where g.daily_offer_id = o.id and g.zielgruppe = z.id)
             group by z.id, z.name, z.sortierung) x), '[]'::jsonb);
end;
$$;
revoke all on function public.admin_gruppen_luecken(text) from public, anon;
grant execute on function public.admin_gruppen_luecken(text) to authenticated;

commit;

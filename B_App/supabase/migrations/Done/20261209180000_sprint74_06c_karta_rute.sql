-- Sprint 74-06c (9. 12. 2026, Kresimir: „rute moraju imati kartu tj. zemlju na koju se odnose“):
-- spiele.land = zemlja karte (ISO 3166-1, npr. DE); spiele.laender ostaje popis saveznih zemalja za regionalne igre.
-- admin_trassen_liste vraća i kartu (igra, zemlja, mreža), ne samo dane.
begin;

alter table public.spiele add column if not exists land text check (land ~ '^[A-Z]{2}$');
update public.spiele set land = 'DE' where id = 'de' and land is null;

drop function if exists public.admin_trassen_liste(text, date, int);
create or replace function public.admin_trassen_liste(p_spiel text, p_ab date, p_tage int default 30)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  if p_ab is null or p_tage is null or p_tage < 1 or p_tage > 100 then raise exception 'admin:zeitraum'; end if;
  return jsonb_build_object(
    'karta', (select jsonb_build_object('spiel', s.id, 'name', s.name, 'land', s.land,
                                        'orte', (select count(*) from public.netz_orte n where n.spiel = s.id and n.aktiv))
                from public.spiele s where s.id = p_spiel),
    'tage', coalesce((
      select jsonb_agg(jsonb_build_object(
               'tag', t.tag, 'datum', t.datum, 'von', t.von, 'ziel', t.ziel,
               'ids', coalesce(t.trasse -> 'ids', '[]'::jsonb), 'km', (t.trasse ->> 'km')::numeric,
               'tag_da', o.id is not null,
               'fahrten', (select count(*) from public.journeys j where j.daily_offer_id = o.id))
             order by t.datum)
        from public.tag_trassen t
        left join public.daily_offers o on o.country = t.spiel and o.game_date = t.datum
       where t.spiel = p_spiel and t.datum between p_ab and p_ab + p_tage - 1), '[]'::jsonb));
end;
$$;

revoke all on function public.admin_trassen_liste(text, date, int) from public, anon;
grant execute on function public.admin_trassen_liste(text, date, int) to authenticated;

insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
select 'admin', 'admin.rt_karta', v.s, to_jsonb(v.w), case when v.s = 'de-DE' then 'quelle' else 'ki' end, false, now()
  from (values ('de-DE', 'Karte: {land} · Spiel {spiel}'), ('hr-HR', 'Karta: {land} · igra {spiel}'), ('en-GB', 'Map: {land} · game {spiel}')) as v(s, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, veraltet = false, geaendert = now();

commit;

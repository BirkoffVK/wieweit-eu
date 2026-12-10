-- Sprint 78-00c (10. 12. 2026): tekstovi sučelja IGRE iz baze bez builda – isti oblik kao dosadašnje datoteke web/texte/<jezik>.json
-- ({ _basis?, ključ: tekst }) i popis jezika za izbornik (index.json = jezici s kvačicom „u izborniku“, alle.json = svi jezici igre).
-- Worker ih poslužuje na istim adresama (/daten/texte/…), pod ključem verzije „texte“ (okidači 78-00b). Samo bereich 'spiel' – tekstovi
-- admina nisu javni (78-00d: admin ih čita prijavljen).
begin;

create or replace function public.ui_texte_sprache(p_sprache text)
returns jsonb
language sql stable security definer set search_path = '' as $$
  select case when exists (select 1 from public.ui_sprachen s where s.code = p_sprache) or p_sprache = 'de-DE' then
    coalesce((select jsonb_build_object('_basis', s.basis) from public.ui_sprachen s where s.code = p_sprache and s.basis is not null), '{}'::jsonb)
    || coalesce((select jsonb_object_agg(t.schluessel, t.wert order by t.schluessel)
                   from public.ui_texte t where t.bereich = 'spiel' and t.aktiv and t.sprache = p_sprache), '{}'::jsonb)
  end;
$$;

-- izbornik jezika u igri: de-DE uvijek prvi; index = s kvačicom „u izborniku“, alle = svi jezici igre (testeri)
create or replace function public.ui_sprachen_menue()
returns jsonb
language sql stable security definer set search_path = '' as $$
  with alle as (
    select s.code, s.im_menue from public.ui_sprachen s
     where s.spiel or exists (select 1 from public.ui_texte t where t.bereich = 'spiel' and t.aktiv and t.sprache = s.code)
  )
  select jsonb_build_object(
    'index', to_jsonb(array['de-DE'] || coalesce((select array_agg(code order by code) from alle where code <> 'de-DE' and coalesce(im_menue, false)), '{}')),
    'alle',  to_jsonb(array['de-DE'] || coalesce((select array_agg(code order by code) from alle where code <> 'de-DE'), '{}')));
$$;

grant execute on function public.ui_texte_sprache(text), public.ui_sprachen_menue() to anon, authenticated;

commit;

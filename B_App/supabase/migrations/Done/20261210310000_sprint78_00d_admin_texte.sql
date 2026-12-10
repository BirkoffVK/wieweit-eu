-- Sprint 78-00d (10. 12. 2026): tekstovi ADMINA iz baze bez builda – samo prijavljeni admin (tekstovi admina nisu javni);
-- popis jezika admina (za izbornik u zaglavlju) je javan (samo kodovi).
begin;

create or replace function public.admin_ui_texte(p_sprache text)
returns jsonb
language sql stable security definer set search_path = '' as $$
  select case when public.is_admin() then
    coalesce((select jsonb_build_object('_basis', s.basis) from public.ui_sprachen s where s.code = p_sprache and s.basis is not null), '{}'::jsonb)
    || coalesce((select jsonb_object_agg(t.schluessel, t.wert order by t.schluessel)
                   from public.ui_texte t where t.bereich = 'admin' and t.aktiv and t.sprache = p_sprache), '{}'::jsonb)
  end;
$$;
revoke all on function public.admin_ui_texte(text) from public, anon;
grant execute on function public.admin_ui_texte(text) to authenticated;

-- jezici admina: de-DE + jezici koji imaju tekstove admina
create or replace function public.admin_ui_sprachen()
returns jsonb
language sql stable security definer set search_path = '' as $$
  select to_jsonb(array['de-DE'] || coalesce((select array_agg(distinct t.sprache order by t.sprache)
                                                from public.ui_texte t where t.bereich = 'admin' and t.aktiv and t.sprache <> 'de-DE'), '{}'));
$$;
grant execute on function public.admin_ui_sprachen() to anon, authenticated;

commit;

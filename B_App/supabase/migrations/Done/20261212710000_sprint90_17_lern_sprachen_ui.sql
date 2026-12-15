-- Sprint 90-17 (Kresimir 12. 12. 2026: „Lernen smo zaboravili kod redizajna“): par materinji jezik → jezik koji se uči, sa zastavom zemlje.
-- Jezik Lernena → jezik sučelja (jezici.ui_sprache, npr. hr → hr-HR) – zastava se crta iz njega; bez ui_sprache bez zastave.
create or replace function public.lern_sprachen_ui()
 returns jsonb
 language sql
 stable security definer
 set search_path to ''
as $function$
  select coalesce(jsonb_object_agg(kod, ui_sprache), '{}'::jsonb) from public.jezici where lernen and ui_sprache is not null;
$function$;
revoke all on function public.lern_sprachen_ui() from public;
grant execute on function public.lern_sprachen_ui() to anon, authenticated;

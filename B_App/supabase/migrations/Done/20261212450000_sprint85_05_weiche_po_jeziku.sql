-- Sprint 85-05: osvježavanje Skretnice po jeziku (cijelo traje ~21 s, admin poziv ima statement_timeout 8 s) – admin zove jezik po jezik
drop function if exists public.weiche_fragen_auffrischen();
create or replace function public.weiche_fragen_auffrischen(p_jezik text default null)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare v_n int;
begin
  insert into public.weiche_fragen (frage_id, jezik, bereich, grund, aktualisiert)
  select f.id, public.duell_quelle_jezik(f.zielgruppe), f.bereich,
         case when f.typ = 'nicht_dazu' then 'nicht_dazu'
              when public.weiche_verweis((select t.text from public.duell_texte t where t.code = f.id and t.sprache = f.sprache)) then 'verweis' end,
         now()
    from public.duell_fragen f
   where f.aktiv and f.bereich is not null and public.duell_quelle_jezik(f.zielgruppe) is not null
     and (p_jezik is null or public.duell_quelle_jezik(f.zielgruppe) = p_jezik)
  on conflict (frage_id) do update set jezik = excluded.jezik, bereich = excluded.bereich, grund = excluded.grund, aktualisiert = now();
  delete from public.weiche_fragen w
   where (p_jezik is null or w.jezik = p_jezik)
     and not exists (select 1 from public.duell_fragen f where f.id = w.frage_id and f.aktiv);
  select count(*) into v_n from public.weiche_fragen where grund is null and (p_jezik is null or jezik = p_jezik);
  return jsonb_build_object('fragen', v_n);
end;
$$;
revoke all on function public.weiche_fragen_auffrischen(text) from public, anon;

-- jezici duela s aktivnim pitanjima (i oni koji još nisu u Skretnici)
create or replace function public.admin_weiche_jezici()
returns text[]
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return array(select distinct public.duell_quelle_jezik(f.zielgruppe) from public.duell_fragen f
                where f.aktiv and public.duell_quelle_jezik(f.zielgruppe) is not null order by 1);
end;
$$;
revoke all on function public.admin_weiche_jezici() from public, anon;
grant execute on function public.admin_weiche_jezici() to authenticated;

drop function if exists public.admin_weiche_auffrischen();
create or replace function public.admin_weiche_auffrischen(p_jezik text)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare v jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  v := public.weiche_fragen_auffrischen(p_jezik);
  perform public.admin_protokoll_schreiben('weiche_auffrischen', null, p_jezik, v);
  return v;
end;
$$;
revoke all on function public.admin_weiche_auffrischen(text) from public, anon;
grant execute on function public.admin_weiche_auffrischen(text) to authenticated;

select clock_timestamp() t0, public.weiche_fragen_auffrischen('de') r, clock_timestamp() t1;

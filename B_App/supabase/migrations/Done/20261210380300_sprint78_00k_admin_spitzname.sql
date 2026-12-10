-- Sprint 78-00k (10. 12. 2026): admin uređuje zabranjene riječi u nadimku (spitzname_sperre) – bez deploya Edgea (Edge čita bazu, 60 s cache).
-- Riječ se uspoređuje s normaliziranim nadimkom (mala slova, umlauti → ae/oe/ue, brojke kao slova) – zato samo a–z i 0–9.
begin;

create or replace function public.admin_spitzname_sperre()
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((select jsonb_object_agg(a.art, a.w) from (
    select art, jsonb_agg(wort order by wort) w from public.spitzname_sperre group by art) a), '{}'::jsonb);
end;
$$;

create or replace function public.admin_spitzname_sperre_setzen(p_wort text, p_art text, p_weg boolean default false)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare v text := lower(btrim(coalesce(p_wort, '')));
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_art not in ('reserviert', 'irgendwo', 'anfang') then raise exception 'sperre_art' using errcode = 'P0001'; end if;
  if v !~ '^[a-z0-9]{2,30}$' then raise exception 'sperre_wort' using errcode = 'P0001'; end if;
  if p_weg then
    delete from public.spitzname_sperre where wort = v and art = p_art;
  else
    insert into public.spitzname_sperre (wort, art) values (v, p_art) on conflict do nothing;
  end if;
  return public.admin_spitzname_sperre();
end;
$$;

revoke all on function public.admin_spitzname_sperre(), public.admin_spitzname_sperre_setzen(text, text, boolean) from public, anon;
grant execute on function public.admin_spitzname_sperre(), public.admin_spitzname_sperre_setzen(text, text, boolean) to authenticated;

commit;

-- Wie weit? – Regio lige besplatne uz prijavu (odluka Kresimira 23. 11. 2026):
-- „Regio trebamo isto ponuditi besplatno uz prijavu – ako smo besplatni, onda smo besplatni.“ Cilj: što više posjeta
-- (sponzori na vozilima). Gost (bez računa) i dalje vidi poziv na prijavu; Abo/proba ostaju u bazi (opseg pretplate se
-- odlučuje u fazi pretplate). Mijenja se samo pravilo 'spiel' u public.recht – Edge funkcija fahrt i mein_status() ga
-- već koriste (bez deploya).
-- Pokretanje: SQL Editor → Run (nakon Sprinta 19c). Idempotentno.

create or replace function public.recht(p_user uuid, p_was text, p_spiel text default null)
returns boolean
language sql stable security definer set search_path = public
as $$
  select case p_was
    when 'fahrtenbuch' then exists (
      select 1 from public.rechte_aktiv(p_user) r where r.entitlement_key in ('abo', 'probe', 'fahrtenbuch_archive'))
    when 'spiel' then
      not exists (select 1 from public.spiele s where s.id = coalesce(p_spiel, 'de') and s.premium)
      or public.ist_angemeldet(p_user)            -- 23. 11. 2026: Regio lige besplatne uz prijavu (e-pošta)
      or exists (
        select 1 from public.rechte_aktiv(p_user) r
        where r.entitlement_key = 'abo' or (r.entitlement_key = 'probe' and r.regio = p_spiel))
    when 'premium' then exists (
      select 1 from public.rechte_aktiv(p_user) r where r.entitlement_key in ('abo', 'probe'))
    else false
  end;
$$;
revoke all on function public.recht(uuid, text, text) from public, anon, authenticated;
grant execute on function public.recht(uuid, text, text) to service_role;

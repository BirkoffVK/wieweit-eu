-- Sprint 79 (Kresimir 11. 12. 2026: „zašto ne mogu kreirati pravila za novu igru kopiranjem postojećih?“): nova igra (npr. IG005) nema redak u
-- spiel_regeln, a admin_regeln_speichern samo mijenja postojeći → pravila se kopiraju iz druge igre (novi redak ili zamjena). Dnevnik admina.
create or replace function public.admin_regeln_kopieren(p_von text, p_nach text)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  v_r jsonb;
  alt jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_von = p_nach then raise exception 'admin:regeln_spiel'; end if;
  if not exists (select 1 from public.igre where kod = p_nach) then raise exception 'admin:regeln_spiel'; end if;
  select regeln into v_r from public.spiel_regeln where spiel = p_von;
  if v_r is null then raise exception 'admin:regeln_spiel'; end if;
  select regeln into alt from public.spiel_regeln where spiel = p_nach;
  insert into public.spiel_regeln (spiel, regeln, geaendert) values (p_nach, v_r, now())
  on conflict (spiel) do update set regeln = excluded.regeln, geaendert = now();
  perform public.admin_protokoll_schreiben('regeln', null, p_nach, jsonb_build_object('spiel', p_nach, 'kopija_od', p_von, 'bilo', alt is not null));
  return public.admin_regeln();
end;
$$;
revoke all on function public.admin_regeln_kopieren(text, text) from public, anon;
grant execute on function public.admin_regeln_kopieren(text, text) to authenticated;

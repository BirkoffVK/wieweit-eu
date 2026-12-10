-- Sprint 57-06 (Kresimir 9. 12. 2026: „da, odgovara mi tako“ – raspon rute upisuje Claude istom funkcijom kao admin, admin_spiel_speichern):
-- raspon rute za ~8 kolodvora prema stvarnoj mreži (prosječna veza hr 31 km, gb 57 km): hr 200/300/120, gb 400/550/250 km.
-- Poziv kao admin (claims prvog admina, aal2) – iste provjere i zapis u dnevnik admina kao klik u Sadržaj › Mreža.
do $$
declare v_admin uuid; v_s public.spiele;
begin
  select user_id into v_admin from public.admins order by user_id limit 1;
  perform set_config('request.jwt.claims', json_build_object('sub', v_admin, 'role', 'authenticated', 'aal', 'aal2')::text, true);
  for v_s in select * from public.spiele where id in ('hr', 'gb') loop
    perform public.admin_spiel_speichern(v_s.id, jsonb_build_object(
      'name', v_s.name, 'kurz', v_s.kurz, 'sprache', v_s.sprache, 'zeitzone', v_s.zeitzone, 'einstieg', v_s.einstieg,
      'land', v_s.land, 'zielgruppe', v_s.zielgruppe, 'aktiv', v_s.aktiv,
      'trasse', case v_s.id when 'hr' then '{"min_km": 200, "max_km": 300, "min_luft": 120}'::jsonb
                            else '{"min_km": 400, "max_km": 550, "min_luft": 250}'::jsonb end));
  end loop;
end $$;

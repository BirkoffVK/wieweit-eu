-- 57-06 korak 4 (dogovor s Kresimirom 9. 12. 2026: aktivaciju radi Claude istom funkcijom kao Admin › Mreža › Spremi):
-- hr i gb aktivne; hr-HR izlazi s njemačke karte (skupina = jedna karta). Rute, plan pitanja i dani složeni u adminu (19:15–19:17).
do $$
declare
  u uuid := (select user_id from public.admins order by user_id limit 1);
  s public.spiele;
begin
  perform set_config('request.jwt.claims', json_build_object('sub', u, 'role', 'authenticated', 'aal', 'aal2')::text, true);
  for s in select * from public.spiele where id in ('hr', 'gb', 'de') order by id loop
    perform public.admin_spiel_speichern(s.id, jsonb_build_object(
      'name', s.name, 'kurz', s.kurz, 'sprache', s.sprache, 'zeitzone', s.zeitzone, 'einstieg', s.einstieg, 'trasse', s.trasse,
      'land', s.land, 'zielgruppe', s.zielgruppe, 'start', s.start, 'aktiv', true,
      'gruppen', case when s.id = 'de' then '[]'::jsonb
                      else coalesce((select jsonb_agg(zielgruppe) from public.spiel_zielgruppen where spiel = s.id), '[]'::jsonb) end));
  end loop;
end $$;

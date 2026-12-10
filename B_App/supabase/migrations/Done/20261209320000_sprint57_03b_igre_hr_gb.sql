-- Sprint 57-03b (9. 12. 2026, Kresimir: „napravi SQL-om te dvije igre“): glavne igre hr (Hrvatska) i gb (Ujedinjeno Kraljevstvo),
-- iste vrijednosti kao „Nova igra“ u adminu (admin_spiel_neu); NEAKTIVNE dok nemaju mrežu – aktivacija u adminu (Sadržaj › Mreža).
-- Raspon rute = procjena za ~8 kolodvora po ruti (veze hr ~40 km, gb ~65 km); ispravlja se u adminu nakon prvih ruta.
begin;
insert into public.spiele (id, name, kurz, art, premium, aktiv, reihenfolge, pfad, laender, sprache, zeitzone, start, trasse, land, zielgruppe)
values
  ('hr', 'WieWeit? · Hrvatska', 'Hrvatska', 'haupt', false, false, (select coalesce(max(reihenfolge), 0) + 1 from public.spiele), '/hr/', '{}',
   'hr-HR', 'Europe/Zagreb', date '2026-12-10', '{"min_km": 350, "max_km": 550, "min_luft": 150}'::jsonb, 'HR', 'hr-HR'),
  ('gb', 'WieWeit? · UK', 'UK', 'haupt', false, false, (select coalesce(max(reihenfolge), 0) + 2 from public.spiele), '/gb/', '{}',
   'en-GB', 'Europe/London', date '2026-12-10', '{"min_km": 550, "max_km": 850, "min_luft": 300}'::jsonb, 'GB', 'en-GB')
on conflict (id) do nothing;
commit;

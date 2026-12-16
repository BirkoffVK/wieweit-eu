-- 91-01 (Kresimir 15. 12. 2026): parametri duela u adminu (Pravila › Duel) – Skretnica 40 tvrdnji, red čekanja 2 dana, 3 teme.
insert into public.fahrschein_einstellungen (schluessel, wert, typ, bereich, reihenfolge, standard, hinweis) values
  ('weiche_niz', '40', 'zahl', 'duell', 85, '40', 'Skretnica: broj tvrdnji u nizu (90 s, −5 s za netočan)'),
  ('duel_teme', '3', 'zahl', 'duell', 86, '3', 'Duel: broj tema – bira ih onaj koji pokreće duel, na početku'),
  ('duel_red_dani', '2', 'zahl', 'duell', 87, '2', 'Duel: dana u redu čekanja (dan pokretanja se broji; pokrenut 15. → briše se 16. u 24:00)')
on conflict (schluessel) do nothing;

-- Skretnica: broj tvrdnji iz admina (prije fiksno 80); STABLE jer čita tablicu
create or replace function public.weiche_konst()
 returns jsonb
 language sql
 stable security definer
 set search_path to 'public'
as $function$
  select jsonb_build_object(
    'sekunden', 90, 'strafe_s', 5, 'toleranz_s', 3,  -- 47 W2: 90 s, netočno −5 s
    'niz', coalesce(nullif(public.fs_wert('weiche_niz'), 0), 40), 'bereiche_wahl', 3,  -- 91-01: broj tvrdnji iz admina (Pravila › Duel)
    'bereiche', jsonb_build_array('geografie', 'natur', 'essen', 'sport', 'kultur', 'wissenschaft', 'alltag', 'offen', 'regional'),
    'min_pro_bereich', 20);
$function$;

-- admin tekstovi (de u texte-admin/de-DE.json; hr i en ovdje)
insert into public.ui_texte (bereich, schluessel, sprache, wert, qa) values
  ('admin', 'admin.es_bereich_duell', 'hr-HR', to_jsonb('Duel'::text), 'import'),
  ('admin', 'admin.es_bereich_duell', 'en-GB', to_jsonb('Duel'::text), 'import'),
  ('admin', 'admin.es_h_weiche_niz', 'hr-HR', to_jsonb('Skretnica: broj tvrdnji u igri (90 s, −5 s za netočan odgovor)'::text), 'import'),
  ('admin', 'admin.es_h_weiche_niz', 'en-GB', to_jsonb('Switch: number of statements per game (90 s, −5 s per wrong answer)'::text), 'import'),
  ('admin', 'admin.es_h_duel_teme', 'hr-HR', to_jsonb('Broj tema u duelu – bira ih onaj koji pokreće duel, na početku'::text), 'import'),
  ('admin', 'admin.es_h_duel_teme', 'en-GB', to_jsonb('Topics per duel – chosen by the player who starts it, at the beginning'::text), 'import'),
  ('admin', 'admin.es_h_duel_red_dani', 'hr-HR', to_jsonb('Dana u redu čekanja (dan pokretanja se broji: pokrenut 15. → briše se 16. u 24:00)'::text), 'import'),
  ('admin', 'admin.es_h_duel_red_dani', 'en-GB', to_jsonb('Days in the waiting queue (start day counts: started on the 15th → deleted on the 16th at 24:00)'::text), 'import')
on conflict do nothing;

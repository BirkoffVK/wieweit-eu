-- 16. 12. 2026 (Kresimir): admin › Danas – zaliha po razini (kontinent / Interrail / nacionalno) u tablicama, 50+ igara.
-- admin_vorrat dobiva razinu i kartu igre (poveznica na čarobnjak) te jezik duela iz duel_jezik (duel je po jeziku, ne po igri);
-- 'duell' broji aktivna pitanja jezika duela (prije d.sprache = jezik igre – krivo za varijante). Brojanje jednom po jeziku duela.
begin;

create or replace function public.admin_vorrat()
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (
    with g as (select i.*, coalesce((select d.izvor from public.duel_jezik d where d.jezik = i.jezik), i.jezik) as dj
                 from public.igre i where public.admin_spiel_erlaubt(i.kod)),
         dn as (select x.dj, (select count(*) from public.duell_fragen f
                               where f.aktiv and not coalesce(f.test, false) and public.duell_quelle_jezik(f.zielgruppe) = x.dj) as n
                  from (select distinct dj from g) x)
    select jsonb_build_object(
      'heute', public.game_today(),
      'spiele', coalesce(jsonb_agg(jsonb_build_object(
          'id', g.kod, 'name', g.naziv, 'aktiv', g.aktiv, 'razina', g.razina, 'karta', g.karta, 'duel_jezik', g.dj,
          'plan_bis', (select max(o.game_date) from public.daily_offers o where o.igra = g.kod and o.ruta is not null and o.paket is not null),
          'katalog', jsonb_build_object('pakete_frei', (
              select count(*) from public.pakete p
               where p.jezik = g.jezik
                 and exists (select 1 from jsonb_to_recordset(coalesce(g.quellen, '[]'::jsonb)) q(quelle text, izdanje text) where q.quelle = p.quelle and q.izdanje = p.izdanje)
                 and p.kod > coalesce((select o.paket from public.daily_offers o where o.igra = g.kod and o.paket is not null order by o.game_date desc limit 1), ''))),
          'duell', jsonb_build_array(jsonb_build_object('aktiv', coalesce(dn.n, 0))))
          order by g.reihenfolge, g.nr), '[]'::jsonb))
      from g left join dn on dn.dj = g.dj);
end;
$$;
revoke all on function public.admin_vorrat() from public, anon;
grant execute on function public.admin_vorrat() to authenticated;

insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.vr_igra', 'de-DE', 'admin', to_jsonb('Spiel'::text), 'quelle'),
('admin.vr_igra', 'en-GB', 'admin', to_jsonb('Game'::text), 'import'),
('admin.vr_igra', 'hr-HR', 'admin', to_jsonb('Igra'::text), 'import'),
('admin.vr_plan', 'de-DE', 'admin', to_jsonb('Spielplan'::text), 'quelle'),
('admin.vr_plan', 'en-GB', 'admin', to_jsonb('Schedule'::text), 'import'),
('admin.vr_plan', 'hr-HR', 'admin', to_jsonb('Raspored'::text), 'import'),
('admin.vr_pakete', 'de-DE', 'admin', to_jsonb('Freie Pakete'::text), 'quelle'),
('admin.vr_pakete', 'en-GB', 'admin', to_jsonb('Free packs'::text), 'import'),
('admin.vr_pakete', 'hr-HR', 'admin', to_jsonb('Slobodni paketi'::text), 'import'),
('admin.vr_duel', 'de-DE', 'admin', to_jsonb('Duell'::text), 'quelle'),
('admin.vr_duel', 'en-GB', 'admin', to_jsonb('Duel'::text), 'import'),
('admin.vr_duel', 'hr-HR', 'admin', to_jsonb('Duel'::text), 'import'),
('admin.vr_tipp', 'de-DE', 'admin', to_jsonb('Je aktivem Spiel: Tage im Spielplan, freie Fragenpakete (1 Paket = 1 Tag) und aktive Duellfragen seiner Duellsprache. Rot = unter 14 Tagen. Zeile öffnet den Assistenten des Spiels.'::text), 'quelle'),
('admin.vr_tipp', 'en-GB', 'admin', to_jsonb('Per active game: days in the schedule, free question packs (1 pack = 1 day) and active duel questions of its duel language. Red = under 14 days. A row opens the game''s wizard.'::text), 'import'),
('admin.vr_tipp', 'hr-HR', 'admin', to_jsonb('Po aktivnoj igri: dani u rasporedu, slobodni paketi pitanja (1 paket = 1 dan) i aktivna duel-pitanja njezina jezika duela. Crveno = manje od 14 dana. Redak otvara čarobnjak igre.'::text), 'import'),
('admin.vr_razina_ko', 'de-DE', 'admin', to_jsonb('Kontinent'::text), 'quelle'),
('admin.vr_razina_ko', 'en-GB', 'admin', to_jsonb('Continent'::text), 'import'),
('admin.vr_razina_ko', 'hr-HR', 'admin', to_jsonb('Kontinent'::text), 'import'),
('admin.vr_razina_ir', 'de-DE', 'admin', to_jsonb('Interrail'::text), 'quelle'),
('admin.vr_razina_ir', 'en-GB', 'admin', to_jsonb('Interrail'::text), 'import'),
('admin.vr_razina_ir', 'hr-HR', 'admin', to_jsonb('Interrail'::text), 'import'),
('admin.vr_razina_nac', 'de-DE', 'admin', to_jsonb('National'::text), 'quelle'),
('admin.vr_razina_nac', 'en-GB', 'admin', to_jsonb('National'::text), 'import'),
('admin.vr_razina_nac', 'hr-HR', 'admin', to_jsonb('Nacionalne'::text), 'import'),
('admin.vr_aufgabe', 'de-DE', 'admin', to_jsonb('{razina}: Spielplan unter 30 Tagen – {n} von {von} Spielen'::text), 'quelle'),
('admin.vr_aufgabe', 'en-GB', 'admin', to_jsonb('{razina}: schedule under 30 days – {n} of {von} games'::text), 'import'),
('admin.vr_aufgabe', 'hr-HR', 'admin', to_jsonb('{razina}: raspored kraći od 30 dana – {n} od {von} igara'::text), 'import'),
('admin.vr_aufgabe_info', 'de-DE', 'admin', to_jsonb('am kürzesten: {igra} bis {datum}'::text), 'quelle'),
('admin.vr_aufgabe_info', 'en-GB', 'admin', to_jsonb('shortest: {igra} until {datum}'::text), 'import'),
('admin.vr_aufgabe_info', 'hr-HR', 'admin', to_jsonb('najkraći: {igra} do {datum}'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

commit;

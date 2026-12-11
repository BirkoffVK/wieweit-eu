-- Sprint 81-00 (Kresimir 11. 12. 2026): brisanje cijele igre iz admina (Igre › igra › „Obriši igru“).
-- Briše: vožnje igre (+ odgovori, događaji), duele igre, dane (+ sadržaj i statistika dana, kaskada), objave pitanja (pitanja se mogu ponovno koristiti),
-- dnevnu statistiku igre, igru. Ostaju: karta, mreža, rute, izvori pitanja, izdanja, paketi, tekstovi; Erfolgi i Bahnpunkte igrača („osvojeno ostaje“).
-- Igrači s tom igrom → automatski (profiles.igra = null, kaskada); Freundesligen → igra koju admin izabere. Zakupi partnera se nikad ne brišu → igra sa
-- zakupom se ne može obrisati. Admin poziv ima 8 s – brisanje u obrocima: admin zove dok ne dobije fertig = true.

create or replace function public.admin_igra_loeschen_info(p_igra text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  v_karta text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select karta into v_karta from public.igre where kod = p_igra;
  if v_karta is null then raise exception 'igra:unbekannt' using errcode = 'P0001'; end if;
  return jsonb_build_object(
    'tage', (select count(*) from public.daily_offers where igra = p_igra),
    'fahrten', (select count(*) from public.journeys where igra = p_igra),
    'duelle', (select count(*) from public.duelle where spiel = p_igra),
    'ligen', (select count(*) from public.ligen where basis_spiel = p_igra),
    'spieler', (select count(*) from public.profiles where igra = p_igra),
    'partner', (select count(*) from public.sponsor_buchungen where spiel = p_igra),
    'ziele', coalesce((select jsonb_agg(jsonb_build_object('kod', i.kod, 'naziv', i.naziv) order by (i.karta = v_karta) desc, i.reihenfolge, i.nr)
                         from public.igre i where i.aktiv and i.kod <> p_igra), '[]'::jsonb));
end;
$$;
revoke all on function public.admin_igra_loeschen_info(text) from public, anon;
grant execute on function public.admin_igra_loeschen_info(text) to authenticated;

create or replace function public.admin_igra_loeschen(p_igra text, p_bestaetigung text, p_liga_ziel text default null)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  n int;
  v_info jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.igre where kod = p_igra) then raise exception 'igra:unbekannt' using errcode = 'P0001'; end if;
  if p_bestaetigung is distinct from p_igra then raise exception 'igra:bestaetigung' using errcode = 'P0001'; end if;
  if exists (select 1 from public.sponsor_buchungen where spiel = p_igra) then raise exception 'igra:partner' using errcode = 'P0001'; end if;
  if exists (select 1 from public.ligen where basis_spiel = p_igra)
     and (p_liga_ziel is null or p_liga_ziel = p_igra or not exists (select 1 from public.igre where kod = p_liga_ziel)) then
    raise exception 'igra:liga_ziel' using errcode = 'P0001';
  end if;

  -- 1. vožnje (odgovori, događaji, merkmale – kaskada)
  delete from public.journeys where id in (
    select j.id from public.journeys j
     where j.igra = p_igra or j.daily_offer_id in (select d.id from public.daily_offers d where d.igra = p_igra)
     limit 1000);
  get diagnostics n = row_count;
  if n > 0 then return jsonb_build_object('fertig', false, 'schritt', 'fahrten', 'n', n); end if;

  -- 2. dueli igre (runde – kaskada)
  delete from public.duell_suche where spiel = p_igra;
  delete from public.duelle where id in (select id from public.duelle where spiel = p_igra limit 300);
  get diagnostics n = row_count;
  if n > 0 then return jsonb_build_object('fertig', false, 'schritt', 'duelle', 'n', n); end if;

  -- 3. dani (sadržaj, statistika dana, moderacija dana – kaskada)
  delete from public.daily_offers where id in (select id from public.daily_offers where igra = p_igra limit 20);
  get diagnostics n = row_count;
  if n > 0 then return jsonb_build_object('fertig', false, 'schritt', 'tage', 'n', n); end if;

  -- 4. ostalo i igra
  v_info := jsonb_build_object('ligen', (select count(*) from public.ligen where basis_spiel = p_igra), 'liga_ziel', p_liga_ziel,
                               'spieler', (select count(*) from public.profiles where igra = p_igra));
  update public.ligen set basis_spiel = p_liga_ziel where basis_spiel = p_igra;
  delete from public.duell_wertung where spiel = p_igra;
  delete from public.katalog_objave where spiel = p_igra;
  delete from public.statistik_tag where spiel = p_igra;
  delete from public.statistik_start_tag where spiel = p_igra;
  delete from public.statistik_fahrzeug_tag where spiel = p_igra;
  delete from public.aktiv_tag where spiel = p_igra;
  delete from public.aktiv_erst where spiel = p_igra;
  delete from public.partner_start where spiel = p_igra;
  delete from public.fahrt_favoriten where spiel = p_igra;
  delete from public.igre where kod = p_igra; -- profiles.igra → null (kaskada)
  perform public.admin_protokoll_schreiben('igra_geloescht', null, p_igra, v_info);
  return jsonb_build_object('fertig', true);
end;
$$;
revoke all on function public.admin_igra_loeschen(text, text, text) from public, anon;
grant execute on function public.admin_igra_loeschen(text, text, text) to authenticated;

-- tekstovi admina (de/en/hr)
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.ig_lo_titel', 'de-DE', 'admin', to_jsonb('Spiel löschen'::text), 'quelle'),
('admin.ig_lo_titel', 'en-GB', 'admin', to_jsonb('Delete game'::text), 'import'),
('admin.ig_lo_titel', 'hr-HR', 'admin', to_jsonb('Obriši igru'::text), 'import'),
('admin.ig_lo_h', 'de-DE', 'admin', to_jsonb('Löscht das Spiel mit allen Tagen, Fahrten und Duellen dieses Spiels. Karte, Netz, Routen, Fragenquellen, Ausgaben, Pakete und Texte bleiben – ein neues Spiel ist schnell zusammengestellt. Erfolge und Bahnpunkte der Spieler bleiben; Spieler mit diesem Spiel bekommen „automatisch“ (Spiel nach Gerätesprache).'::text), 'quelle'),
('admin.ig_lo_h', 'en-GB', 'admin', to_jsonb('Deletes the game with all days, rides and duels of this game. Map, network, routes, question sources, editions, packages and texts stay – a new game is quickly put together. Players keep their achievements and rail points; players with this game get “automatic” (game by device language).'::text), 'import'),
('admin.ig_lo_h', 'hr-HR', 'admin', to_jsonb('Briše igru sa svim danima, vožnjama i duelima te igre. Karta, mreža, rute, izvori pitanja, izdanja, paketi i tekstovi ostaju – nova igra se brzo složi. Erfolgi i Bahnpunkte igrača ostaju; igrači s ovom igrom dobivaju „automatski“ (igra po jeziku uređaja).'::text), 'import'),
('admin.ig_lo_stand', 'de-DE', 'admin', to_jsonb('{tage} Tage · {fahrten} Fahrten · {duelle} Duelle · {ligen} Freundesligen · {spieler} Spieler mit diesem Spiel'::text), 'quelle'),
('admin.ig_lo_stand', 'en-GB', 'admin', to_jsonb('{tage} days · {fahrten} rides · {duelle} duels · {ligen} friends leagues · {spieler} players with this game'::text), 'import'),
('admin.ig_lo_stand', 'hr-HR', 'admin', to_jsonb('{tage} dana · {fahrten} vožnji · {duelle} duela · {ligen} Freundesligen · {spieler} igrača s ovom igrom'::text), 'import'),
('admin.ig_lo_ligen_ziel', 'de-DE', 'admin', to_jsonb('Freundesligen wechseln zu'::text), 'quelle'),
('admin.ig_lo_ligen_ziel', 'en-GB', 'admin', to_jsonb('Friends leagues move to'::text), 'import'),
('admin.ig_lo_ligen_ziel', 'hr-HR', 'admin', to_jsonb('Freundesligen prelaze u'::text), 'import'),
('admin.ig_lo_frage', 'de-DE', 'admin', to_jsonb('Spiel {kod} endgültig löschen? Dabei werden {fahrten} Fahrten von Spielern gelöscht. Das lässt sich nicht rückgängig machen. Zur Bestätigung den Code des Spiels eingeben:'::text), 'quelle'),
('admin.ig_lo_frage', 'en-GB', 'admin', to_jsonb('Delete game {kod} permanently? This deletes {fahrten} rides of players. This cannot be undone. Enter the game code to confirm:'::text), 'import'),
('admin.ig_lo_frage', 'hr-HR', 'admin', to_jsonb('Trajno obrisati igru {kod}? Pritom se briše {fahrten} vožnji igrača. To se ne može poništiti. Za potvrdu upiši šifru igre:'::text), 'import'),
('admin.ig_lo_laeuft', 'de-DE', 'admin', to_jsonb('Wird gelöscht … {n} Einträge'::text), 'quelle'),
('admin.ig_lo_laeuft', 'en-GB', 'admin', to_jsonb('Deleting … {n} entries'::text), 'import'),
('admin.ig_lo_laeuft', 'hr-HR', 'admin', to_jsonb('Brisanje u tijeku … {n} zapisa'::text), 'import'),
('admin.ig_lo_ok', 'de-DE', 'admin', to_jsonb('Spiel {kod} gelöscht.'::text), 'quelle'),
('admin.ig_lo_ok', 'en-GB', 'admin', to_jsonb('Game {kod} deleted.'::text), 'import'),
('admin.ig_lo_ok', 'hr-HR', 'admin', to_jsonb('Igra {kod} obrisana.'::text), 'import'),
('admin.ig_lo_fehler_code', 'de-DE', 'admin', to_jsonb('Der eingegebene Code stimmt nicht – nichts gelöscht.'::text), 'quelle'),
('admin.ig_lo_fehler_code', 'en-GB', 'admin', to_jsonb('The code entered does not match – nothing deleted.'::text), 'import'),
('admin.ig_lo_fehler_code', 'hr-HR', 'admin', to_jsonb('Upisana šifra se ne podudara – ništa nije obrisano.'::text), 'import'),
('admin.ig_lo_fehler_partner', 'de-DE', 'admin', to_jsonb('Das Spiel hat Partner-Buchungen. Buchungen werden nie gelöscht, daher kann das Spiel nicht gelöscht werden.'::text), 'quelle'),
('admin.ig_lo_fehler_partner', 'en-GB', 'admin', to_jsonb('The game has partner bookings. Bookings are never deleted, so the game cannot be deleted.'::text), 'import'),
('admin.ig_lo_fehler_partner', 'hr-HR', 'admin', to_jsonb('Igra ima zakupe partnera. Zakupi se nikad ne brišu, pa se igra ne može obrisati.'::text), 'import'),
('admin.ig_lo_fehler_ziel', 'de-DE', 'admin', to_jsonb('Bitte ein Spiel für die Freundesligen wählen.'::text), 'quelle'),
('admin.ig_lo_fehler_ziel', 'en-GB', 'admin', to_jsonb('Please choose a game for the friends leagues.'::text), 'import'),
('admin.ig_lo_fehler_ziel', 'hr-HR', 'admin', to_jsonb('Izaberi igru za Freundesligen.'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

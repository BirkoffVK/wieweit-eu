-- 16. 12. 2026 (Kresimir: „sve aktivne igre možemo obrisati, karte ostaju; obriši i vožnje i statistike“) – priprema za ed_03:
-- sve igre su bile testne (ed_02). Brišu se igre i sve što visi o njima: dani (daily_offers + kaskada: sadržaj dana, statistika
-- odgovora, brojači, kolodvori dana …), vožnje (journeys + kaskada), testni duel igre, paketi, retci statistike / bodova / napretka po igri.
-- NE dira se: karte, kolodvori, veze, rute, zajednicki_plan, pravila moderacije (answer_rules), računi igrača, Erfolgi (global), duel i Skretnica
-- (pitanja), retci 'alle' / 'global'. Nove igre slažu se na ed_03 (čarobnjaci).
-- Redoslijed: journeys, duelle i daily_offers imaju FK prema igre / pakete bez kaskade (NO ACTION) – brišu se prije igara i paketa.
begin;

-- vožnje (kaskada: journey_answers, journey_events, fahrt_merkmale, recalc_jobs)
delete from public.journeys where igra in (select kod from public.igre);

-- duel vezan uz igru (1 testni; kaskada: weiche_*, duell_runden; fahrschein_buchungen.duell → null)
delete from public.duelle where spiel in (select kod from public.igre);

-- dani (kaskada: daily_offer_content, answer_daily_stats, answer_reviews, bahnhof_tag, daily_summary, fahrt_histogramm,
-- fortschritt_tag_fertig, frage_zaehler, frage_zaehler_sprache, wissen_tag_fertig, details_geloescht)
delete from public.daily_offers where igra in (select kod from public.igre);

-- paketi (vezani uz izdanje ed_02; novi se slažu iz ed_03)
delete from public.pakete where true;

-- objave pitanja po igri i danu
delete from public.katalog_objave where spiel in (select kod from public.igre);

-- statistika, bodovi, napredak i aktivnost po igri (retci 'alle' / 'global' ostaju)
delete from public.aktiv_erst             where spiel in (select kod from public.igre);
delete from public.aktiv_tag              where spiel in (select kod from public.igre);
delete from public.fortschritt_stand      where spiel in (select kod from public.igre);
delete from public.partner_start          where spiel in (select kod from public.igre);
delete from public.punkte_buchungen       where spiel in (select kod from public.igre);
delete from public.spieler_wissen         where spiel in (select kod from public.igre);
delete from public.statistik_tag          where spiel in (select kod from public.igre);
delete from public.statistik_start_tag    where spiel in (select kod from public.igre);
delete from public.statistik_fahrzeug_tag where spiel in (select kod from public.igre);
delete from public.fahrt_favoriten        where spiel in (select kod from public.igre);
delete from public.erfolge_erreicht       where spiel in (select kod from public.igre);
delete from public.erfolg_stufen_erreicht where spiel in (select kod from public.igre);
delete from public.duell_wertung          where spiel in (select kod from public.igre);

-- profil: izabrana igra i popis igara (igra složi tri igre iznova – 87-14e)
update public.profiles set igra = null where igra in (select kod from public.igre);
update public.profiles set spiele = null where spiele && (select array_agg(kod) from public.igre);

-- igre (okidač inhalt_verzija_igre isprazni predmemoriju Workera)
delete from public.igre where true;

commit;

-- 16. 12. 2026 (Kresimir): Nova karta › 8. Rute – „Obriši rute bez vožnji“: rute karte koje nijedan dan s vožnjama ne koristi.
-- Stanje za gumb: broj takvih ruta i po igri karte budući dani bez vožnji (oni dobivaju nove trase – admin_raspored_rute_zamijeni –
-- prije brisanja, pa igra nikad ne ostane bez rute dana). Brisanje: admin_rute_nekoristene_brisati (20261216233000).
begin;

create or replace function public.admin_rute_bez_voznji(p_karta text)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'rute', (select count(*) from public.rute r
              where r.karta = p_karta
                and not exists (select 1 from public.daily_offers o join public.journeys j on j.daily_offer_id = o.id where o.ruta = r.kod)),
    'igre', coalesce((select jsonb_agg(jsonb_build_object('igra', x.igra, 'od', x.od, 'dana', x.dana) order by x.igra)
                        from (select o.igra, min(o.game_date) as od, count(*) as dana
                                from public.daily_offers o join public.igre i on i.kod = o.igra
                               where i.karta = p_karta and o.game_date >= public.game_today(o.igra)
                                 and not exists (select 1 from public.journeys j where j.daily_offer_id = o.id)
                               group by o.igra) x), '[]'::jsonb));
end;
$$;
revoke all on function public.admin_rute_bez_voznji(text) from public, anon;
grant execute on function public.admin_rute_bez_voznji(text) to authenticated;

insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($q$admin.rt_bv_titel$q$, 'de-DE', 'admin', to_jsonb($q$Strecken ohne Fahrten$q$::text), 'quelle'),
($q$admin.rt_bv_titel$q$, 'en-GB', 'admin', to_jsonb($q$Routes without journeys$q$::text), 'import'),
($q$admin.rt_bv_titel$q$, 'hr-HR', 'admin', to_jsonb($q$Rute bez vožnji$q$::text), 'import'),
($q$admin.rt_bv_h$q$, 'de-DE', 'admin', to_jsonb($q${rute} Strecken ohne Fahrten. Künftige Tage ohne Fahrten ({dana}) bekommen zuerst neue Strecken über das heutige Netz (Fragen bleiben), danach werden alle Strecken ohne Fahrten gelöscht. Neue Vorräte dann mit „Strecken erzeugen“.$q$::text), 'quelle'),
($q$admin.rt_bv_h$q$, 'en-GB', 'admin', to_jsonb($q${rute} routes without journeys. Future days without journeys ({dana}) first get new routes over the current network (questions stay), then all routes without journeys are deleted. Then build new stock with “Generate routes”.$q$::text), 'import'),
($q$admin.rt_bv_h$q$, 'hr-HR', 'admin', to_jsonb($q${rute} ruta bez vožnji. Budući dani bez vožnji ({dana}) najprije dobivaju nove trase po sadašnjoj mreži (pitanja ostaju), zatim se brišu sve rute bez vožnji. Novu zalihu zatim „Složi rute“.$q$::text), 'import'),
($q$admin.rt_bv_knopf$q$, 'de-DE', 'admin', to_jsonb($q$Strecken ohne Fahrten löschen$q$::text), 'quelle'),
($q$admin.rt_bv_knopf$q$, 'en-GB', 'admin', to_jsonb($q$Delete routes without journeys$q$::text), 'import'),
($q$admin.rt_bv_knopf$q$, 'hr-HR', 'admin', to_jsonb($q$Obriši rute bez vožnji$q$::text), 'import'),
($q$admin.rt_bv_frage$q$, 'de-DE', 'admin', to_jsonb($q${rute} Strecken ohne Fahrten löschen? {dana} künftige Tage bekommen vorher neue Strecken.$q$::text), 'quelle'),
($q$admin.rt_bv_frage$q$, 'en-GB', 'admin', to_jsonb($q$Delete {rute} routes without journeys? {dana} future days get new routes first.$q$::text), 'import'),
($q$admin.rt_bv_frage$q$, 'hr-HR', 'admin', to_jsonb($q$Obrisati {rute} ruta bez vožnji? {dana} budućih dana prije toga dobiva nove trase.$q$::text), 'import'),
($q$admin.rt_bv_laeuft$q$, 'de-DE', 'admin', to_jsonb($q${igra}: neue Strecken {n} / {von} Tage …$q$::text), 'quelle'),
($q$admin.rt_bv_laeuft$q$, 'en-GB', 'admin', to_jsonb($q${igra}: new routes {n} / {von} days …$q$::text), 'import'),
($q$admin.rt_bv_laeuft$q$, 'hr-HR', 'admin', to_jsonb($q${igra}: nove trase {n} / {von} dana …$q$::text), 'import'),
($q$admin.rt_bv_ok$q$, 'de-DE', 'admin', to_jsonb($q${dana} Tage mit neuen Strecken, {weg} Strecken gelöscht.$q$::text), 'quelle'),
($q$admin.rt_bv_ok$q$, 'en-GB', 'admin', to_jsonb($q${dana} days with new routes, {weg} routes deleted.$q$::text), 'import'),
($q$admin.rt_bv_ok$q$, 'hr-HR', 'admin', to_jsonb($q${dana} dana s novim trasama, {weg} ruta obrisano.$q$::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

commit;

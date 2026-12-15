-- 13. 12. 2026 (Kresimir: „to brisanje starih paketa moraš dodati u čarobnjaku za ovaj slučaj“): Pokretanje igre › 7 Pakete.
-- Paket je neispravan kad neko njegovo pitanje više ne daje tekst na jeziku igre (pitanje obrisano iz izvora ili bez teksta) –
-- raspored_tag tada staje („paket …: 7 pitanja s tekstom umjesto 8“). Isti uvjet kao tag_fragen_bauen (katalog_fragen + katalog_fragen_text).
-- Paketi koje koristi neki dan ili vožnja ostaju (FK daily_offers / journeys); brišu se samo neiskorišteni.

create or replace function public.admin_pakete_neispravni(p_igra text)
returns jsonb
language plpgsql
stable
security definer
set search_path to ''
as $function$
declare
  v_i public.igre;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into v_i from public.igre where kod = p_igra;
  if not found then raise exception 'igra:nicht_gefunden'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object('kod', x.kod, 'fehlt', x.fehlt, 'tage', x.tage) order by x.kod)
      from (select p.kod,
                   (select count(*) from unnest(p.fragen) k(kat_id)
                     where not exists (select 1 from public.katalog_fragen f
                                         join public.katalog_fragen_text ft on ft.edition = f.edition and ft.zielgruppe = f.zielgruppe
                                                                         and ft.code = f.code and ft.sprache = v_i.jezik
                                        where f.kat_id = k.kat_id)) as fehlt,
                   (select count(*) from public.daily_offers o where o.paket = p.kod)
                   + (select count(*) from public.journeys j where j.paket = p.kod) as tage
              from public.pakete p
             where p.jezik = v_i.jezik
               and exists (select 1 from jsonb_array_elements(coalesce(v_i.quellen, '[]'::jsonb)) q
                            where q ->> 'quelle' = p.quelle and q ->> 'izdanje' = p.izdanje)) x
     where x.fehlt > 0), '[]'::jsonb);
end;
$function$;
grant execute on function public.admin_pakete_neispravni(text) to authenticated;

create or replace function public.admin_pakete_neispravni_loeschen(p_igra text)
returns integer
language plpgsql
security definer
set search_path to ''
as $function$
declare
  v_kodovi text[];
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select array_agg(e ->> 'kod') into v_kodovi
    from jsonb_array_elements(public.admin_pakete_neispravni(p_igra)) e
   where (e ->> 'tage')::int = 0;
  if coalesce(cardinality(v_kodovi), 0) = 0 then return 0; end if;
  delete from public.pakete where kod = any (v_kodovi);
  perform public.admin_protokoll_schreiben('pakete_geloescht', null, p_igra, jsonb_build_object('pakete', to_jsonb(v_kodovi)));
  return cardinality(v_kodovi);
end;
$function$;
grant execute on function public.admin_pakete_neispravni_loeschen(text) to authenticated;

insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.start_pk_neisp', 'de-DE', 'admin', to_jsonb('⚠️ {n} Pakete enthalten Fragen, die es nicht mehr gibt oder die keinen Text auf {jezik} haben – mit ihnen bricht der Spielplan ab.'::text), 'quelle'),
('admin.start_pk_neisp', 'en-GB', 'admin', to_jsonb('⚠️ {n} packages contain questions that no longer exist or have no text in {jezik} – the schedule stops at them.'::text), 'import'),
('admin.start_pk_neisp', 'hr-HR', 'admin', to_jsonb('⚠️ {n} paketa sadrži pitanja kojih više nema ili nemaju tekst na {jezik} – raspored na njima staje.'::text), 'import'),
('admin.start_pk_neisp_frei', 'de-DE', 'admin', to_jsonb('{n} davon nutzt kein Tag – löschen, danach schlägt der Assistent neue Pakete vor.'::text), 'quelle'),
('admin.start_pk_neisp_frei', 'en-GB', 'admin', to_jsonb('{n} of them are not used by any day – delete them; the wizard then suggests new packages.'::text), 'import'),
('admin.start_pk_neisp_frei', 'hr-HR', 'admin', to_jsonb('{n} od njih ne koristi nijedan dan – obriši ih, čarobnjak zatim predlaže nove pakete.'::text), 'import'),
('admin.start_pk_neisp_tage', 'de-DE', 'admin', to_jsonb('{n} werden von Tagen oder Fahrten genutzt und bleiben: {liste}'::text), 'quelle'),
('admin.start_pk_neisp_tage', 'en-GB', 'admin', to_jsonb('{n} are used by days or rides and stay: {liste}'::text), 'import'),
('admin.start_pk_neisp_tage', 'hr-HR', 'admin', to_jsonb('{n} koriste dani ili vožnje i ostaju: {liste}'::text), 'import'),
('admin.start_pk_loeschen', 'de-DE', 'admin', to_jsonb('Fehlerhafte Pakete löschen ({n})'::text), 'quelle'),
('admin.start_pk_loeschen', 'en-GB', 'admin', to_jsonb('Delete faulty packages ({n})'::text), 'import'),
('admin.start_pk_loeschen', 'hr-HR', 'admin', to_jsonb('Obriši neispravne pakete ({n})'::text), 'import'),
('admin.start_pk_frage', 'de-DE', 'admin', to_jsonb('{n} Pakete endgültig löschen? Kein Tag und keine Fahrt nutzt sie: {liste}'::text), 'quelle'),
('admin.start_pk_frage', 'en-GB', 'admin', to_jsonb('Delete {n} packages permanently? No day and no ride uses them: {liste}'::text), 'import'),
('admin.start_pk_frage', 'hr-HR', 'admin', to_jsonb('Trajno obrisati {n} paketa? Ne koristi ih nijedan dan ni vožnja: {liste}'::text), 'import'),
('admin.start_pk_geloescht', 'de-DE', 'admin', to_jsonb('{n} fehlerhafte Pakete gelöscht.'::text), 'quelle'),
('admin.start_pk_geloescht', 'en-GB', 'admin', to_jsonb('{n} faulty packages deleted.'::text), 'import'),
('admin.start_pk_geloescht', 'hr-HR', 'admin', to_jsonb('Obrisano neispravnih paketa: {n}.'::text), 'import'),
('admin.start_f_pakete', 'de-DE', 'admin', to_jsonb('Fehlerhafte Pakete zuerst in Schritt 7 löschen.'::text), 'quelle'),
('admin.start_f_pakete', 'en-GB', 'admin', to_jsonb('Delete the faulty packages in step 7 first.'::text), 'import'),
('admin.start_f_pakete', 'hr-HR', 'admin', to_jsonb('Najprije u koraku 7 obriši neispravne pakete.'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

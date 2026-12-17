-- Sprint 96-12 (Kresimir 17. 12. 2026): admin › Karte › Regije statistike – spoj „kolodvor IR karte → službena regija“ (96-10) bez SQL-a.
-- Pregled po karti, promjena regije kolodvora, nova regija (Wikidata QID + nazivi), automatska dopuna kolodvora bez regije
-- (regija većine kolodvora iste jedinice – na toj karti, inače na drugim IR kartama).
begin;

create or replace function public.admin_statistik_regije(p_karta text, p_jezik text default 'hr')
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare v_karta text := upper(p_karta);
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'regije', coalesce((select jsonb_agg(jsonb_build_object('qid', g.qid, 'naziv',
                 coalesce(g.nazivi ->> p_jezik, g.nazivi ->> 'en', (select x.value from jsonb_each_text(g.nazivi) x order by x.key limit 1), g.qid),
                 'n', (select count(*) from public.statistik_regije_orte r where r.karta = v_karta and r.regija = g.qid)) order by g.qid)
               from public.statistik_regije g
              where g.qid in (select r.regija from public.statistik_regije_orte r where r.karta = v_karta)
                 or g.qid in (select r2.regija from public.statistik_regije_orte r2 join public.netz_orte o2 on o2.karta = r2.karta and o2.id = r2.ort
                               where left(o2.land, 2) in (select distinct left(o.land, 2) from public.netz_orte o where o.karta = v_karta and o.land is not null))
                 or not exists (select 1 from public.statistik_regije_orte r3 where r3.regija = g.qid)), -- nova regija (još bez kolodvora)
               '[]'::jsonb),
    'orte', coalesce((select jsonb_agg(jsonb_build_object('ort', o.id, 'name', o.name, 'land', o.land, 'regija', r.regija) order by o.land, o.name)
               from public.netz_orte o left join public.statistik_regije_orte r on r.karta = o.karta and r.ort = o.id
              where o.karta = v_karta and o.aktiv), '[]'::jsonb));
end;
$$;

create or replace function public.admin_statistik_regija_setzen(p_karta text, p_ort text, p_qid text)
returns void
language plpgsql security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if nullif(p_qid, '') is null then
    delete from public.statistik_regije_orte where karta = upper(p_karta) and ort = p_ort;
  else
    insert into public.statistik_regije_orte (karta, ort, regija) values (upper(p_karta), p_ort, p_qid)
    on conflict (karta, ort) do update set regija = excluded.regija;
  end if;
  perform public.admin_protokoll_schreiben('statistik_regija', null, upper(p_karta), jsonb_build_object('ort', p_ort, 'regija', p_qid));
end;
$$;

create or replace function public.admin_statistik_regija_neu(p_qid text, p_nazivi jsonb)
returns void
language plpgsql security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_qid !~ '^Q[0-9]+$' then raise exception 'admin:qid_ungueltig'; end if;
  insert into public.statistik_regije (qid, nazivi) values (p_qid, coalesce(p_nazivi, '{}'::jsonb))
  on conflict (qid) do update set nazivi = excluded.nazivi;
end;
$$;

-- kolodvori IR karata bez regije: regija većine kolodvora iste jedinice (land) na istoj karti, inače na svim IR kartama
create or replace function public.statistik_regije_dopuni(p_karta text default null)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare v_n int; v_bez int;
begin
  insert into public.statistik_regije_orte (karta, ort, regija)
  select o.karta, o.id,
         coalesce((select r.regija from public.statistik_regije_orte r join public.netz_orte x on x.karta = r.karta and x.id = r.ort
                    where r.karta = o.karta and x.land = o.land group by r.regija order by count(*) desc, r.regija limit 1),
                  (select r.regija from public.statistik_regije_orte r join public.netz_orte x on x.karta = r.karta and x.id = r.ort
                    where x.land = o.land group by r.regija order by count(*) desc, r.regija limit 1))
    from public.netz_orte o
   where o.aktiv and o.karta like 'IR-%' and (p_karta is null or o.karta = upper(p_karta)) and o.land is not null
     and not exists (select 1 from public.statistik_regije_orte r where r.karta = o.karta and r.ort = o.id)
     and exists (select 1 from public.statistik_regije_orte r join public.netz_orte x on x.karta = r.karta and x.id = r.ort where x.land = o.land)
  on conflict do nothing;
  get diagnostics v_n = row_count;
  select count(*) into v_bez from public.netz_orte o
   where o.aktiv and o.karta like 'IR-%' and (p_karta is null or o.karta = upper(p_karta))
     and not exists (select 1 from public.statistik_regije_orte r where r.karta = o.karta and r.ort = o.id);
  return jsonb_build_object('dodano', v_n, 'bez', v_bez);
end;
$$;
revoke all on function public.statistik_regije_dopuni(text) from public, anon, authenticated;

create or replace function public.admin_statistik_regije_dopuni(p_karta text default null)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare v jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  v := public.statistik_regije_dopuni(p_karta);
  perform public.admin_protokoll_schreiben('statistik_regije_dopuni', null, coalesce(upper(p_karta), 'IR'), v);
  return v;
end;
$$;

revoke all on function public.admin_statistik_regije(text, text), public.admin_statistik_regija_setzen(text, text, text),
                       public.admin_statistik_regija_neu(text, jsonb), public.admin_statistik_regije_dopuni(text) from public, anon;
grant execute on function public.admin_statistik_regije(text, text), public.admin_statistik_regija_setzen(text, text, text),
                          public.admin_statistik_regija_neu(text, jsonb), public.admin_statistik_regije_dopuni(text) to authenticated;

-- tekstovi admina
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($q$admin.sr_tab$q$, 'de-DE', 'admin', to_jsonb($q$Statistik-Regionen$q$::text), 'quelle'),
($q$admin.sr_tab$q$, 'en-GB', 'admin', to_jsonb($q$Statistics regions$q$::text), 'import'),
($q$admin.sr_tab$q$, 'hr-HR', 'admin', to_jsonb($q$Regije statistike$q$::text), 'import'),
($q$admin.sr_hinweis$q$, 'de-DE', 'admin', to_jsonb($q$Interrail-Karten: Jeder Bahnhof gehört zu einer amtlichen Region (NUTS oder nationale Statistikregion). Danach zählt die Statistik „erobert nach Gebieten“. Neue Bahnhöfe ohne Region bekommt „Automatisch ergänzen“ (Region der meisten Bahnhöfe derselben Einheit).$q$::text), 'quelle'),
($q$admin.sr_hinweis$q$, 'en-GB', 'admin', to_jsonb($q$Interrail maps: every station belongs to an official region (NUTS or national statistical region). The statistics “conquered by area” count by it. New stations without a region are filled by “Fill in automatically” (region of most stations of the same unit).$q$::text), 'import'),
($q$admin.sr_hinweis$q$, 'hr-HR', 'admin', to_jsonb($q$Interrail karte: svaki kolodvor pripada službenoj regiji (NUTS ili nacionalna statistička regija). Po njoj se broji statistika „osvojeno po područjima“. Nove kolodvore bez regije popunjava „Dopuni automatski“ (regija većine kolodvora iste jedinice).$q$::text), 'import'),
($q$admin.sr_karta$q$, 'de-DE', 'admin', to_jsonb($q$Karte$q$::text), 'quelle'),
($q$admin.sr_karta$q$, 'en-GB', 'admin', to_jsonb($q$Map$q$::text), 'import'),
($q$admin.sr_karta$q$, 'hr-HR', 'admin', to_jsonb($q$Karta$q$::text), 'import'),
($q$admin.sr_regije_n$q$, 'de-DE', 'admin', to_jsonb($q${n} Gebiete$q$::text), 'quelle'),
($q$admin.sr_regije_n$q$, 'en-GB', 'admin', to_jsonb($q${n} areas$q$::text), 'import'),
($q$admin.sr_regije_n$q$, 'hr-HR', 'admin', to_jsonb($q${n} područja$q$::text), 'import'),
($q$admin.sr_bez_n$q$, 'de-DE', 'admin', to_jsonb($q${n} Bahnhöfe ohne Region$q$::text), 'quelle'),
($q$admin.sr_bez_n$q$, 'en-GB', 'admin', to_jsonb($q${n} stations without a region$q$::text), 'import'),
($q$admin.sr_bez_n$q$, 'hr-HR', 'admin', to_jsonb($q${n} kolodvora bez regije$q$::text), 'import'),
($q$admin.sr_dopuni$q$, 'de-DE', 'admin', to_jsonb($q$Automatisch ergänzen$q$::text), 'quelle'),
($q$admin.sr_dopuni$q$, 'en-GB', 'admin', to_jsonb($q$Fill in automatically$q$::text), 'import'),
($q$admin.sr_dopuni$q$, 'hr-HR', 'admin', to_jsonb($q$Dopuni automatski$q$::text), 'import'),
($q$admin.sr_dopuni_ok$q$, 'de-DE', 'admin', to_jsonb($q${dodano} Bahnhöfe ergänzt, {bez} noch ohne Region.$q$::text), 'quelle'),
($q$admin.sr_dopuni_ok$q$, 'en-GB', 'admin', to_jsonb($q${dodano} stations filled in, {bez} still without a region.$q$::text), 'import'),
($q$admin.sr_dopuni_ok$q$, 'hr-HR', 'admin', to_jsonb($q${dodano} kolodvora dopunjeno, {bez} još bez regije.$q$::text), 'import'),
($q$admin.sr_samo_bez$q$, 'de-DE', 'admin', to_jsonb($q$Nur ohne Region$q$::text), 'quelle'),
($q$admin.sr_samo_bez$q$, 'en-GB', 'admin', to_jsonb($q$Only without a region$q$::text), 'import'),
($q$admin.sr_samo_bez$q$, 'hr-HR', 'admin', to_jsonb($q$Samo bez regije$q$::text), 'import'),
($q$admin.sr_trazi$q$, 'de-DE', 'admin', to_jsonb($q$Bahnhof suchen$q$::text), 'quelle'),
($q$admin.sr_trazi$q$, 'en-GB', 'admin', to_jsonb($q$Search station$q$::text), 'import'),
($q$admin.sr_trazi$q$, 'hr-HR', 'admin', to_jsonb($q$Traži kolodvor$q$::text), 'import'),
($q$admin.sr_kolodvor$q$, 'de-DE', 'admin', to_jsonb($q$Bahnhof$q$::text), 'quelle'),
($q$admin.sr_kolodvor$q$, 'en-GB', 'admin', to_jsonb($q$Station$q$::text), 'import'),
($q$admin.sr_kolodvor$q$, 'hr-HR', 'admin', to_jsonb($q$Kolodvor$q$::text), 'import'),
($q$admin.sr_jedinica$q$, 'de-DE', 'admin', to_jsonb($q$Einheit$q$::text), 'quelle'),
($q$admin.sr_jedinica$q$, 'en-GB', 'admin', to_jsonb($q$Unit$q$::text), 'import'),
($q$admin.sr_jedinica$q$, 'hr-HR', 'admin', to_jsonb($q$Jedinica$q$::text), 'import'),
($q$admin.sr_regija$q$, 'de-DE', 'admin', to_jsonb($q$Region$q$::text), 'quelle'),
($q$admin.sr_regija$q$, 'en-GB', 'admin', to_jsonb($q$Region$q$::text), 'import'),
($q$admin.sr_regija$q$, 'hr-HR', 'admin', to_jsonb($q$Regija$q$::text), 'import'),
($q$admin.sr_bez_regije$q$, 'de-DE', 'admin', to_jsonb($q$– ohne Region –$q$::text), 'quelle'),
($q$admin.sr_bez_regije$q$, 'en-GB', 'admin', to_jsonb($q$– no region –$q$::text), 'import'),
($q$admin.sr_bez_regije$q$, 'hr-HR', 'admin', to_jsonb($q$– bez regije –$q$::text), 'import'),
($q$admin.sr_nova$q$, 'de-DE', 'admin', to_jsonb($q$Neue Region (Wikidata-QID)$q$::text), 'quelle'),
($q$admin.sr_nova$q$, 'en-GB', 'admin', to_jsonb($q$New region (Wikidata QID)$q$::text), 'import'),
($q$admin.sr_nova$q$, 'hr-HR', 'admin', to_jsonb($q$Nova regija (Wikidata QID)$q$::text), 'import'),
($q$admin.sr_nova_knopf$q$, 'de-DE', 'admin', to_jsonb($q$Hinzufügen$q$::text), 'quelle'),
($q$admin.sr_nova_knopf$q$, 'en-GB', 'admin', to_jsonb($q$Add$q$::text), 'import'),
($q$admin.sr_nova_knopf$q$, 'hr-HR', 'admin', to_jsonb($q$Dodaj$q$::text), 'import'),
($q$admin.sr_nova_ok$q$, 'de-DE', 'admin', to_jsonb($q$Region {naziv} hinzugefügt – jetzt im Auswahlfeld der Bahnhöfe.$q$::text), 'quelle'),
($q$admin.sr_nova_ok$q$, 'en-GB', 'admin', to_jsonb($q$Region {naziv} added – now in the stations' selection.$q$::text), 'import'),
($q$admin.sr_nova_ok$q$, 'hr-HR', 'admin', to_jsonb($q$Regija {naziv} dodana – sada je u izboru kod kolodvora.$q$::text), 'import'),
($q$admin.sr_nova_nema$q$, 'de-DE', 'admin', to_jsonb($q$Diesen Eintrag gibt es auf Wikidata nicht.$q$::text), 'quelle'),
($q$admin.sr_nova_nema$q$, 'en-GB', 'admin', to_jsonb($q$This item does not exist on Wikidata.$q$::text), 'import'),
($q$admin.sr_nova_nema$q$, 'hr-HR', 'admin', to_jsonb($q$Ta stavka ne postoji na Wikidati.$q$::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

commit;

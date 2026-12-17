-- 16. 12. 2026 (Kresimir): čarobnjak lige › Strecken – „Buduće trase iznova“. Nakon promjene mreže (KO-EU: dodane zemlje) trase budućih
-- dana bez vožnji slažu se iznova novim rutama (generator Edge `rute` po sadašnjoj mreži); paket dana ostaje isti. Dani s vožnjama se ne diraju
-- (raspored_tag → 'gesperrt'). Na kraju se brišu stare rute karte koje više nijedan dan ne koristi (zaliha nastala na staroj mreži).
begin;

-- koliko dana od danas (vrijeme igre) nema nijednu vožnju
create or replace function public.admin_raspored_bez_voznji(p_igra text)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare v_od date;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  v_od := public.game_today(p_igra);
  return (select jsonb_build_object('od', min(o.game_date), 'do', max(o.game_date), 'dana', count(*))
            from public.daily_offers o
           where o.igra = p_igra and o.game_date >= v_od
             and not exists (select 1 from public.journeys j where j.daily_offer_id = o.id));
end;
$$;
revoke all on function public.admin_raspored_bez_voznji(text) from public, anon;
grant execute on function public.admin_raspored_bez_voznji(text) to authenticated;

-- jedan obrok: sljedećih cardinality(p_rute) dana bez vožnji od p_od dobiva nove rute (redom); paket ostaje. Vraća zadnji obrađeni datum.
create or replace function public.admin_raspored_rute_zamijeni(p_igra text, p_od date, p_rute text[])
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v_d record;
  v_i int := 0;
  v_st text;
  v_zadnji date;
  v_erg jsonb := '{}'::jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  for v_d in
    select o.game_date, o.paket from public.daily_offers o
     where o.igra = p_igra and o.game_date >= greatest(p_od, public.game_today(p_igra))
       and not exists (select 1 from public.journeys j where j.daily_offer_id = o.id)
     order by o.game_date
     limit coalesce(cardinality(p_rute), 0)
  loop
    v_i := v_i + 1;
    v_st := public.raspored_tag(p_igra, v_d.game_date, p_rute[v_i], v_d.paket, true);
    v_erg := jsonb_set(v_erg, array[v_st], to_jsonb(coalesce((v_erg ->> v_st)::int, 0) + 1));
    v_zadnji := v_d.game_date;
  end loop;
  perform public.admin_protokoll_schreiben('raspored_rute_iznova', null, p_igra, jsonb_build_object('od', p_od, 'do', v_zadnji) || v_erg);
  return jsonb_build_object('do', v_zadnji, 'dana', v_i, 'status', v_erg);
end;
$$;
revoke all on function public.admin_raspored_rute_zamijeni(text, date, text[]) from public, anon;
grant execute on function public.admin_raspored_rute_zamijeni(text, date, text[]) to authenticated;

-- stare rute karte koje nijedan dan više ne koristi (nove rute p_zadrzi ostaju u zalihi)
create or replace function public.admin_rute_nekoristene_brisati(p_karta text, p_zadrzi text[] default '{}')
returns int
language plpgsql security definer set search_path = '' as $$
declare v_n int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  delete from public.rute r
   where r.karta = p_karta and not (r.kod = any (coalesce(p_zadrzi, '{}')))
     and not exists (select 1 from public.daily_offers o where o.ruta = r.kod);
  get diagnostics v_n = row_count;
  perform public.admin_protokoll_schreiben('rute_nekoristene', null, p_karta, jsonb_build_object('obrisano', v_n));
  return v_n;
end;
$$;
revoke all on function public.admin_rute_nekoristene_brisati(text, text[]) from public, anon;
grant execute on function public.admin_rute_nekoristene_brisati(text, text[]) to authenticated;

insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
($q$admin.lg_rt_iznova$q$, 'de-DE', 'admin', to_jsonb($q$Künftige Strecken neu$q$::text), 'quelle'),
($q$admin.lg_rt_iznova$q$, 'en-GB', 'admin', to_jsonb($q$Rebuild future routes$q$::text), 'import'),
($q$admin.lg_rt_iznova$q$, 'hr-HR', 'admin', to_jsonb($q$Buduće trase iznova$q$::text), 'import'),
($q$admin.lg_rt_iznova_h$q$, 'de-DE', 'admin', to_jsonb($q$Nach einer Änderung des Netzes (z. B. neue Länder): {n} Tage ab {od} ohne Fahrten bekommen neue Strecken über das heutige Netz; die Fragen bleiben. Tage mit Fahrten bleiben unverändert, nicht genutzte alte Strecken werden gelöscht.$q$::text), 'quelle'),
($q$admin.lg_rt_iznova_h$q$, 'en-GB', 'admin', to_jsonb($q$After a network change (e.g. new countries): {n} days from {od} without journeys get new routes over the current network; the questions stay. Days with journeys stay unchanged, unused old routes are deleted.$q$::text), 'import'),
($q$admin.lg_rt_iznova_h$q$, 'hr-HR', 'admin', to_jsonb($q$Nakon promjene mreže (npr. nove zemlje): {n} dana od {od} bez vožnji dobiva nove trase po sadašnjoj mreži; pitanja ostaju. Dani s vožnjama se ne mijenjaju, a stare neiskorištene rute se brišu.$q$::text), 'import'),
($q$admin.lg_rt_iznova_nema$q$, 'de-DE', 'admin', to_jsonb($q$Keine künftigen Tage ohne Fahrten.$q$::text), 'quelle'),
($q$admin.lg_rt_iznova_nema$q$, 'en-GB', 'admin', to_jsonb($q$No future days without journeys.$q$::text), 'import'),
($q$admin.lg_rt_iznova_nema$q$, 'hr-HR', 'admin', to_jsonb($q$Nema budućih dana bez vožnji.$q$::text), 'import'),
($q$admin.lg_rt_iznova_frage$q$, 'de-DE', 'admin', to_jsonb($q${n} Tage ab {od} bekommen neue Strecken. Fortfahren?$q$::text), 'quelle'),
($q$admin.lg_rt_iznova_frage$q$, 'en-GB', 'admin', to_jsonb($q${n} days from {od} get new routes. Continue?$q$::text), 'import'),
($q$admin.lg_rt_iznova_frage$q$, 'hr-HR', 'admin', to_jsonb($q${n} dana od {od} dobiva nove trase. Nastaviti?$q$::text), 'import'),
($q$admin.lg_rt_iznova_laeuft$q$, 'de-DE', 'admin', to_jsonb($q$Neue Strecken: {n} / {von} Tage …$q$::text), 'quelle'),
($q$admin.lg_rt_iznova_laeuft$q$, 'en-GB', 'admin', to_jsonb($q$New routes: {n} / {von} days …$q$::text), 'import'),
($q$admin.lg_rt_iznova_laeuft$q$, 'hr-HR', 'admin', to_jsonb($q$Nove trase: {n} / {von} dana …$q$::text), 'import'),
($q$admin.lg_rt_iznova_ok$q$, 'de-DE', 'admin', to_jsonb($q${n} Tage mit neuen Strecken, {weg} alte Strecken gelöscht.$q$::text), 'quelle'),
($q$admin.lg_rt_iznova_ok$q$, 'en-GB', 'admin', to_jsonb($q${n} days with new routes, {weg} old routes deleted.$q$::text), 'import'),
($q$admin.lg_rt_iznova_ok$q$, 'hr-HR', 'admin', to_jsonb($q${n} dana s novim trasama, {weg} starih ruta obrisano.$q$::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

commit;

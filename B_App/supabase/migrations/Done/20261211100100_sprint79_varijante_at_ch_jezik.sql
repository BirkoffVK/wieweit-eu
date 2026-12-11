-- Sprint 79 (Kresimir 11. 12. 2026: igra IG005 na karti AT – Pokretanje ne nudi izvor pitanja): izvori de-AT i de-CH imali su jezik 'de'
-- (zielgruppen.sprache i tekstovi), a igra na karti AT/CH ima jezik 'at'/'ch' (jezici, duell_quelle_jezik, pakete_erzeugen_jezik traže tekst
-- na jeziku igre). Ispravak u smjeru postojećeg pravila (de-AT → at, de-CH → ch): jezik izvora + tekstovi Vožnje kopirani de → at / ch
-- (redci 'de' ostaju). Duel nije pogođen (bira se po izvoru, tekst po duell_fragen.sprache); brojač duela u spremnosti igre sada po izvoru.
update public.zielgruppen set sprache = 'at' where id = 'de-AT';
update public.zielgruppen set sprache = 'ch' where id = 'de-CH';

insert into public.katalog_fragen_text (edition, zielgruppe, code, sprache, frage, grenzen, frage_quelle, version, qa, geaendert)
select t.edition, t.zielgruppe, t.code, case t.zielgruppe when 'de-AT' then 'at' else 'ch' end, t.frage, t.grenzen, t.frage_quelle, t.version, t.qa, now()
  from public.katalog_fragen_text t
 where t.zielgruppe in ('de-AT', 'de-CH') and t.sprache = 'de'
on conflict do nothing;

insert into public.katalog_antworten_text (edition, zielgruppe, code, sprache, name, aliase, artikel, pv_monat, pv_quelle, pv_hinweis, pv_zeitraum, pv_excel, version, qa, geaendert)
select t.edition, t.zielgruppe, t.code, case t.zielgruppe when 'de-AT' then 'at' else 'ch' end, t.name, t.aliase, t.artikel, t.pv_monat, t.pv_quelle, t.pv_hinweis, t.pv_zeitraum, t.pv_excel, t.version, t.qa, now()
  from public.katalog_antworten_text t
 where t.zielgruppe in ('de-AT', 'de-CH') and t.sprache = 'de'
on conflict do nothing;

CREATE OR REPLACE FUNCTION public.admin_igra_spremnost(p_igra text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  i public.igre;
  v_karta jsonb; v_heute date; v_bis date; v_pakete int; v_runden int; v_rute int; v_duel int; v_ui text; v_menue boolean;
  v_izvori jsonb; v_moguci jsonb; v_kol int; v_naz int; v_tek int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into i from public.igre where kod = p_igra;
  if i.kod is null then raise exception 'admin:igra_fehlt' using errcode = 'P0001'; end if;
  v_karta := public.admin_karta_spremnost(i.karta);
  v_kol := (v_karta -> 'mreza' ->> 'kolodvori')::int;
  v_naz := coalesce((v_karta -> 'jezici' -> i.jezik ->> 'nazivi')::int, 0);
  v_tek := coalesce((v_karta -> 'jezici' -> i.jezik ->> 'tekstovi')::int, 0);

  -- izvori igre: status izdanja i broj (odobrenih) pitanja
  v_izvori := (select coalesce(jsonb_agg(jsonb_build_object('quelle', q.quelle, 'izdanje', q.izdanje,
                  'status', coalesce((select s.status from public.katalog_izdanje_status s where s.edition = q.izdanje and s.zielgruppe = q.quelle), 'u_pripremi'),
                  'pitanja', (select count(*) from public.katalog_fragen f where f.zielgruppe = q.quelle and f.edition = q.izdanje and f.aktiv),
                  'odobreno', (select count(*) from public.katalog_fragen f where f.zielgruppe = q.quelle and f.edition = q.izdanje and f.aktiv and f.freigabe))), '[]'::jsonb)
                 from jsonb_to_recordset(coalesce(i.quellen, '[]'::jsonb)) q(quelle text, izdanje text));
  -- izvori koji odgovaraju jeziku igre (gotova izdanja) – izbor u čarobnjaku
  v_moguci := (select coalesce(jsonb_agg(jsonb_build_object('quelle', s.zielgruppe, 'izdanje', s.edition,
                  'pitanja', (select count(*) from public.katalog_fragen f where f.zielgruppe = s.zielgruppe and f.edition = s.edition and f.aktiv and f.freigabe))
                  order by s.zielgruppe, s.edition), '[]'::jsonb)
                 from public.katalog_izdanje_status s where s.status = 'fertig' and public.duell_quelle_jezik(s.zielgruppe) = i.jezik);

  select count(*) into v_duel from public.duell_fragen where aktiv and not coalesce(test, false) and public.duell_quelle_jezik(zielgruppe) = i.jezik;
  select count(*) into v_rute from public.rute where karta = i.karta;
  select count(*), count(distinct (quelle, izdanje, runde)) into v_pakete, v_runden
    from public.pakete p where p.jezik = i.jezik
     and exists (select 1 from jsonb_to_recordset(coalesce(i.quellen, '[]'::jsonb)) q(quelle text, izdanje text) where q.quelle = p.quelle and q.izdanje = p.izdanje);
  v_heute := public.game_today(i.kod);
  select max(game_date) into v_bis from public.daily_offers where igra = i.kod and ruta is not null and paket is not null;
  select j.ui_sprache into v_ui from public.jezici j where j.kod = i.jezik;
  select u.im_menue into v_menue from public.ui_sprachen u where u.code = v_ui;

  return jsonb_build_object(
    'igra', i.kod, 'karta', i.karta, 'jezik', i.jezik, 'naziv', i.naziv, 'aktiv', i.aktiv, 'heute', v_heute,
    'karta_stanje', jsonb_build_object(
      'stanje', case when not (v_karta->>'aktiv')::boolean or v_karta->'mreza'->>'stanje' <> 'gotovo' or v_karta->'objava'->>'stanje' = 'nedostaje' then 'nedostaje'
                     when v_tek < v_kol then 'nedostaje'
                     when v_karta->'objava'->>'stanje' = 'ceka' then 'ceka' else 'gotovo' end,
      'aktiv', (v_karta->>'aktiv')::boolean, 'objava', v_karta->'objava'->>'stanje', 'kolodvori', v_kol, 'nazivi', v_naz, 'tekstovi', v_tek,
      'trasa', v_karta->'trasa'->>'stanje'),
    'izvori', jsonb_build_object('stanje', case when jsonb_array_length(v_izvori) > 0 and not exists (select 1 from jsonb_array_elements(v_izvori) e where e->>'status' <> 'fertig') then 'gotovo' else 'nedostaje' end,
                                 'popis', v_izvori, 'moguci', v_moguci),
    'duel', jsonb_build_object('stanje', case when v_duel >= 100 then 'gotovo' else 'nedostaje' end, 'pitanja', v_duel),
    'pravila', jsonb_build_object('stanje', case when exists (select 1 from public.spiel_regeln r where r.spiel = i.kod) then 'gotovo' else 'nedostaje' end),
    'rute', jsonb_build_object('stanje', case when v_rute >= 14 then 'gotovo' else 'nedostaje' end, 'n', v_rute),
    'paketi', jsonb_build_object('stanje', case when v_pakete >= 14 then 'gotovo' else 'nedostaje' end, 'n', v_pakete, 'runde', v_runden),
    'raspored', jsonb_build_object('stanje', case when v_bis >= v_heute + 13 then 'gotovo' else 'nedostaje' end, 'do', v_bis,
                                   'dana', case when v_bis is null then 0 else greatest(0, v_bis - v_heute + 1) end),
    'postavke', jsonb_build_object('stanje', case when coalesce(i.naziv, '') <> '' and i.prvi_dan_nr between 1000 and 9999 then 'gotovo' else 'nedostaje' end,
                                   'naziv', i.naziv, 'kurz', i.kurz, 'prvi_dan_nr', i.prvi_dan_nr, 'einstieg', i.einstieg),
    'sucelje', jsonb_build_object('stanje', case when coalesce(v_menue, false) then 'gotovo' else 'nedostaje' end, 'ui', v_ui, 'im_menue', coalesce(v_menue, false)),
    'aktivna', jsonb_build_object('stanje', case when i.aktiv then 'gotovo' else 'nedostaje' end)
  );
end;
$function$
;

-- Sprint 78-03b (10. 12. 2026): nazivi kolodvora samo informacija (prazan naziv = isti kao izvorni); stanje po TEKSTOVIMA na jezicima igara karte.
-- Sprint 78-03 (10. 12. 2026): spremnost karte i igre za čarobnjake (B1, B2) – jedan poziv, stanje svakog koraka računa baza
-- ('gotovo' / 'nedostaje' / 'ceka' = čeka objavu), uz brojke. Čarobnjak je time ujedno popis za provjeru (nastavak sutra pokazuje gdje se stalo).
begin;

-- B2: karta – osnovno, mreža (povezanost), objava geometrije, obris, nazivi i tekstovi po jeziku, slike, pravila rute, rute
create or replace function public.admin_karta_spremnost(p_karta text)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare
  k public.karte;
  v_orte int; v_kanten int; v_erreichbar int; v_ohne_kante int; v_ohne_q int; v_bilder int; v_rute int;
  v_stand jsonb; v_jezici jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into k from public.karte where kod = upper(p_karta);
  if k.kod is null then raise exception 'admin:karta_fehlt' using errcode = 'P0001'; end if;

  select count(*), count(*) filter (where coalesce(wikidata, '') = ''), count(*) filter (where bild_freigabe and coalesce(bild_datei, '') <> '')
    into v_orte, v_ohne_q, v_bilder from public.netz_orte where karta = k.kod and aktiv;
  select count(*) into v_kanten from public.netz_kanten where karta = k.kod;
  select count(*) into v_ohne_kante from public.netz_orte o where o.karta = k.kod and o.aktiv
     and not exists (select 1 from public.netz_kanten e where e.karta = k.kod and (e.a = o.id or e.b = o.id));
  -- povezanost: koliko je kolodvora dostupno od prvog (neusmjereno)
  with recursive w(id) as (
    (select id from public.netz_orte where karta = k.kod and aktiv order by reihenfolge nulls last, id limit 1)
    union
    select case when e.a = w.id then e.b else e.a end from w join public.netz_kanten e on e.karta = k.kod and (e.a = w.id or e.b = w.id)
  ) select count(*) into v_erreichbar from w join public.netz_orte o on o.karta = k.kod and o.id = w.id and o.aktiv;
  select count(*) into v_rute from public.rute where karta = k.kod;
  v_stand := (select jsonb_build_object('objavljeno', g.objavljeno, 'aktuell', g.netz_hash is not distinct from public.karta_netz_hash(k.kod),
                                        'polja', jsonb_array_length(coalesce(g.felder, '[]'::jsonb)))
                from (select 1) x left join public.karta_geometrie g on g.karta = k.kod);
  -- jezici: jezik karte, jezici igara na karti i jezici koji već imaju tekstove
  v_jezici := (select coalesce(jsonb_object_agg(j.jezik, jsonb_build_object(
                  'nazivi', case when j.jezik = k.jezik then v_orte else (select count(*) from public.netz_texte t join public.netz_orte o on o.karta = t.karta and o.id = t.ort and o.aktiv
                                                                         where t.karta = k.kod and t.sprache = j.jezik and coalesce(t.name, '') <> '') end,
                  'tekstovi', (select count(*) from public.netz_texte t join public.netz_orte o on o.karta = t.karta and o.id = t.ort and o.aktiv
                                where t.karta = k.kod and t.sprache = j.jezik and coalesce(t.text, '') <> ''))), '{}'::jsonb)
                 from (select k.jezik as jezik union select jezik from public.igre where karta = k.kod union select distinct sprache from public.netz_texte where karta = k.kod) j
                where j.jezik is not null);

  return jsonb_build_object(
    'karta', k.kod, 'naziv', k.naziv, 'zona', k.zeitzone, 'jezik', k.jezik, 'aktiv', k.aktiv,
    'osnovno', jsonb_build_object('stanje', case when coalesce(k.naziv, '') <> '' and k.zeitzone is not null and k.jezik is not null then 'gotovo' else 'nedostaje' end),
    'mreza', jsonb_build_object('stanje', case when v_orte >= 2 and v_kanten > 0 and v_erreichbar = v_orte then 'gotovo' else 'nedostaje' end,
                                'kolodvori', v_orte, 'veze', v_kanten, 'nepovezani', v_ohne_kante, 'izvan_mreze', v_orte - v_erreichbar, 'bez_q', v_ohne_q),
    'objava', v_stand || jsonb_build_object('stanje', case when (v_stand->>'objavljeno') is null then 'nedostaje' when (v_stand->>'aktuell')::boolean then 'gotovo' else 'ceka' end),
    'obris', jsonb_build_object('stanje', case when k.obris is not null then 'gotovo' else 'nedostaje' end),
    'jezici', v_jezici,
    'tekstovi', jsonb_build_object('stanje', case when v_orte > 0 and not exists (select 1 from (select k.jezik as j union select jezik from public.igre where karta = k.kod) x
                                                                  where coalesce((v_jezici -> x.j ->> 'tekstovi')::int, 0) < v_orte) then 'gotovo' else 'nedostaje' end),
    'slike', jsonb_build_object('stanje', case when v_bilder > 0 then 'gotovo' else 'nedostaje' end, 'odobrene', v_bilder, 'kolodvori', v_orte),
    'trasa', jsonb_build_object('stanje', case when k.trasse ? 'min_km' and k.trasse ? 'max_km' then 'gotovo' else 'nedostaje' end, 'pravila', k.trasse),
    'rute', jsonb_build_object('stanje', case when v_rute > 0 then 'gotovo' else 'nedostaje' end, 'n', v_rute)
  );
end;
$$;

-- B1: igra – karta, izvori pitanja, duel, pravila, rute, paketi, raspored, postavke, jezik sučelja u izborniku, aktivna
create or replace function public.admin_igra_spremnost(p_igra text)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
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

  select count(*) into v_duel from public.duell_fragen where aktiv and not coalesce(test, false) and sprache = i.jezik;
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
$$;

revoke all on function public.admin_karta_spremnost(text), public.admin_igra_spremnost(text) from public, anon;
grant execute on function public.admin_karta_spremnost(text), public.admin_igra_spremnost(text) to authenticated;

commit;

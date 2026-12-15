-- Sprint 87-13 (Kresimir 14. 12. 2026): pitanja prema igri – igra prima samo pitanja svoje razine.
--   zajednička igra → razina 'zajednicko'; IR igra → 'ir:<karta>' (npr. ir:IR-DACH); nacionalna → 'nac:<karta>' (npr. nac:HR).
-- Nacionalne igre koje danas voze zajednička pitanja (7 igara do nacionalnih setova) dobivaju vidljivu privremenu iznimku
-- igre.pitanja_prijelaz: uz 'nac:<karta>' smiju i 'zajednicko'. Iznimka se gasi u adminu (Igre › igra) kad stigne nacionalni set.
-- Brane: slaganje paketa (pakete_erzeugen_jezik), raspored (raspored_naechstes_paket), spremanje izvora (admin_igra_speichern),
-- neispravni paketi (admin_pakete_neispravni). Pregled: admin_igra_spremnost (razine, dana zalihe), admin_razine_pregled, admin_pakete (razine paketa),
-- admin_izdanja_pregled (razine po izvoru).

alter table public.igre add column if not exists pitanja_prijelaz boolean not null default false;
comment on column public.igre.pitanja_prijelaz is
  '87-13: privremeno – nacionalna igra smije uz nac:<karta> i zajednička pitanja (dok ne postoji nacionalni set)';
update public.igre set pitanja_prijelaz = true where razina = 'nac';

-- razine pitanja koje igra prima
create or replace function public.igra_razine(p_igra text)
 returns text[]
 language sql
 stable security definer
 set search_path to ''
as $function$
  select case i.razina
           when 'zajednicko' then array['zajednicko']
           when 'ir' then array['ir:' || upper(i.karta)]
           else array['nac:' || upper(i.karta)] || case when i.pitanja_prijelaz then array['zajednicko'] else '{}'::text[] end
         end
    from public.igre i where i.kod = p_igra;
$function$;
revoke all on function public.igra_razine(text) from public;
grant execute on function public.igra_razine(text) to authenticated;

-- broj pitanja dnevne vožnje igre: zajednička = plan (Kresimir 14. 12.: 8), ostale = pravila (4–8)
create or replace function public.igra_fragen_n(p_igra text)
 returns integer
 language sql
 stable security definer
 set search_path to ''
as $function$
  select case when (select razina from public.igre where kod = p_igra) = 'zajednicko'
              then coalesce((select cardinality(z.fragen) from public.zajednicki_plan z order by z.datum desc limit 1), 8)
              else least(8, greatest(4, coalesce((select (r.regeln ->> 'fragen_pro_tag')::int from public.regeln r limit 1), 8))) end;
$function$;
revoke all on function public.igra_fragen_n(text) from public;
grant execute on function public.igra_fragen_n(text) to authenticated;

-- paket sadrži samo pitanja dopuštenih razina
create or replace function public.paket_razine_ok(p_fragen text[], p_razine text[])
 returns boolean
 language sql
 stable security definer
 set search_path to ''
as $function$
  select not exists (select 1 from public.katalog_fragen f where f.kat_id = any (p_fragen) and not (f.razina = any (p_razine)));
$function$;
revoke all on function public.paket_razine_ok(text[], text[]) from public;
grant execute on function public.paket_razine_ok(text[], text[]) to authenticated;

-- slaganje paketa: novi parametar p_razine (null = bez ograničenja, kao prije)
drop function if exists public.pakete_erzeugen_jezik(text, text, text, double precision);
create or replace function public.pakete_erzeugen_jezik(p_jezik text, p_quelle text, p_izdanje text, p_seed double precision default null, p_razine text[] default null)
 returns integer
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  c_bereiche constant text[] := array['geografie', 'natur', 'essen', 'sport', 'kultur', 'wissenschaft', 'alltag', 'offen'];
  v_jezik text := lower(p_jezik);
  v_runde int;
  v_nr int := 0;
  v_versuch int;
  v_ok boolean;
  v_schwer text;
  v_mittel text[];
  v_stufe text;
  v_b text;
  v_k record;
  v_paket text[];
  v_basis text[];
  v_kurz boolean;
  v_n int := least(8, greatest(4, coalesce((select (r.regeln ->> 'fragen_pro_tag')::int from public.regeln r limit 1), 8)));
  v_auswahl text[];
begin
  if not exists (select 1 from public.jezici where kod = v_jezik) then raise exception 'nepoznat jezik %', p_jezik; end if;
  if p_seed is not null then perform setseed(p_seed); end if;
  perform pg_advisory_xact_lock(hashtext('pakete|' || v_jezik));

  select coalesce(max(runde), 0) + 1 into v_runde from public.pakete where jezik = v_jezik and quelle = p_quelle and izdanje = p_izdanje;

  drop table if exists pg_temp._pool;
  create temp table _pool on commit drop as
    select s.kat_id, s.bereich, s.stufe, s.basis, s.kurzliste, false as genutzt
      from public.katalog_fragen_spiel s
     where s.bereich = any (c_bereiche) and s.stufe in ('leicht', 'mittel', 'schwer')
       and s.zielgruppe = p_quelle and s.edition = p_izdanje
       and exists (select 1 from public.katalog_fragen f
                     join public.katalog_fragen_text t on t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code and t.sprache = v_jezik
                    where f.kat_id = s.kat_id
                      and (p_razine is null or f.razina = any (p_razine))); -- 87-13

  loop
    v_ok := false;
    for v_versuch in 1 .. 40 loop
      select x.bereich into v_schwer
        from (select bereich, count(*) filter (where stufe = 'schwer')::numeric / count(*) as anteil
                from pg_temp._pool where not genutzt group by bereich) x
       where x.anteil > 0
       order by x.anteil * (0.8 + 0.4 * random()) desc
       limit 1;
      exit when v_schwer is null;

      select array_agg(bereich) into v_mittel from (
        select x.bereich
          from (select b as bereich,
                       count(p.kat_id) filter (where p.stufe = 'leicht') as leicht,
                       count(p.kat_id) filter (where p.stufe = 'mittel') as mittel,
                       count(p.kat_id) as alle
                  from unnest(c_bereiche) b
                  left join pg_temp._pool p on p.bereich = b and not p.genutzt
                 group by b) x
         where x.bereich <> v_schwer and x.mittel > 0
         order by (x.leicht = 0) desc, x.mittel::numeric / greatest(x.alle, 1) * (0.8 + 0.4 * random()) desc
         limit 2) y;
      continue when coalesce(cardinality(v_mittel), 0) < 2;
      -- 87-09 (R8): manje od 8 pitanja – 1 teško, 1 srednje, ostala područja lako (nasumično)
      if v_n < 8 then
        v_mittel := v_mittel[1:1];
        v_auswahl := array[v_schwer, v_mittel[1]] || coalesce((select array_agg(x.b) from (select b from unnest(c_bereiche) b
                       where b <> v_schwer and b <> v_mittel[1] order by random() limit v_n - 2) x), '{}');
      else
        v_auswahl := c_bereiche;
      end if;

      v_paket := '{}';
      v_basis := '{}';
      v_kurz := false;
      v_ok := true;
      foreach v_b in array v_auswahl loop
        v_stufe := case when v_b = v_schwer then 'schwer' when v_b = any (v_mittel) then 'mittel' else 'leicht' end;
        select p.kat_id, p.basis, p.kurzliste into v_k
          from pg_temp._pool p
         where not p.genutzt and p.bereich = v_b and p.stufe = v_stufe
           and not (p.basis = any (v_basis))
           and (not v_kurz or not p.kurzliste)
         order by p.kurzliste, random()
         limit 1;
        if not found then v_ok := false; exit; end if;
        v_paket := v_paket || v_k.kat_id;
        v_basis := v_basis || v_k.basis;
        v_kurz := v_kurz or v_k.kurzliste;
      end loop;
      exit when v_ok;
    end loop;
    exit when not v_ok;

    insert into public.pakete (kod, jezik, quelle, izdanje, runde, nr, fragen)
    values (public.pakete_kod_naechster(v_jezik), v_jezik, p_quelle, p_izdanje, v_runde, v_nr + 1, v_paket);
    v_nr := v_nr + 1;
    update pg_temp._pool set genutzt = true where kat_id = any (v_paket);
  end loop;

  if v_nr = 0 then
    raise exception 'nijedan paket – izvor % / izdanje % nema dovoljno pitanja na jeziku % po područjima i težini (razine: %)',
      p_quelle, p_izdanje, v_jezik, coalesce(array_to_string(p_razine, ', '), 'sve');
  end if;
  return v_nr;
end;
$function$;
revoke all on function public.pakete_erzeugen_jezik(text, text, text, double precision, text[]) from public;

-- paketi za igru: samo razine igre
create or replace function public.admin_pakete_igra(p_igra text)
 returns jsonb
 language plpgsql
 security definer
 set search_path to ''
 set statement_timeout to '120s'
as $function$
declare
  v_i public.igre;
  v_q jsonb;
  v_n int;
  v_out jsonb := '[]'::jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into v_i from public.igre where kod = p_igra;
  if not found then raise exception 'igra:nicht_gefunden'; end if;
  perform public.katalog_stufen_aktualisieren();
  for v_q in select * from jsonb_array_elements(v_i.quellen) loop
    v_n := public.pakete_erzeugen_jezik(v_i.jezik, v_q ->> 'quelle', v_q ->> 'izdanje', null, public.igra_razine(p_igra));
    v_out := v_out || jsonb_build_object('quelle', v_q ->> 'quelle', 'izdanje', v_q ->> 'izdanje', 'pakete', v_n);
  end loop;
  return jsonb_build_object('igra', p_igra, 'jezik', v_i.jezik, 'krugovi', v_out, 'razine', to_jsonb(public.igra_razine(p_igra)));
end;
$function$;

-- raspored: sljedeći paket samo s pitanjima razina igre
create or replace function public.raspored_naechstes_paket(p_igra text, p_nach text default null)
 returns text
 language sql
 stable security definer
 set search_path to ''
as $function$
  with i as (select jezik, quellen, public.igra_razine(p_igra) as razine from public.igre where kod = p_igra),
       moguci as (select p.kod from public.pakete p, i
                   where p.jezik = i.jezik and p.runde > 0
                     and exists (select 1 from jsonb_array_elements(i.quellen) q where q ->> 'quelle' = p.quelle and q ->> 'izdanje' = p.izdanje)
                     and public.paket_razine_ok(p.fragen, i.razine)), -- 87-13
       zadnji as (select coalesce(p_nach, (select o.paket from public.daily_offers o where o.igra = p_igra order by o.game_date desc limit 1)) as kod)
  select coalesce(
    (select m.kod from moguci m, zadnji where m.kod > coalesce(zadnji.kod, '') order by m.kod limit 1),
    (select m.kod from moguci m order by m.kod limit 1));
$function$;

-- neispravni paketi: pitanje bez teksta, pitanje druge razine (krivo), broj pitanja ≠ pravilo (zajednički paketi runde 0 izuzeti)
create or replace function public.admin_pakete_neispravni(p_igra text)
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
declare
  v_i public.igre;
  v_n int;
  v_razine text[];
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into v_i from public.igre where kod = p_igra;
  if not found then raise exception 'igra:nicht_gefunden'; end if;
  v_n := public.igra_fragen_n(p_igra);
  v_razine := public.igra_razine(p_igra);
  return coalesce((
    select jsonb_agg(jsonb_build_object('kod', x.kod, 'fehlt', x.fehlt, 'krivo', x.krivo, 'tage', x.tage, 'anzahl', x.anzahl) order by x.kod)
      from (select p.kod, p.runde, cardinality(p.fragen) as anzahl,
                   (select count(*) from unnest(p.fragen) k(kat_id)
                     where not exists (select 1 from public.katalog_fragen f
                                         join public.katalog_fragen_text ft on ft.edition = f.edition and ft.zielgruppe = f.zielgruppe
                                                                         and ft.code = f.code and ft.sprache = v_i.jezik
                                        where f.kat_id = k.kat_id)) as fehlt,
                   (select count(*) from public.katalog_fragen f where f.kat_id = any (p.fragen) and not (f.razina = any (v_razine))) as krivo,
                   (select count(*) from public.daily_offers o where o.paket = p.kod)
                   + (select count(*) from public.journeys j where j.paket = p.kod) as tage
              from public.pakete p
             where p.jezik = v_i.jezik
               and (p.runde > 0 or v_i.razina = 'zajednicko')
               and exists (select 1 from jsonb_array_elements(coalesce(v_i.quellen, '[]'::jsonb)) q
                            where q ->> 'quelle' = p.quelle and q ->> 'izdanje' = p.izdanje)) x
     where x.fehlt > 0 or x.krivo > 0 or (x.runde > 0 and x.anzahl <> v_n)), '[]'::jsonb);
end;
$function$;

-- spremanje igre: izvor bez pitanja razine igre se odbija; privremena iznimka (pitanja_prijelaz) samo za nacionalne igre
create or replace function public.admin_igra_speichern(p_igra text, p jsonb)
 returns jsonb
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_razina text;
  v_q record;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select razina into v_razina from public.igre where kod = p_igra;
  if v_razina is null then raise exception 'igra:nicht_gefunden'; end if;
  update public.igre set
    naziv       = coalesce(nullif(btrim(p ->> 'naziv'), ''), naziv),
    kurz        = coalesce(nullif(btrim(p ->> 'kurz'), ''), kurz),
    aktiv       = coalesce((p ->> 'aktiv')::boolean, aktiv),
    prvi_dan_nr = coalesce((p ->> 'prvi_dan_nr')::int, prvi_dan_nr),
    quellen     = coalesce(p -> 'quellen', quellen),
    einstieg    = case when p ? 'einstieg' then nullif(btrim(p ->> 'einstieg'), '') else einstieg end,
    znak        = case when p ? 'znak' then nullif(lower(btrim(p ->> 'znak')), '') else znak end, -- 90-10
    pitanja_prijelaz = case when v_razina = 'nac' then coalesce((p ->> 'pitanja_prijelaz')::boolean, pitanja_prijelaz) else false end, -- 87-13
    reihenfolge = coalesce((p ->> 'reihenfolge')::int, reihenfolge)
  where kod = p_igra;
  -- 87-13: svaki izvor mora imati pitanja razine igre
  if p ? 'quellen' then
    for v_q in select * from jsonb_to_recordset(coalesce(p -> 'quellen', '[]'::jsonb)) q(quelle text, izdanje text) loop
      if not exists (select 1 from public.katalog_fragen f
                      where f.zielgruppe = v_q.quelle and f.edition = v_q.izdanje and f.aktiv
                        and f.razina = any (public.igra_razine(p_igra))) then
        raise exception 'admin:izvor_razina (% ed_% – igra prima samo: %)', v_q.quelle, v_q.izdanje, array_to_string(public.igra_razine(p_igra), ', ')
          using errcode = 'P0001';
      end if;
    end loop;
  end if;
  return public.igra_laden(p_igra);
end;
$function$;

-- spremnost igre: izvori i brojevi samo po razinama igre, dana zalihe
create or replace function public.admin_igra_spremnost(p_igra text)
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
declare
  i public.igre;
  v_karta jsonb; v_heute date; v_bis date; v_pakete int; v_runden int; v_rute int; v_duel int; v_ui text; v_menue boolean;
  v_izvori jsonb; v_moguci jsonb; v_kol int; v_naz int; v_tek int;
  v_razine text[]; v_n int; v_frei int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into i from public.igre where kod = p_igra;
  if i.kod is null then raise exception 'admin:igra_fehlt' using errcode = 'P0001'; end if;
  v_razine := public.igra_razine(i.kod);
  v_n := public.igra_fragen_n(i.kod);
  v_karta := public.admin_karta_spremnost(i.karta);
  v_kol := (v_karta -> 'mreza' ->> 'kolodvori')::int;
  v_naz := coalesce((v_karta -> 'jezici' -> i.jezik ->> 'nazivi')::int, 0);
  v_tek := coalesce((v_karta -> 'jezici' -> i.jezik ->> 'tekstovi')::int, 0);

  -- izvori igre: status izdanja i broj (odobrenih) pitanja razina igre (87-13); ukupno = sva pitanja izvora
  v_izvori := (select coalesce(jsonb_agg(jsonb_build_object('quelle', q.quelle, 'izdanje', q.izdanje,
                  'status', coalesce((select s.status from public.katalog_izdanje_status s where s.edition = q.izdanje and s.zielgruppe = q.quelle), 'u_pripremi'),
                  'pitanja', (select count(*) from public.katalog_fragen f where f.zielgruppe = q.quelle and f.edition = q.izdanje and f.aktiv and f.razina = any (v_razine)),
                  'odobreno', (select count(*) from public.katalog_fragen f where f.zielgruppe = q.quelle and f.edition = q.izdanje and f.aktiv and f.freigabe and f.razina = any (v_razine)),
                  'ukupno', (select count(*) from public.katalog_fragen f where f.zielgruppe = q.quelle and f.edition = q.izdanje and f.aktiv))), '[]'::jsonb)
                 from jsonb_to_recordset(coalesce(i.quellen, '[]'::jsonb)) q(quelle text, izdanje text));
  -- izvori koji odgovaraju jeziku igre (gotova izdanja) i imaju pitanja razina igre – izbor u čarobnjaku
  v_moguci := (select coalesce(jsonb_agg(jsonb_build_object('quelle', x.zielgruppe, 'izdanje', x.edition, 'pitanja', x.n, 'dana', x.n / v_n)
                  order by x.zielgruppe, x.edition), '[]'::jsonb)
                 from (select s.zielgruppe, s.edition,
                              (select count(*) from public.katalog_fragen f where f.zielgruppe = s.zielgruppe and f.edition = s.edition
                                 and f.aktiv and f.freigabe and f.razina = any (v_razine))::int as n
                         from public.katalog_izdanje_status s
                        where s.status = 'fertig' and public.duell_quelle_jezik(s.zielgruppe) = i.jezik) x
                where x.n > 0);

  select count(*) into v_duel from public.duell_fragen where aktiv and not coalesce(test, false) and public.duell_quelle_jezik(zielgruppe) = i.jezik;
  select count(*) into v_rute from public.rute where karta = i.karta;
  select count(*), count(distinct (quelle, izdanje, runde)) into v_pakete, v_runden
    from public.pakete p where p.jezik = i.jezik and p.runde > 0
     and exists (select 1 from jsonb_to_recordset(coalesce(i.quellen, '[]'::jsonb)) q(quelle text, izdanje text) where q.quelle = p.quelle and q.izdanje = p.izdanje)
     and public.paket_razine_ok(p.fragen, v_razine);
  -- neiskorišteni paketi (zaliha dana)
  select count(*) into v_frei
    from public.pakete p where p.jezik = i.jezik and p.runde > 0
     and exists (select 1 from jsonb_to_recordset(coalesce(i.quellen, '[]'::jsonb)) q(quelle text, izdanje text) where q.quelle = p.quelle and q.izdanje = p.izdanje)
     and public.paket_razine_ok(p.fragen, v_razine)
     and not exists (select 1 from public.daily_offers o where o.igra = i.kod and o.paket = p.kod);
  v_heute := public.game_today(i.kod);
  select max(game_date) into v_bis from public.daily_offers where igra = i.kod and ruta is not null and paket is not null;
  select j.ui_sprache into v_ui from public.jezici j where j.kod = i.jezik;
  select u.im_menue into v_menue from public.ui_sprachen u where u.code = v_ui;

  return jsonb_build_object(
    'igra', i.kod, 'karta', i.karta, 'jezik', i.jezik, 'naziv', i.naziv, 'aktiv', i.aktiv, 'heute', v_heute,
    'razina', i.razina, 'razine', to_jsonb(v_razine), 'prijelaz', i.pitanja_prijelaz, 'n', v_n, -- 87-13
    'karta_stanje', jsonb_build_object(
      'stanje', case when not (v_karta->>'aktiv')::boolean or v_karta->'mreza'->>'stanje' <> 'gotovo' or v_karta->'objava'->>'stanje' = 'nedostaje' then 'nedostaje'
                     when v_tek < v_kol then 'nedostaje'
                     when v_karta->'objava'->>'stanje' = 'ceka' then 'ceka' else 'gotovo' end,
      'aktiv', (v_karta->>'aktiv')::boolean, 'objava', v_karta->'objava'->>'stanje', 'kolodvori', v_kol, 'nazivi', v_naz, 'tekstovi', v_tek,
      'trasa', v_karta->'trasa'->>'stanje'),
    'izvori', jsonb_build_object('stanje', case when jsonb_array_length(v_izvori) > 0
                                                 and not exists (select 1 from jsonb_array_elements(v_izvori) e where e->>'status' <> 'fertig' or (e->>'pitanja')::int = 0)
                                                then 'gotovo' else 'nedostaje' end,
                                 'popis', v_izvori, 'moguci', v_moguci),
    'duel', jsonb_build_object('stanje', case when v_duel >= 100 then 'gotovo' else 'nedostaje' end, 'pitanja', v_duel),
    'pravila', jsonb_build_object('stanje', case when exists (select 1 from public.spiel_regeln r where r.spiel = i.kod) then 'gotovo' else 'nedostaje' end),
    'rute', jsonb_build_object('stanje', case when v_rute >= 14 then 'gotovo' else 'nedostaje' end, 'n', v_rute),
    'paketi', jsonb_build_object('stanje', case when v_pakete >= 14 or i.razina = 'zajednicko' then 'gotovo' else 'nedostaje' end, 'n', v_pakete, 'runde', v_runden, 'frei', v_frei),
    'raspored', jsonb_build_object('stanje', case when v_bis >= v_heute + 13 then 'gotovo' else 'nedostaje' end, 'do', v_bis,
                                   'dana', case when v_bis is null then 0 else greatest(0, v_bis - v_heute + 1) end),
    'postavke', jsonb_build_object('stanje', case when coalesce(i.naziv, '') <> '' and i.prvi_dan_nr between 1000 and 9999 then 'gotovo' else 'nedostaje' end,
                                   'naziv', i.naziv, 'kurz', i.kurz, 'prvi_dan_nr', i.prvi_dan_nr, 'einstieg', i.einstieg),
    'sucelje', jsonb_build_object('stanje', case when coalesce(v_menue, false) then 'gotovo' else 'nedostaje' end, 'ui', v_ui, 'im_menue', coalesce(v_menue, false)),
    'aktivna', jsonb_build_object('stanje', case when i.aktiv then 'gotovo' else 'nedostaje' end)
  );
end;
$function$;

-- pregled: pitanja po razini (zajednička / IR regija / zemlja) – izvori, broj, odobreno, dana, igre koje ih voze
create or replace function public.admin_razine_pregled()
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
declare
  v_n int := least(8, greatest(4, coalesce((select (r.regeln ->> 'fragen_pro_tag')::int from public.regeln r limit 1), 8)));
  v_nz int := coalesce((select cardinality(z.fragen) from public.zajednicki_plan z order by z.datum desc limit 1), 8);
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object(
             'razina', r.razina, 'izvori', to_jsonb(r.izvori), 'pitanja', r.pitanja, 'odobreno', r.odobreno,
             'dana', r.odobreno / case when r.razina = 'zajednicko' then v_nz else v_n end,
             'igre', coalesce((select jsonb_agg(jsonb_build_object('kod', i.kod, 'aktiv', i.aktiv, 'prijelaz', i.pitanja_prijelaz and r.razina = 'zajednicko')
                                                order by i.reihenfolge, i.nr)
                                 from public.igre i where r.razina = any (public.igra_razine(i.kod))), '[]'::jsonb))
           order by case when r.razina = 'zajednicko' then 0 when r.razina like 'ir:%' then 1 else 2 end, r.razina)
      from (select f.razina, array_agg(distinct f.zielgruppe order by f.zielgruppe) as izvori,
                   count(distinct f.code) filter (where f.aktiv)::int as pitanja,
                   count(distinct f.code) filter (where f.aktiv and f.freigabe)::int as odobreno
              from public.katalog_fragen f where f.razina is not null group by f.razina) r), '[]'::jsonb);
end;
$function$;
revoke all on function public.admin_razine_pregled() from public;
grant execute on function public.admin_razine_pregled() to authenticated;

-- paketi jezika: uz paket i razine njegovih pitanja (Paketi: samo paketi koje igra smije voziti)
create or replace function public.admin_pakete(p_jezik text)
 returns jsonb
 language sql
 stable security definer
 set search_path to ''
as $function$
  select case when public.is_admin() then coalesce(jsonb_agg(jsonb_build_object(
           'kod', p.kod, 'quelle', p.quelle, 'izdanje', p.izdanje, 'runde', p.runde, 'nr', p.nr, 'fragen', p.fragen,
           'razine', (select coalesce(jsonb_agg(distinct f.razina), '[]'::jsonb) from public.katalog_fragen f where f.kat_id = any (p.fragen))) -- 87-13
           order by p.kod), '[]'::jsonb) end
    from public.pakete p where p.jezik = lower(p_jezik);
$function$;

-- izdanja: razine po izvoru (filter „Razina“ u Izdanja)
create or replace function public.admin_izdanja_pregled()
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
declare
  -- 77-06c: zadani izvor = izvor prve aktivne igre (umjesto glavne ciljne skupine)
  v_haupt text := (select i.quellen->0->>'quelle' from public.igre i where i.aktiv order by i.reihenfolge, i.nr limit 1);
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (
    with zahlen as (select * from public.katalog_izdanja_zahlen()),
    -- 75-06b: duel po ciljnoj skupini (ed_01 bez skupine = glavna skupina igre); tekst na jeziku skupine
    d_q as (
      select coalesce(f.zielgruppe, v_haupt) as zg, f.edition, f.id, f.aktiv
        from public.duell_fragen f
    ),
    d_n as (
      select q.zg, q.edition, count(*)::int as fragen, (count(*) filter (where q.aktiv))::int as aktiv, count(t.code)::int as mit_text
        from d_q q
        left join public.zielgruppen z on z.id = q.zg
        left join public.duell_texte t on t.code = q.id and t.sprache = z.sprache and coalesce(btrim(t.text), '') <> ''
       group by q.zg, q.edition
    )
    select jsonb_build_object(
      'heute', (now() at time zone 'Europe/Berlin')::date,
      'editionen', coalesce((select jsonb_agg(jsonb_build_object('edition', e.edition, 'name', e.name) order by e.edition)
                               from public.katalog_editionen e), '[]'::jsonb),
      'zielgruppen', coalesce((
        select jsonb_agg(jsonb_build_object(
                 'id', z.id, 'name', z.name, 'sprache', z.sprache, 'aktiv', exists (select 1 from public.igre i, jsonb_array_elements(coalesce(i.quellen, '[]'::jsonb)) q where q ->> 'quelle' = z.id),
                 -- 77-06c: igre kojima je ovaj izvor u quellen
                 'spiele', coalesce((select jsonb_agg(i.kod order by i.kod) from public.igre i
                                      where exists (select 1 from jsonb_array_elements(i.quellen) q where q->>'quelle' = z.id)), '[]'::jsonb),
                 -- 87-13: broj aktivnih pitanja po razini
                 'razine', coalesce((select jsonb_object_agg(x.razina, x.n) from (select f.razina, count(*)::int as n from public.katalog_fragen f
                                      where f.zielgruppe = z.id and f.aktiv and f.razina is not null group by f.razina) x), '{}'::jsonb),
                 'izdanja', coalesce((
                   select jsonb_agg(jsonb_build_object(
                            'edition', x.edition, 'status', coalesce(st.status, 'in_arbeit'), 'geaendert', st.geaendert,
                            'fragen', x.fragen, 'inaktiv', x.inaktiv, 'freigegeben', x.freigegeben,
                            'unvollstaendig', x.unvollstaendig, 'antworten_ohne_name', x.antworten_ohne_name,
                            'von', x.von, 'bis', x.bis) order by x.edition)
                     from zahlen x
                     left join public.katalog_izdanje_status st on st.zielgruppe = x.zielgruppe and st.edition = x.edition
                    where x.zielgruppe = z.id), '[]'::jsonb))
               order by z.sortierung, z.id)
          from public.zielgruppen z), '[]'::jsonb),
      'duell', coalesce((
        select jsonb_agg(jsonb_build_object('zielgruppe', n.zg, 'edition', n.edition, 'status', coalesce(st.status, 'in_arbeit'),
                                            'fragen', n.fragen, 'aktiv', n.aktiv, 'mit_text', n.mit_text)
               order by (select z.sortierung from public.zielgruppen z where z.id = n.zg), n.edition)
          from d_n n left join public.duell_izdanje_status st on st.zielgruppe = n.zg and st.edition = n.edition), '[]'::jsonb))
  );
end;
$function$;

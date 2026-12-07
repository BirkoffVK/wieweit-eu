-- Sprint 70-02 (odluke Kresimira 7. 12. 2026):
--   * zielgruppen.izdanja – iz kojih izdanja ciljna skupina smije slagati pakete (prazno = sva izdanja skupine); de-DE → 02
--   * pakete_erzeugen poštuje izdanja skupine
--   * tag_erstellen čita pitanja i odgovore na jeziku skupine (zielgruppen.sprache), ne više fiksno 'de'
--   * katalog_fragen_spiel: posjećenost za težinu na jeziku skupine pitanja
--   * admin: admin_zielgruppe_stand, admin_zielgruppe_izdanja_setzen, admin_pakete_ersetzen (sve u dnevniku)
begin;

alter table public.zielgruppen add column if not exists izdanja text[] not null default '{}';
update public.zielgruppen set izdanja = array['02'] where id = 'de-DE';

create or replace view public.katalog_fragen_spiel as
with top5 as (
  select a.edition, a.frage_code as code,
         (array_agg(t.pv_monat order by t.pv_monat desc))[1:5] as pv
    from public.katalog_antworten a
    join public.katalog_fragen f0 on f0.edition = a.edition and f0.code = a.frage_code
    left join public.zielgruppen z on z.id = f0.zielgruppe
    join public.katalog_antworten_text t on t.edition = a.edition and t.code = a.code and t.sprache = coalesce(z.sprache, 'de')
   where t.pv_monat is not null
   group by a.edition, a.frage_code
),
rang as (
  select f.edition, f.code,
         (row_number() over (partition by f.zielgruppe
                             order by f.leichtigkeit desc,
                                      coalesce(p.pv[cardinality(p.pv) / 2 + 1], 0) desc,
                                      f.code) - 0.5)
         / count(*) over (partition by f.zielgruppe) as p
    from public.katalog_fragen f
    left join top5 p on p.edition = f.edition and p.code = f.code
   where f.leichtigkeit is not null and f.status = 'bereit' and f.freigabe and f.aktiv
)
select f.kat_id,
       f.edition,
       f.code,
       coalesce(f.bereich, g.bereich) as bereich,
       coalesce(f.meta ->> 'schwierigkeit',
                case when r.p is null then 'mittel'
                     when r.p < 4.0 / 7 then 'leicht'
                     when r.p < 6.0 / 7 then 'mittel'
                     else 'schwer' end) as stufe,
       f.untergruppe as basis,
       f.kurzliste,
       coalesce(f.typ, 'geschlossen') as typ,
       f.zielgruppe
  from public.katalog_fragen f
  left join public.katalog_gruppen g on g.edition = f.edition and g.kod = f.gruppe
  left join rang r on r.edition = f.edition and r.code = f.code
 where f.status = 'bereit' and f.freigabe and f.aktiv;

create or replace function public.pakete_erzeugen(p_spiel text, p_zielgruppe text, p_seed double precision default null)
returns int
language plpgsql
security definer
set search_path = ''
as $$
declare
  c_bereiche constant text[] := array['geografie', 'natur', 'essen', 'sport', 'kultur', 'wissenschaft', 'alltag', 'offen'];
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
  v_izd text[];
begin
  if not exists (select 1 from public.spiele where id = p_spiel) then
    raise exception 'nepoznata igra %', p_spiel;
  end if;
  if not exists (select 1 from public.zielgruppen where id = p_zielgruppe) then
    raise exception 'nepoznata ciljna skupina %', p_zielgruppe;
  end if;
  select izdanja into v_izd from public.zielgruppen where id = p_zielgruppe;
  if p_seed is not null then perform setseed(p_seed); end if;

  select coalesce(max(runde), 0) + 1 into v_runde from public.tag_pakete where spiel = p_spiel and zielgruppe = p_zielgruppe;

  drop table if exists pg_temp._pool;
  create temp table _pool on commit drop as
    select kat_id, bereich, stufe, basis, kurzliste, false as genutzt, random() as zufall
      from public.katalog_fragen_spiel
     where bereich = any (c_bereiche) and stufe in ('leicht', 'mittel', 'schwer') and zielgruppe = p_zielgruppe
       and (cardinality(v_izd) = 0 or edition = any (v_izd));

  loop
    v_ok := false;
    for v_versuch in 1 .. 40 loop
      -- schwer: područje s najvećim preostalim udjelom teških (malo slučajnosti)
      select x.bereich into v_schwer
        from (select bereich,
                     count(*) filter (where stufe = 'schwer')::numeric / count(*) as anteil
                from pg_temp._pool where not genutzt group by bereich) x
       where x.anteil > 0
       order by x.anteil * (0.8 + 0.4 * random()) desc
       limit 1;
      exit when v_schwer is null;

      -- mittel: područja bez lakih (obavezno) + ostala po udjelu srednjih, ukupno 2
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

      v_paket := '{}';
      v_basis := '{}';
      v_kurz := false;
      v_ok := true;
      foreach v_b in array c_bereiche loop
        v_stufe := case when v_b = v_schwer then 'schwer' when v_b = any (v_mittel) then 'mittel' else 'leicht' end;
        -- kratku listu štedimo: najviše jedna po paketu, i to samo ako nema obične
        select p.kat_id, p.basis, p.kurzliste into v_k
          from pg_temp._pool p
         where not p.genutzt and p.bereich = v_b and p.stufe = v_stufe
           and not (p.basis = any (v_basis))
           and (not v_kurz or not p.kurzliste)
         order by p.kurzliste, random()
         limit 1;
        if not found then
          v_ok := false;
          exit;
        end if;
        v_paket := v_paket || v_k.kat_id;
        v_basis := v_basis || v_k.basis;
        v_kurz := v_kurz or v_k.kurzliste;
      end loop;
      exit when v_ok;
    end loop;
    exit when not v_ok;

    v_nr := v_nr + 1;
    update pg_temp._pool set genutzt = true where kat_id = any (v_paket);
    insert into public.tag_pakete (spiel, zielgruppe, runde, nr, fragen) values (p_spiel, p_zielgruppe, v_runde, v_nr, v_paket);
  end loop;

  if v_nr = 0 then
    raise exception 'nijedan paket – ciljna skupina % nema dovoljno pitanja (bereit + freigabe) po područjima i težini', p_zielgruppe;
  end if;
  return v_nr;
end;
$$;

create or replace function public.tag_erstellen(p_spiel text, p_datum date, p_ersetzen boolean default false)
returns text
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_tr public.tag_trassen;
  v_offer bigint;
  v_paket text[];
  v_fragen jsonb;
  v_oeffentlich jsonb;
  v_full jsonb;
  v_public jsonb;
  v_rules text;
  v_versuch int := 0;
  v_zg text;
  v_sp text;
begin
  select zielgruppe into v_zg from public.spiele where id = p_spiel;
  if v_zg is null then return 'keine_zielgruppe'; end if;
  select sprache into v_sp from public.zielgruppen where id = v_zg;
  select * into v_tr from public.tag_trassen where spiel = p_spiel and datum = p_datum;
  if not found then return 'keine_trasse'; end if;

  select id into v_offer from public.daily_offers where country = p_spiel and game_date = p_datum;
  if v_offer is not null then
    if not p_ersetzen then return 'vorhanden'; end if;
    if exists (select 1 from public.journeys j where j.daily_offer_id = v_offer) then return 'gesperrt'; end if;
  end if;

  -- paket: Tag N = N-ti paket; nema ga → novi krug (s osvježenim težinama)
  loop
    select fragen into v_paket from public.tag_pakete where spiel = p_spiel and zielgruppe = v_zg order by runde, nr offset v_tr.tag - 1 limit 1;
    exit when v_paket is not null;
    v_versuch := v_versuch + 1;
    if v_versuch > 20 then raise exception 'nema paketa za Tag % (%)', v_tr.tag, p_spiel; end if;
    perform public.katalog_stufen_aktualisieren();
    perform public.pakete_erzeugen(p_spiel, v_zg);
  end loop;

  -- pitanja redom iz paketa; odgovori po rijetkosti (kao build-data: { n, a, s, j }) – rijetkost samo nad odgovorima toga pitanja
  select jsonb_agg(
           jsonb_build_object(
             'id', f.kat_id,
             'frage', ft.frage,
             'grenzen', coalesce(ft.grenzen, ''),
             'typ', coalesce(f.typ, 'geschlossen'),
             'bereich', coalesce(f.bereich, g.bereich),
             'schwierigkeit', coalesce(st.stufe, 'mittel'),
             'antworten', coalesce((
               select jsonb_agg(jsonb_strip_nulls(jsonb_build_object('k', x.code, 'n', x.name, 'a', to_jsonb(x.aliase), 's', x.s,
                                                                     'j', case when x.jackpot then 1 end))
                                order by x.s, x.name)
                 from (select a.code, t.name, t.aliase, a.jackpot,
                              case when t.pv_monat is null or coalesce(sum(t.pv_monat) over (), 0) <= 0 then 0.95
                                   else round(least(0.95, greatest(0.05, 1 - ln(1 + 100.0 * t.pv_monat / sum(t.pv_monat) over ()) / ln(101)))::numeric, 3)
                              end as s
                         from public.katalog_antworten a
                         join public.katalog_antworten_text t on t.edition = a.edition and t.code = a.code and t.sprache = v_sp
                        where a.edition = f.edition and a.frage_code = f.code and a.status <> 'Neaktivno' and a.aktiv) x), '[]'::jsonb))
           order by k.i)
    into v_fragen
    from unnest(v_paket) with ordinality k(kat_id, i)
    join public.katalog_fragen f on f.kat_id = k.kat_id
    join public.katalog_fragen_text ft on ft.edition = f.edition and ft.code = f.code and ft.sprache = v_sp
    left join public.katalog_gruppen g on g.edition = f.edition and g.kod = f.gruppe
    left join public.katalog_stufen st on st.kat_id = f.kat_id;
  if coalesce(jsonb_array_length(v_fragen), 0) <> 8 then
    raise exception 'Tag % (%): paket ima % pitanja s tekstom umjesto 8', v_tr.tag, p_spiel, coalesce(jsonb_array_length(v_fragen), 0);
  end if;

  -- javni dio: bez popisa odgovora, samo broj odgovora
  -- 61-03e: prazan popis antworten ostaje (kao dosad u buildu: antworten [] + anzahl_antworten) – ekran pitanja ga očekuje
  select jsonb_agg(x || jsonb_build_object('antworten', '[]'::jsonb, 'anzahl_antworten', jsonb_array_length(x -> 'antworten')) order by i)
    into v_oeffentlich
    from jsonb_array_elements(v_fragen) with ordinality e(x, i);

  -- oblik dana Sprinta 60 (format 3); trassen = premosnica za SQL funkcije koje još čitaju "von>ziel" (do 61-05)
  v_full := jsonb_build_object('tag', v_tr.tag, 'format', 3, 'von', v_tr.von, 'ziel', v_tr.ziel, 'trasse', v_tr.trasse,
                               'trassen', jsonb_build_object(v_tr.von || '>' || v_tr.ziel, v_tr.trasse), 'fragen', v_fragen);
  v_public := jsonb_set(v_full, '{fragen}', v_oeffentlich);

  -- verzija pravila: kao zadnji dan te igre (pravila se ne mijenjaju s danom)
  select o.rules_version into v_rules from public.daily_offers o where o.country = p_spiel order by o.game_date desc limit 1;

  perform public.upsert_day(jsonb_build_object(
    'country', p_spiel,
    'game_date', p_datum,
    'day_no', v_tr.tag,
    'stations', jsonb_build_array(v_tr.von, v_tr.ziel),
    'plan_version', left(md5(v_full::text), 12),
    'rules_version', coalesce(v_rules, 'db'),
    'status', 'published',
    'public_day', v_public,
    'full_day', v_full));

  -- kada je pitanje bilo u igri
  delete from public.katalog_objave where spiel = p_spiel and tag = v_tr.tag;
  insert into public.katalog_objave (edition, code, spiel, tag, datum)
  select f.edition, f.code, p_spiel, v_tr.tag, p_datum
    from unnest(v_paket) k(kat_id) join public.katalog_fragen f on f.kat_id = k.kat_id
  on conflict do nothing;

  return case when v_offer is null then 'neu' else 'ersetzt' end;
end;
$$;

-- stanje za admin: ciljna skupina igre, izdanja s brojem pitanja te skupine, paketi
create or replace function public.admin_zielgruppe_stand(p_spiel text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare
  v_zg text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  select zielgruppe into v_zg from public.spiele where id = p_spiel;
  return jsonb_build_object(
    'zielgruppe', v_zg,
    'name', (select name from public.zielgruppen where id = v_zg),
    'izdanja', (select to_jsonb(izdanja) from public.zielgruppen where id = v_zg),
    'pakete', (select count(*) from public.tag_pakete where spiel = p_spiel and zielgruppe = v_zg),
    'genutzt', (select coalesce(max(t.tag), 0) from public.tag_trassen t join public.daily_offers o on o.country = t.spiel and o.game_date = t.datum where t.spiel = p_spiel),
    'verfuegbar', coalesce((
      select jsonb_agg(jsonb_build_object('edition', e.edition, 'name', e.name,
                                          'fragen', (select count(*) from public.katalog_fragen_spiel f where f.edition = e.edition and f.zielgruppe = v_zg))
                       order by e.edition)
        from public.katalog_editionen e), '[]'::jsonb));
end;
$$;

create or replace function public.admin_zielgruppe_izdanja_setzen(p_zielgruppe text, p_izdanja text[])
returns void
language plpgsql security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  update public.zielgruppen set izdanja = coalesce(p_izdanja, '{}') where id = p_zielgruppe;
  if not found then raise exception 'nepoznata ciljna skupina %', p_zielgruppe; end if;
  perform public.admin_protokoll_schreiben('zielgruppe_izdanja', null, p_zielgruppe, jsonb_build_object('izdanja', p_izdanja));
end;
$$;

create or replace function public.admin_pakete_ersetzen(p_spiel text)
returns jsonb
language plpgsql security definer set search_path = ''
as $$
declare
  v_zg text;
  v_n int;
  v_behalten int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  select zielgruppe into v_zg from public.spiele where id = p_spiel;
  if v_zg is null then raise exception 'igra % nema ciljnu skupinu', p_spiel; end if;
  v_n := public.pakete_ersetzen(p_spiel, v_zg);
  select count(*) - v_n into v_behalten from public.tag_pakete where spiel = p_spiel and zielgruppe = v_zg;
  perform public.admin_protokoll_schreiben('pakete_ersetzt', null, p_spiel, jsonb_build_object('zielgruppe', v_zg, 'neu', v_n, 'behalten', v_behalten));
  return jsonb_build_object('neu', v_n, 'behalten', v_behalten);
end;
$$;

revoke all on function public.admin_zielgruppe_stand(text) from public, anon;
revoke all on function public.admin_zielgruppe_izdanja_setzen(text, text[]) from public, anon;
revoke all on function public.admin_pakete_ersetzen(text) from public, anon;
grant execute on function public.admin_zielgruppe_stand(text) to authenticated;
grant execute on function public.admin_zielgruppe_izdanja_setzen(text, text[]) to authenticated;
grant execute on function public.admin_pakete_ersetzen(text) to authenticated;

commit;
notify pgrst, 'reload schema';
select public.katalog_stufen_aktualisieren() as stufen;

-- Sprint 57-03 (9. 12. 2026, Kresimir: „sve se mora moći raditi kroz admin; ako nešto kao opcija nedostaje u adminu, tamo ga moramo dodati“):
-- nova glavna igra (karta) iz admina + koje ciljne skupine igraju koju kartu.
-- spiel_zielgruppen: ostale skupine (ne glavna) koje dobivaju pitanja dana na toj karti; tag_erstellen i upozorenja gledaju samo njih;
-- Plan pitanja skupinu sam povezuje s kartom. Postojeće stanje: de ↔ hr-HR.
begin;

create table if not exists public.spiel_zielgruppen (
  spiel      text not null references public.spiele (id) on update cascade on delete cascade,
  zielgruppe text not null references public.zielgruppen (id) on update cascade,
  primary key (spiel, zielgruppe)
);
alter table public.spiel_zielgruppen enable row level security;
drop policy if exists spiel_zielgruppen_lesen on public.spiel_zielgruppen;
create policy spiel_zielgruppen_lesen on public.spiel_zielgruppen for select to anon, authenticated using (true);
grant select on public.spiel_zielgruppen to anon, authenticated;
insert into public.spiel_zielgruppen (spiel, zielgruppe)
select s.id, z.id from public.spiele s join public.zielgruppen z on z.aktiv and z.id is distinct from s.zielgruppe
 where s.art = 'haupt' and s.aktiv
on conflict do nothing;

-- nova glavna igra (karta): neaktivna; reihenfolge iza postojećih (de ostaje prva – standard_spiel); Dan 1 od danas
create or replace function public.admin_spiel_neu(p jsonb)
returns text
language plpgsql security definer set search_path = '' as $$
declare
  v_id text := lower(btrim(coalesce(p ->> 'id', '')));
  v_tr jsonb := p -> 'trasse';
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if v_id !~ '^[a-z]{2}$' then raise exception 'admin:spiel_id'; end if;
  if exists (select 1 from public.spiele where id = v_id) then raise exception 'admin:spiel_vorhanden'; end if;
  if length(btrim(coalesce(p ->> 'name', ''))) not between 1 and 60 or length(btrim(coalesce(p ->> 'kurz', ''))) not between 1 and 30 then
    raise exception 'admin:spiel_name';
  end if;
  if coalesce(p ->> 'land', '') !~ '^[A-Z]{2}$' then raise exception 'admin:spiel_land'; end if;
  if coalesce(p ->> 'sprache', '') !~ '^[a-z]{2}-[A-Z]{2}$' then raise exception 'admin:spiel_sprache'; end if;
  if not exists (select 1 from pg_timezone_names where name = p ->> 'zeitzone') then raise exception 'admin:spiel_zeitzone'; end if;
  if (p ->> 'start') is null or (p ->> 'start')::date < public.game_today() then raise exception 'admin:spiel_start'; end if;
  if not exists (select 1 from public.zielgruppen where id = p ->> 'zielgruppe') then raise exception 'admin:spiel_zielgruppe'; end if;
  if jsonb_typeof(v_tr -> 'min_km') is distinct from 'number' or jsonb_typeof(v_tr -> 'max_km') is distinct from 'number'
     or jsonb_typeof(v_tr -> 'min_luft') is distinct from 'number'
     or (v_tr ->> 'min_km')::numeric < 50 or (v_tr ->> 'max_km')::numeric > 5000
     or (v_tr ->> 'min_km')::numeric >= (v_tr ->> 'max_km')::numeric
     or (v_tr ->> 'min_luft')::numeric <= 0 or (v_tr ->> 'min_luft')::numeric > (v_tr ->> 'max_km')::numeric then
    raise exception 'admin:spiel_trasse';
  end if;
  insert into public.spiele (id, name, kurz, art, premium, aktiv, reihenfolge, pfad, laender, sprache, zeitzone, start, trasse, land, zielgruppe)
  values (v_id, btrim(p ->> 'name'), btrim(p ->> 'kurz'), 'haupt', false, false,
          coalesce((select max(reihenfolge) from public.spiele), 0) + 1, '/' || v_id || '/', '{}', p ->> 'sprache', p ->> 'zeitzone',
          (p ->> 'start')::date,
          jsonb_build_object('min_km', (v_tr ->> 'min_km')::numeric, 'max_km', (v_tr ->> 'max_km')::numeric, 'min_luft', (v_tr ->> 'min_luft')::numeric),
          p ->> 'land', p ->> 'zielgruppe');
  perform public.admin_protokoll_schreiben('spiel', null, v_id, jsonb_build_object('spiel', v_id, 'neu', p));
  return v_id;
end;
$$;
revoke all on function public.admin_spiel_neu(jsonb) from public, anon;
grant execute on function public.admin_spiel_neu(jsonb) to authenticated;

-- postavke igre: + zemlja, glavna skupina, aktivna, skupine na karti (ostale – glavna se ne upisuje)
create or replace function public.admin_spiel_speichern(p_spiel text, p jsonb)
returns jsonb
language plpgsql security definer set search_path to 'public' as $function$
declare
  alt public.spiele;
  neu public.spiele;
  v_tr jsonb := p -> 'trasse';
  v_zg text;
  v_land text;
  v_aktiv boolean;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into alt from public.spiele where id = p_spiel for update;
  if alt.id is null then raise exception 'admin:netz_spiel'; end if;
  if length(btrim(coalesce(p ->> 'name', ''))) not between 1 and 60 or length(btrim(coalesce(p ->> 'kurz', ''))) not between 1 and 30 then
    raise exception 'admin:spiel_name';
  end if;
  if coalesce(p ->> 'sprache', '') !~ '^[a-z]{2}-[A-Z]{2}$' then raise exception 'admin:spiel_sprache'; end if;
  if not exists (select 1 from pg_timezone_names where name = p ->> 'zeitzone') then raise exception 'admin:spiel_zeitzone'; end if;
  if nullif(btrim(coalesce(p ->> 'einstieg', '')), '') !~ '^[a-z0-9-]{2,40}$' then raise exception 'admin:spiel_einstieg'; end if;
  if jsonb_typeof(v_tr -> 'min_km') is distinct from 'number' or jsonb_typeof(v_tr -> 'max_km') is distinct from 'number'
     or jsonb_typeof(v_tr -> 'min_luft') is distinct from 'number'
     or (v_tr ->> 'min_km')::numeric < 50 or (v_tr ->> 'max_km')::numeric > 5000
     or (v_tr ->> 'min_km')::numeric >= (v_tr ->> 'max_km')::numeric
     or (v_tr ->> 'min_luft')::numeric <= 0 or (v_tr ->> 'min_luft')::numeric > (v_tr ->> 'max_km')::numeric then
    raise exception 'admin:spiel_trasse';
  end if;
  v_land := coalesce(nullif(p ->> 'land', ''), alt.land);
  if v_land is not null and v_land !~ '^[A-Z]{2}$' then raise exception 'admin:spiel_land'; end if;
  v_zg := coalesce(nullif(p ->> 'zielgruppe', ''), alt.zielgruppe);
  if v_zg is not null and not exists (select 1 from public.zielgruppen where id = v_zg) then raise exception 'admin:spiel_zielgruppe'; end if;
  v_aktiv := coalesce((p ->> 'aktiv')::boolean, alt.aktiv);
  -- aktivna glavna igra treba mrežu i glavnu skupinu (inače dani ne mogu nastati)
  if v_aktiv and alt.art = 'haupt' and (v_zg is null or not exists (select 1 from public.netz_orte o where o.spiel = p_spiel and o.aktiv)) then
    raise exception 'admin:spiel_nicht_bereit';
  end if;

  update public.spiele set
    name = btrim(p ->> 'name'), kurz = btrim(p ->> 'kurz'), sprache = p ->> 'sprache', zeitzone = p ->> 'zeitzone',
    einstieg = nullif(btrim(coalesce(p ->> 'einstieg', '')), ''),
    trasse = jsonb_build_object('min_km', (v_tr ->> 'min_km')::numeric, 'max_km', (v_tr ->> 'max_km')::numeric, 'min_luft', (v_tr ->> 'min_luft')::numeric),
    land = v_land, zielgruppe = v_zg, aktiv = v_aktiv
  where id = p_spiel
  returning * into neu;

  if p ? 'gruppen' and jsonb_typeof(p -> 'gruppen') = 'array' then
    delete from public.spiel_zielgruppen sz
     where sz.spiel = p_spiel and not (sz.zielgruppe in (select jsonb_array_elements_text(p -> 'gruppen')));
    insert into public.spiel_zielgruppen (spiel, zielgruppe)
    select p_spiel, g from jsonb_array_elements_text(p -> 'gruppen') g
     where g is distinct from v_zg and exists (select 1 from public.zielgruppen z where z.id = g)
    on conflict do nothing;
  end if;

  perform public.admin_protokoll_schreiben('spiel', null, p_spiel, jsonb_build_object('spiel', p_spiel,
    'alt', jsonb_build_object('name', alt.name, 'kurz', alt.kurz, 'sprache', alt.sprache, 'zeitzone', alt.zeitzone, 'einstieg', alt.einstieg, 'trasse', alt.trasse,
                              'land', alt.land, 'zielgruppe', alt.zielgruppe, 'aktiv', alt.aktiv),
    'neu', jsonb_build_object('name', neu.name, 'kurz', neu.kurz, 'sprache', neu.sprache, 'zeitzone', neu.zeitzone, 'einstieg', neu.einstieg, 'trasse', neu.trasse,
                              'land', neu.land, 'zielgruppe', neu.zielgruppe, 'aktiv', neu.aktiv, 'gruppen', p -> 'gruppen')));
  return public.admin_netz(p_spiel);
end;
$function$;

create or replace function public.tag_erstellen(p_spiel text, p_datum date, p_ersetzen boolean default false)
returns text
language plpgsql security definer set search_path = '' as $$
declare
  v_tr public.tag_trassen;
  v_offer bigint;
  v_neu bigint;
  v_paket text[];
  v_runde int;
  v_nr int;
  v_fragen jsonb;
  v_full jsonb;
  v_public jsonb;
  v_rules text;
  v_versuch int := 0;
  v_zg text;
  v_sp text;
  v_g record;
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
    select runde, nr, fragen into v_runde, v_nr, v_paket from public.tag_pakete
     where spiel = p_spiel and zielgruppe = v_zg order by runde, nr offset v_tr.tag - 1 limit 1;
    exit when v_paket is not null;
    v_versuch := v_versuch + 1;
    if v_versuch > 20 then raise exception 'nema paketa za Tag % (%)', v_tr.tag, p_spiel; end if;
    perform public.katalog_stufen_aktualisieren();
    perform public.pakete_erzeugen(p_spiel, v_zg);
  end loop;

  v_fragen := public.tag_fragen_bauen(v_paket, v_sp);
  if coalesce(jsonb_array_length(v_fragen), 0) <> 8 then
    raise exception 'Tag % (%): paket ima % pitanja s tekstom umjesto 8', v_tr.tag, p_spiel, coalesce(jsonb_array_length(v_fragen), 0);
  end if;

  v_full := jsonb_build_object('tag', v_tr.tag, 'format', 3, 'von', v_tr.von, 'ziel', v_tr.ziel, 'trasse', v_tr.trasse,
                               'trassen', jsonb_build_object(v_tr.von || '>' || v_tr.ziel, v_tr.trasse), 'fragen', v_fragen);
  v_public := jsonb_set(v_full, '{fragen}', public.tag_fragen_oeffentlich(v_fragen));

  select o.rules_version into v_rules from public.daily_offers o where o.country = p_spiel order by o.game_date desc limit 1;

  v_neu := public.upsert_day(jsonb_build_object(
    'country', p_spiel,
    'game_date', p_datum,
    'day_no', v_tr.tag,
    'stations', jsonb_build_array(v_tr.von, v_tr.ziel),
    'plan_version', left(md5(v_full::text), 12),
    'rules_version', coalesce(v_rules, 'db'),
    'status', 'published',
    'public_day', v_public,
    'full_day', v_full));

  perform public.tag_gruppe_speichern(v_neu, v_zg, v_runde, v_nr, v_paket, v_fragen);

  -- aktivne ostale skupine: samo ako za taj dan još nemaju pitanja (74-05)
  for v_g in select z.id from public.zielgruppen z
              where z.aktiv and z.id <> v_zg
                and exists (select 1 from public.spiel_zielgruppen sz where sz.spiel = p_spiel and sz.zielgruppe = z.id) -- 57-03: samo skupine ove karte
              order by z.sortierung loop
    begin
      perform public.tag_gruppe_erstellen(p_spiel, p_datum, v_g.id, false);
    exception when others then
      raise warning 'tag_erstellen % %: skupina % – %', p_spiel, p_datum, v_g.id, sqlerrm;
    end;
  end loop;

  return case when v_offer is null then 'neu' else 'ersetzt' end;
end;
$$;

create or replace function public.admin_plan_anwenden(p_spiel text, p_zielgruppe text, p_izdanja text[], p_ab date, p_tage int)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v_p jsonb;
  v_ab date;
  v_bis date;
  v_start int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  v_p := public.plan_rechnen(p_spiel, p_zielgruppe, p_izdanja, p_ab, p_tage);
  v_ab := (v_p ->> 'ab')::date;
  v_bis := (v_p ->> 'bis')::date;

  update public.zielgruppen set izdanja = (select array_agg(distinct x order by x) from unnest(p_izdanja) x), aktiv = true
   where id = p_zielgruppe;
  -- 57-03: skupina igra ovu kartu (glavna skupina igre ne treba redak)
  if not (v_p ->> 'haupt')::boolean then
    insert into public.spiel_zielgruppen (spiel, zielgruppe) values (p_spiel, p_zielgruppe) on conflict do nothing;
  end if;

  if (v_p ->> 'haupt')::boolean then
    -- glavna skupina: Tag N = N-ti paket → paketi od prvog dana plana iznova (dane zamjenjuje admin_plan_tage)
    select t.tag into v_start from public.tag_trassen t where t.spiel = p_spiel and t.datum = v_ab;
    if v_start is null then raise exception 'plan:keine_trasse'; end if;
    delete from public.tag_pakete p
     using (select runde, nr, row_number() over (order by runde, nr) as pos
              from public.tag_pakete where spiel = p_spiel and zielgruppe = p_zielgruppe) x
     where p.spiel = p_spiel and p.zielgruppe = p_zielgruppe and p.runde = x.runde and p.nr = x.nr and x.pos >= v_start;
    perform public.katalog_stufen_aktualisieren();
    perform public.pakete_erzeugen(p_spiel, p_zielgruppe);
  else
    delete from public.daily_offer_gruppe g
     using public.daily_offers o
     where o.id = g.daily_offer_id and o.country = p_spiel and g.zielgruppe = p_zielgruppe and o.game_date between v_ab and v_bis
       and not exists (select 1 from public.journeys j where j.daily_offer_id = o.id and j.zielgruppe = p_zielgruppe);
    delete from public.katalog_objave k where k.spiel = p_spiel and k.zielgruppe = p_zielgruppe and k.datum between v_ab and v_bis
       and not exists (select 1 from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id
                        where o.country = p_spiel and o.game_date = k.datum and g.zielgruppe = p_zielgruppe);
    perform public.pakete_ersetzen(p_spiel, p_zielgruppe);
  end if;

  perform public.admin_protokoll_schreiben('plan_angewendet', null, p_spiel || ' ' || p_zielgruppe,
    jsonb_build_object('izdanja', p_izdanja, 'ab', v_ab, 'bis', v_bis));
  return v_p;
end;
$$;

create or replace function public.admin_gruppen_luecken(p_spiel text)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not public.admin_spiel_erlaubt(p_spiel) then raise exception 'admin:spiel'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object('zielgruppe', x.id, 'name', x.name, 'tage', x.n, 'ab', x.ab) order by x.sortierung)
      from (select z.id, z.name, z.sortierung, count(*) as n, min(o.game_date) as ab
              from public.zielgruppen z
              join public.daily_offers o on o.country = p_spiel and o.game_date >= public.game_today()
              join public.spiele s on s.id = p_spiel
             where z.aktiv and z.id is distinct from s.zielgruppe
               and exists (select 1 from public.spiel_zielgruppen sz where sz.spiel = p_spiel and sz.zielgruppe = z.id) -- 57-03
               and not exists (select 1 from public.daily_offer_gruppe g where g.daily_offer_id = o.id and g.zielgruppe = z.id)
             group by z.id, z.name, z.sortierung) x), '[]'::jsonb);
end;
$$;

CREATE OR REPLACE FUNCTION public.admin_netz(p_spiel text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.spiele where id = p_spiel) then raise exception 'admin:netz_spiel'; end if;
  return jsonb_build_object(
    'spiel', (select jsonb_build_object('id', s.id, 'name', s.name, 'kurz', coalesce(s.kurz, s.name), 'pfad', s.pfad, 'einstieg', s.einstieg,
                                        'domain', s.domain, 'start', s.start, 'sprache', s.sprache, 'zeitzone', s.zeitzone, 'trasse', s.trasse,
                                        -- 57-03: zemlja karte, glavna ciljna skupina, aktivna, skupine na ovoj karti
                                        'land', s.land, 'zielgruppe', s.zielgruppe, 'aktiv', s.aktiv,
                                        'gruppen', coalesce((select jsonb_agg(sz.zielgruppe order by sz.zielgruppe) from public.spiel_zielgruppen sz where sz.spiel = s.id), '[]'::jsonb))
              from public.spiele s where s.id = p_spiel),
    'orte', coalesce((select jsonb_agg(jsonb_build_object('id', o.id, 'name', o.name, 'typ', o.typ, 'lat', o.lat, 'lon', o.lon, 'land', o.land,
                                         'einwohner_tsd', o.einwohner_tsd, 'wikipedia', o.wikipedia, 'wikidata', o.wikidata, 'endpunkt', o.endpunkt,
                                         'einwohner', o.einwohner, 'einwohner_stand', o.einwohner_stand, 'hoehe_m', o.hoehe_m, 'bild_datei', o.bild_datei,
                                         'bild_autor', o.bild_autor, 'bild_lizenz', o.bild_lizenz, 'bild_lizenz_url', o.bild_lizenz_url, 'bild_seite', o.bild_seite,
                                         'bild_freigabe', o.bild_freigabe, 'aktiv', o.aktiv,
                                         'reihenfolge', o.reihenfolge, 'geaendert', o.geaendert)
                                       order by o.reihenfolge nulls last, o.id)
                      from public.netz_orte o where o.spiel = p_spiel), '[]'::jsonb),
    'kanten', coalesce((select jsonb_agg(jsonb_build_array(k.a, k.b, k.km) order by k.a, k.b)
                        from public.netz_kanten k where k.spiel = p_spiel), '[]'::jsonb),
    -- 64-03a: tekstovi kolodvora po jeziku { "<kolodvor>": { "<jezik>": { gruss, text, qa } } }
    'texte', coalesce((select jsonb_object_agg(t.ort, t.j) from (
                 select x.ort, jsonb_object_agg(x.sprache, jsonb_build_object('name', x.name, 'gruss', x.gruss, 'text', x.text, 'qa', x.qa)) j
                 from public.netz_texte x where x.spiel = p_spiel group by x.ort) t), '{}'::jsonb),
    'verlauf', coalesce((select jsonb_agg(jsonb_build_object('am', p.am, 'wer', p.admin_email, 'aktion', p.aktion, 'ziel', p.ziel, 'daten', p.daten)
                                          order by p.id desc)
                         from (select * from public.admin_protokoll
                               where aktion in ('netz', 'spiel') and daten ->> 'spiel' = p_spiel order by id desc limit 30) p), '[]'::jsonb)
  );
end;
$function$;

commit;

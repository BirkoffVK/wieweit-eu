-- Sprint 64-01a (Kresimir 5. 12. 2026: Supabase = jedini izvor istine): pravila igre iz content/regeln.yaml u bazu.
--   spiel_regeln               – jedan redak po igri: pravila kao jsonb (isti oblik kao dosad „regeln“ u spiel.json)
--   spiel_regeln_lesen()        – javno čitanje (build igre; igra bez prijave) → { "<igra>": { …pravila } }
--   admin_regeln()              – admin: pravila svih igara + posljednje promjene iz dnevnika
--   admin_regeln_speichern()    – admin: provjera i spremanje; stara i nova vrijednost idu u admin_protokoll
-- Edge funkcija fahrt čita tablicu izravno (60 s cache) – promjena vrijedi za bodovanje od sljedeće vožnje, bez deploya.
-- Prikaz u igri (vozila, vrijeme) dolazi iz builda igre (build-data čita bazu) → 64-01b: igra čita bazu i pri pokretanju.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno – postojeća pravila se ne prepisuju).

create table if not exists public.spiel_regeln (
  spiel text primary key references public.spiele (id) on delete cascade,
  regeln jsonb not null,
  geaendert timestamptz not null default now()
);
alter table public.spiel_regeln enable row level security;
revoke all on table public.spiel_regeln from public, anon, authenticated;
comment on table public.spiel_regeln is '64-01a: pravila igre po izdanju (vozila, vrijeme, cilj, radar, rijetkost) – izvor istine; uređuje admin Betrieb › Regeln';

-- prvo punjenje: današnje vrijednosti iz content/regeln.yaml (odluke 16.–20. 11. 2026, Sprint 09e, Sprint 60)
insert into public.spiel_regeln (spiel, regeln)
select s.id, $j${"zeit_pro_frage_s":30,"lesezeit_s":5,"fehlversuch_km":0,"ziel_km":1000,"fahrzeuge":[{"id":"zu_fuss","name":"zu Fuß","emoji":"🚶","ab_seltenheit":0,"km":15,"farbe":"#8A949A"},{"id":"fahrrad","name":"Fahrrad","emoji":"🚲","ab_seltenheit":0.15,"km":30,"farbe":"#3FAD6A"},{"id":"bus","name":"Bus","emoji":"🚌","ab_seltenheit":0.3,"km":50,"farbe":"#2A8DB0"},{"id":"auto","name":"Auto","emoji":"🚗","ab_seltenheit":0.45,"km":70,"farbe":"#E8743B"},{"id":"zug","name":"Zug","emoji":"🚆","ab_seltenheit":0.6,"km":90,"farbe":"#D64545"},{"id":"schnellzug","name":"Schnellzug","emoji":"🚄","ab_seltenheit":0.75,"km":110,"farbe":"#9B5DE5"},{"id":"flugzeug","name":"Flugzeug","emoji":"✈️","ab_seltenheit":0.9,"km":125,"farbe":"#F4B41E"}],"jackpot":{"id":"rakete","name":"Rakete","emoji":"🚀","km":175,"farbe":"#FF4FA3"},"radar_ab_km":1100,"radar_km":-50,"km_anteil_min":0.015,"km_anteil_max":0.125,"seltenheit_min_fahrten":50,"seltenheit_k":100,"fragen_pro_tag":8}$j$::jsonb
from public.spiele s
where s.art = 'haupt'
on conflict (spiel) do nothing;

-- javno čitanje: pravila nisu tajna (igra ih prikazuje); build igre ih čita s javnim ključem
create or replace function public.spiel_regeln_lesen()
returns jsonb
language sql stable security definer set search_path = public
as $$
  select coalesce(jsonb_object_agg(spiel, regeln), '{}'::jsonb) from public.spiel_regeln;
$$;
revoke all on function public.spiel_regeln_lesen() from public;
grant execute on function public.spiel_regeln_lesen() to anon, authenticated, service_role;

create or replace function public.admin_regeln()
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'spiele', coalesce((select jsonb_agg(jsonb_build_object('spiel', r.spiel, 'name', s.name, 'regeln', r.regeln, 'geaendert', r.geaendert)
                                         order by s.reihenfolge, r.spiel)
                          from public.spiel_regeln r join public.spiele s on s.id = r.spiel), '[]'::jsonb),
    'verlauf', coalesce((select jsonb_agg(jsonb_build_object('am', p.am, 'wer', p.admin_email, 'spiel', p.ziel, 'geaendert', p.daten -> 'geaendert')
                                          order by p.id desc)
                           from (select * from public.admin_protokoll where aktion = 'regeln' order by id desc limit 30) p), '[]'::jsonb)
  );
end;
$$;
revoke all on function public.admin_regeln() from public, anon;
grant execute on function public.admin_regeln() to authenticated;

-- provjera: brojevi u razumnim granicama, vozila poredana po rijetkosti (prvo od 0), boje #RRGGBB.
-- Greške su kodovi admin:<kod> → tekst admin.app_fehler_<kod> u adminu.
create or replace function public.admin_regeln_speichern(p_spiel text, p_regeln jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  alt jsonb;
  f jsonb;
  vorher numeric := -1;
  n int := 0;
  diff jsonb := '{}'::jsonb;
  k text;
  -- ključ → [min, max]
  grenzen constant jsonb := '{"zeit_pro_frage_s":[5,300],"lesezeit_s":[0,60],"fehlversuch_km":[-500,500],"ziel_km":[100,5000],
    "radar_ab_km":[100,10000],"radar_km":[-1000,0],"km_anteil_min":[0,1],"km_anteil_max":[0,1],
    "seltenheit_min_fahrten":[1,100000],"seltenheit_k":[1,100000],"fragen_pro_tag":[1,20]}';
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select regeln into alt from public.spiel_regeln where spiel = p_spiel for update;
  if alt is null then raise exception 'admin:regeln_spiel'; end if;
  if jsonb_typeof(p_regeln) is distinct from 'object' then raise exception 'admin:regeln_form'; end if;

  for k in select jsonb_object_keys(grenzen) loop
    if jsonb_typeof(p_regeln -> k) is distinct from 'number'
       or (p_regeln ->> k)::numeric < (grenzen -> k ->> 0)::numeric
       or (p_regeln ->> k)::numeric > (grenzen -> k ->> 1)::numeric then
      raise exception 'admin:regeln_wert' using detail = k;
    end if;
  end loop;
  if (p_regeln ->> 'km_anteil_min')::numeric >= (p_regeln ->> 'km_anteil_max')::numeric then raise exception 'admin:regeln_anteil'; end if;
  if (p_regeln ->> 'radar_ab_km')::numeric <= (p_regeln ->> 'ziel_km')::numeric then raise exception 'admin:regeln_radar'; end if;

  if jsonb_typeof(p_regeln -> 'fahrzeuge') is distinct from 'array' or jsonb_array_length(p_regeln -> 'fahrzeuge') < 2 then raise exception 'admin:regeln_fahrzeuge'; end if;
  for f in select * from jsonb_array_elements(p_regeln -> 'fahrzeuge') loop
    n := n + 1;
    if coalesce(f ->> 'id', '') !~ '^[a-z][a-z0-9_]{1,30}$' or coalesce(f ->> 'name', '') = '' or coalesce(f ->> 'emoji', '') = ''
       or coalesce(f ->> 'farbe', '') !~ '^#[0-9A-Fa-f]{6}$' or jsonb_typeof(f -> 'km') is distinct from 'number' or (f ->> 'km')::numeric <= 0
       or jsonb_typeof(f -> 'ab_seltenheit') is distinct from 'number' then
      raise exception 'admin:regeln_fahrzeuge';
    end if;
    -- poredak: rijetkost raste, prvo vozilo od 0
    if (n = 1 and (f ->> 'ab_seltenheit')::numeric <> 0) or (f ->> 'ab_seltenheit')::numeric <= vorher
       or (f ->> 'ab_seltenheit')::numeric >= 1 then
      raise exception 'admin:regeln_reihenfolge';
    end if;
    vorher := (f ->> 'ab_seltenheit')::numeric;
  end loop;
  f := p_regeln -> 'jackpot';
  if jsonb_typeof(f) is distinct from 'object' or coalesce(f ->> 'id', '') !~ '^[a-z][a-z0-9_]{1,30}$' or coalesce(f ->> 'emoji', '') = ''
     or coalesce(f ->> 'farbe', '') !~ '^#[0-9A-Fa-f]{6}$' or jsonb_typeof(f -> 'km') is distinct from 'number' or (f ->> 'km')::numeric <= 0 then
    raise exception 'admin:regeln_fahrzeuge';
  end if;

  -- u dnevnik samo promijenjeni ključevi (staro → novo)
  for k in select jsonb_object_keys(alt || p_regeln) loop
    if (alt -> k) is distinct from (p_regeln -> k) then
      diff := diff || jsonb_build_object(k, jsonb_build_object('alt', alt -> k, 'neu', p_regeln -> k));
    end if;
  end loop;
  if diff = '{}'::jsonb then return public.admin_regeln(); end if;

  update public.spiel_regeln set regeln = p_regeln, geaendert = now() where spiel = p_spiel;
  perform public.admin_protokoll_schreiben('regeln', null, p_spiel, jsonb_build_object('geaendert', diff));
  return public.admin_regeln();
end;
$$;
revoke all on function public.admin_regeln_speichern(text, jsonb) from public, anon;
grant execute on function public.admin_regeln_speichern(text, jsonb) to authenticated;

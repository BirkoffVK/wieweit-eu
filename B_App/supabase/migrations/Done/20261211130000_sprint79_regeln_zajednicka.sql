-- Sprint 79 (Kresimir 11. 12. 2026: „većina pravila, tj. sva osim udaljenosti za generiranje trasa, ista su za sve igre … jedan skup pravila za
-- sve i za pojedinu kartu samo udaljenosti za generator mreže i trasa“): pravila igre = JEDAN zapis (public.regeln). Udaljenosti za generator
-- ruta ostaju po karti (karte.trasse: min_km, max_km, min_luft). spiel_regeln postaje pogled (svaka igra × zajednička pravila), pa igra, Edge
-- (regelnLaden), Worker i baza čitaju kao i dosad – bez deploya. Sve 4 igre imale su ionako ista pravila (1 različit zapis).
begin;
create table if not exists public.regeln (
  id        boolean primary key default true check (id),
  regeln    jsonb not null,
  geaendert timestamptz not null default now()
);
comment on table public.regeln is 'Sprint 79: zajednička pravila svih igara (vrijeme, bodovanje, radar, rijetkost, vozila); po karti samo karte.trasse';
insert into public.regeln (id, regeln, geaendert)
select true, regeln, geaendert from public.spiel_regeln order by (spiel = 'IG001-K-DE-L-de') desc, geaendert desc limit 1
on conflict (id) do nothing;
alter table public.regeln enable row level security;
revoke all on public.regeln from anon, authenticated;
grant select on public.regeln to service_role;
create trigger inhalt_verzija_regeln after insert or update or delete or truncate on public.regeln
  for each statement execute function public.inhalt_verzija_hoch('regeln');

drop table public.spiel_regeln;
create view public.spiel_regeln as
  select i.kod as spiel, r.regeln, r.geaendert from public.igre i cross join public.regeln r;
comment on view public.spiel_regeln is 'Sprint 79: zajednička pravila (public.regeln) za svaku igru – samo čitanje';
revoke all on public.spiel_regeln from anon, authenticated;
grant select on public.spiel_regeln to service_role;

drop function if exists public.admin_regeln_kopieren(text, text);

create or replace function public.admin_regeln()
 returns jsonb
 language plpgsql stable security definer set search_path to 'public'
as $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    -- 79: jedan skup za sve igre; 'spiele' ostaje za stare pozive (svaka igra s istim pravilima)
    'regeln', (select regeln from public.regeln where id),
    'geaendert', (select geaendert from public.regeln where id),
    'spiele', coalesce((select jsonb_agg(jsonb_build_object('spiel', r.spiel, 'name', i.naziv, 'regeln', r.regeln, 'geaendert', r.geaendert)
                                         order by i.reihenfolge, r.spiel)
                          from public.spiel_regeln r join public.igre i on i.kod = r.spiel), '[]'::jsonb),
    'verlauf', coalesce((select jsonb_agg(jsonb_build_object('am', p.am, 'wer', p.admin_email, 'spiel', p.ziel, 'geaendert', p.daten -> 'geaendert')
                                          order by p.id desc)
                           from (select * from public.admin_protokoll where aktion = 'regeln' order by id desc limit 30) p), '[]'::jsonb)
  );
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_regeln_speichern(p_spiel text, p_regeln jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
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
  select regeln into alt from public.regeln where id for update; -- 79: jedan skup za sve igre (p_spiel se ne koristi)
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

  update public.regeln set regeln = p_regeln, geaendert = now() where id;
  perform public.admin_protokoll_schreiben('regeln', null, 'sve igre', jsonb_build_object('geaendert', diff));
  return public.admin_regeln();
end;
$function$
;
commit;

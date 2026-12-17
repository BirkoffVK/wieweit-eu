-- Sprint 96-13 (Kresimir 17. 12. 2026): „malta, island i luxemburg … ne možemo pronaći dovoljno trasa … predlažem da igraju na
-- pripadnim IR ligama ali svoja nacionalna pitanja“. Nacionalna liga zemlje vozi na karti svoje IR lige (rute, kolodvori, karta, raspored
-- – sve po igre.karta), a liga ostaje zemlja: igre.zemlja (kod igre, naziv, putanja /mt/, zastava, KO / IR po zemlji).
--   karte.nac_karta – karta na kojoj vozi nacionalna liga zemlje (null = vlastita karta); bira se u čarobnjaku nacionalnih liga, korak Karta
--   igre.zemlja     – zemlja nacionalne lige kad vozi na tuđoj karti (null = igre.karta)
-- MT → IR-APEN, IS → IR-NORD, LU → IR-BENELUX (LU još nema igru – čarobnjak je složi na IR-BENELUX).

alter table public.karte add column if not exists nac_karta text references public.karte (kod);
comment on column public.karte.nac_karta is '96-13: nacionalna liga ove zemlje vozi na ovoj karti (IR liga); null = vlastita karta';
alter table public.igre add column if not exists zemlja text references public.karte (kod);
comment on column public.igre.zemlja is '96-13: zemlja nacionalne lige koja vozi na karti IR lige (igre.karta); null = igre.karta';

-- kod i jedinstvenost po zemlji lige (IG032-K-MT-L-en ostaje i na karti IR-APEN)
alter table public.igre drop constraint if exists igre_kod_slozen;
alter table public.igre add constraint igre_kod_slozen
  check (kod = 'IG' || lpad(nr::text, 3, '0') || '-K-' || coalesce(zemlja, karta) || '-L-' || jezik);
alter table public.igre drop constraint if exists igre_karta_jezik;
create unique index if not exists igre_karta_jezik on public.igre ((coalesce(zemlja, karta)), jezik, razina);

CREATE OR REPLACE FUNCTION public.igre_liste()
 RETURNS jsonb
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object(
           'id', i.kod, 'name', i.naziv, 'kurz', coalesce(i.kurz, i.naziv), 'art', 'haupt',
           'pfad', '/' || lower(coalesce(i.zemlja, k.kod)) || case when i.razina = 'ko' and k.kod not like 'KO-%' then '-zaj' else '' end || '/', 'einstieg', i.einstieg,
           'start', '', 'sprache', coalesce(j.ui_sprache, i.jezik), 'zeitzone', k.zeitzone, 'land', coalesce(i.zemlja, k.kod),
           'karta', k.kod, 'jezik', i.jezik, 'prvi_dan_nr', i.prvi_dan_nr, 'quelle', i.quellen -> 0 ->> 'quelle', 'razina', i.razina, 'znak', i.znak,
           'laender', case when i.razina = 'ir' or k.kod like 'KO-%' then to_jsonb(public.karta_laender(k.kod)) end,
           'sprachen', (select jsonb_agg(coalesce(js.ui_sprache, u.x) order by u.n)
                          from unnest(public.igra_jezici(i.kod)) with ordinality u(x, n)
                          left join public.jezici js on js.kod = u.x)))
         order by i.reihenfolge, i.nr), '[]'::jsonb)
    from public.igre i join public.karte k on k.kod = i.karta join public.jezici j on j.kod = i.jezik
   where i.aktiv and k.aktiv;
$function$;

CREATE OR REPLACE FUNCTION public.igra_fuer_geraet(p_geraet text[])
 RETURNS text
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v text;
  v_norm text;
  v_land text;
  v_jezik text;
  v_igra text;
  v_kand text[];
begin
  foreach v in array coalesce(p_geraet, '{}') loop
    v_norm := lower(replace(coalesce(v, ''), '_', '-'));
    v_land := upper(split_part(v_norm, '-', 2));
    -- kandidati: jezik čija oznaka uređaja točno odgovara, zatim jezik osnovne oznake (prvi dio)
    v_kand := array(
      select j.kod from public.jezici j, unnest(j.geraet) g where lower(g) = v_norm
      union all
      select j.kod from public.jezici j, unnest(j.geraet) g where lower(g) = split_part(v_norm, '-', 1));
    foreach v_jezik in array v_kand loop
      -- 81-01: osnovni jezik igre ili dodatni jezik njezina izvora
      select i.kod into v_igra from public.igre i join public.karte k on k.kod = i.karta
       where i.aktiv and k.aktiv and v_jezik = any (public.igra_jezici(i.kod))
       order by (coalesce(i.zemlja, i.karta) = v_land) desc, (coalesce(i.razina, 'nac') = 'nac') desc, (i.jezik = v_jezik) desc, i.reihenfolge, i.nr limit 1;
      if v_igra is not null then return v_igra; end if;
    end loop;
  end loop;
  select i.kod into v_igra from public.igre i join public.karte k on k.kod = i.karta
   where i.aktiv and k.aktiv and i.jezik = 'en' order by (coalesce(i.razina, 'nac') = 'nac') desc, i.reihenfolge, i.nr limit 1;
  return coalesce(v_igra, (select kod from public.igre where aktiv order by reihenfolge, nr limit 1));
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_igra_neu(p_karta text, p_jezik text, p_naziv text DEFAULT NULL::text, p_razina text DEFAULT NULL::text)
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v_nr int;
  v_kod text;
  v_voznja text;
  v_razina text := coalesce(nullif(btrim(p_razina), ''), case when upper(p_karta) like 'IR-%' then 'ir' when upper(p_karta) like 'KO-%' then 'ko' else 'nac' end); -- 87-14a
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select coalesce(max(nr), 0) + 1 into v_nr from public.igre;
  -- 96-13: nacionalna liga zemlje s kartom IR lige (karte.nac_karta) vozi na toj karti; kod i zemlja ostaju zemlja lige
  if v_razina = 'nac' then select nac_karta into v_voznja from public.karte where kod = upper(p_karta); end if;
  v_kod := 'IG' || lpad(v_nr::text, 3, '0') || '-K-' || upper(p_karta) || '-L-' || lower(p_jezik);
  insert into public.igre (kod, nr, karta, zemlja, jezik, naziv, kurz, razina)
  values (v_kod, v_nr, coalesce(v_voznja, upper(p_karta)), case when v_voznja is not null then upper(p_karta) end, lower(p_jezik), coalesce(nullif(btrim(p_naziv), ''), v_kod), coalesce(nullif(btrim(p_naziv), ''), v_kod), v_razina);
  return v_kod;
end;
$function$;

-- izbor u čarobnjaku (korak Karta): postavlja kartu zemlje i premješta postojeće nacionalne igre zemlje
create or replace function public.admin_karta_nac_karta(p_karta text, p_nac text)
returns void
language plpgsql
security definer
set search_path to ''
as $$
declare
  v_k text := upper(p_karta);
  v_n text := nullif(upper(btrim(coalesce(p_nac, ''))), '');
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if v_n is not null and not exists (select 1 from public.karte where kod = v_n and kod like 'IR-%') then
    raise exception 'karta: %', v_n;
  end if;
  update public.karte set nac_karta = v_n where kod = v_k;
  update public.igre set karta = coalesce(v_n, v_k), zemlja = case when v_n is not null then v_k end
   where razina = 'nac' and coalesce(zemlja, karta) = v_k;
end;
$$;
revoke all on function public.admin_karta_nac_karta(text, text) from public, anon;
grant execute on function public.admin_karta_nac_karta(text, text) to authenticated;

update public.karte set nac_karta = x.n from (values ('MT', 'IR-APEN'), ('IS', 'IR-NORD'), ('LU', 'IR-BENELUX')) x(k, n) where kod = x.k;
update public.igre i set karta = k.nac_karta, zemlja = k.kod
  from public.karte k where k.nac_karta is not null and i.razina = 'nac' and i.karta = k.kod;

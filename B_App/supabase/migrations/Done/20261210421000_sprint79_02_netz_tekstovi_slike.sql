-- Sprint 79-02 / 79-03 (Kresimir 10. 12. 2026: „ja radim sam“; AI samo kao prompt za kopiranje):
-- 1) admin_netz_offen_karta – kao admin_netz_offen, ali samo jedna karta: kolodvori bez teksta na traženom jeziku; izvor = tekst na jeziku karte
--    (i de/hr/en ako postoje). Za izvorne tekstove (jezik karte) vraća sve kolodvore bez teksta, s člankom Wikipedije i brojem stanovnika.
-- 2) admin_netz_bild_setzen – slika i činjenice kolodvora iz Wikidate / Commonsa (čarobnjak Nova karta › Slike) i odobrenje slike.

create or replace function public.admin_netz_offen_karta(p_karta text, p_sprache text, p_limit int default 40)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  v_jezik text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_sprache is null or p_sprache !~ '^[a-z]{2}$' then raise exception 'admin:sprache'; end if;
  select jezik into v_jezik from public.karte where kod = p_karta;
  if v_jezik is null then raise exception 'admin:netz_spiel'; end if;
  return jsonb_build_object(
    'jezik', v_jezik,
    'zeilen', coalesce((select jsonb_agg(z order by r) from (
        select o.reihenfolge r, jsonb_build_object(
                 'code', 'N:' || o.karta || ':' || o.id,
                 'name', o.name,
                 'wikipedia', o.wikipedia,
                 'einwohner', o.einwohner,
                 'texte', (select jsonb_object_agg(q.sprache, q.text) from public.netz_texte q
                            where q.karta = o.karta and q.ort = o.id and q.text <> '' and q.sprache in (v_jezik, 'de', 'hr', 'en') and q.sprache <> p_sprache)) z
          from public.netz_orte o
         where o.karta = p_karta and o.aktiv
           and not exists (select 1 from public.netz_texte t where t.karta = o.karta and t.ort = o.id and t.sprache = p_sprache and t.text <> '')
           -- prijevod samo kad postoji izvorni tekst; izvorni tekst (jezik karte) za sve
           and (p_sprache = v_jezik or exists (select 1 from public.netz_texte t where t.karta = o.karta and t.ort = o.id and t.sprache = v_jezik and t.text <> ''))
         order by o.reihenfolge
         limit greatest(1, least(coalesce(p_limit, 40), 200))) t), '[]'::jsonb),
    'namen', coalesce((select jsonb_object_agg(o.name, t.name) from public.netz_texte t
                        join public.netz_orte o on o.karta = t.karta and o.id = t.ort
                       where t.karta = p_karta and t.sprache = p_sprache and t.name is not null), '{}'::jsonb)
  );
end;
$$;
revoke all on function public.admin_netz_offen_karta(text, text, int) from public, anon;
grant execute on function public.admin_netz_offen_karta(text, text, int) to authenticated;

create or replace function public.admin_netz_bild_setzen(p_karta text, p_ort text, p jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  o public.netz_orte;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into o from public.netz_orte where karta = p_karta and id = p_ort for update;
  if o.id is null then raise exception 'admin:netz_kante'; end if;
  if (p ? 'einwohner' and jsonb_typeof(p -> 'einwohner') not in ('number', 'null'))
     or (p ? 'hoehe_m' and jsonb_typeof(p -> 'hoehe_m') not in ('number', 'null'))
     or nullif(p ->> 'einwohner_stand', '') !~ '^\d{4}-\d{2}-\d{2}$' then
    raise exception 'admin:netz_fakten';
  end if;
  update public.netz_orte set
    bild_datei      = case when p ? 'bild_datei' then nullif(btrim(p ->> 'bild_datei'), '') else bild_datei end,
    bild_autor      = case when p ? 'bild_autor' then left(nullif(btrim(p ->> 'bild_autor'), ''), 200) else bild_autor end,
    bild_lizenz     = case when p ? 'bild_lizenz' then left(nullif(btrim(p ->> 'bild_lizenz'), ''), 80) else bild_lizenz end,
    bild_lizenz_url = case when p ? 'bild_lizenz_url' then nullif(btrim(p ->> 'bild_lizenz_url'), '') else bild_lizenz_url end,
    bild_seite      = case when p ? 'bild_seite' then nullif(btrim(p ->> 'bild_seite'), '') else bild_seite end,
    einwohner       = case when p ? 'einwohner' then (p ->> 'einwohner')::numeric::int else einwohner end,
    einwohner_stand = case when p ? 'einwohner_stand' then nullif(p ->> 'einwohner_stand', '')::date else einwohner_stand end,
    hoehe_m         = case when p ? 'hoehe_m' then (p ->> 'hoehe_m')::numeric::int else hoehe_m end,
    bild_freigabe   = case when p ? 'bild_freigabe' then coalesce((p ->> 'bild_freigabe')::boolean, false)
                           when p ? 'bild_datei' then false else bild_freigabe end,   -- nova slika čeka odobrenje
    geaendert = now()
  where karta = p_karta and id = p_ort
  returning * into o;
  if o.bild_freigabe and (o.bild_datei is null or o.bild_autor is null or o.bild_lizenz is null) then raise exception 'admin:netz_bild'; end if;
  perform public.admin_protokoll_schreiben('netz', null, p_ort || ' (bild)', jsonb_build_object('spiel', p_karta, 'ort', p_ort, 'neu', p));
  return jsonb_build_object('ort', o.id, 'bild_datei', o.bild_datei, 'bild_freigabe', o.bild_freigabe);
end;
$$;
revoke all on function public.admin_netz_bild_setzen(text, text, jsonb) from public, anon;
grant execute on function public.admin_netz_bild_setzen(text, text, jsonb) to authenticated;

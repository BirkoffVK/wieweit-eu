-- Sprint 65-02a (Kresimir 5. 12. 2026: „cijela igra na jeziku igrača – i odgovori na jeziku igrača“): dan na jeziku igrača.
-- Dan u bazi ostaje jedan (šifre pitanja i odgovora + izvorni tekst); tekst na jeziku igrača slaže se pri čitanju po šiframa
-- (novi prijevod odmah vrijedi i za stare dane). Spremanje vožnje ostaje po šifri odgovora (+ izvorni naziv) – statistika i rijetkost zajedničke.
--   fragen_texte(p_ids, p_sprache)        – igra: pitanje i granice po id-u pitanja (kat_eEE_GG_PP_QQ) na jeziku; nema prijevoda → nema retka
--   tag_sprache_texte(p_offer, p_sprache) – Edge (fahrt): cijeli dan na jeziku – pitanja, granice, nazivi i aliasi odgovora po šifri
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create or replace function public.fragen_texte(p_ids text[], p_sprache text)
returns jsonb
language sql stable security definer set search_path = public
as $$
  select coalesce(jsonb_object_agg(q.id, jsonb_strip_nulls(jsonb_build_object('frage', t.frage, 'grenzen', t.grenzen))), '{}'::jsonb)
    from unnest(coalesce(p_ids, '{}')) as q (id)
    join public.katalog_fragen_text t
      on t.edition = substring(q.id from '^kat_e(\d{2})_')
     and t.code = replace(substring(q.id from '^kat_e\d{2}_(\d{2}_\d{2}_\d{2})$'), '_', '.')
     and t.sprache = left(p_sprache, 2)
   where cardinality(p_ids) <= 2000;
$$;
revoke all on function public.fragen_texte(text[], text) from public;
grant execute on function public.fragen_texte(text[], text) to anon, authenticated, service_role;

create or replace function public.tag_sprache_texte(p_offer bigint, p_sprache text)
returns jsonb
language sql stable security definer set search_path = public
as $$
  with tag as (
    select c.full_day from public.daily_offer_content c where c.daily_offer_id = p_offer
  ), fragen as (
    select f ->> 'id' as id, f -> 'antworten' as antworten from tag, jsonb_array_elements(coalesce(tag.full_day -> 'fragen', '[]'::jsonb)) f
  ), kods as (
    select distinct a ->> 'k' as k from fragen, jsonb_array_elements(coalesce(fragen.antworten, '[]'::jsonb)) a where a ->> 'k' is not null
  )
  select jsonb_build_object(
    'fragen', public.fragen_texte((select array_agg(id) from fragen), p_sprache),
    'antworten', coalesce((select jsonb_object_agg(x.code, jsonb_build_object('name', x.name, 'aliase', to_jsonb(x.aliase)))
                             from (select distinct on (t.code) t.code, t.name, t.aliase
                                     from public.katalog_antworten_text t join kods on kods.k = t.code
                                    where t.sprache = left(p_sprache, 2)
                                    order by t.code, t.edition desc) x), '{}'::jsonb)
  );
$$;
revoke all on function public.tag_sprache_texte(bigint, text) from public, anon, authenticated;
grant execute on function public.tag_sprache_texte(bigint, text) to service_role;

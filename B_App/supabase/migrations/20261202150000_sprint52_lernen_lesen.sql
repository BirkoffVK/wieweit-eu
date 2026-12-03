-- Sprint 52 (odluka Kresimira 2. 12. 2026): igra čita „Lernen“ IZ BAZE – zajednička struktura + paket po jeziku (materinji i ciljni).
-- Preduvjet: 20261202120000_sprint52_lernen_inhalt.sql (tablice lern_*), napunjeno s npm run supabase:lernen.
--
--   lern_struktur()        → { version, stationen: [[id, linie, zone, nr, [kods], {orte}]…],
--                              begriffe: { kod: [vrsta, podrucje, [gleich], [fragen_ablenker]] } }
--   lern_paket(p_sprache)  → { sprache, version,
--                              w: { kod: [anzeige, lemma, [falsch]] },
--                              s: { kod: [[satz_id, satz, loesung, [oblici distraktora]]…] },
--                              b: { kod: [opis, [šifre distraktora ako se u ovom jeziku razlikuju]] } }
-- version = zadnja izmjena (igra ponovno učitava samo kad se promijeni). Samo aktivni retci (aktiv = true).
-- Čitaju svi (sadržaj je isti za sve; Abo provjerava igra). Pokretanje: SQL Editor → cijela datoteka → Run (ponovno je bezopasno).

-- gleich: šifre s istim značenjem / vidski par (puni npm run supabase:lernen) – nikad zajedno u istom pitanju
alter table public.lern_begriffe add column if not exists gleich text[] not null default '{}';

create or replace function public.lern_struktur()
returns jsonb
language sql stable security definer set search_path = ''
as $$
  select jsonb_build_object(
    'version', greatest(
      (select max(geaendert) from public.lern_stationen),
      (select max(geaendert) from public.lern_begriffe),
      (select coalesce(max(geaendert), 'epoch'::timestamptz) from public.lern_fragen)),
    'stationen', coalesce((
      select jsonb_agg(jsonb_build_array(s.id, s.linie, s.zone, s.nr, to_jsonb(s.kods), s.orte) order by s.linie, s.nr)
        from public.lern_stationen s), '[]'::jsonb),
    'begriffe', coalesce((
      select jsonb_object_agg(b.kod, jsonb_build_array(b.vrsta, b.podrucje, to_jsonb(b.gleich),
               coalesce((select to_jsonb(f.ablenker) from public.lern_fragen f where f.kod = b.kod and f.aktiv limit 1), '[]'::jsonb)))
        from public.lern_begriffe b where b.aktiv), '{}'::jsonb)
  );
$$;

create or replace function public.lern_paket(p_sprache text)
returns jsonb
language sql stable security definer set search_path = ''
as $$
  select jsonb_build_object(
    'sprache', p_sprache,
    'version', greatest(
      (select coalesce(max(geaendert), 'epoch'::timestamptz) from public.lern_woerter where sprache = p_sprache),
      (select coalesce(max(geaendert), 'epoch'::timestamptz) from public.lern_saetze where sprache = p_sprache),
      (select coalesce(max(geaendert), 'epoch'::timestamptz) from public.lern_fragen_text where sprache = p_sprache)),
    'w', coalesce((
      select jsonb_object_agg(w.kod, jsonb_build_array(coalesce(w.anzeige, w.lema), w.lema, to_jsonb(w.falsch)))
        from public.lern_woerter w where w.sprache = p_sprache and w.aktiv), '{}'::jsonb),
    's', coalesce((
      select jsonb_object_agg(x.kod, x.liste) from (
        select z.kod, jsonb_agg(jsonb_build_array(z.satz_id, z.satz, z.loesung,
                 (select coalesce(jsonb_agg(a->>'form'), '[]'::jsonb) from jsonb_array_elements(z.ablenker) a)) order by z.satz_id) as liste
          from public.lern_saetze z where z.sprache = p_sprache and z.aktiv group by z.kod) x), '{}'::jsonb),
    'b', coalesce((
      select jsonb_object_agg(f.kod, jsonb_build_array(t.text, coalesce(to_jsonb(t.ablenker), 'null'::jsonb)))
        from public.lern_fragen_text t join public.lern_fragen f on f.frage_id = t.frage_id
       where t.sprache = p_sprache and t.aktiv and f.aktiv), '{}'::jsonb)
  );
$$;

-- samo verzije (mali odgovor): igra ponovno učitava strukturu / paket jezika tek kad se verzija promijeni
create or replace function public.lern_version(p_sprachen text[])
returns jsonb
language sql stable security definer set search_path = ''
as $$
  select jsonb_build_object(
    'struktur', greatest(
      (select max(geaendert) from public.lern_stationen),
      (select max(geaendert) from public.lern_begriffe),
      (select coalesce(max(geaendert), 'epoch'::timestamptz) from public.lern_fragen)),
    'sprachen', coalesce((
      select jsonb_object_agg(sp, greatest(
               (select coalesce(max(geaendert), 'epoch'::timestamptz) from public.lern_woerter where sprache = sp),
               (select coalesce(max(geaendert), 'epoch'::timestamptz) from public.lern_saetze where sprache = sp),
               (select coalesce(max(geaendert), 'epoch'::timestamptz) from public.lern_fragen_text where sprache = sp)))
        from unnest(p_sprachen) as sp), '{}'::jsonb)
  );
$$;
revoke all on function public.lern_version(text[]) from public;
grant execute on function public.lern_version(text[]) to anon, authenticated, service_role;

revoke all on function public.lern_struktur() from public;
revoke all on function public.lern_paket(text) from public;
grant execute on function public.lern_struktur() to anon, authenticated, service_role;
grant execute on function public.lern_paket(text) to anon, authenticated, service_role;

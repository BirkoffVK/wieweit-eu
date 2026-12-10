-- Sprint 73-08b (8. 12. 2026, zahtjev Kresimira): Lernen brže – paket jezika bez rečenica, rečenice po liniji tek kad se linija otvori.
-- Izmjereno 8. 12.: lern_paket('de') = 2,3 MB (w 448 KB, s 1.411 KB, b 475 KB), struktura 527 KB – prvo otvaranje ~5 MB.
--   lern_paket_basis(p_sprache)          → { sprache, version, w, b }          (bez s; ~0,9 MB)
--   lern_saetze(p_sprache, p_linie)      → { sprache, linie, version, s }      (samo šifre sa stanica te linije)
-- version = ista kao u lern_paket / lern_version (zadnja izmjena riječi, rečenica ili opisa jezika) – predmemorija na uređaju ostaje valjana.
-- lern_paket ostaje nepromijenjen (igra objavljena prije ovog sprinta ga i dalje koristi do novog builda).

create or replace function public.lern_paket_basis(p_sprache text)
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
    'b', coalesce((
      select jsonb_object_agg(f.kod, jsonb_build_array(t.text, coalesce(to_jsonb(t.ablenker), 'null'::jsonb)))
        from public.lern_fragen_text t join public.lern_fragen f on f.frage_id = t.frage_id
       where t.sprache = p_sprache and t.aktiv and f.aktiv), '{}'::jsonb)
  );
$$;

create or replace function public.lern_saetze(p_sprache text, p_linie text)
returns jsonb
language sql stable security definer set search_path = ''
as $$
  select jsonb_build_object(
    'sprache', p_sprache,
    'linie', p_linie,
    'version', greatest(
      (select coalesce(max(geaendert), 'epoch'::timestamptz) from public.lern_woerter where sprache = p_sprache),
      (select coalesce(max(geaendert), 'epoch'::timestamptz) from public.lern_saetze where sprache = p_sprache),
      (select coalesce(max(geaendert), 'epoch'::timestamptz) from public.lern_fragen_text where sprache = p_sprache)),
    's', coalesce((
      select jsonb_object_agg(x.kod, x.liste) from (
        select z.kod, jsonb_agg(jsonb_build_array(z.satz_id, z.satz, z.loesung,
                 (select coalesce(jsonb_agg(a->>'form'), '[]'::jsonb) from jsonb_array_elements(z.ablenker) a)) order by z.satz_id) as liste
          from public.lern_saetze z
         where z.sprache = p_sprache and z.aktiv
           and z.kod in (select unnest(s.kods) from public.lern_stationen s where s.linie = p_linie)
         group by z.kod) x), '{}'::jsonb)
  );
$$;

revoke all on function public.lern_paket_basis(text) from public;
revoke all on function public.lern_saetze(text, text) from public;
grant execute on function public.lern_paket_basis(text) to anon, authenticated, service_role;
grant execute on function public.lern_saetze(text, text) to anon, authenticated, service_role;

-- Sprint 90-10: znak igre (IR regije, zajednička vožnja). Zastava postoji samo za državu; igra s poljem znak pokazuje sliku
-- iz spremnika „znakovi“ (<znak>.webp, Worker /znakovi/<znak>.webp). null = zastava iz jezika sučelja kao danas. Bez slike → ništa.
alter table public.igre add column if not exists znak text;
do $$
begin
  if not exists (select 1 from pg_constraint where conname = 'igre_znak_check') then
    alter table public.igre add constraint igre_znak_check check (znak is null or znak ~ '^[a-z0-9_-]{1,60}$');
  end if;
end $$;
comment on column public.igre.znak is 'Sprint 90-10: znak igre = ime datoteke u spremniku znakovi (bez .webp); null = zastava iz jezika sučelja';

-- spremnik znakovi (kao kategorien): čitanje javno, upis samo admin
do $$
begin
  if exists (select 1 from information_schema.schemata where schema_name = 'storage') then
    insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
    values ('znakovi', 'znakovi', true, 524288, array['image/webp'])
    on conflict (id) do update set public = true, file_size_limit = 524288, allowed_mime_types = array['image/webp'];
    drop policy if exists znakovi_admin_upload on storage.objects;
    create policy znakovi_admin_upload on storage.objects for insert to authenticated with check (bucket_id = 'znakovi' and public.is_admin());
    drop policy if exists znakovi_admin_update on storage.objects;
    create policy znakovi_admin_update on storage.objects for update to authenticated using (bucket_id = 'znakovi' and public.is_admin());
    drop policy if exists znakovi_admin_delete on storage.objects;
    create policy znakovi_admin_delete on storage.objects for delete to authenticated using (bucket_id = 'znakovi' and public.is_admin());
  end if;
end $$;

-- igre.json: + znak
create or replace function public.igre_liste()
returns jsonb
language sql
stable
security definer
set search_path to ''
as $function$
  select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object(
           'id', i.kod, 'name', i.naziv, 'kurz', coalesce(i.kurz, i.naziv), 'art', 'haupt',
           'pfad', '/' || lower(k.kod) || case when i.razina = 'zajednicko' then '-zaj' else '' end || '/', 'einstieg', i.einstieg,
           'start', '', 'sprache', coalesce(j.ui_sprache, i.jezik), 'zeitzone', k.zeitzone, 'land', k.kod,
           'karta', k.kod, 'jezik', i.jezik, 'prvi_dan_nr', i.prvi_dan_nr, 'quelle', i.quellen -> 0 ->> 'quelle', 'razina', i.razina, 'znak', i.znak,
           'sprachen', (select jsonb_agg(coalesce(js.ui_sprache, u.x) order by u.n)
                          from unnest(public.igra_jezici(i.kod)) with ordinality u(x, n)
                          left join public.jezici js on js.kod = u.x)))
         order by i.reihenfolge, i.nr), '[]'::jsonb)
    from public.igre i join public.karte k on k.kod = i.karta join public.jezici j on j.kod = i.jezik
   where i.aktiv and k.aktiv;
$function$;

-- admin: znak (prazno = zastava)
create or replace function public.admin_igra_speichern(p_igra text, p jsonb)
returns jsonb
language plpgsql
security definer
set search_path to ''
as $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  update public.igre set
    naziv       = coalesce(nullif(btrim(p ->> 'naziv'), ''), naziv),
    kurz        = coalesce(nullif(btrim(p ->> 'kurz'), ''), kurz),
    aktiv       = coalesce((p ->> 'aktiv')::boolean, aktiv),
    prvi_dan_nr = coalesce((p ->> 'prvi_dan_nr')::int, prvi_dan_nr),
    quellen     = coalesce(p -> 'quellen', quellen),
    einstieg    = case when p ? 'einstieg' then nullif(btrim(p ->> 'einstieg'), '') else einstieg end,
    znak        = case when p ? 'znak' then nullif(lower(btrim(p ->> 'znak')), '') else znak end, -- 90-10
    reihenfolge = coalesce((p ->> 'reihenfolge')::int, reihenfolge)
  where kod = p_igra;
  if not found then raise exception 'igra:nicht_gefunden'; end if;
  return public.igra_laden(p_igra);
end;
$function$;

insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.ig_f_znak', 'de-DE', 'admin', to_jsonb('Zeichen'::text), 'quelle'),
('admin.ig_f_znak', 'en-GB', 'admin', to_jsonb('Symbol'::text), 'import'),
('admin.ig_f_znak', 'hr-HR', 'admin', to_jsonb('Znak'::text), 'import'),
('admin.ig_znak_h', 'de-DE', 'admin', to_jsonb('Leer = Flagge der Sprache. Sonst Dateiname (z. B. ir-dach, zajednicko) – Bild WebP, höchstens 512 KB; ohne Bild zeigt das Spiel nichts.'::text), 'quelle'),
('admin.ig_znak_h', 'en-GB', 'admin', to_jsonb('Empty = flag of the language. Otherwise file name (e.g. ir-dach, zajednicko) – WebP image, at most 512 KB; without an image the game shows nothing.'::text), 'import'),
('admin.ig_znak_h', 'hr-HR', 'admin', to_jsonb('Prazno = zastava jezika. Inače ime datoteke (npr. ir-dach, zajednicko) – slika WebP, najviše 512 KB; bez slike igra ne pokazuje ništa.'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

update public.inhalt_verzija set verzija = verzija + 1, geaendert = now() where bereich = 'igre';

-- Sprint 78-00j (10. 12. 2026, O-4): slike sadržaja u Storage – ikone Erfolga (bucket 'erfolge') i slike vozila (bucket 'fahrzeuge').
-- Čitanje javno (igra, stranice Erfolga); upis, zamjena i brisanje samo admin (is_admin). Prvo punjenje iz web/public/erfolge i web/public/fahrzeuge
-- (bez okvira „rand/“ i „geheim“ – to je izgled aplikacije). Igra i Worker koriste Storage URL – nova ikona / novo vozilo bez builda.
do $$
declare
  b text;
begin
  if exists (select 1 from information_schema.schemata where schema_name = 'storage') then
    foreach b in array array['erfolge', 'fahrzeuge'] loop
      insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
      values (b, b, true, 307200, array['image/webp', 'image/png', 'image/svg+xml', 'image/jpeg'])
      on conflict (id) do update set public = true, file_size_limit = 307200, allowed_mime_types = array['image/webp', 'image/png', 'image/svg+xml', 'image/jpeg'];
      execute format('drop policy if exists %I on storage.objects', b || '_admin_upload');
      execute format('create policy %I on storage.objects for insert to authenticated with check (bucket_id = %L and public.is_admin())', b || '_admin_upload', b);
      execute format('drop policy if exists %I on storage.objects', b || '_admin_update');
      execute format('create policy %I on storage.objects for update to authenticated using (bucket_id = %L and public.is_admin())', b || '_admin_update', b);
      execute format('drop policy if exists %I on storage.objects', b || '_admin_delete');
      execute format('create policy %I on storage.objects for delete to authenticated using (bucket_id = %L and public.is_admin())', b || '_admin_delete', b);
    end loop;
  end if;
end $$;

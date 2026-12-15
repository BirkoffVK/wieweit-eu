-- Sprint 82-01 (12. 12. 2026, A_Doku/AC_Sprint/Done/Sprint-82/82_Sprint_Ikone_kategorija.md): vlastite ikone kategorija umjesto emojija.
-- 33 kategorije (24 grupe 01–24 + 9 starih područja), jedna ikona po kategoriji za sve jezike i skupine. Bez emojija i bez rezerve:
-- kategorija bez ikone pokazuje samo naziv (Kresimir 12. 12.: nedostatak se mora vidjeti).
-- Ikone u Storageu (bucket 'kategorien', <kod>.webp), upis u adminu (Editor › Grupe); Worker ih poslužuje na /kategorien/<kod>.webp.
-- `ikona` = postoji li datoteka u bucketu – postavlja je admin_kategorie_ikona nakon upisa (provjerom Storagea), igra traži sliku samo kad je true.
begin;

create table if not exists public.kategorien (
  kod          text primary key check (kod ~ '^([0-9]{2}|[a-z]+)$'),
  art          text not null check (art in ('gruppe', 'bereich')),
  ikona        boolean not null default false,
  reihenfolge  int not null default 0,
  geaendert    timestamptz not null default now()
);
comment on table public.kategorien is 'Sprint 82: kategorije pitanja (grupe 01–24, stara područja) – ima li ikonu u bucketu kategorien; bez emojija';
alter table public.kategorien enable row level security;
drop policy if exists kategorien_lesen on public.kategorien;
create policy kategorien_lesen on public.kategorien for select using (true);
grant select on public.kategorien to anon, authenticated;
grant select, insert, update, delete on public.kategorien to service_role;

insert into public.kategorien (kod, art, reihenfolge)
select lpad(n::text, 2, '0'), 'gruppe', n from generate_series(1, 24) n
union all
select b, 'bereich', 100 + o::int
  from unnest(array['geografie', 'natur', 'essen', 'sport', 'kultur', 'wissenschaft', 'alltag', 'offen', 'regional']) with ordinality x(b, o)
on conflict (kod) do nothing;

-- novo područje sadržaja: promjena kategorija (ikona upisana / uklonjena) → Worker i kopija igre osvježeni za ≤ 60 s
insert into public.inhalt_verzija (bereich) values ('kategorien') on conflict (bereich) do nothing;
drop trigger if exists inhalt_verzija_kategorien on public.kategorien;
create trigger inhalt_verzija_kategorien after insert or update or delete or truncate on public.kategorien
  for each statement execute function public.inhalt_verzija_hoch('kategorien');

-- igra (Worker /daten/kategorien.json): samo kategorije s ikonom
create or replace function public.kategorien_liste()
returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_agg(k.kod order by k.reihenfolge), '[]'::jsonb) from public.kategorien k where k.ikona;
$$;
grant execute on function public.kategorien_liste() to anon, authenticated;

-- admin: popis svih 33 (kod, vrsta, ima li ikonu)
create or replace function public.admin_kategorien()
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((select jsonb_agg(jsonb_build_object('kod', k.kod, 'art', k.art, 'ikona', k.ikona) order by k.reihenfolge)
                     from public.kategorien k), '[]'::jsonb);
end;
$$;
revoke all on function public.admin_kategorien() from public, anon;
grant execute on function public.admin_kategorien() to authenticated;

-- admin nakon upisa / brisanja slike: ikona = postoji li <kod>.webp u bucketu (Storage je mjerodavan, ne klik)
create or replace function public.admin_kategorie_ikona(p_kod text)
returns boolean
language plpgsql security definer set search_path = ''
as $$
declare v boolean;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  v := exists (select 1 from storage.objects o where o.bucket_id = 'kategorien' and o.name = p_kod || '.webp');
  update public.kategorien set ikona = v, geaendert = now() where kod = p_kod and ikona is distinct from v;
  if not exists (select 1 from public.kategorien where kod = p_kod) then raise exception 'kategorie:nepoznata' using errcode = 'P0001'; end if;
  perform public.admin_protokoll_schreiben('kategorie_ikona', null, p_kod, jsonb_build_object('ikona', v));
  return v;
end;
$$;
revoke all on function public.admin_kategorie_ikona(text) from public, anon;
grant execute on function public.admin_kategorie_ikona(text) to authenticated;

-- bucket kategorien (kao erfolge / fahrzeuge u 78-00j): čitanje javno, upis samo admin
do $$
begin
  if exists (select 1 from information_schema.schemata where schema_name = 'storage') then
    insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
    values ('kategorien', 'kategorien', true, 524288, array['image/webp'])
    on conflict (id) do update set public = true, file_size_limit = 524288, allowed_mime_types = array['image/webp'];
    drop policy if exists kategorien_admin_upload on storage.objects;
    create policy kategorien_admin_upload on storage.objects for insert to authenticated with check (bucket_id = 'kategorien' and public.is_admin());
    drop policy if exists kategorien_admin_update on storage.objects;
    create policy kategorien_admin_update on storage.objects for update to authenticated using (bucket_id = 'kategorien' and public.is_admin());
    drop policy if exists kategorien_admin_delete on storage.objects;
    create policy kategorien_admin_delete on storage.objects for delete to authenticated using (bucket_id = 'kategorien' and public.is_admin());
  end if;
end $$;

-- tekstovi admina (Editor › Grupe)
insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.kat_ikone', 'de-DE', 'admin', to_jsonb('Symbole: {n} von {m}'::text), 'quelle'),
('admin.kat_ikone', 'en-GB', 'admin', to_jsonb('Icons: {n} of {m}'::text), 'import'),
('admin.kat_ikone', 'hr-HR', 'admin', to_jsonb('Ikone: {n} od {m}'::text), 'import'),
('admin.kat_ikone_h', 'de-DE', 'admin', to_jsonb('Ein Symbol pro Kategorie, gleich für alle Sprachen. WebP, 512 × 512, höchstens 512 KB. Ohne Symbol zeigt das Spiel nur den Namen.'::text), 'quelle'),
('admin.kat_ikone_h', 'en-GB', 'admin', to_jsonb('One icon per category, the same for all languages. WebP, 512 × 512, at most 512 KB. Without an icon the game shows only the name.'::text), 'import'),
('admin.kat_ikone_h', 'hr-HR', 'admin', to_jsonb('Jedna ikona po kategoriji, ista za sve jezike. WebP, 512 × 512, najviše 512 KB. Bez ikone igra pokazuje samo naziv.'::text), 'import'),
('admin.kat_gruppen', 'de-DE', 'admin', to_jsonb('Gruppen 01–24'::text), 'quelle'),
('admin.kat_gruppen', 'en-GB', 'admin', to_jsonb('Groups 01–24'::text), 'import'),
('admin.kat_gruppen', 'hr-HR', 'admin', to_jsonb('Grupe 01–24'::text), 'import'),
('admin.kat_bereiche', 'de-DE', 'admin', to_jsonb('Alte Bereiche'::text), 'quelle'),
('admin.kat_bereiche', 'en-GB', 'admin', to_jsonb('Old areas'::text), 'import'),
('admin.kat_bereiche', 'hr-HR', 'admin', to_jsonb('Stara područja'::text), 'import'),
('admin.kat_fehlt', 'de-DE', 'admin', to_jsonb('Symbol fehlt'::text), 'quelle'),
('admin.kat_fehlt', 'en-GB', 'admin', to_jsonb('Icon missing'::text), 'import'),
('admin.kat_fehlt', 'hr-HR', 'admin', to_jsonb('Nema ikone'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

commit;

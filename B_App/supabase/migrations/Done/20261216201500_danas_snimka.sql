-- 16. 12. 2026 (Kresimir): admin › Danas bez automatskih upita pri otvaranju – stanje (admin_heute + admin_vorrat) se snima na gumb
-- u admin_stanje (vrsta 'danas', ključ = izabrana igra ili '') i stranica pokazuje snimku s vremenom.
begin;

alter table public.admin_stanje drop constraint if exists admin_stanje_vrsta_check;
alter table public.admin_stanje add constraint admin_stanje_vrsta_check check (vrsta in ('izvor', 'weiche', 'danas'));

-- čitanje: samo snimka (bez brojanja)
create or replace function public.admin_stanje_danas(p_spiel text default null)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (select jsonb_build_object('podaci', s.podaci, 'snimljeno', s.snimljeno)
            from public.admin_stanje s where s.vrsta = 'danas' and s.kljuc = coalesce(p_spiel, '') and s.sprache = '');
end;
$$;
revoke all on function public.admin_stanje_danas(text) from public, anon;
grant execute on function public.admin_stanje_danas(text) to authenticated;

-- gumb „Osvježi stanje“: izračun i spremanje
create or replace function public.admin_stanje_snimi_danas(p_spiel text default null)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare v jsonb; r jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  v := jsonb_build_object('heute', public.admin_heute(nullif(p_spiel, '')), 'vorrat', public.admin_vorrat());
  insert into public.admin_stanje as s (vrsta, kljuc, sprache, podaci, snimljeno) values ('danas', coalesce(p_spiel, ''), '', v, now())
  on conflict (vrsta, kljuc, sprache) do update set podaci = excluded.podaci, snimljeno = excluded.snimljeno
  returning jsonb_build_object('podaci', s.podaci, 'snimljeno', s.snimljeno) into r;
  return r;
end;
$$;
revoke all on function public.admin_stanje_snimi_danas(text) from public, anon;
grant execute on function public.admin_stanje_snimi_danas(text) to authenticated;

insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.st_osvjezi', 'de-DE', 'admin', to_jsonb('Stand aktualisieren'::text), 'quelle'),
('admin.st_osvjezi', 'en-GB', 'admin', to_jsonb('Refresh status'::text), 'import'),
('admin.st_osvjezi', 'hr-HR', 'admin', to_jsonb('Osvježi stanje'::text), 'import'),
('admin.st_danas_h', 'de-DE', 'admin', to_jsonb('Die Seite fragt die Datenbank beim Öffnen nicht ab; sie zeigt den zuletzt gespeicherten Stand. „Stand aktualisieren“ zählt neu.'::text), 'quelle'),
('admin.st_danas_h', 'en-GB', 'admin', to_jsonb('The page does not query the database when opened; it shows the last saved status. “Refresh status” counts again.'::text), 'import'),
('admin.st_danas_h', 'hr-HR', 'admin', to_jsonb('Stranica pri otvaranju ne pretražuje bazu; pokazuje zadnje snimljeno stanje. „Osvježi stanje“ broji iznova.'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

commit;

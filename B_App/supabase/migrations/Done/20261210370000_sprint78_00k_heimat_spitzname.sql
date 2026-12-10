-- Sprint 78-00k (10. 12. 2026): zavičaj (države, regije, mjesta) i zabranjeni nadimci u bazi – bez builda i deploya Edgea.
-- Izvor: GeoNames Postal Codes (CC BY 4.0) – dosad web/public/orte/<land>.json i supabase/functions/_shared/orte.ts; popisi riječi iz _shared/fahrgast.ts.
-- O-6: zemlje ciljanog tržišta (HR, GB …) dodaje isti alat (tools/orte_plz.py) – upis u ove tablice.
begin;

create table if not exists public.heimat_regionen (
  land  text not null check (land ~ '^[A-Z]{2}$'),
  kod   text not null,
  naziv text not null,
  primary key (land, kod)
);
create table if not exists public.heimat_orte (
  land   text not null,
  region text not null,
  name   text not null,
  plz    text not null default '',
  primary key (land, region, name),
  foreign key (land, region) references public.heimat_regionen (land, kod) on update cascade on delete cascade
);
create index if not exists heimat_orte_name_idx on public.heimat_orte (land, lower(name));
create table if not exists public.spitzname_sperre (
  wort text not null check (wort = lower(wort) and wort <> ''),
  art  text not null check (art in ('reserviert', 'irgendwo', 'anfang')),
  primary key (wort, art)
);
comment on table public.heimat_orte is '78-00k: mjesta za zavičaj igrača (GeoNames Postal Codes), po državi i regiji';
comment on table public.spitzname_sperre is '78-00k: zabranjene riječi u nadimku – reserviert (cijelo ime), irgendwo (bilo gdje), anfang (početak riječi)';
alter table public.heimat_regionen enable row level security;
alter table public.heimat_orte enable row level security;
alter table public.spitzname_sperre enable row level security;
drop policy if exists heimat_regionen_lesen on public.heimat_regionen;
create policy heimat_regionen_lesen on public.heimat_regionen for select using (true);
drop policy if exists heimat_orte_lesen on public.heimat_orte;
create policy heimat_orte_lesen on public.heimat_orte for select using (true);
grant select on public.heimat_regionen, public.heimat_orte to anon, authenticated;
grant select, insert, update, delete on public.heimat_regionen, public.heimat_orte, public.spitzname_sperre to service_role;
insert into public.heimat_regionen (land, kod, naziv) values
('DE', 'BW', 'Baden-Württemberg'),
('DE', 'BY', 'Bayern'),
('DE', 'BE', 'Berlin'),
('DE', 'BB', 'Brandenburg'),
('DE', 'HB', 'Bremen'),
('DE', 'HH', 'Hamburg'),
('DE', 'HE', 'Hessen'),
('DE', 'MV', 'Mecklenburg-Vorpommern'),
('DE', 'NI', 'Niedersachsen'),
('DE', 'NW', 'Nordrhein-Westfalen'),
('DE', 'RP', 'Rheinland-Pfalz'),
('DE', 'SL', 'Saarland'),
('DE', 'SN', 'Sachsen'),
('DE', 'ST', 'Sachsen-Anhalt'),
('DE', 'SH', 'Schleswig-Holstein'),
('DE', 'TH', 'Thüringen'),
('AT', '01', 'Burgenland'),
('AT', '02', 'Kärnten'),
('AT', '03', 'Niederösterreich'),
('AT', '04', 'Oberösterreich'),
('AT', '05', 'Salzburg'),
('AT', '06', 'Steiermark'),
('AT', '07', 'Tirol'),
('AT', '08', 'Vorarlberg'),
('AT', '09', 'Wien'),
('CH', 'AG', 'Aargau'),
('CH', 'AR', 'Appenzell Ausserrhoden'),
('CH', 'AI', 'Appenzell Innerrhoden'),
('CH', 'BL', 'Basel-Landschaft'),
('CH', 'BS', 'Basel-Stadt'),
('CH', 'BE', 'Bern'),
('CH', 'FR', 'Freiburg'),
('CH', 'GE', 'Genf'),
('CH', 'GL', 'Glarus'),
('CH', 'GR', 'Graubünden'),
('CH', 'JU', 'Jura'),
('CH', 'LU', 'Luzern'),
('CH', 'NE', 'Neuenburg'),
('CH', 'NW', 'Nidwalden'),
('CH', 'OW', 'Obwalden'),
('CH', 'SH', 'Schaffhausen'),
('CH', 'SZ', 'Schwyz'),
('CH', 'SO', 'Solothurn'),
('CH', 'SG', 'St. Gallen'),
('CH', 'TI', 'Tessin'),
('CH', 'TG', 'Thurgau'),
('CH', 'UR', 'Uri'),
('CH', 'VD', 'Waadt'),
('CH', 'VS', 'Wallis'),
('CH', 'ZG', 'Zug'),
('CH', 'ZH', 'Zürich')
on conflict (land, kod) do update set naziv = excluded.naziv;
insert into public.spitzname_sperre (wort, art) values
('fahrgast', 'reserviert'),
('wieweit', 'reserviert'),
('dabrory', 'reserviert'),
('admin', 'reserviert'),
('moderator', 'reserviert'),
('support', 'reserviert'),
('kontakt', 'reserviert'),
('offiziell', 'reserviert'),
('system', 'reserviert'),
('fick', 'irgendwo'),
('fuck', 'irgendwo'),
('fotze', 'irgendwo'),
('wichs', 'irgendwo'),
('schlampe', 'irgendwo'),
('schwuchtel', 'irgendwo'),
('missgeburt', 'irgendwo'),
('nutte', 'irgendwo'),
('hitler', 'irgendwo'),
('siegheil', 'irgendwo'),
('heilhitler', 'irgendwo'),
('ss88', 'irgendwo'),
('hh88', 'irgendwo'),
('kanake', 'irgendwo'),
('nigg', 'irgendwo'),
('zigeuner', 'irgendwo'),
('kinderf', 'irgendwo'),
('paedo', 'irgendwo'),
('vagina', 'irgendwo'),
('muschi', 'irgendwo'),
('pussy', 'irgendwo'),
('kokain', 'irgendwo'),
('arsch', 'anfang'),
('hure', 'anfang'),
('pedo', 'anfang'),
('neger', 'anfang'),
('spast', 'anfang'),
('nazi', 'anfang'),
('porn', 'anfang'),
('penis', 'anfang'),
('titten', 'anfang'),
('bitch', 'anfang'),
('cunt', 'anfang'),
('whore', 'anfang'),
('retard', 'anfang')
on conflict do nothing;

-- zavičaj za igru i Worker (/daten/heimat/<land>.json) – isti oblik kao dosadašnja datoteka { quelle, land, regionen, orte: [[name, region, plz]] }
create or replace function public.heimat_land(p_land text)
returns jsonb
language sql stable security definer set search_path = '' as $$
  select case when exists (select 1 from public.heimat_regionen where land = upper(p_land)) then jsonb_build_object(
    'quelle', 'GeoNames Postal Codes (CC BY 4.0), www.geonames.org',
    'land', upper(p_land),
    'regionen', (select jsonb_object_agg(kod, naziv) from public.heimat_regionen where land = upper(p_land)),
    'orte', coalesce((select jsonb_agg(jsonb_build_array(name, region, plz) order by name, region) from public.heimat_orte where land = upper(p_land)), '[]'::jsonb))
  end;
$$;
-- države sa zavičajem (izbornik)
create or replace function public.heimat_laender()
returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_agg(distinct land order by land), '[]'::jsonb) from public.heimat_regionen;
$$;
grant execute on function public.heimat_land(text), public.heimat_laender() to anon, authenticated;

-- verzija sadržaja: zavičaj i nadimci = „postavke“
do $v$
declare r text;
begin
  foreach r in array array['heimat_regionen', 'heimat_orte', 'spitzname_sperre'] loop
    execute format('drop trigger if exists inhalt_verzija_%1$s on public.%1$I', r);
    execute format('create trigger inhalt_verzija_%1$s after insert or update or delete or truncate on public.%1$I for each statement execute function public.inhalt_verzija_hoch(%2$L)', r, 'postavke');
  end loop;
end $v$;

commit;

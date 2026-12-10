-- Sprint 78-00b (10. 12. 2026, A_Doku/AC_Sprint/Sprint-78/78-00_Sadrzaj_bez_builda_popis.md): temelj „sadržaj bez builda“.
-- Kresimir 10. 12.: sav sadržaj u bazi, build samo za kod. Svako područje sadržaja ima broj verzije; okidač ga poveća pri svakoj promjeni.
-- Worker (/daten/*) i igra koriste verziju kao ključ predmemorije – promjena u adminu vidljiva za ≤ 1 min, bez builda i deploya.
begin;

create table if not exists public.inhalt_verzija (
  bereich   text primary key,      -- texte | karte | igre | regeln | sponzori | erfolge | lernen | postavke
  verzija   bigint not null default 1,
  geaendert timestamptz not null default now()
);
comment on table public.inhalt_verzija is 'Sprint 78-00b: verzija sadržaja po području – ključ predmemorije Workera i igre (promjena bez builda)';
alter table public.inhalt_verzija enable row level security;
drop policy if exists inhalt_verzija_lesen on public.inhalt_verzija;
create policy inhalt_verzija_lesen on public.inhalt_verzija for select using (true);
grant select on public.inhalt_verzija to anon, authenticated;

insert into public.inhalt_verzija (bereich) values
  ('texte'), ('karte'), ('igre'), ('regeln'), ('sponzori'), ('erfolge'), ('lernen'), ('postavke')
on conflict (bereich) do nothing;

-- okidač (na razini naredbe): područje = argument okidača
create or replace function public.inhalt_verzija_hoch()
returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  update public.inhalt_verzija set verzija = verzija + 1, geaendert = now() where bereich = tg_argv[0];
  return null;
end;
$$;

-- sve verzije jednim pozivom (Worker /daten/verzija.json, igra)
create or replace function public.inhalt_verzija_lesen()
returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_object_agg(bereich, verzija), '{}'::jsonb) from public.inhalt_verzija;
$$;
grant execute on function public.inhalt_verzija_lesen() to anon, authenticated;

-- tablica → područje
do $$
declare
  r record;
begin
  for r in select * from (values
      ('ui_texte', 'texte'), ('ui_sprachen', 'texte'),
      ('karte', 'karte'), ('netz_orte', 'karte'), ('netz_kanten', 'karte'), ('netz_texte', 'karte'), ('spiel_felder', 'karte'),
      ('igre', 'igre'), ('jezici', 'igre'), ('katalog_gruppen', 'igre'), ('gruppen_namen', 'igre'),
      ('spiel_regeln', 'regeln'),
      ('sponsor_buchungen', 'sponzori'), ('sponsor_konfig', 'sponzori'),
      ('erfolg_familien', 'erfolge'), ('erfolg_texte', 'erfolge'),
      ('lern_begriffe', 'lernen'), ('lern_woerter', 'lernen'),
      ('fahrschein_einstellungen', 'postavke'), ('fortschritt_konfig', 'postavke')
    ) as x(tabelle, bereich) loop
    execute format('drop trigger if exists inhalt_verzija_%1$s on public.%1$I', r.tabelle);
    execute format('create trigger inhalt_verzija_%1$s after insert or update or delete or truncate on public.%1$I
                    for each statement execute function public.inhalt_verzija_hoch(%2$L)', r.tabelle, r.bereich);
  end loop;
end $$;

commit;

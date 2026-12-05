-- Sprint 65-00a (Kresimir 5. 12. 2026): tekstovi sučelja igre I admina u bazi – jedan izvor za sve jezike, prijevod kroz admin kao sav ostali sadržaj.
-- Odluke: novi ključ nastaje u kodu (web/texte/de-DE.json, web/texte-admin/de-DE.json) i build ga JEDNOM prenese u bazu; nakon toga se tekst
-- mijenja samo u adminu. Build piše sve datoteke jezika iz baze (zrcalo) – igra, Worker i admin ih čitaju kao i dosad. Igrač promjenu vidi
-- nakon builda. I admin tekstovi su u bazi („sve jednako“).
--   ui_sprachen                  – jezici sučelja: kod (de-DE …), osnova (de-AT → de-DE: datoteka nosi samo razlike), za igru / admin
--   ui_texte                     – (bereich spiel|admin, ključ, jezik) → wert (tekst ili oblici množine {one, few, other …}),
--                                  qa (quelle = njemački izvor | mensch | ki | import), veraltet (njemački izvor promijenjen nakon prijevoda), aktiv
--   ui_texte_sync(...)           – SAMO build (tajni ključ): novi ključevi iz koda → baza; ključ kojeg u kodu više nema → aktiv = false
--   ui_texte_export()            – SAMO build: svi aktivni tekstovi svih jezika → datoteke
--   ui_texte_import(...)         – SAMO prvo punjenje (npm run supabase:texte): postojeći prijevodi iz datoteka, bez prepisivanja
--   admin_ui_stand(), admin_ui_texte(...), admin_ui_text_speichern(...) – admin Übersetzung › Sučelje (65-00b)
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

create table if not exists public.ui_sprachen (
  code    text primary key check (code ~ '^[a-z]{2}-[A-Z]{2}$'),
  basis   text references public.ui_sprachen (code),   -- varijanta: samo razlike, ostalo iz osnove
  spiel   boolean not null default true,               -- jezik sučelja igre
  admin   boolean not null default false,              -- jezik sučelja admina
  geaendert timestamptz not null default now()
);
alter table public.ui_sprachen enable row level security;
revoke all on table public.ui_sprachen from public, anon, authenticated;
comment on table public.ui_sprachen is '65-00a: jezici sučelja (igra / admin); basis = varijanta s razlikama';

create table if not exists public.ui_texte (
  bereich   text not null check (bereich in ('spiel', 'admin')),
  schluessel text not null,
  sprache   text not null references public.ui_sprachen (code) on update cascade,
  wert      jsonb not null check (jsonb_typeof(wert) in ('string', 'object')),
  qa        text not null default 'mensch' check (qa in ('quelle', 'mensch', 'ki', 'import')),
  veraltet  boolean not null default false,
  aktiv     boolean not null default true,
  geaendert timestamptz not null default now(),
  primary key (bereich, schluessel, sprache)
);
create index if not exists ui_texte_sprache_idx on public.ui_texte (sprache, bereich);
alter table public.ui_texte enable row level security;
revoke all on table public.ui_texte from public, anon, authenticated;
grant select, insert, update, delete on public.ui_texte, public.ui_sprachen to service_role;
comment on table public.ui_texte is '65-00a: tekstovi sučelja po jeziku – izvor istine; datoteke web/texte*/ su zrcalo (build)';

insert into public.ui_sprachen (code, admin) values ('de-DE', true) on conflict (code) do nothing;

-- build: novi ključevi njemačkog izvora → baza (postojeći tekst se NE prepisuje); ključ kojeg u kodu nema → neaktivan (ne briše se)
-- p_master = { "<ključ>": tekst | {one, other …} } iz web/texte[-admin]/de-DE.json
create or replace function public.ui_texte_sync(p_bereich text, p_master jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  neu int;
  weg int;
  zurueck int;
begin
  if p_bereich not in ('spiel', 'admin') or jsonb_typeof(p_master) is distinct from 'object' then raise exception 'ui_texte_sync: krivi ulaz'; end if;
  insert into public.ui_texte (bereich, schluessel, sprache, wert, qa)
  select p_bereich, m.key, 'de-DE', m.value, 'quelle'
    from jsonb_each(p_master) m
   where left(m.key, 1) <> '_'
  on conflict (bereich, schluessel, sprache) do nothing;
  get diagnostics neu = row_count;
  update public.ui_texte t set aktiv = false, geaendert = now()
   where t.bereich = p_bereich and t.aktiv and not (p_master ? t.schluessel);
  get diagnostics weg = row_count;
  update public.ui_texte t set aktiv = true, geaendert = now()
   where t.bereich = p_bereich and not t.aktiv and p_master ? t.schluessel;
  get diagnostics zurueck = row_count;
  return jsonb_build_object('neu', neu, 'inaktiv', weg, 'wieder', zurueck);
end;
$$;
revoke all on function public.ui_texte_sync(text, jsonb) from public, anon, authenticated;
grant execute on function public.ui_texte_sync(text, jsonb) to service_role;

-- build: { sprachen: [{code, basis, spiel, admin}], spiel: { "<jezik>": {ključ: wert} }, admin: { … } } – samo aktivni ključevi
create or replace function public.ui_texte_export()
returns jsonb
language sql stable security definer set search_path = public
as $$
  select jsonb_build_object(
    'sprachen', coalesce((select jsonb_agg(jsonb_build_object('code', s.code, 'basis', s.basis, 'spiel', s.spiel, 'admin', s.admin) order by s.code)
                          from public.ui_sprachen s), '[]'::jsonb),
    'spiel', coalesce((select jsonb_object_agg(x.sprache, x.j) from (
               select t.sprache, jsonb_object_agg(t.schluessel, t.wert order by t.schluessel) j
               from public.ui_texte t where t.bereich = 'spiel' and t.aktiv group by t.sprache) x), '{}'::jsonb),
    'admin', coalesce((select jsonb_object_agg(x.sprache, x.j) from (
               select t.sprache, jsonb_object_agg(t.schluessel, t.wert order by t.schluessel) j
               from public.ui_texte t where t.bereich = 'admin' and t.aktiv group by t.sprache) x), '{}'::jsonb)
  );
$$;
revoke all on function public.ui_texte_export() from public, anon, authenticated;
grant execute on function public.ui_texte_export() to service_role;

-- prvo punjenje: jedan jezik iz datoteke (postojeći tekst u bazi ostaje); jezik se upisuje ako ga nema
create or replace function public.ui_texte_import(p_bereich text, p_sprache text, p_basis text, p_texte jsonb)
returns int
language plpgsql security definer set search_path = public
as $$
declare
  n int;
begin
  if p_bereich not in ('spiel', 'admin') then raise exception 'ui_texte_import: bereich'; end if;
  if p_basis is not null then
    insert into public.ui_sprachen (code) values (p_basis) on conflict (code) do nothing;
  end if;
  insert into public.ui_sprachen (code, basis, spiel, admin) values (p_sprache, p_basis, p_bereich = 'spiel', p_bereich = 'admin')
  on conflict (code) do update set basis = coalesce(excluded.basis, ui_sprachen.basis),
    spiel = ui_sprachen.spiel or excluded.spiel, admin = ui_sprachen.admin or excluded.admin;
  insert into public.ui_texte (bereich, schluessel, sprache, wert, qa)
  select p_bereich, m.key, p_sprache, m.value, case when p_sprache = 'de-DE' then 'quelle' else 'import' end
    from jsonb_each(p_texte) m
   where left(m.key, 1) <> '_' and jsonb_typeof(m.value) in ('string', 'object')
     and (p_sprache = 'de-DE' or exists (select 1 from public.ui_texte d where d.bereich = p_bereich and d.schluessel = m.key and d.sprache = 'de-DE'))
  on conflict (bereich, schluessel, sprache) do nothing;
  get diagnostics n = row_count;
  return n;
end;
$$;
revoke all on function public.ui_texte_import(text, text, text, jsonb) from public, anon, authenticated;
grant execute on function public.ui_texte_import(text, text, text, jsonb) to service_role;

-- ---------- admin (stranica Übersetzung › Sučelje – 65-00b) ----------
-- stanje po jeziku: koliko ključeva ima tekst, koliko nedostaje (varijanta: nasljeđuje osnovu), koliko je zastarjelo, koliko je KI
create or replace function public.admin_ui_stand()
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((select jsonb_agg(jsonb_build_object(
      'code', s.code, 'basis', s.basis, 'spiel', s.spiel, 'admin', s.admin,
      'stand', (select jsonb_object_agg(b.bereich, jsonb_build_object(
                  'gesamt', b.gesamt,
                  'fertig', (select count(*) from public.ui_texte t join public.ui_texte d on d.bereich = t.bereich and d.schluessel = t.schluessel and d.sprache = 'de-DE' and d.aktiv
                              where t.bereich = b.bereich and t.sprache = s.code),
                  'veraltet', (select count(*) from public.ui_texte t where t.bereich = b.bereich and t.sprache = s.code and t.veraltet and t.aktiv),
                  'ki', (select count(*) from public.ui_texte t where t.bereich = b.bereich and t.sprache = s.code and t.qa = 'ki' and t.aktiv)))
                from (select d.bereich, count(*) gesamt from public.ui_texte d where d.sprache = 'de-DE' and d.aktiv group by d.bereich) b))
    order by (s.code = 'de-DE') desc, s.code) from public.ui_sprachen s), '[]'::jsonb);
end;
$$;
revoke all on function public.admin_ui_stand() from public, anon;
grant execute on function public.admin_ui_stand() to authenticated;

-- popis za uređivanje: njemački izvor + tekst na jeziku; p_filter: alle | fehlt | veraltet | ki; p_suche u ključu ili tekstu
create or replace function public.admin_ui_texte(p_bereich text, p_sprache text, p_filter text default 'alle', p_suche text default null,
                                                  p_limit int default 100, p_nach text default null)
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  q text := nullif(lower(btrim(coalesce(p_suche, ''))), '');
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_bereich not in ('spiel', 'admin') then raise exception 'admin:ui_bereich'; end if;
  if not exists (select 1 from public.ui_sprachen where code = p_sprache) then raise exception 'admin:sprache'; end if;
  return coalesce((select jsonb_agg(z order by z ->> 'schluessel') from (
    select jsonb_build_object('schluessel', d.schluessel, 'quelle', d.wert, 'wert', t.wert, 'qa', t.qa, 'veraltet', coalesce(t.veraltet, false),
                              'geaendert', t.geaendert) z
      from public.ui_texte d
      left join public.ui_texte t on t.bereich = d.bereich and t.schluessel = d.schluessel and t.sprache = p_sprache
     where d.bereich = p_bereich and d.sprache = 'de-DE' and d.aktiv
       and (p_nach is null or d.schluessel > p_nach)
       and (q is null or lower(d.schluessel) like '%' || q || '%' or lower(d.wert::text) like '%' || q || '%' or lower(coalesce(t.wert::text, '')) like '%' || q || '%')
       and case coalesce(p_filter, 'alle')
             when 'fehlt' then t.schluessel is null
             when 'veraltet' then coalesce(t.veraltet, false)
             when 'ki' then t.qa = 'ki'
             else true end
     order by d.schluessel
     limit greatest(1, least(coalesce(p_limit, 100), 500))) x), '[]'::jsonb);
end;
$$;
revoke all on function public.admin_ui_texte(text, text, text, text, int, text) from public, anon;
grant execute on function public.admin_ui_texte(text, text, text, text, int, text) to authenticated;

-- spremanje: njemački izvor promijenjen → svi prijevodi tog ključa „veraltet“; prijevod spremljen → veraltet = false, qa = mensch.
-- Zamjene {ime} moraju ostati iste kao u izvoru; množina mora imati oblik "other". p_wert = null → prijevod se briše (vrijedi osnova / izvor).
create or replace function public.admin_ui_text_speichern(p_bereich text, p_schluessel text, p_sprache text, p_wert jsonb)
returns jsonb
language plpgsql security definer set search_path = public
as $$
declare
  d public.ui_texte;
  alt jsonb;
  ph_q text[];
  ph_n text[];
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into d from public.ui_texte where bereich = p_bereich and schluessel = p_schluessel and sprache = 'de-DE' and aktiv;
  if d.schluessel is null then raise exception 'admin:ui_schluessel'; end if;
  if not exists (select 1 from public.ui_sprachen where code = p_sprache) then raise exception 'admin:sprache'; end if;
  select wert into alt from public.ui_texte where bereich = p_bereich and schluessel = p_schluessel and sprache = p_sprache;

  if p_wert is null or p_wert = '""'::jsonb then
    if p_sprache = 'de-DE' then raise exception 'admin:ui_leer'; end if;
    delete from public.ui_texte where bereich = p_bereich and schluessel = p_schluessel and sprache = p_sprache;
  else
    if jsonb_typeof(p_wert) not in ('string', 'object') or (jsonb_typeof(p_wert) = 'object' and not p_wert ? 'other') then raise exception 'admin:ui_form'; end if;
    -- zamjene {ime}: isti skup kao u njemačkom izvoru
    select coalesce(array_agg(distinct m[1] order by m[1]), '{}') into ph_q from regexp_matches(d.wert::text, '\{(\w+)\}', 'g') m;
    select coalesce(array_agg(distinct m[1] order by m[1]), '{}') into ph_n from regexp_matches(p_wert::text, '\{(\w+)\}', 'g') m;
    if p_sprache <> 'de-DE' and ph_q is distinct from ph_n then raise exception 'admin:ui_platzhalter'; end if;
    insert into public.ui_texte as t (bereich, schluessel, sprache, wert, qa, veraltet, geaendert)
    values (p_bereich, p_schluessel, p_sprache, p_wert, case when p_sprache = 'de-DE' then 'quelle' else 'mensch' end, false, now())
    on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert, qa = excluded.qa, veraltet = false, geaendert = now();
    if p_sprache = 'de-DE' and alt is distinct from p_wert then
      update public.ui_texte set veraltet = true where bereich = p_bereich and schluessel = p_schluessel and sprache <> 'de-DE';
    end if;
  end if;
  perform public.admin_protokoll_schreiben('ui_text', null, p_bereich || ':' || p_schluessel || ' (' || p_sprache || ')',
    jsonb_build_object('alt', alt, 'neu', p_wert));
  return jsonb_build_object('schluessel', p_schluessel, 'sprache', p_sprache, 'wert', p_wert);
end;
$$;
revoke all on function public.admin_ui_text_speichern(text, text, text, jsonb) from public, anon;
grant execute on function public.admin_ui_text_speichern(text, text, text, jsonb) to authenticated;

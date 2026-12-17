-- 16. 12. 2026 (Kresimir): Inhalte › Izdanja – stanje prijevoda, razlikovne riječi i Skretnica pucali su na statement_timeout (8 s):
-- stranica je pri otvaranju za svaku skupinu brojila sve odgovore po svakom jeziku (admin_izvor_jezici, admin_kurz_stand, admin_weiche_stand).
-- Sada: gumb „Snimi stanje“ broji skupinu po skupinu i jezik po jezik (jedan poziv = jedna skupina × jedan jezik ili jedan jezik Skretnice)
-- i sprema u admin_stanje; stranica pokazuje samo snimku. Stanje se mijenja samo kad izlaze nova pitanja i odgovori.
-- Brojanje skupine i jezika u jednom prolazu po odgovorima (prijevod + razlikovne riječi zajedno).
begin;

create table if not exists public.admin_stanje (
  vrsta     text not null check (vrsta in ('izvor', 'weiche')),
  kljuc     text not null,          -- izvor: zielgruppe; weiche: ''
  sprache   text not null,          -- izvor: jezik sadržaja (osnovni ili dodatni); weiche: jezik duela
  podaci    jsonb not null,
  snimljeno timestamptz not null default now(),
  primary key (vrsta, kljuc, sprache)
);
comment on table public.admin_stanje is '16. 12. 2026: snimka teških brojanja za admin Inhalte › Izdanja (gumb „Snimi stanje“); izvor = prijevod i razlikovne riječi po skupini i jeziku, weiche = Skretnica po jeziku';
alter table public.admin_stanje enable row level security;

-- čitanje: sve snimke + jezici skupina (osnovni prvi, pa dodatni) i jezici Skretnice – bez brojanja
create or replace function public.admin_stanje()
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'snimke', coalesce((select jsonb_agg(jsonb_build_object('vrsta', s.vrsta, 'kljuc', s.kljuc, 'sprache', s.sprache, 'podaci', s.podaci, 'snimljeno', s.snimljeno)
                                         order by s.vrsta, s.kljuc, s.sprache)
                          from public.admin_stanje s), '[]'::jsonb),
    'jezici', coalesce((select jsonb_object_agg(z.id, to_jsonb(array[z.sprache] || coalesce(z.dodatni_jezici, '{}'))) from public.zielgruppen z), '{}'::jsonb));
end;
$$;
revoke all on function public.admin_stanje() from public, anon;
grant execute on function public.admin_stanje() to authenticated;

-- jedna skupina × jedan jezik: po izdanju pitanja / odgovori / duel / nazivi grupa s tekstom na tom jeziku + razlikovne riječi (kao admin_kurz_stand)
create or replace function public.admin_stanje_snimi_izvor(p_zielgruppe text, p_sprache text)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare v jsonb; r jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.zielgruppen where id = p_zielgruppe) then raise exception 'izvor:nepoznat' using errcode = 'P0001'; end if;
  with f as (
    select f.edition, count(*) as fragen, count(*) filter (where coalesce(btrim(t.frage), '') <> '') as fragen_text
      from public.katalog_fragen f
      left join public.katalog_fragen_text t on t.zielgruppe = f.zielgruppe and t.edition = f.edition and t.code = f.code and t.sprache = p_sprache
     where f.zielgruppe = p_zielgruppe and f.aktiv
     group by f.edition),
  a as (
    select a.edition, count(*) as antworten,
           count(*) filter (where coalesce(btrim(t.name), '') <> '') as antworten_text,
           count(t.code) filter (where a.status <> 'Neaktivno') as k_odgovora,
           count(t.kurz) filter (where a.status <> 'Neaktivno') as k_generirano,
           count(*) filter (where a.status <> 'Neaktivno' and t.kurz_rucno) as k_rucno,
           count(*) filter (where a.status <> 'Neaktivno' and cardinality(t.kurz) > 0) as k_s_rijecima
      from public.katalog_antworten a
      left join public.katalog_antworten_text t on t.edition = a.edition and t.zielgruppe = a.zielgruppe and t.code = a.code and t.sprache = p_sprache
     where a.zielgruppe = p_zielgruppe and a.aktiv
     group by a.edition),
  d as (
    select d.edition, count(*) as duel,
           count(*) filter (where exists (select 1 from public.duell_texte t where t.code = d.id and t.sprache = p_sprache and coalesce(btrim(t.text), '') <> '')) as duel_text
      from public.duell_fragen d
     where d.zielgruppe = p_zielgruppe
     group by d.edition),
  g as (
    select (select count(*) from public.gruppen_namen n where n.zielgruppe = p_zielgruppe) as grupe,
           (select count(*) from public.gruppen_namen_text n where n.zielgruppe = p_zielgruppe and n.sprache = p_sprache) as grupe_text)
  select jsonb_build_object(
           'editionen', coalesce((select jsonb_agg(jsonb_build_object(
                                     'edition', f.edition, 'fragen', f.fragen, 'fragen_text', f.fragen_text,
                                     'antworten', coalesce(a.antworten, 0), 'antworten_text', coalesce(a.antworten_text, 0),
                                     'duel', coalesce(d.duel, 0), 'duel_text', coalesce(d.duel_text, 0),
                                     'grupe', g.grupe, 'grupe_text', g.grupe_text) order by f.edition)
                                    from f left join a on a.edition = f.edition left join d on d.edition = 'ed_' || f.edition cross join g), '[]'::jsonb),
           'kurz', (select jsonb_build_object('odgovora', coalesce(sum(k_odgovora), 0), 'generirano', coalesce(sum(k_generirano), 0),
                                              'rucno', coalesce(sum(k_rucno), 0), 's_rijecima', coalesce(sum(k_s_rijecima), 0)) from a))
    into v;
  insert into public.admin_stanje as s (vrsta, kljuc, sprache, podaci, snimljeno) values ('izvor', p_zielgruppe, p_sprache, v, now())
  on conflict (vrsta, kljuc, sprache) do update set podaci = excluded.podaci, snimljeno = excluded.snimljeno
  returning jsonb_build_object('vrsta', s.vrsta, 'kljuc', s.kljuc, 'sprache', s.sprache, 'podaci', s.podaci, 'snimljeno', s.snimljeno) into r;
  return r;
end;
$$;
revoke all on function public.admin_stanje_snimi_izvor(text, text) from public, anon;
grant execute on function public.admin_stanje_snimi_izvor(text, text) to authenticated;

-- Skretnica: jedan jezik (kao admin_weiche_stand, ali samo taj jezik)
create or replace function public.admin_stanje_snimi_weiche(p_jezik text)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare v jsonb; r jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select jsonb_build_object('fragen', count(*) filter (where grund is null), 'aussagen', 4 * count(*) filter (where grund is null),
                            'verweis', count(*) filter (where grund = 'verweis'), 'nicht_dazu', count(*) filter (where grund = 'nicht_dazu'))
    into v from public.weiche_fragen where jezik = p_jezik;
  insert into public.admin_stanje as s (vrsta, kljuc, sprache, podaci, snimljeno) values ('weiche', '', p_jezik, v, now())
  on conflict (vrsta, kljuc, sprache) do update set podaci = excluded.podaci, snimljeno = excluded.snimljeno
  returning jsonb_build_object('vrsta', s.vrsta, 'kljuc', s.kljuc, 'sprache', s.sprache, 'podaci', s.podaci, 'snimljeno', s.snimljeno) into r;
  return r;
end;
$$;
revoke all on function public.admin_stanje_snimi_weiche(text) from public, anon;
grant execute on function public.admin_stanje_snimi_weiche(text) to authenticated;

insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.st_snimi', 'de-DE', 'admin', to_jsonb('Stand speichern'::text), 'quelle'),
('admin.st_snimi', 'en-GB', 'admin', to_jsonb('Save status'::text), 'import'),
('admin.st_snimi', 'hr-HR', 'admin', to_jsonb('Snimi stanje'::text), 'import'),
('admin.st_hinweis', 'de-DE', 'admin', to_jsonb('Übersetzungsstand, unterscheidende Wörter und Weiche zu zählen dauert lange. Gezählt wird nur auf Knopfdruck, Quelle für Quelle und Sprache für Sprache – nach neuen Fragen und Antworten.'::text), 'quelle'),
('admin.st_hinweis', 'en-GB', 'admin', to_jsonb('Counting translation status, distinguishing words and Weiche takes long. It is counted only on request, source by source and language by language – after new questions and answers.'::text), 'import'),
('admin.st_hinweis', 'hr-HR', 'admin', to_jsonb('Brojanje stanja prijevoda, razlikovnih riječi i Skretnice traje dugo. Broji se samo na gumb, skupina po skupina i jezik po jezik – nakon novih pitanja i odgovora.'::text), 'import'),
('admin.st_laeuft', 'de-DE', 'admin', to_jsonb('Stand wird gespeichert: {i} / {n} – {was} …'::text), 'quelle'),
('admin.st_laeuft', 'en-GB', 'admin', to_jsonb('Saving status: {i} / {n} – {was} …'::text), 'import'),
('admin.st_laeuft', 'hr-HR', 'admin', to_jsonb('Snimam stanje: {i} / {n} – {was} …'::text), 'import'),
('admin.st_ok', 'de-DE', 'admin', to_jsonb('Stand gespeichert: {n} Zählungen.'::text), 'quelle'),
('admin.st_ok', 'en-GB', 'admin', to_jsonb('Status saved: {n} counts.'::text), 'import'),
('admin.st_ok', 'hr-HR', 'admin', to_jsonb('Stanje snimljeno: {n} brojanja.'::text), 'import'),
('admin.st_vom', 'de-DE', 'admin', to_jsonb('Stand vom {datum}'::text), 'quelle'),
('admin.st_vom', 'en-GB', 'admin', to_jsonb('Status of {datum}'::text), 'import'),
('admin.st_vom', 'hr-HR', 'admin', to_jsonb('Stanje od {datum}'::text), 'import'),
('admin.st_nema', 'de-DE', 'admin', to_jsonb('Stand noch nicht gespeichert'::text), 'quelle'),
('admin.st_nema', 'en-GB', 'admin', to_jsonb('Status not saved yet'::text), 'import'),
('admin.st_nema', 'hr-HR', 'admin', to_jsonb('Stanje još nije snimljeno'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

commit;

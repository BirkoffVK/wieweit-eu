-- Sprint 107-01 (27. 12. 2026): Sadržaj › Pitanja se nije otvarala – obje funkcije brojale su pri otvaranju cijele duell_texte i
-- katalog_antworten_text i prekidale se nakon 8 s. Sada: popis jezika bez brojanja, brojke iz snimke (admin_stanje, vrsta 'pitanja').
-- Snimka se broji na gumb „Prebroji“, dio po dio (izvor × vožnja / duel, uz to Lernen); mjereno 1–5 s po najvećem izvoru, samo preko indeksa.
begin;

-- nova vrsta snimke
alter table public.admin_stanje drop constraint if exists admin_stanje_vrsta_check;
alter table public.admin_stanje add constraint admin_stanje_vrsta_check check (vrsta in ('izvor', 'weiche', 'danas', 'pitanja'));

-- 1) popis jezika koji imaju sadržaj (brojke stranica nikad nije prikazivala)
create or replace function public.admin_inhalt_sprachen()
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object('sprache', j.kod, 'naziv', j.naziv) order by (j.kod = 'de') desc, j.kod)
      from public.jezici j
     where j.kod in (select t.sprache from public.katalog_fragen_text t)
        or exists (select 1 from public.lern_woerter w where w.sprache = j.kod)
        or exists (select 1 from public.duell_texte d where d.sprache = j.kod)), '[]'::jsonb);
end;
$$;

-- 2) dijelovi brojanja za jedan jezik: izvori s pitanjima na tom jeziku (vožnja), izvori čiji je jezik to (duel), Lernen
create or replace function public.pitanja_dijelovi(p_sprache text)
returns table (dio text, izvor text)
language sql stable security definer set search_path = ''
as $$
  select 'voznja', x.zielgruppe from (select distinct t.zielgruppe from public.katalog_fragen_text t where t.sprache = p_sprache) x
  union all
  select 'duel', z.id from public.zielgruppen z
   where (z.sprache = p_sprache or p_sprache = any (coalesce(z.dodatni_jezici, '{}')))
     and exists (select 1 from public.duell_fragen d where d.zielgruppe = z.id)
  union all
  select 'lernen', '' where exists (select 1 from public.lern_woerter w where w.sprache = p_sprache);
$$;
revoke all on function public.pitanja_dijelovi(text) from public, anon, authenticated;

-- 3) brojanje jednog dijela i upis u snimku (bez provjere admina – zovu je samo admin_pitanja_snimi i održavanje)
create or replace function public.pitanja_snimi(p_sprache text, p_dio text, p_izvor text)
returns timestamptz
language plpgsql security definer set search_path = ''
as $$
declare v jsonb; v_am timestamptz := now();
begin
  if p_dio = 'voznja' then
    -- materialized + left join: bez toga planer za jedan izvor spaja sva pitanja sa svim odgovorima (26 mil. međuredaka)
    with f as materialized (
      select f.edition, f.code, f.gruppe, f.status, f.freigabe, f.aktiv from public.katalog_fragen f where f.zielgruppe = p_izvor),
    k as (
      select f.gruppe, count(*) as fragen,
             count(*) filter (where f.status = 'bereit' and f.freigabe and f.aktiv) as bereit,
             count(*) filter (where coalesce(btrim(t.frage), '') <> '') as text
        from f join public.katalog_fragen_text t on t.edition = f.edition and t.zielgruppe = p_izvor and t.code = f.code and t.sprache = p_sprache
       group by f.gruppe),
    a as materialized (
      select a.edition, a.code, f.gruppe
        from f join public.katalog_antworten a on a.edition = f.edition and a.zielgruppe = p_izvor and a.frage_code = f.code
       where f.aktiv and a.aktiv and a.status <> 'Neaktivno'),
    o as (
      select a.gruppe, count(t.code) as antworten, count(t.code) filter (where coalesce(btrim(t.name), '') <> '') as text
        from a left join public.katalog_antworten_text t on t.edition = a.edition and t.zielgruppe = p_izvor and t.code = a.code and t.sprache = p_sprache
       group by a.gruppe)
    select jsonb_object_agg(k.gruppe, jsonb_build_object('fragen', k.fragen, 'bereit', k.bereit, 'text', k.text,
                                                         'antworten', coalesce(o.antworten, 0), 'antworten_text', coalesce(o.text, 0)))
      into v from k left join o on o.gruppe = k.gruppe where k.gruppe is not null;
  elsif p_dio = 'duel' then
    with f as materialized (
      select d.id, d.thema, d.gespielt, d.schwierigkeit, d.aktiv, d.test from public.duell_fragen d where d.zielgruppe = p_izvor)
    select jsonb_object_agg(x.thema, to_jsonb(x) - 'thema') into v
      from (select f.thema, count(*) as aktiv,
                   count(*) filter (where f.gespielt = 0) as nie,
                   count(*) filter (where f.schwierigkeit = 'leicht') as leicht,
                   count(*) filter (where f.schwierigkeit = 'mittel') as mittel,
                   count(*) filter (where f.schwierigkeit = 'schwer') as schwer
              from f join public.duell_texte t on t.code = f.id and t.sprache = p_sprache
             where f.aktiv and not f.test and f.thema is not null
             group by f.thema) x;
  elsif p_dio = 'lernen' then
    select jsonb_object_agg(x.podrucje, to_jsonb(x) - 'podrucje') into v
      from (select b.podrucje, count(*) as begriffe, coalesce(sum(w.n), 0) as woerter, coalesce(sum(s.n), 0) as saetze, coalesce(sum(d.n), 0) as beschreibungen
              from public.lern_begriffe b
              left join (select kod, count(*) n from public.lern_woerter where sprache = p_sprache and aktiv group by kod) w on w.kod = b.kod
              left join (select kod, count(*) n from public.lern_saetze where sprache = p_sprache and aktiv group by kod) s on s.kod = b.kod
              left join (select f.kod, count(*) n from public.lern_fragen_text t join public.lern_fragen f on f.frage_id = t.frage_id
                          where t.sprache = p_sprache and t.aktiv group by f.kod) d on d.kod = b.kod
             where b.aktiv
             group by b.podrucje) x;
  else
    raise exception 'admin:unbekannt' using errcode = 'P0001';
  end if;
  insert into public.admin_stanje as s (vrsta, kljuc, sprache, podaci, snimljeno)
  values ('pitanja', p_dio || ':' || p_izvor, p_sprache, coalesce(v, '{}'::jsonb), v_am)
  on conflict (vrsta, kljuc, sprache) do update set podaci = excluded.podaci, snimljeno = excluded.snimljeno;
  return v_am;
end;
$$;
revoke all on function public.pitanja_snimi(text, text, text) from public, anon, authenticated;

create or replace function public.admin_pitanja_snimi(p_sprache text, p_dio text, p_izvor text)
returns timestamptz
language plpgsql security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if not exists (select 1 from public.pitanja_dijelovi(p_sprache) d where d.dio = p_dio and d.izvor = p_izvor) then
    raise exception 'admin:unbekannt' using errcode = 'P0001';
  end if;
  return public.pitanja_snimi(p_sprache, p_dio, p_izvor);
end;
$$;
revoke all on function public.admin_pitanja_snimi(text, text, text) from public, anon;
grant execute on function public.admin_pitanja_snimi(text, text, text) to authenticated;

-- 4) pregled jednog jezika: zbroj snimki svih njegovih dijelova. 'snimljeno' = najstariji dio (null = još ništa), 'fali' = dijelovi bez snimke
create or replace function public.admin_fragen_uebersicht(p_sprache text)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare v_ed text := (select max(edition) from public.katalog_gruppen where ober is null);
        v_dijelovi jsonb; v_duel jsonb; v_voznja jsonb; v_lernen jsonb; v_am timestamptz; v_fali int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  with d as materialized (
    select x.dio, x.izvor, s.podaci, s.snimljeno
      from public.pitanja_dijelovi(p_sprache) x
      left join public.admin_stanje s on s.vrsta = 'pitanja' and s.kljuc = x.dio || ':' || x.izvor and s.sprache = p_sprache),
  z as materialized (
    select d.dio, g.key as gruppe, b.key as polje, sum(b.value::bigint) as n
      from d cross join lateral jsonb_each(coalesce(d.podaci, '{}'::jsonb)) g cross join lateral jsonb_each_text(g.value) b
     group by d.dio, g.key, b.key),
  r as (select dio, gruppe, jsonb_object_agg(polje, n) as brojevi from z group by dio, gruppe)
  select (select jsonb_agg(jsonb_build_object('dio', d.dio, 'izvor', d.izvor) order by d.dio, d.izvor) from d),
         (select jsonb_object_agg(gruppe, brojevi) from r where dio = 'duel'),
         (select jsonb_object_agg(gruppe, brojevi) from r where dio = 'voznja'),
         (select jsonb_object_agg(gruppe, brojevi) from r where dio = 'lernen'),
         (select min(d.snimljeno) from d), (select count(*) from d where d.snimljeno is null)
    into v_dijelovi, v_duel, v_voznja, v_lernen, v_am, v_fali;
  return jsonb_build_object(
    'sprache', p_sprache, 'snimljeno', v_am, 'fali', v_fali, 'dijelovi', coalesce(v_dijelovi, '[]'::jsonb),
    'duell', coalesce((
      select jsonb_agg(jsonb_build_object('gruppe', g.kod, 'name', g.name, 'bereich', g.bereich, 'aktiv', 0, 'nie', 0, 'leicht', 0, 'mittel', 0, 'schwer', 0)
                       || coalesce(v_duel -> g.kod, '{}'::jsonb) order by g.kod)
        from public.katalog_gruppen g where g.edition = v_ed and g.ober is null), '[]'::jsonb),
    'katalog', coalesce((
      select jsonb_agg(jsonb_build_object('gruppe', g.kod, 'name', g.name, 'bereich', g.bereich, 'fragen', 0, 'bereit', 0, 'text', 0, 'antworten', 0, 'antworten_text', 0)
                       || coalesce(v_voznja -> g.kod, '{}'::jsonb) order by g.kod)
        from public.katalog_gruppen g where g.edition = v_ed and g.ober is null), '[]'::jsonb),
    'lernen', coalesce((select jsonb_agg(jsonb_build_object('linie', e.key) || e.value order by e.key) from jsonb_each(v_lernen) e), '[]'::jsonb));
end;
$$;

-- 5) Sadržaj › Izdanja čita samo svoje snimke (izvor, weiche), bez novih 'pitanja' i bez 'danas'
create or replace function public.admin_stanje()
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'snimke', coalesce((select jsonb_agg(jsonb_build_object('vrsta', s.vrsta, 'kljuc', s.kljuc, 'sprache', s.sprache, 'podaci', s.podaci, 'snimljeno', s.snimljeno)
                                         order by s.vrsta, s.kljuc, s.sprache)
                          from public.admin_stanje s where s.vrsta in ('izvor', 'weiche')), '[]'::jsonb),
    'jezici', coalesce((select jsonb_object_agg(z.id, to_jsonb(array[z.sprache] || coalesce(z.dodatni_jezici, '{}'))) from public.zielgruppen z), '{}'::jsonb));
end;
$$;

-- 6) tekstovi admina
insert into public.ui_texte (bereich, schluessel, sprache, wert, qa)
select 'admin', k, s, to_jsonb(w), 'quelle' from (values
('admin.app_fr_zaehlen','de-DE','Neu zählen'),
('admin.app_fr_zaehlen','en-GB','Recount'),
('admin.app_fr_zaehlen','hr-HR','Prebroji'),
('admin.app_fr_zaehlen_tipp','de-DE','Zählt nur die gewählte Sprache, Quelle für Quelle. Nötig nach neuen Fragen, Antworten oder Übersetzungen.'),
('admin.app_fr_zaehlen_tipp','en-GB','Counts only the selected language, source by source. Needed after new questions, answers or translations.'),
('admin.app_fr_zaehlen_tipp','hr-HR','Broji samo izabrani jezik, izvor po izvor. Potrebno nakon novih pitanja, odgovora ili prijevoda.'),
('admin.app_fr_fehlt','de-DE','Noch nicht gezählt: {n} von {alle} Teilen. „Neu zählen“ holt sie nach.'),
('admin.app_fr_fehlt','en-GB','Not counted yet: {n} of {alle} parts. “Recount” adds them.'),
('admin.app_fr_fehlt','hr-HR','Još nije prebrojano: {n} od {alle} dijelova. „Prebroji“ ih dodaje.'),
('admin.app_fr_hinweis','de-DE','Nur Ansicht – bearbeitet wird im Editor. Zahlen aus der letzten Zählung.'),
('admin.app_fr_hinweis','en-GB','View only – editing happens in the editor. Figures from the last count.'),
('admin.app_fr_hinweis','hr-HR','Samo pregled – uređuje se u editoru. Brojke su iz zadnjeg brojanja.')
) x(k, s, w)
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

commit;

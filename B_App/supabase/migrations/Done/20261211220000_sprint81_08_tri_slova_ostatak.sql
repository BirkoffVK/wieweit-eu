-- Sprint 81-08 (Kresimir 11. 12. 2026: „uredi i tu tablicu jezici u igri da uzima u obzir tri slova; ima li još negdje …“):
-- 1. Jezici u igri (admin_sprachen_stand): dodatni jezici izvora (fr-CH → chf, it-CH → chi) broje vlastite tekstove prema osnovnom jeziku
--    izvora (chd), ne francuski / talijanski općenito. Ostali redci kao do sada (udio njemačkog izvora po prva dva slova).
-- 2. orte_sprache: oznaka jezika 2–3 slova (chd …); u igri s više jezika jezik sučelja → jezik sadržaja (fr → chf).
-- 3. jezik upisa igrača kad ga vožnja nema: jezik sučelja igre (at → de-AT → de, chd → de-CH → de), kao Edge (spielSprache) –
--    ne prva dva slova oznake igre (at, ch). fahrt_sprache, kandidat_eintragen, admin_frage.
-- 4. fragen_texte / tag_sprache_texte (testni podaci): oznaka od 3 slova bez rezanja.
begin;

-- 3. jezik upisa (dva slova) igre
create or replace function public.spiel_upis_sprache(p_spiel text)
returns text
language sql stable security definer set search_path = ''
as $$
  select left(coalesce((select j.ui_sprache from public.igre i join public.jezici j on j.kod = i.jezik
                         where i.kod = coalesce(p_spiel, public.standard_spiel())),
                       public.spiel_sprache(p_spiel)), 2);
$$;
grant execute on function public.spiel_upis_sprache(text) to authenticated;

create or replace function public.fahrt_sprache(p_sprache text, p_spiel text)
returns text
language sql stable security definer set search_path = ''
as $$
  select coalesce(nullif(left(lower(p_sprache), 2), ''), public.spiel_upis_sprache(p_spiel)); -- 81-08
$$;

do $$
declare d text;
begin
  d := pg_get_functiondef('public.kandidat_eintragen'::regproc);
  if position('left(public.spiel_sprache(o.igra), 2)' in d) = 0 then raise exception '81-08: kandidat_eintragen'; end if;
  execute replace(d, 'left(public.spiel_sprache(o.igra), 2)', 'public.spiel_upis_sprache(o.igra)');
  d := pg_get_functiondef('public.admin_frage'::regproc);
  if position('left(public.spiel_sprache(o.igra), 2)' in d) = 0 then raise exception '81-08: admin_frage'; end if;
  execute replace(d, 'left(public.spiel_sprache(o.igra), 2)', 'public.spiel_upis_sprache(o.igra)');
  -- 4. testni podaci
  d := pg_get_functiondef('public.fragen_texte'::regproc);
  if position('t.sprache = left(p_sprache, 2)' in d) = 0 then raise exception '81-08: fragen_texte'; end if;
  execute replace(d, 't.sprache = left(p_sprache, 2)', 't.sprache = case when p_sprache ~ ''^[a-z]{3}$'' then p_sprache else left(p_sprache, 2) end');
  d := pg_get_functiondef('public.tag_sprache_texte'::regproc);
  if position('t.sprache = left(p_sprache, 2)' in d) = 0 then raise exception '81-08: tag_sprache_texte'; end if;
  execute replace(d, 't.sprache = left(p_sprache, 2)', 't.sprache = case when p_sprache ~ ''^[a-z]{3}$'' then p_sprache else left(p_sprache, 2) end');
end $$;

-- 2. nazivi i tekstovi kolodvora po jeziku
create or replace function public.orte_sprache(p_igra text, p_jezik text)
returns jsonb
language sql stable security definer set search_path = ''
as $$
  with j as (
    select lower(p_jezik) as roh,
           case when coalesce(array_length(public.igra_jezici(p_igra), 1), 1) > 1 then public.igra_jezik_za(p_igra, p_jezik) end as kod
  )
  select coalesce(jsonb_object_agg(y.ort, jsonb_strip_nulls(jsonb_build_object('n', y.name, 't', nullif(y.text, '')))), '{}'::jsonb)
    from (select distinct on (x.ort) x.ort, x.name, x.text
            from public.igre i
            cross join j
            join public.netz_texte x on x.karta = i.karta and x.sprache in (j.roh, j.kod)
            join public.netz_orte o on o.karta = x.karta and o.id = x.ort and o.aktiv
           where i.kod = p_igra and (x.name is not null or x.text <> '')
           order by x.ort, (x.sprache = j.kod) desc) y;
$$;

-- 1. Jezici u igri
create or replace function public.admin_sprachen_stand()
returns jsonb
language plpgsql stable security definer set search_path = public
as $$
declare
  r jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  with
  ui as (select s.code, count(distinct t.schluessel) n
           from public.ui_sprachen s
           join public.ui_texte t on t.bereich = 'spiel' and t.aktiv and t.wert is not null
                                 and t.sprache in (s.code, coalesce(s.basis, s.code))
          group by s.code),
  kf as (select sprache l, count(*) n from public.katalog_fragen_text group by 1),
  ka as (select sprache l, count(*) n from public.katalog_antworten_text group by 1),
  du as (select sprache l, count(*) n from public.duell_texte group by 1),
  nz as (select sprache l, count(*) n from public.netz_texte where text <> '' group by 1),
  er as (select left(sprache, 2) l, count(distinct familie) n from public.erfolg_texte where coalesce(name, text) is not null group by 1),
  -- 81-08: dodatni jezik izvora (fr-CH → chf iz de-CH) – vlastiti tekstovi prema osnovnom jeziku izvora (chd)
  dod as (
    select distinct on (s.code) s.code, j.kod, z.id as zg, z.sprache as basis
      from public.ui_sprachen s
      join public.jezici j on j.ui_sprache = s.code
      join public.zielgruppen z on j.kod = any (z.dodatni_jezici)
     order by s.code, z.sortierung
  ),
  dod_n as (
    select d.code, d.kod,
           jsonb_build_object(
             'fragen', (select count(*) from public.katalog_fragen_text t where t.zielgruppe = d.zg and t.sprache = d.kod and coalesce(btrim(t.frage), '') <> ''),
             'antworten', (select count(*) from public.katalog_antworten_text t where t.zielgruppe = d.zg and t.sprache = d.kod and coalesce(btrim(t.name), '') <> ''),
             'duell', (select count(*) from public.duell_texte t where t.sprache = d.kod and coalesce(btrim(t.text), '') <> ''),
             'netz', (select count(*) from public.netz_texte t where t.sprache = d.kod and t.text <> '')) as n,
           jsonb_build_object(
             'fragen', (select count(*) from public.katalog_fragen_text t where t.zielgruppe = d.zg and t.sprache = d.basis),
             'antworten', (select count(*) from public.katalog_antworten_text t where t.zielgruppe = d.zg and t.sprache = d.basis),
             'duell', (select count(*) from public.duell_texte t where t.sprache = d.basis),
             'netz', (select count(*) from public.netz_texte t where t.sprache = d.basis and t.text <> '')) as ges
      from dod d
  )
  select jsonb_build_object(
    'gesamt', jsonb_build_object(
      'ui', (select count(*) from public.ui_texte where bereich = 'spiel' and aktiv and sprache = 'de-DE'),
      'fragen', coalesce((select n from kf where l = 'de'), 0),
      'antworten', coalesce((select n from ka where l = 'de'), 0),
      'duell', coalesce((select n from du where l = 'de'), 0),
      'netz', coalesce((select n from nz where l = 'de'), 0),
      'erfolge', (select count(*) from public.erfolg_familien)),
    'sprachen', coalesce(jsonb_agg(jsonb_build_object(
      'code', s.code, 'basis', s.basis, 'im_menue', s.im_menue,
      'ui', coalesce(ui.n, 0),
      'fragen', coalesce((dn.n ->> 'fragen')::int, kf.n, 0), 'antworten', coalesce((dn.n ->> 'antworten')::int, ka.n, 0),
      'duell', coalesce((dn.n ->> 'duell')::int, du.n, 0), 'netz', coalesce((dn.n ->> 'netz')::int, nz.n, 0),
      'erfolge', case when left(s.code, 2) = 'de' then (select count(*) from public.erfolg_familien) else coalesce(er.n, 0) end,
      'inhalt', dn.kod, 'gesamt_red', dn.ges)
      order by s.im_menue desc, s.code), '[]'::jsonb))
    into r
    from public.ui_sprachen s
    left join ui on ui.code = s.code
    left join dod_n dn on dn.code = s.code
    left join kf on kf.l = left(s.code, 2)
    left join ka on ka.l = left(s.code, 2)
    left join du on du.l = left(s.code, 2)
    left join nz on nz.l = left(s.code, 2)
    left join er on er.l = left(s.code, 2)
   where s.spiel;
  return r;
end;
$$;
revoke all on function public.admin_sprachen_stand() from public, anon;
grant execute on function public.admin_sprachen_stand() to authenticated;

insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.sp_inhalt', 'de-DE', 'admin', to_jsonb('Inhalt {kod}: Anteil der Grundsprache der Quelle'::text), 'quelle'),
('admin.sp_inhalt', 'en-GB', 'admin', to_jsonb('Content {kod}: share of the source''s base language'::text), 'import'),
('admin.sp_inhalt', 'hr-HR', 'admin', to_jsonb('Sadržaj {kod}: udio osnovnog jezika izvora'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

commit;

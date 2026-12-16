-- 15. 12. 2026 (Kresimir: „ima li još sličnih upita u adminu“): spore stranice stanja – admin_inhalt_sprachen (76 s), admin_uebersetzen_stand (24 s),
-- admin_sprachen_stand (9 s), admin_weiche_jezici (15 s) – brojanje po jeziku preko indeksa umjesto red po red.
begin;

CREATE OR REPLACE FUNCTION public.admin_inhalt_sprachen()
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object('sprache', s.sprache, 'duell', s.duell, 'katalog', s.katalog, 'lernen', s.lernen)
                     order by (s.sprache = 'de') desc, s.sprache)
      -- 15. 12. 2026: jedno brojanje po jeziku (indeks sprache) umjesto podupita po jeziku – prije 76 s (statement timeout);
      -- duel = svi tekstovi duela tog jezika (bez spajanja s aktivnim pitanjima)
      from (select coalesce(du.sprache, kf.sprache, lw.sprache) as sprache, coalesce(du.n, 0) as duell, coalesce(kf.n, 0) as katalog, coalesce(lw.n, 0) as lernen
              from (select t.sprache, count(*) as n from public.duell_texte t group by 1) du
              full join (select k.sprache, count(*) as n from public.katalog_fragen_text k group by 1) kf on kf.sprache = du.sprache
              full join (select w.sprache, count(*) as n from public.lern_woerter w where w.aktiv group by 1) lw on lw.sprache = coalesce(du.sprache, kf.sprache)) s), '[]'::jsonb);
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_uebersetzen_stand(p_sprache text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    -- 15. 12. 2026: brojanje preko indeksa jezika (prije provjera svakog od 2,1 mil. odgovora – 24 s); fertig = tekstovi tog jezika
    'katalog_antwort', jsonb_build_object(
                          'gesamt', (select count(*) from public.katalog_antworten a where a.aktiv and a.status <> 'Neaktivno'),
                          'fertig', (select count(*) from public.katalog_antworten_text t where t.sprache = p_sprache)),
    'katalog_frage', (select jsonb_build_object('gesamt', count(*),
                        'fertig', count(*) filter (where exists (select 1 from public.katalog_fragen_text t
                                                                  where t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code and t.sprache = p_sprache)))
                        from public.katalog_fragen f where f.aktiv),
    'duell', jsonb_build_object(
                'gesamt', (select count(*) from public.duell_fragen d where d.aktiv and not d.test),
                'fertig', (select count(*) from public.duell_texte t where t.sprache = p_sprache)),
    'lernen', (select jsonb_build_object('gesamt', count(*),
                 'fertig', count(*) filter (where exists (select 1 from public.lern_woerter w where w.kod = b.kod and w.sprache = p_sprache)))
                 from public.lern_begriffe b where b.aktiv),
    -- 64-03c: rečenice kolodvora (izvor = tekst na jeziku igre)
    'netz', (select jsonb_build_object('gesamt', count(*),
               'fertig', count(*) filter (where exists (select 1 from public.netz_texte z
                                                         where z.karta = x.karta and z.ort = x.ort and z.sprache = p_sprache and z.text <> '')))
               from public.netz_texte x
               join public.karte s on s.kod = x.karta
               join public.netz_orte o on o.karta = x.karta and o.id = x.ort and o.aktiv
              where x.sprache = s.jezik and x.text <> ''));
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_sprachen_stand()
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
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
  kf as (select sprache l, count(*) n from public.katalog_fragen_text where coalesce(btrim(frage), '') <> '' group by 1),
  -- 15. 12. 2026: odgovori i duel brojeni preko indeksa jezika (bez provjere praznog teksta na milijunima redaka – 9 s)
  ka as (select sprache l, count(*) n from public.katalog_antworten_text group by 1),
  du as (select sprache l, count(*) n from public.duell_texte group by 1),
  nz as (select sprache l, count(*) n from public.netz_texte where text <> '' group by 1),
  er as (select left(sprache, 2) l, count(distinct familie) n from public.erfolg_texte where coalesce(name, text) is not null group by 1),
  -- jezik sadržaja retka: naša oznaka (jezici) ili prva dva slova jezika sučelja
  sp as (select s.*, coalesce((select j.kod from public.jezici j where j.ui_sprache = s.code order by j.reihenfolge limit 1), left(s.code, 2)) as inhalt
           from public.ui_sprachen s where s.spiel)
  select jsonb_build_object(
    'gesamt', jsonb_build_object(
      'ui', (select count(*) from public.ui_texte where bereich = 'spiel' and aktiv and sprache = 'de-DE'),
      'erfolge', (select count(*) from public.erfolg_familien)),
    'sprachen', coalesce(jsonb_agg(jsonb_build_object(
      'code', s.code, 'basis', s.basis, 'im_menue', s.im_menue, 'inhalt', s.inhalt,
      'ui', coalesce(ui.n, 0),
      'fragen', coalesce(kf.n, 0), 'antworten', coalesce(ka.n, 0), 'duell', coalesce(du.n, 0), 'netz', coalesce(nz.n, 0),
      'erfolge', case when left(s.code, 2) = 'de' then (select count(*) from public.erfolg_familien) else coalesce(er.n, 0) end)
      order by s.im_menue desc, s.code), '[]'::jsonb))
    into r
    from sp s
    left join ui on ui.code = s.code
    left join kf on kf.l = s.inhalt
    left join ka on ka.l = s.inhalt
    left join du on du.l = s.inhalt
    left join nz on nz.l = s.inhalt
    left join er on er.l = left(s.code, 2);
  return r;
end;
$function$;

create or replace function public.admin_weiche_jezici()
 returns text[]
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  -- 15. 12. 2026: jezici iz skupina (zielgruppen), postojanje pitanja preko indeksa duell_fragen_jezik_idx (prije distinct nad 770.000 redaka)
  return array(select j from (select distinct public.duell_quelle_jezik(z.id) as j from public.zielgruppen z) x
                where j is not null
                  and exists (select 1 from public.duell_fragen f where f.aktiv and public.duell_quelle_jezik(f.zielgruppe) = x.j)
                order by 1);
end;
$function$;

commit;

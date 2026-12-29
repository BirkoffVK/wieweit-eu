-- Sprint 107-02 (27. 12. 2026): Jezici › Jezici u igri se nije otvarala – brojala je sve odgovore i duel tekstove (11 mil. redaka).
-- Stranica za sadržaj pokazuje samo ✓ / –: to daje exists preko indeksa. Broj (natpis na prelazak mišem) dolazi iz snimke 'pitanja' (107-01):
-- null = sadržaj postoji, još nije prebrojan (Sadržaj › Pitanja › Prebroji).
create or replace function public.admin_sprachen_stand()
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare r jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  with
  t as materialized (select t.sprache, t.schluessel from public.ui_texte t where t.bereich = 'spiel' and t.aktiv and t.wert is not null),
  ui as (select x.code, count(*) n
           from (select distinct s.code, t.schluessel from public.ui_sprachen s join t on t.sprache = s.code or t.sprache = s.basis where s.spiel) x
          group by x.code),
  kf as (select sprache l, count(*) n from public.katalog_fragen_text group by 1),
  nz as (select sprache l, count(*) n from public.netz_texte where text <> '' group by 1),
  er as (select left(sprache, 2) l, count(distinct familie) n from public.erfolg_texte where coalesce(name, text) is not null group by 1),
  sn as (select s.sprache l, sum((g.value ->> 'antworten_text')::bigint) antworten, sum((g.value ->> 'aktiv')::bigint) duell
           from public.admin_stanje s cross join lateral jsonb_each(s.podaci) g where s.vrsta = 'pitanja' group by 1),
  -- jezik sadržaja retka: naša oznaka (jezici) ili prva dva slova jezika sučelja
  sp as (select s.*, coalesce((select j.kod from public.jezici j where j.ui_sprache = s.code order by j.reihenfolge limit 1), left(s.code, 2)) as inhalt
           from public.ui_sprachen s where s.spiel)
  select jsonb_build_object(
    'gesamt', jsonb_build_object(
      'ui', (select count(*) from public.ui_texte where bereich = 'spiel' and aktiv and sprache = 'de-DE'),
      'erfolge', (select count(*) from public.erfolg_familien)),
    'sprachen', coalesce(jsonb_agg(jsonb_build_object(
      'code', s.code, 'basis', s.basis, 'im_menue', s.im_menue, 'inhalt', s.inhalt,
      'ui', coalesce(ui.n, 0), 'fragen', coalesce(kf.n, 0),
      'antworten', case when not exists (select 1 from public.katalog_antworten_text a where a.sprache = s.inhalt) then 0 else nullif(sn.antworten, 0) end,
      'duell', case when not exists (select 1 from public.duell_texte d where d.sprache = s.inhalt) then 0 else nullif(sn.duell, 0) end,
      'netz', coalesce(nz.n, 0),
      'erfolge', case when left(s.code, 2) = 'de' then (select count(*) from public.erfolg_familien) else coalesce(er.n, 0) end)
      order by s.im_menue desc, s.code), '[]'::jsonb))
    into r
    from sp s
    left join ui on ui.code = s.code
    left join kf on kf.l = s.inhalt
    left join sn on sn.l = s.inhalt
    left join nz on nz.l = s.inhalt
    left join er on er.l = left(s.code, 2);
  return r;
end;
$$;

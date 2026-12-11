-- Jezici u igri (Kresimir 11. 12. 2026): stupac Postignuća za de-* pokazivao 2 %. Njemački je osnova (tekstovi u erfolg_familien,
-- ne u erfolg_texte), pa je spajanje po prva dva slova nalazilo samo jedan de-CH redak. erfolg_text za de-* uvijek ima osnovni tekst
-- → de-* = sva postignuća. Ostalo nepromijenjeno (66-01).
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
  er as (select left(sprache, 2) l, count(distinct familie) n from public.erfolg_texte where coalesce(name, text) is not null group by 1)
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
      'fragen', coalesce(kf.n, 0), 'antworten', coalesce(ka.n, 0), 'duell', coalesce(du.n, 0),
      'netz', coalesce(nz.n, 0),
      'erfolge', case when left(s.code, 2) = 'de' then (select count(*) from public.erfolg_familien) else coalesce(er.n, 0) end)
      order by s.im_menue desc, s.code), '[]'::jsonb))
    into r
    from public.ui_sprachen s
    left join ui on ui.code = s.code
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

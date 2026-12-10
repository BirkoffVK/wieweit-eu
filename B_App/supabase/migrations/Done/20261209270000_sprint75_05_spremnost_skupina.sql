-- Sprint 75-05 (9. 12. 2026, A_Doku/AC_Sprint/Sprint-75): spremnost po CILJNOJ SKUPINI (pregled prije izlaska: de, hr, YU, en).
-- Postojeća tablica „Jezici u igri“ (admin_sprachen_stand, po kodu sučelja) ostaje netaknuta; ovo je dodatni pregled iznad nje.
-- Po skupini: sučelje (kod skupine ako postoji u ui_sprachen, inače prvi kod istog jezika), Vožnja (gotova izdanja, dani do, rupe),
-- nazivi grupa, duel / kolodvori / Erfolgi / Lernen na jeziku skupine (duel još bez skupine – 75-06).
begin;

create or replace function public.admin_zielgruppen_bereit()
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare
  r jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  with
  haupt as (select s.zielgruppe as zg from public.spiele s where s.haupt is null and s.zielgruppe is not null order by s.id limit 1), -- glavna igra (haupt = null)
  ui_ges as (select count(*) as n from public.ui_texte where bereich = 'spiel' and aktiv and sprache = 'de-DE'),
  ui as (select s.code, left(s.code, 2) as l, s.im_menue, count(distinct t.schluessel) as n
           from public.ui_sprachen s
           join public.ui_texte t on t.bereich = 'spiel' and t.aktiv and t.wert is not null and t.sprache in (s.code, coalesce(s.basis, s.code))
          where s.spiel
          group by s.code, s.im_menue),
  du_ges as (select count(*) as n from public.duell_fragen where aktiv),
  du as (select t.sprache as l, count(*) as n from public.duell_fragen f join public.duell_texte t on t.code = f.id where f.aktiv group by 1),
  nz_ges as (select count(*) as n from public.netz_orte where aktiv),
  nz as (select sprache as l, count(*) as n from public.netz_texte where coalesce(text, '') <> '' group by 1),
  er_ges as (select count(*) as n from public.erfolg_familien),
  er as (select left(sprache, 2) as l, count(distinct familie) as n from public.erfolg_texte where coalesce(name, text) is not null group by 1),
  le as (select sprache as l, count(*) as n from public.lern_woerter where aktiv group by 1),
  gr_ges as (select count(*) as n from public.inhalt_gruppen),
  gr as (select zielgruppe as zg, count(*) as n from public.gruppen_namen group by 1)
  select jsonb_build_object(
    'gesamt', jsonb_build_object('ui', (select n from ui_ges), 'duell', (select n from du_ges), 'netz', (select n from nz_ges),
                                 'erfolge', (select n from er_ges), 'gruppen', (select n from gr_ges)),
    'gruppen', coalesce(jsonb_agg(jsonb_build_object(
      'id', z.id, 'name', z.name, 'sprache', z.sprache, 'aktiv', z.aktiv, 'haupt', z.id = (select zg from haupt),
      'ui_code', u.code, 'ui', coalesce(u.n, 0),
      'izdanja', coalesce((select jsonb_agg(s.edition order by s.edition) from public.katalog_izdanje_status s
                            where s.zielgruppe = z.id and s.status = 'fertig'), '[]'::jsonb),
      'plan_bis', (select max(o.game_date) from public.daily_offer_gruppe g join public.daily_offers o on o.id = g.daily_offer_id where g.zielgruppe = z.id),
      'gruppen_namen', coalesce((select n from gr where gr.zg = z.id), 0),
      'duell', coalesce((select n from du where du.l = z.sprache), 0),
      'netz', coalesce((select n from nz where nz.l = z.sprache), 0),
      'erfolge', coalesce((select n from er where er.l = z.sprache), 0),
      'lernen', coalesce((select n from le where le.l = z.sprache), 0))
      order by z.sortierung, z.id), '[]'::jsonb))
    into r
    from public.zielgruppen z
    left join lateral (select ui.code, ui.n from ui where ui.code = z.id or ui.l = z.sprache
                        order by (ui.code = z.id) desc, ui.im_menue desc, ui.code limit 1) u on true;
  return r;
end;
$$;
revoke all on function public.admin_zielgruppen_bereit() from public, anon;
grant execute on function public.admin_zielgruppen_bereit() to authenticated;

commit;

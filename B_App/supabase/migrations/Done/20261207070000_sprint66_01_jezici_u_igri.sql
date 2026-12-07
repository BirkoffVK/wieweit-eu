-- Sprint 66-01 (Kresimir 6. 12. 2026): Übersetzung › Jezici u igri – tablica koliko je čega prevedeno po jeziku i kvačica na kraju retka
-- koja jezik otvara u izborniku sučelja (igra, stranice Workera). Kresimir sam odlučuje (bez blokade); otvoreno za početak:
-- de-DE, de-AT, de-CH, hr-HR, en-GB, en-US, en-AU.
--   ui_sprachen.im_menue                  – jezik je u izborniku (ostali i dalje rade za tko ga već ima u profilu, a testeri vide sve)
--   admin_sprachen_stand()                – po jeziku: sučelje, pitanja i odgovori Kataloga, duel, kolodvori, Erfolgi (+ ukupno na njemačkom)
--   admin_sprache_menue_setzen(code, an)  – kvačica (u admin_protokoll)
--   ui_texte_export()                     – sada i im_menue (build piše popis izbornika)
-- Igrač promjenu vidi nakon sljedećeg builda igre i deploya Workera.
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run (ponovno pokretanje je bezopasno).

alter table public.ui_sprachen add column if not exists im_menue boolean not null default false;
comment on column public.ui_sprachen.im_menue is '66-01: jezik u izborniku sučelja igre (kvačica u Übersetzung › Jezici u igri)';

-- prvo otvaranje (samo dok nijedan jezik nije u izborniku – ponovno pokretanje ne poništava kvačice iz admina)
update public.ui_sprachen set im_menue = true
 where code in ('de-DE', 'de-AT', 'de-CH', 'hr-HR', 'en-GB', 'en-US', 'en-AU')
   and not exists (select 1 from public.ui_sprachen where im_menue);

create or replace function public.ui_texte_export()
returns jsonb
language sql stable security definer set search_path = public
as $$
  select jsonb_build_object(
    'sprachen', coalesce((select jsonb_agg(jsonb_build_object('code', s.code, 'basis', s.basis, 'spiel', s.spiel, 'admin', s.admin, 'im_menue', s.im_menue)
                                           order by s.code)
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

-- stanje po jeziku: sučelje po punom kodu (varijanta + osnova), sadržaj po jeziku (prva dva slova; Erfolgi po punom kodu → po jeziku)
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
      'netz', coalesce(nz.n, 0), 'erfolge', coalesce(er.n, 0))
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

create or replace function public.admin_sprache_menue_setzen(p_code text, p_an boolean)
returns void
language plpgsql security definer set search_path = public
as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_code = 'de-DE' and not p_an then raise exception 'admin:sprache_de'; end if; -- izvorni jezik ostaje uvijek u izborniku
  update public.ui_sprachen set im_menue = p_an, geaendert = now() where code = p_code and spiel;
  if not found then raise exception 'admin:sprache_unbekannt'; end if;
  perform public.admin_protokoll_schreiben('sprache', null, p_code, jsonb_build_object('im_menue', p_an));
end;
$$;
revoke all on function public.admin_sprache_menue_setzen(text, boolean) from public, anon;
grant execute on function public.admin_sprache_menue_setzen(text, boolean) to authenticated;

-- provjera: select code, im_menue from public.ui_sprachen where im_menue order by 1;

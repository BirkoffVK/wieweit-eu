-- 16. 12. 2026 (Kresimir): jezik nacionalne igre vrijedi za sve tri razine i za duel; otvorena nacionalna igra je zemlja igrača
-- (HR otvorena → KO-EU · IR-EXYU · HR). Igra (lib/liga.ts inhaltUi) šalje jezik sadržaja po nacionalnoj igri; ovdje:
-- 1) spiele_setzen – samo tri igre u profil (bez jezika sučelja; sprachen_einstellen s null briše sučelje) – igra je zove kad se trojka promijeni;
-- 2) spieler_duell_jezik – jezik sadržaja iz NACIONALNE igre profila (prije: zadnja otvorena igra), sučelje samo unutar nje (Švicarska).
begin;

create or replace function public.spiele_setzen(p_spiele text[])
returns text[]
language plpgsql security definer set search_path = '' as $$
declare v_uid uuid := (select auth.uid()); v_spiele text[];
begin
  if v_uid is null then raise exception 'konto:nicht_angemeldet' using errcode = 'P0001'; end if;
  v_spiele := array(select z.x from (select u.x, min(u.o) as o from unnest(coalesce(p_spiele, '{}')) with ordinality as u(x, o) group by u.x) z order by z.o);
  if cardinality(v_spiele) > 3 then raise exception 'sprache:zu_viele' using errcode = 'P0001', detail = json_build_object('n', 3)::text; end if;
  if exists (select 1 from unnest(v_spiele) as u(x) where not exists (select 1 from public.igre i where i.kod = u.x and i.aktiv)) then
    raise exception 'sprache:spiel_unbekannt' using errcode = 'P0001';
  end if;
  update public.profiles set spiele = nullif(v_spiele, '{}') where id = v_uid;
  return v_spiele;
end;
$$;
revoke all on function public.spiele_setzen(text[]) from public, anon;
grant execute on function public.spiele_setzen(text[]) to authenticated;

create or replace function public.spieler_duell_jezik(p_user uuid)
returns text
language sql
stable
security definer
set search_path to ''
as $function$
  with c as (select public.igra_jezik_za(
                      coalesce((select i.kod from public.igre i where i.kod = any (p.spiele) and i.razina = 'nac'
                                 order by array_position(p.spiele, i.kod) limit 1), p.igra),
                      public.ui_sprache_von(p_user)) as x
               from public.profiles p where p.id = p_user and (p.igra is not null or p.spiele is not null))
  select coalesce(
    (select d.izvor from public.duel_jezik d, c where d.jezik = c.x),
    (select z.sprache from public.zielgruppen z, c
      where (z.sprache = c.x or c.x = any (z.dodatni_jezici))
        and exists (select 1 from public.duell_fragen f where f.zielgruppe = z.id and f.aktiv)
      order by (z.sprache = c.x) desc, z.sortierung, z.id
      limit 1),
    (select i.jezik from public.profiles p join public.igre i on i.kod = p.igra where p.id = p_user),
    public.spiel_sprache(public.standard_spiel()));
$function$;

commit;

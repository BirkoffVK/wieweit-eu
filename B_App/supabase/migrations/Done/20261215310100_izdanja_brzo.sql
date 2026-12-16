-- 15. 12. 2026 (Kresimir: „da napravi to“): Sadržaj › Izdanja – statement timeout (katalog_izdanja_zahlen ≈ 30 s nad svim odgovorima).
-- Pregled bez provjere naziva odgovora; „gotovo“ i gumb „Provjeri“ provjeravaju samo jedno izdanje (≈ 0,03 s).
begin;

drop function public.katalog_izdanja_zahlen();
create or replace function public.katalog_izdanja_zahlen(p_zielgruppe text default null, p_edition text default null, p_odgovori boolean default true)
 returns table(zielgruppe text, edition text, fragen integer, inaktiv integer, freigegeben integer, unvollstaendig integer, antworten_ohne_name integer, von date, bis date)
 language sql
 stable security definer
 set search_path to ''
as $function$
  -- 15. 12. 2026: filtar izvor / izdanje; p_odgovori = false → bez provjere naziva odgovora (2,1 mil. × 2,8 mil. redaka ≈ 30 s), antworten_ohne_name = null
  with txt as (
    select t.zielgruppe, t.edition, t.code
      from public.katalog_fragen_text t
      join public.zielgruppen z on z.id = t.zielgruppe and t.sprache = z.sprache
     where coalesce(btrim(t.frage), '') <> ''
       and (p_zielgruppe is null or t.zielgruppe = p_zielgruppe) and (p_edition is null or t.edition = p_edition)
  ), ohne as (
    select a.zielgruppe, a.edition, a.frage_code as code, count(*)::int as n
      from public.katalog_antworten a
      join public.zielgruppen z on z.id = a.zielgruppe
     where p_odgovori and a.aktiv
       and (p_zielgruppe is null or a.zielgruppe = p_zielgruppe) and (p_edition is null or a.edition = p_edition)
       and not exists (select 1 from public.katalog_antworten_text t
                        where t.zielgruppe = a.zielgruppe and t.edition = a.edition and t.code = a.code
                          and t.sprache = z.sprache and coalesce(btrim(t.name), '') <> '')
     group by 1, 2, 3
  ), q as (
    select f.zielgruppe, f.edition, f.code, f.aktiv, f.freigabe, (txt.code is not null) as mit_text, coalesce(ohne.n, 0) as ohne_name
      from public.katalog_fragen f
      left join txt  on txt.zielgruppe = f.zielgruppe and txt.edition = f.edition and txt.code = f.code
      left join ohne on ohne.zielgruppe = f.zielgruppe and ohne.edition = f.edition and ohne.code = f.code
     where f.zielgruppe is not null
       and (p_zielgruppe is null or f.zielgruppe = p_zielgruppe) and (p_edition is null or f.edition = p_edition)
  ), obj as (
    select o.zielgruppe, o.edition, min(o.datum) as von, max(o.datum) as bis
      from public.katalog_objave o
     where (p_zielgruppe is null or o.zielgruppe = p_zielgruppe) and (p_edition is null or o.edition = p_edition)
     group by 1, 2
  )
  select q.zielgruppe, q.edition,
         (count(*) filter (where q.aktiv))::int,
         (count(*) filter (where not q.aktiv))::int,
         (count(*) filter (where q.aktiv and q.freigabe))::int,
         (count(*) filter (where q.aktiv and (not q.mit_text or q.ohne_name > 0)))::int,
         case when p_odgovori then (coalesce(sum(q.ohne_name) filter (where q.aktiv), 0))::int end,
         obj.von, obj.bis
    from q
    left join obj on obj.zielgruppe = q.zielgruppe and obj.edition = q.edition
   group by q.zielgruppe, q.edition, obj.von, obj.bis;
$function$;

-- provjera jednog izdanja (gumb „Provjeri“ u Izdanjima): pitanja bez teksta ili s odgovorom bez naziva
create or replace function public.admin_izdanje_provjera(p_zielgruppe text, p_edition text)
 returns jsonb
 language plpgsql
 stable security definer
 set search_path to ''
as $function$
declare v record;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into v from public.katalog_izdanja_zahlen(p_zielgruppe, p_edition, true) x;
  return jsonb_build_object('unvollstaendig', coalesce(v.unvollstaendig, 0), 'antworten_ohne_name', coalesce(v.antworten_ohne_name, 0));
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_izdanja_pregled()
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  -- 77-06c: zadani izvor = izvor prve aktivne igre (umjesto glavne ciljne skupine)
  v_haupt text := (select i.quellen->0->>'quelle' from public.igre i where i.aktiv order by i.reihenfolge, i.nr limit 1);
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (
    with zahlen as (select * from public.katalog_izdanja_zahlen(null, null, false)), -- 15. 12. 2026: bez provjere naziva odgovora (gumb „Provjeri“)
    -- 75-06b: duel po ciljnoj skupini (ed_01 bez skupine = glavna skupina igre); tekst na jeziku skupine
    d_q as (
      select coalesce(f.zielgruppe, v_haupt) as zg, f.edition, f.id, f.aktiv
        from public.duell_fragen f
    ),
    d_n as (
      select q.zg, q.edition, count(*)::int as fragen, (count(*) filter (where q.aktiv))::int as aktiv, count(t.code)::int as mit_text
        from d_q q
        left join public.zielgruppen z on z.id = q.zg
        left join public.duell_texte t on t.code = q.id and t.sprache = z.sprache and coalesce(btrim(t.text), '') <> ''
       group by q.zg, q.edition
    )
    select jsonb_build_object(
      'heute', (now() at time zone 'Europe/Berlin')::date,
      'editionen', coalesce((select jsonb_agg(jsonb_build_object('edition', e.edition, 'name', e.name) order by e.edition)
                               from public.katalog_editionen e), '[]'::jsonb),
      'zielgruppen', coalesce((
        select jsonb_agg(jsonb_build_object(
                 'id', z.id, 'name', z.name, 'sprache', z.sprache, 'aktiv', exists (select 1 from public.igre i, jsonb_array_elements(coalesce(i.quellen, '[]'::jsonb)) q where q ->> 'quelle' = z.id),
                 -- 77-06c: igre kojima je ovaj izvor u quellen
                 'spiele', coalesce((select jsonb_agg(i.kod order by i.kod) from public.igre i
                                      where exists (select 1 from jsonb_array_elements(i.quellen) q where q->>'quelle' = z.id)), '[]'::jsonb),
                 -- 87-13: broj aktivnih pitanja po razini
                 'razine', coalesce((select jsonb_object_agg(x.razina, x.n) from (select f.razina, count(*)::int as n from public.katalog_fragen f
                                      where f.zielgruppe = z.id and f.aktiv and f.razina is not null group by f.razina) x), '{}'::jsonb),
                 'izdanja', coalesce((
                   select jsonb_agg(jsonb_build_object(
                            'edition', x.edition, 'status', coalesce(st.status, 'in_arbeit'), 'geaendert', st.geaendert,
                            'fragen', x.fragen, 'inaktiv', x.inaktiv, 'freigegeben', x.freigegeben,
                            'unvollstaendig', x.unvollstaendig, 'antworten_ohne_name', x.antworten_ohne_name,
                            'von', x.von, 'bis', x.bis) order by x.edition)
                     from zahlen x
                     left join public.katalog_izdanje_status st on st.zielgruppe = x.zielgruppe and st.edition = x.edition
                    where x.zielgruppe = z.id), '[]'::jsonb))
               order by z.sortierung, z.id)
          from public.zielgruppen z), '[]'::jsonb),
      'duell', coalesce((
        select jsonb_agg(jsonb_build_object('zielgruppe', n.zg, 'edition', n.edition, 'status', coalesce(st.status, 'in_arbeit'),
                                            'fragen', n.fragen, 'aktiv', n.aktiv, 'mit_text', n.mit_text)
               order by (select z.sortierung from public.zielgruppen z where z.id = n.zg), n.edition)
          from d_n n left join public.duell_izdanje_status st on st.zielgruppe = n.zg and st.edition = n.edition), '[]'::jsonb))
  );
end;
$function$;

CREATE OR REPLACE FUNCTION public.admin_izdanje_status_setzen(p_zielgruppe text, p_edition text, p_status text)
 RETURNS void
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare
  v record;
  v_alt text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_status not in ('in_arbeit', 'fertig', 'archiv') then raise exception 'izdanje:status'; end if;
  select * into v from public.katalog_izdanja_zahlen(p_zielgruppe, p_edition, true) x; -- 15. 12. 2026: samo ovo izdanje
  if not found then raise exception 'izdanje:leer'; end if;
  if p_status = 'fertig' then
    if v.fragen = 0 then raise exception 'izdanje:leer'; end if;
    if v.unvollstaendig > 0 then raise exception 'izdanje:nicht_uebersetzt'; end if;
    if v.freigegeben < v.fragen then raise exception 'izdanje:nicht_freigegeben'; end if;
  end if;
  select s.status into v_alt from public.katalog_izdanje_status s where s.zielgruppe = p_zielgruppe and s.edition = p_edition;
  insert into public.katalog_izdanje_status as s (edition, zielgruppe, status, geaendert)
  values (p_edition, p_zielgruppe, p_status, now())
  on conflict (edition, zielgruppe) do update set status = excluded.status, geaendert = now();
  perform public.admin_protokoll_schreiben('izdanje_status', null, p_zielgruppe || ' ' || p_edition,
          jsonb_build_object('alt', coalesce(v_alt, 'in_arbeit'), 'neu', p_status));
end;
$function$;

revoke all on function public.katalog_izdanja_zahlen(text, text, boolean) from public, anon, authenticated;

insert into public.ui_texte (bereich, schluessel, sprache, wert, qa) values
  ('admin', 'admin.izd_provjeri', 'hr-HR', to_jsonb('Provjeri'::text), 'import'),
  ('admin', 'admin.izd_provjeri', 'en-GB', to_jsonb('Check'::text), 'import'),
  ('admin', 'admin.izd_pitanja_ok', 'hr-HR', to_jsonb('✓ pitanja'::text), 'import'),
  ('admin', 'admin.izd_pitanja_ok', 'en-GB', to_jsonb('✓ questions'::text), 'import')
on conflict do nothing;

commit;

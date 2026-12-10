-- Sprint 74-01 (8. 12. 2026, A_Doku/AC_Sprint/Sprint-74): status izdanja po ciljnoj skupini + pregled za admin › Izdanja.
-- Status: in_arbeit (prijevod / izbor / odobrenje u tijeku) → fertig (sve aktivno prevedeno i odobreno; samo takvo ide u plan, 74-05) → archiv.
-- Par (skupina, izdanje) bez retka = in_arbeit. Brojke se uvijek računaju iz Kataloga, ništa se ne sprema dvaput.
begin;

create table if not exists public.katalog_izdanje_status (
  edition    text not null references public.katalog_editionen (edition) on update cascade,
  zielgruppe text not null references public.zielgruppen (id) on update cascade,
  status     text not null default 'in_arbeit' check (status in ('in_arbeit', 'fertig', 'archiv')),
  geaendert  timestamptz not null default now(),
  primary key (edition, zielgruppe)
);
alter table public.katalog_izdanje_status enable row level security;
revoke all on public.katalog_izdanje_status from public, anon, authenticated;

-- početno stanje (8. 12.): de-DE ed_02 u igri, de-DE ed_01 = ostatak (arhiva), hr-HR ed_02 = prijevod gotov, izbor i odobrenje čekaju
insert into public.katalog_izdanje_status (edition, zielgruppe, status) values
  ('02', 'de-DE', 'fertig'),
  ('01', 'de-DE', 'archiv'),
  ('02', 'hr-HR', 'in_arbeit')
on conflict (edition, zielgruppe) do nothing;

-- brojke po (skupina, izdanje): prijevod = tekst pitanja i naziv svakog aktivnog odgovora na jeziku skupine (zielgruppen.sprache)
create or replace function public.katalog_izdanja_zahlen()
returns table (zielgruppe text, edition text, fragen int, inaktiv int, freigegeben int, unvollstaendig int, antworten_ohne_name int, von date, bis date)
language sql stable security definer set search_path = '' as $$
  with txt as (
    select t.zielgruppe, t.edition, t.code
      from public.katalog_fragen_text t
      join public.zielgruppen z on z.id = t.zielgruppe and t.sprache = z.sprache
     where coalesce(btrim(t.frage), '') <> ''
  ), ohne as (
    select a.zielgruppe, a.edition, a.frage_code as code, count(*)::int as n
      from public.katalog_antworten a
      join public.zielgruppen z on z.id = a.zielgruppe
     where a.aktiv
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
  ), obj as (
    select o.zielgruppe, o.edition, min(o.datum) as von, max(o.datum) as bis
      from public.katalog_objave o group by 1, 2
  )
  select q.zielgruppe, q.edition,
         (count(*) filter (where q.aktiv))::int,
         (count(*) filter (where not q.aktiv))::int,
         (count(*) filter (where q.aktiv and q.freigabe))::int,
         (count(*) filter (where q.aktiv and (not q.mit_text or q.ohne_name > 0)))::int,
         (coalesce(sum(q.ohne_name) filter (where q.aktiv), 0))::int,
         obj.von, obj.bis
    from q
    left join obj on obj.zielgruppe = q.zielgruppe and obj.edition = q.edition
   group by q.zielgruppe, q.edition, obj.von, obj.bis;
$$;
revoke all on function public.katalog_izdanja_zahlen() from public, anon, authenticated;

-- pregled za admin › Izdanja: sve skupine (redoslijed zielgruppen.sortierung), po skupini njezina izdanja sa statusom i brojkama
create or replace function public.admin_izdanja_pregled()
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (
    with zahlen as (select * from public.katalog_izdanja_zahlen())
    select jsonb_build_object(
      'heute', (now() at time zone 'Europe/Berlin')::date,
      'editionen', coalesce((select jsonb_agg(jsonb_build_object('edition', e.edition, 'name', e.name) order by e.edition)
                               from public.katalog_editionen e), '[]'::jsonb),
      'zielgruppen', coalesce((
        select jsonb_agg(jsonb_build_object(
                 'id', z.id, 'name', z.name, 'sprache', z.sprache, 'aktiv', z.aktiv,
                 'spiele', coalesce((select jsonb_agg(s.id order by s.id) from public.spiele s where s.zielgruppe = z.id), '[]'::jsonb),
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
          from public.zielgruppen z), '[]'::jsonb))
  );
end;
$$;

-- promjena statusa; „fertig“ samo ako ima aktivnih pitanja, sva su prevedena i sva odobrena (greška = kod izdanje:<razlog>)
create or replace function public.admin_izdanje_status_setzen(p_zielgruppe text, p_edition text, p_status text)
returns void
language plpgsql security definer set search_path = '' as $$
declare
  v record;
  v_alt text;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_status not in ('in_arbeit', 'fertig', 'archiv') then raise exception 'izdanje:status'; end if;
  select * into v from public.katalog_izdanja_zahlen() x where x.zielgruppe = p_zielgruppe and x.edition = p_edition;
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
$$;

revoke all on function public.admin_izdanja_pregled() from public, anon;
revoke all on function public.admin_izdanje_status_setzen(text, text, text) from public, anon;
grant execute on function public.admin_izdanja_pregled() to authenticated;
grant execute on function public.admin_izdanje_status_setzen(text, text, text) to authenticated;

commit;

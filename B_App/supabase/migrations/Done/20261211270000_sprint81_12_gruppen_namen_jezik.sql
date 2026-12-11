-- Sprint 81-12 (Kresimir 11. 12. 2026): nazivi grupa i tema (24 + 144) na dodatnim jezicima izvora (de-CH: chf, chi).
-- Osnovni jezik ostaje u gruppen_namen (bez promjene); prijevodi u gruppen_namen_text (izvor, šifra, jezik). Igra s više jezika uzima naziv
-- na jeziku igrača, inače osnovni. Upis prijevoda: admin › Grupe (jezik) ili SQL (qa 'ki').
begin;

create table if not exists public.gruppen_namen_text (
  zielgruppe text not null,
  kod        text not null,
  sprache    text not null references public.jezici (kod) on update cascade,
  name       text not null check (btrim(name) <> ''),
  qa         text not null default 'ki',
  geaendert  timestamptz not null default now(),
  primary key (zielgruppe, kod, sprache),
  foreign key (zielgruppe, kod) references public.gruppen_namen (zielgruppe, kod) on update cascade on delete cascade
);
alter table public.gruppen_namen_text enable row level security;
drop policy if exists gruppen_namen_text_lesen on public.gruppen_namen_text;
create policy gruppen_namen_text_lesen on public.gruppen_namen_text for select to anon, authenticated using (true);
grant select on public.gruppen_namen_text to anon, authenticated;

-- admin › Grupe: p_sprache = dodatni jezik izvora (null / osnovni = kao do sada); basis = naziv na osnovnom jeziku (za usporedbu)
drop function if exists public.admin_gruppen_namen(text);
create or replace function public.admin_gruppen_namen(p_zielgruppe text, p_sprache text default null)
returns jsonb
language plpgsql stable security definer set search_path = ''
as $$
declare v_basis text := (select sprache from public.zielgruppen where id = p_zielgruppe);
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if p_sprache is null or p_sprache = v_basis then
    return coalesce((
      select jsonb_agg(jsonb_build_object('kod', g.kod, 'ober', g.ober, 'bereich', g.bereich, 'name', n.name, 'qa', n.qa) order by g.kod)
        from public.inhalt_gruppen g
        left join public.gruppen_namen n on n.kod = g.kod and n.zielgruppe = p_zielgruppe), '[]'::jsonb);
  end if;
  return coalesce((
    select jsonb_agg(jsonb_build_object('kod', g.kod, 'ober', g.ober, 'bereich', g.bereich, 'name', x.name, 'qa', x.qa, 'basis', n.name) order by g.kod)
      from public.inhalt_gruppen g
      left join public.gruppen_namen n on n.kod = g.kod and n.zielgruppe = p_zielgruppe
      left join public.gruppen_namen_text x on x.kod = g.kod and x.zielgruppe = p_zielgruppe and x.sprache = p_sprache), '[]'::jsonb);
end;
$$;
revoke all on function public.admin_gruppen_namen(text, text) from public, anon;
grant execute on function public.admin_gruppen_namen(text, text) to authenticated;

drop function if exists public.admin_gruppe_name_setzen(text, text, text);
create or replace function public.admin_gruppe_name_setzen(p_zielgruppe text, p_kod text, p_name text, p_sprache text default null)
returns void
language plpgsql security definer set search_path = ''
as $$
declare
  v_alt text;
  v_basis text := (select sprache from public.zielgruppen where id = p_zielgruppe);
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if coalesce(btrim(p_name), '') = '' then raise exception 'gruppe:leer'; end if;
  if p_sprache is null or p_sprache = v_basis then
    select name into v_alt from public.gruppen_namen where zielgruppe = p_zielgruppe and kod = p_kod;
    insert into public.gruppen_namen as n (zielgruppe, kod, name, qa, geaendert)
    values (p_zielgruppe, p_kod, btrim(p_name), 'mensch', now())
    on conflict (zielgruppe, kod) do update set name = excluded.name, qa = 'mensch', geaendert = now();
  else
    -- 81-12: prijevod naziva – samo dodatni jezik izvora i samo uz postojeći osnovni naziv
    if not exists (select 1 from public.zielgruppen z where z.id = p_zielgruppe and p_sprache = any (z.dodatni_jezici)) then
      raise exception 'gruppe:jezik';
    end if;
    if not exists (select 1 from public.gruppen_namen where zielgruppe = p_zielgruppe and kod = p_kod) then raise exception 'gruppe:bez_osnove'; end if;
    select name into v_alt from public.gruppen_namen_text where zielgruppe = p_zielgruppe and kod = p_kod and sprache = p_sprache;
    insert into public.gruppen_namen_text as n (zielgruppe, kod, sprache, name, qa, geaendert)
    values (p_zielgruppe, p_kod, p_sprache, btrim(p_name), 'mensch', now())
    on conflict (zielgruppe, kod, sprache) do update set name = excluded.name, qa = 'mensch', geaendert = now();
  end if;
  perform public.admin_protokoll_schreiben('gruppe_name', null, p_zielgruppe || ' ' || p_kod || coalesce(' ' || p_sprache, ''),
                                           jsonb_build_object('alt', v_alt, 'neu', btrim(p_name)));
end;
$$;
revoke all on function public.admin_gruppe_name_setzen(text, text, text, text) from public, anon;
grant execute on function public.admin_gruppe_name_setzen(text, text, text, text) to authenticated;

-- stanje izvora po jeziku (81-06): i nazivi grupa
do $$
declare d text := pg_get_functiondef('public.admin_izvor_jezici'::regproc);
begin
  if position('''duel_text'',' in d) = 0 then raise exception '81-12: admin_izvor_jezici'; end if;
  d := replace(d, '''duel_text'',',
    '''grupe'', (select count(*) from public.gruppen_namen g where g.zielgruppe = z.id),
               ''grupe_text'', (select count(*) from public.gruppen_namen_text g where g.zielgruppe = z.id and g.sprache = x.sprache),
               ''duel_text'',');
  execute d;
end $$;

insert into public.ui_texte (schluessel, sprache, bereich, wert, qa) values
('admin.gr_jezik', 'de-DE', 'admin', to_jsonb('Sprache'::text), 'quelle'),
('admin.gr_jezik', 'en-GB', 'admin', to_jsonb('Language'::text), 'import'),
('admin.gr_jezik', 'hr-HR', 'admin', to_jsonb('Jezik'::text), 'import'),
('admin.gr_basis', 'de-DE', 'admin', to_jsonb('Grundsprache'::text), 'quelle'),
('admin.gr_basis', 'en-GB', 'admin', to_jsonb('Base language'::text), 'import'),
('admin.gr_basis', 'hr-HR', 'admin', to_jsonb('Osnovni jezik'::text), 'import'),
('admin.gr_fehler_jezik', 'de-DE', 'admin', to_jsonb('Diese Sprache ist keine weitere Sprache der Quelle.'::text), 'quelle'),
('admin.gr_fehler_jezik', 'en-GB', 'admin', to_jsonb('This language is not an additional language of the source.'::text), 'import'),
('admin.gr_fehler_jezik', 'hr-HR', 'admin', to_jsonb('Ovaj jezik nije dodatni jezik izvora.'::text), 'import'),
('admin.gr_fehler_bez_osnove', 'de-DE', 'admin', to_jsonb('Zuerst den Namen in der Grundsprache eintragen.'::text), 'quelle'),
('admin.gr_fehler_bez_osnove', 'en-GB', 'admin', to_jsonb('Enter the name in the base language first.'::text), 'import'),
('admin.gr_fehler_bez_osnove', 'hr-HR', 'admin', to_jsonb('Najprije upiši naziv na osnovnom jeziku.'::text), 'import'),
('admin.iz_jezici_grupe', 'de-DE', 'admin', to_jsonb('Gruppennamen {g} / {gv}'::text), 'quelle'),
('admin.iz_jezici_grupe', 'en-GB', 'admin', to_jsonb('group names {g} / {gv}'::text), 'import'),
('admin.iz_jezici_grupe', 'hr-HR', 'admin', to_jsonb('nazivi grupa {g} / {gv}'::text), 'import')
on conflict (bereich, schluessel, sprache) do update set wert = excluded.wert;

commit;

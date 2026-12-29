-- Sprint 105-01 (Kresimir 24. 12. 2026): pravne stranice iz baze (A_Doku/AC_Sprint/Sprint-105/105_Sprint_Pravno_u_igri.md).
-- Pet stranica (naziv = adresa na webu): impressum, terms, privacy, refunds, pricing. Svaka verzija nosi tekst na više jezika; službeni je en-GB.
-- Objavljena verzija se ne mijenja (samo se dodaje jezik koji joj nedostaje) – za izmjenu nova verzija; stare ostaju (dokaz što je vrijedilo).
-- Vrijedi najnovija objavljena verzija kojoj je datum „vrijedi od“ prošao; buduća verzija čeka svoj datum.
begin;

create table if not exists public.recht_verzije (
  stranica      text not null check (stranica in ('impressum', 'terms', 'privacy', 'refunds', 'pricing')),
  verzija       int  not null check (verzija > 0),
  vrijedi_od    date,
  objavljeno_am timestamptz,                     -- null = nacrt (najviše jedan po stranici)
  stvoreno      timestamptz not null default now(),
  primary key (stranica, verzija),
  check (objavljeno_am is null or vrijedi_od is not null)
);
create unique index if not exists recht_verzije_nacrt on public.recht_verzije (stranica) where objavljeno_am is null;

create table if not exists public.recht_texte (
  stranica  text not null,
  verzija   int  not null,
  jezik     text not null check (jezik ~ '^[a-z]{2}-[A-Z]{2}$'),
  tekst     text not null check (length(tekst) between 1 and 200000),
  geaendert timestamptz not null default now(),
  primary key (stranica, verzija, jezik),
  foreign key (stranica, verzija) references public.recht_verzije (stranica, verzija) on delete cascade
);
comment on table public.recht_verzije is 'Sprint 105-01: verzije pravnih stranica; objavljena se ne mijenja';
comment on table public.recht_texte is 'Sprint 105-01: tekst pravne stranice po verziji i jeziku (Markdown); en-GB je službeni';

-- čitanje i pisanje samo preko funkcija
alter table public.recht_verzije enable row level security;
alter table public.recht_texte enable row level security;
revoke all on public.recht_verzije, public.recht_texte from anon, authenticated;
grant select, insert, update, delete on public.recht_verzije, public.recht_texte to service_role;

-- promjena → Worker najkasnije za 30 s daje novi tekst
insert into public.inhalt_verzija (bereich) values ('recht') on conflict (bereich) do nothing;
drop trigger if exists inhalt_verzija_recht_verzije on public.recht_verzije;
create trigger inhalt_verzija_recht_verzije after insert or update or delete or truncate on public.recht_verzije
  for each statement execute function public.inhalt_verzija_hoch('recht');
drop trigger if exists inhalt_verzija_recht_texte on public.recht_texte;
create trigger inhalt_verzija_recht_texte after insert or update or delete or truncate on public.recht_texte
  for each statement execute function public.inhalt_verzija_hoch('recht');

-- važeće verzije: jedna po stranici
create or replace function public.recht_aktuell()
returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_object_agg(x.stranica, jsonb_build_object('verzija', x.verzija, 'vrijedi_od', x.vrijedi_od)), '{}'::jsonb)
    from (select distinct on (v.stranica) v.stranica, v.verzija, v.vrijedi_od
            from public.recht_verzije v
           where v.objavljeno_am is not null and v.vrijedi_od <= (now() at time zone 'Europe/Berlin')::date
           order by v.stranica, v.vrijedi_od desc, v.verzija desc) x;
$$;
revoke all on function public.recht_aktuell() from public;
grant execute on function public.recht_aktuell() to anon, authenticated, service_role;

-- tekst važeće verzije: jezik igrača → njegov osnovni jezik (de-AT → de-DE, es-PE → es-MX → es-ES) → engleski; null = još nije objavljeno
create or replace function public.recht_seite(p_stranica text, p_sprache text)
returns jsonb
language sql stable security definer set search_path = '' as $$
  with recursive v as (
    select p_stranica as stranica, (public.recht_aktuell() -> p_stranica ->> 'verzija')::int as verzija
  ), lanac (code, red) as (
    select p_sprache, 0
    union all
    select s.basis, l.red + 1 from lanac l join public.ui_sprachen s on s.code = l.code where s.basis is not null and l.red < 4
  ), kandidati as (
    select code, red from lanac union all select 'en-GB', 99
  )
  select jsonb_build_object(
           'verzija', t.verzija, 'vrijedi_od', rv.vrijedi_od, 'sprache', t.jezik, 'tekst', t.tekst,
           'ersatz', k.red = 99,
           'sprachen', (select jsonb_agg(a.jezik order by a.jezik) from public.recht_texte a where a.stranica = t.stranica and a.verzija = t.verzija))
    from v
    join public.recht_verzije rv on rv.stranica = v.stranica and rv.verzija = v.verzija
    join public.recht_texte t on t.stranica = v.stranica and t.verzija = v.verzija
    join kandidati k on k.code = t.jezik
   order by k.red
   limit 1;
$$;
revoke all on function public.recht_seite(text, text) from public;
grant execute on function public.recht_seite(text, text) to anon, authenticated, service_role;

-- ---------- admin ----------
create or replace function public.admin_recht_liste()
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'aktuell', public.recht_aktuell(),
    'verzije', coalesce((
      select jsonb_agg(jsonb_build_object(
               'stranica', v.stranica, 'verzija', v.verzija, 'vrijedi_od', v.vrijedi_od, 'objavljeno_am', v.objavljeno_am,
               'jezici', (select coalesce(jsonb_agg(t.jezik order by t.jezik), '[]'::jsonb) from public.recht_texte t
                           where t.stranica = v.stranica and t.verzija = v.verzija))
             order by v.stranica, v.verzija desc)
        from public.recht_verzije v), '[]'::jsonb));
end;
$$;

create or replace function public.admin_recht_text(p_stranica text, p_verzija int, p_jezik text)
returns text
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return (select t.tekst from public.recht_texte t where t.stranica = p_stranica and t.verzija = p_verzija and t.jezik = p_jezik);
end;
$$;

-- novi nacrt = kopija najnovije verzije sa svim jezicima; postojeći nacrt se samo vrati
create or replace function public.admin_recht_nacrt(p_stranica text)
returns int
language plpgsql security definer set search_path = '' as $$
declare
  v_zadnja int;
  v_nova int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  perform pg_advisory_xact_lock(hashtext('recht:' || p_stranica));
  select verzija into v_nova from public.recht_verzije where stranica = p_stranica and objavljeno_am is null;
  if found then return v_nova; end if;
  select max(verzija) into v_zadnja from public.recht_verzije where stranica = p_stranica;
  v_nova := coalesce(v_zadnja, 0) + 1;
  insert into public.recht_verzije (stranica, verzija) values (p_stranica, v_nova);
  insert into public.recht_texte (stranica, verzija, jezik, tekst)
  select stranica, v_nova, jezik, tekst from public.recht_texte where stranica = p_stranica and verzija = v_zadnja;
  return v_nova;
end;
$$;

-- nacrt: slobodno; objavljena verzija: samo jezik kojeg još nema (naknadni prijevod). Prazan tekst u nacrtu briše jezik iz nacrta
create or replace function public.admin_recht_spremi(p_stranica text, p_verzija int, p_jezik text, p_tekst text)
returns void
language plpgsql security definer set search_path = '' as $$
declare
  v public.recht_verzije;
  v_tekst text := btrim(coalesce(p_tekst, ''), E' \t\r\n');
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  perform pg_advisory_xact_lock(hashtext('recht:' || p_stranica));
  select * into v from public.recht_verzije where stranica = p_stranica and verzija = p_verzija;
  if not found then raise exception 'admin:unbekannt'; end if;
  if v.objavljeno_am is not null then
    if exists (select 1 from public.recht_texte where stranica = p_stranica and verzija = p_verzija and jezik = p_jezik) then
      raise exception 'admin:recht_objavljeno';
    end if;
    perform public.recht_provjera(p_stranica, v_tekst);
  end if;
  if v_tekst = '' then
    delete from public.recht_texte where stranica = p_stranica and verzija = p_verzija and jezik = p_jezik;
    return;
  end if;
  insert into public.recht_texte (stranica, verzija, jezik, tekst) values (p_stranica, p_verzija, p_jezik, v_tekst)
  on conflict (stranica, verzija, jezik) do update set tekst = excluded.tekst, geaendert = now();
  if v.objavljeno_am is not null then
    perform public.admin_protokoll_schreiben('recht_jezik', null, p_stranica || ' ' || p_verzija, jsonb_build_object('notiz', p_jezik));
  end if;
end;
$$;

-- tekst spreman za objavu: jedina dopuštena mjesta su [[DATE]] i [[PRICE]]; cjenik ima točno četiri cijene
-- (redom: Solo mjesec, Family mjesec, Solo godina, Family godina – Worker ih puni iz Paddlea)
create or replace function public.recht_provjera(p_stranica text, p_tekst text)
returns void
language plpgsql immutable set search_path = '' as $$
begin
  if coalesce(p_tekst, '') = '' then raise exception 'admin:recht_prazno'; end if;
  if replace(replace(p_tekst, '[[DATE]]', ''), '[[PRICE]]', '') ~ '\[\[|\]\]' then raise exception 'admin:recht_mjesta'; end if;
  if (length(p_tekst) - length(replace(p_tekst, '[[PRICE]]', ''))) / length('[[PRICE]]') <> (case when p_stranica = 'pricing' then 4 else 0 end) then
    raise exception 'admin:recht_cijene';
  end if;
end;
$$;

create or replace function public.admin_recht_objavi(p_stranica text, p_verzija int, p_vrijedi_od date)
returns void
language plpgsql security definer set search_path = '' as $$
declare
  t record;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  perform pg_advisory_xact_lock(hashtext('recht:' || p_stranica));
  if not exists (select 1 from public.recht_verzije where stranica = p_stranica and verzija = p_verzija and objavljeno_am is null) then
    raise exception 'admin:unbekannt';
  end if;
  if p_vrijedi_od is null or p_vrijedi_od < (now() at time zone 'Europe/Berlin')::date
     or p_vrijedi_od < (select max(vrijedi_od) from public.recht_verzije where stranica = p_stranica and objavljeno_am is not null) then
    raise exception 'admin:recht_datum';
  end if;
  if not exists (select 1 from public.recht_texte where stranica = p_stranica and verzija = p_verzija and jezik = 'en-GB') then
    raise exception 'admin:recht_engleski';
  end if;
  for t in select tekst from public.recht_texte where stranica = p_stranica and verzija = p_verzija loop
    perform public.recht_provjera(p_stranica, t.tekst);
  end loop;
  update public.recht_verzije set vrijedi_od = p_vrijedi_od, objavljeno_am = now() where stranica = p_stranica and verzija = p_verzija;
  perform public.admin_protokoll_schreiben('recht_objava', null, p_stranica || ' ' || p_verzija, jsonb_build_object('notiz', p_vrijedi_od));
end;
$$;

-- nacrt se briše; objavljena verzija koja još ne vrijedi vraća se u nacrt; važeća i stare se ne diraju
create or replace function public.admin_recht_povuci(p_stranica text, p_verzija int)
returns void
language plpgsql security definer set search_path = '' as $$
declare
  v public.recht_verzije;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  perform pg_advisory_xact_lock(hashtext('recht:' || p_stranica));
  select * into v from public.recht_verzije where stranica = p_stranica and verzija = p_verzija;
  if not found then raise exception 'admin:unbekannt'; end if;
  if v.objavljeno_am is null then
    delete from public.recht_verzije where stranica = p_stranica and verzija = p_verzija and objavljeno_am is null;
  elsif v.vrijedi_od > (now() at time zone 'Europe/Berlin')::date then
    if exists (select 1 from public.recht_verzije where stranica = p_stranica and objavljeno_am is null) then raise exception 'admin:recht_nacrt'; end if;
    update public.recht_verzije set objavljeno_am = null, vrijedi_od = null where stranica = p_stranica and verzija = p_verzija;
  else
    raise exception 'admin:recht_objavljeno';
  end if;
  perform public.admin_protokoll_schreiben('recht_povuceno', null, p_stranica || ' ' || p_verzija, '{}'::jsonb);
end;
$$;

revoke all on function public.admin_recht_liste(), public.admin_recht_text(text, int, text), public.admin_recht_nacrt(text),
  public.admin_recht_spremi(text, int, text, text), public.admin_recht_objavi(text, int, date), public.admin_recht_povuci(text, int),
  public.recht_provjera(text, text) from public, anon, authenticated;
grant execute on function public.admin_recht_liste(), public.admin_recht_text(text, int, text), public.admin_recht_nacrt(text),
  public.admin_recht_spremi(text, int, text, text), public.admin_recht_objavi(text, int, date), public.admin_recht_povuci(text, int) to authenticated;

commit;

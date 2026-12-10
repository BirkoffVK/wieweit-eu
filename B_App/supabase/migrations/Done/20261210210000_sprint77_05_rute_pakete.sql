-- Sprint 77-05 (10. 12. 2026, A_Doku/AC_Sprint/Sprint-77/77-05_Rute_i_paketi.md): rute i paketi sa šiframa, bez datuma.
-- Ruta = karta + start + kraj + kolodvori (HR-R00042); paket = 8 pitanja na jednom jeziku (hr-P00017). Ponavljanje dopušteno – nema kontrole
-- (Kresimir 10. 12.). Krug kod paketa i razmak polazišta kod ruta su način miješanja generatora, ne zabrana u bazi.
-- Stare tablice tag_trassen, tag_pakete i funkcije nad njima brišu se u 77-06 (zajedno s rasporedom).
begin;

-- ---------- rute ----------
create table public.rute (
  kod       text primary key check (kod ~ '^[A-Z]{2}-R\d{5}$'),
  karta     text not null references public.karte (kod) on update cascade,
  von       text not null,
  ziel      text not null check (ziel <> von),
  ids       text[] not null check (cardinality(ids) >= 2),   -- kolodvori redom: von … ziel
  ueber     text[] not null default '{}',
  km        int not null,
  quelle    text not null default 'generator' check (quelle in ('generator', 'rucno')),
  angelegt  timestamptz not null default now(),
  constraint rute_kod_karta check (left(kod, 2) = karta),
  constraint rute_von_fkey  foreign key (karta, von)  references public.netz_orte (karta, id) on update cascade,
  constraint rute_ziel_fkey foreign key (karta, ziel) references public.netz_orte (karta, id) on update cascade
);
create index rute_karta_idx on public.rute (karta, kod);
comment on table public.rute is 'Sprint 77-05: ruta (karta + start + kraj + kolodvori), šifra s prefiksom karte; bez datuma – raspored je spaja s danom';

-- ---------- pakete ----------
create table public.pakete (
  kod       text primary key check (kod ~ '^[a-z]{2}-P\d{5}$'),
  jezik     text not null references public.jezici (kod) on update cascade,
  quelle    text not null,                  -- izvor pitanja u katalogu (npr. de-DE) – O5
  izdanje   text not null,                  -- izdanje kataloga (npr. 02)
  runde     int not null,                   -- krug miješanja: svako pitanje jednom prije ponavljanja
  nr        int not null,
  fragen    text[] not null check (cardinality(fragen) = 8),   -- kat_id redom; tekst se uzima na jeziku paketa (O1)
  angelegt  timestamptz not null default now(),
  constraint pakete_kod_jezik check (left(kod, 2) = jezik)
);
create index pakete_jezik_idx on public.pakete (jezik, quelle, izdanje, runde, nr);
comment on table public.pakete is 'Sprint 77-05: paket od 8 pitanja na jednom jeziku (šifra s jezikom); bez datuma – raspored ga spaja s danom';

alter table public.rute enable row level security;
alter table public.pakete enable row level security;
create policy rute_admin on public.rute for select to authenticated using (public.is_admin());
create policy pakete_admin on public.pakete for select to authenticated using (public.is_admin());
revoke all on public.rute, public.pakete from anon;
grant select, insert, update, delete on public.rute, public.pakete to service_role;

-- ---------- šifre ----------
create or replace function public.rute_kod_naechster(p_karta text, p_pomak int default 0)
returns text
language sql stable security definer set search_path = '' as $$
  select upper(p_karta) || '-R' || lpad((coalesce(max(substr(kod, 5)::int), 0) + 1 + p_pomak)::text, 5, '0')
    from public.rute where karta = upper(p_karta);
$$;

create or replace function public.pakete_kod_naechster(p_jezik text, p_pomak int default 0)
returns text
language sql stable security definer set search_path = '' as $$
  select lower(p_jezik) || '-P' || lpad((coalesce(max(substr(kod, 5)::int), 0) + 1 + p_pomak)::text, 5, '0')
    from public.pakete where jezik = lower(p_jezik);
$$;

-- upis ruta iz generatora (Edge) – šifre dodjeljuje baza redom; p_rute = [{ von, ziel, ids, ueber, km }]
create or replace function public.rute_einfuegen(p_karta text, p_rute jsonb, p_quelle text default 'generator')
returns text[]
language plpgsql security definer set search_path = '' as $$
declare
  v_karta text := upper(p_karta);
  v_r jsonb;
  v_kod text;
  v_out text[] := '{}';
begin
  perform pg_advisory_xact_lock(hashtext('rute|' || v_karta));
  for v_r in select * from jsonb_array_elements(p_rute) loop
    v_kod := public.rute_kod_naechster(v_karta);
    insert into public.rute (kod, karta, von, ziel, ids, ueber, km, quelle)
    values (v_kod, v_karta, v_r ->> 'von', v_r ->> 'ziel',
            array(select jsonb_array_elements_text(v_r -> 'ids')),
            coalesce(array(select jsonb_array_elements_text(v_r -> 'ueber')), '{}'),
            round((v_r ->> 'km')::numeric)::int, p_quelle);
    v_out := v_out || v_kod;
  end loop;
  return v_out;
end;
$$;
revoke all on function public.rute_einfuegen(text, jsonb, text) from public, anon, authenticated;

-- ---------- generator paketa: jezik + izvor + izdanje ----------
-- Isti algoritam kao pakete_erzeugen (61-01 / 70-01): po paketu 8 područja, jedno teško, dva srednja, ostala laka; kratka lista najviše jednom;
-- pitanje jednom po krugu. Novo: pitanje mora imati tekst na jeziku paketa (katalog_fragen_text.sprache = jezik).
create or replace function public.pakete_erzeugen_jezik(p_jezik text, p_quelle text, p_izdanje text, p_seed double precision default null)
returns int
language plpgsql security definer set search_path = '' as $$
declare
  c_bereiche constant text[] := array['geografie', 'natur', 'essen', 'sport', 'kultur', 'wissenschaft', 'alltag', 'offen'];
  v_jezik text := lower(p_jezik);
  v_runde int;
  v_nr int := 0;
  v_versuch int;
  v_ok boolean;
  v_schwer text;
  v_mittel text[];
  v_stufe text;
  v_b text;
  v_k record;
  v_paket text[];
  v_basis text[];
  v_kurz boolean;
begin
  if not exists (select 1 from public.jezici where kod = v_jezik) then raise exception 'nepoznat jezik %', p_jezik; end if;
  if p_seed is not null then perform setseed(p_seed); end if;
  perform pg_advisory_xact_lock(hashtext('pakete|' || v_jezik));

  select coalesce(max(runde), 0) + 1 into v_runde from public.pakete where jezik = v_jezik and quelle = p_quelle and izdanje = p_izdanje;

  drop table if exists pg_temp._pool;
  create temp table _pool on commit drop as
    select s.kat_id, s.bereich, s.stufe, s.basis, s.kurzliste, false as genutzt
      from public.katalog_fragen_spiel s
     where s.bereich = any (c_bereiche) and s.stufe in ('leicht', 'mittel', 'schwer')
       and s.zielgruppe = p_quelle and s.edition = p_izdanje
       and exists (select 1 from public.katalog_fragen f
                     join public.katalog_fragen_text t on t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code and t.sprache = v_jezik
                    where f.kat_id = s.kat_id);

  loop
    v_ok := false;
    for v_versuch in 1 .. 40 loop
      select x.bereich into v_schwer
        from (select bereich, count(*) filter (where stufe = 'schwer')::numeric / count(*) as anteil
                from pg_temp._pool where not genutzt group by bereich) x
       where x.anteil > 0
       order by x.anteil * (0.8 + 0.4 * random()) desc
       limit 1;
      exit when v_schwer is null;

      select array_agg(bereich) into v_mittel from (
        select x.bereich
          from (select b as bereich,
                       count(p.kat_id) filter (where p.stufe = 'leicht') as leicht,
                       count(p.kat_id) filter (where p.stufe = 'mittel') as mittel,
                       count(p.kat_id) as alle
                  from unnest(c_bereiche) b
                  left join pg_temp._pool p on p.bereich = b and not p.genutzt
                 group by b) x
         where x.bereich <> v_schwer and x.mittel > 0
         order by (x.leicht = 0) desc, x.mittel::numeric / greatest(x.alle, 1) * (0.8 + 0.4 * random()) desc
         limit 2) y;
      continue when coalesce(cardinality(v_mittel), 0) < 2;

      v_paket := '{}';
      v_basis := '{}';
      v_kurz := false;
      v_ok := true;
      foreach v_b in array c_bereiche loop
        v_stufe := case when v_b = v_schwer then 'schwer' when v_b = any (v_mittel) then 'mittel' else 'leicht' end;
        select p.kat_id, p.basis, p.kurzliste into v_k
          from pg_temp._pool p
         where not p.genutzt and p.bereich = v_b and p.stufe = v_stufe
           and not (p.basis = any (v_basis))
           and (not v_kurz or not p.kurzliste)
         order by p.kurzliste, random()
         limit 1;
        if not found then v_ok := false; exit; end if;
        v_paket := v_paket || v_k.kat_id;
        v_basis := v_basis || v_k.basis;
        v_kurz := v_kurz or v_k.kurzliste;
      end loop;
      exit when v_ok;
    end loop;
    exit when not v_ok;

    insert into public.pakete (kod, jezik, quelle, izdanje, runde, nr, fragen)
    values (public.pakete_kod_naechster(v_jezik), v_jezik, p_quelle, p_izdanje, v_runde, v_nr + 1, v_paket);
    v_nr := v_nr + 1;
    update pg_temp._pool set genutzt = true where kat_id = any (v_paket);
  end loop;

  if v_nr = 0 then
    raise exception 'nijedan paket – izvor % / izdanje % nema dovoljno pitanja na jeziku % po područjima i težini', p_quelle, p_izdanje, v_jezik;
  end if;
  return v_nr;
end;
$$;
revoke all on function public.pakete_erzeugen_jezik(text, text, text, double precision) from public, anon, authenticated;

-- admin: paketi za igru – jedan krug po svakom izvoru igre, na jeziku igre
create or replace function public.admin_pakete_igra(p_igra text)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v_i public.igre;
  v_q jsonb;
  v_n int;
  v_out jsonb := '[]'::jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  select * into v_i from public.igre where kod = p_igra;
  if not found then raise exception 'igra:nicht_gefunden'; end if;
  perform public.katalog_stufen_aktualisieren();
  for v_q in select * from jsonb_array_elements(v_i.quellen) loop
    v_n := public.pakete_erzeugen_jezik(v_i.jezik, v_q ->> 'quelle', v_q ->> 'izdanje');
    v_out := v_out || jsonb_build_object('quelle', v_q ->> 'quelle', 'izdanje', v_q ->> 'izdanje', 'pakete', v_n);
  end loop;
  return jsonb_build_object('igra', p_igra, 'jezik', v_i.jezik, 'krugovi', v_out);
end;
$$;

-- admin: popis ruta karte i paketa jezika (s brojem korištenja u rasporedu – 77-06 dodaje stupce u daily_offers)
create or replace function public.admin_rute(p_karta text)
returns jsonb
language sql stable security definer set search_path = '' as $$
  select case when public.is_admin() then coalesce(jsonb_agg(jsonb_build_object(
           'kod', r.kod, 'von', r.von, 'ziel', r.ziel, 'km', r.km, 'ueber', r.ueber, 'ids', r.ids, 'quelle', r.quelle) order by r.kod), '[]'::jsonb) end
    from public.rute r where r.karta = upper(p_karta);
$$;

create or replace function public.admin_pakete(p_jezik text)
returns jsonb
language sql stable security definer set search_path = '' as $$
  select case when public.is_admin() then coalesce(jsonb_agg(jsonb_build_object(
           'kod', p.kod, 'quelle', p.quelle, 'izdanje', p.izdanje, 'runde', p.runde, 'nr', p.nr, 'fragen', p.fragen) order by p.kod), '[]'::jsonb) end
    from public.pakete p where p.jezik = lower(p_jezik);
$$;

revoke all on function public.admin_pakete_igra(text), public.admin_rute(text), public.admin_pakete(text) from public, anon;
grant execute on function public.admin_pakete_igra(text), public.admin_rute(text), public.admin_pakete(text) to authenticated;

commit;

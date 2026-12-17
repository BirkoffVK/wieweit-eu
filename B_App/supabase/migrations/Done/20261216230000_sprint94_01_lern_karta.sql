-- Sprint 94-01 (Kresimir 16. 12. 2026, A_Doku/AC_Sprint/Sprint-94/94_Sprint_Lernen_karta.md): vlastita karta Lernena po jeziku –
-- shema gradskog prijevoza (10 tematskih linija + Brojevi), tarifne zone = prstenovi, stanice nazvane riječima lekcije.
-- Karta se generira u adminu (web/lib/lernKarta.ts) i sprema ovdje; igra je čita (lern_karta_lesen). Zamjenjuje gradove (lern_stationen.orte).
begin;

create table if not exists public.lern_karta (
  jezik       text primary key references public.jezici (kod) on update cascade,
  seed        int not null,
  daten       jsonb not null,             -- { w, h, zonen: [{ zone, r }], linije: [{ id, punkte: [[x, y] …] }] }
  objavljeno  boolean not null default false,
  geaendert   timestamptz not null default now()
);
comment on table public.lern_karta is '94-01: karta Lernena po jeziku (generator lib/lernKarta.ts, seed); objavljeno = igra je vidi';

create table if not exists public.lern_karta_stanice (
  jezik     text not null references public.lern_karta (jezik) on update cascade on delete cascade,
  stanica   text not null,                -- lern_stationen.id ili Z-1 … Z-14 (Brojevi)
  x         numeric not null,
  y         numeric not null,
  ime_kod   text,                         -- šifra riječi (lern_woerter) – ime stanice na jeziku karte; Brojevi: null (94-04)
  ime_rucno boolean not null default false,   -- promijenjeno u adminu – generator ga ne mijenja
  primary key (jezik, stanica)
);
alter table public.lern_karta enable row level security;
alter table public.lern_karta_stanice enable row level security;

-- admin: ulaz za generator – stanice (linija, zona, redni broj, riječi) i riječi stanica na tom jeziku (vrsta, lema)
create or replace function public.admin_lern_karta_quelle(p_jezik text)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'stanice', coalesce((select jsonb_agg(jsonb_build_object('id', s.id, 'linie', s.linie, 'zone', s.zone, 'nr', s.nr, 'kods', to_jsonb(s.kods))
                                           order by s.linie, s.nr) from public.lern_stationen s), '[]'::jsonb),
    'rijeci', coalesce((select jsonb_object_agg(b.kod, jsonb_build_array(b.vrsta, w.lema))
                          from public.lern_begriffe b join public.lern_woerter w on w.kod = b.kod and w.sprache = p_jezik and w.aktiv
                         where b.aktiv and b.kod in (select unnest(s.kods) from public.lern_stationen s)), '{}'::jsonb));
end;
$$;
revoke all on function public.admin_lern_karta_quelle(text) from public, anon;
grant execute on function public.admin_lern_karta_quelle(text) to authenticated;

-- admin: spremljena karta jezika (null = još nije generirana) + popis jezika Lernena sa stanjem karte
create or replace function public.admin_lern_karta(p_jezik text default null)
returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  return jsonb_build_object(
    'jezici', coalesce((select jsonb_agg(jsonb_build_object('kod', j.kod, 'naziv', j.naziv, 'karta', k.jezik is not null, 'objavljeno', coalesce(k.objavljeno, false))
                                         order by j.kod)
                          from public.jezici j left join public.lern_karta k on k.jezik = j.kod
                         where exists (select 1 from public.lern_woerter w where w.sprache = j.kod)), '[]'::jsonb),
    'karta', (select jsonb_build_object('seed', k.seed, 'daten', k.daten, 'objavljeno', k.objavljeno, 'geaendert', k.geaendert,
                       'stanice', coalesce((select jsonb_object_agg(s.stanica, jsonb_build_object('x', s.x, 'y', s.y, 'ime_kod', s.ime_kod, 'rucno', s.ime_rucno))
                                              from public.lern_karta_stanice s where s.jezik = k.jezik), '{}'::jsonb))
                from public.lern_karta k where k.jezik = p_jezik));
end;
$$;
revoke all on function public.admin_lern_karta(text) from public, anon;
grant execute on function public.admin_lern_karta(text) to authenticated;

-- admin: spremanje generirane karte; ručno promijenjena imena stanica ostaju (ime_rucno)
-- p_stanice = { <stanica>: { x, y, ime_kod } }
create or replace function public.admin_lern_karta_speichern(p_jezik text, p_seed int, p_daten jsonb, p_stanice jsonb)
returns jsonb
language plpgsql security definer set search_path = '' as $$
declare v_n int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  insert into public.lern_karta as k (jezik, seed, daten, geaendert) values (p_jezik, p_seed, p_daten, now())
  on conflict (jezik) do update set seed = excluded.seed, daten = excluded.daten, geaendert = now();
  delete from public.lern_karta_stanice s where s.jezik = p_jezik and not (p_stanice ? s.stanica);
  insert into public.lern_karta_stanice as s (jezik, stanica, x, y, ime_kod)
  select p_jezik, e.key, (e.value ->> 'x')::numeric, (e.value ->> 'y')::numeric, nullif(e.value ->> 'ime_kod', '')
    from jsonb_each(p_stanice) e
  on conflict (jezik, stanica) do update
    set x = excluded.x, y = excluded.y, ime_kod = case when s.ime_rucno then s.ime_kod else excluded.ime_kod end;
  get diagnostics v_n = row_count;
  perform public.admin_protokoll_schreiben('lern_karta', null, p_jezik, jsonb_build_object('seed', p_seed, 'stanice', v_n));
  return jsonb_build_object('jezik', p_jezik, 'stanice', v_n);
end;
$$;
revoke all on function public.admin_lern_karta_speichern(text, int, jsonb, jsonb) from public, anon;
grant execute on function public.admin_lern_karta_speichern(text, int, jsonb, jsonb) to authenticated;

-- admin: ime stanice ručno (p_kod null = natrag generatoru – ime vrati sljedeće „Generiraj“)
create or replace function public.admin_lern_stanica_ime(p_jezik text, p_stanica text, p_kod text)
returns void
language plpgsql security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  update public.lern_karta_stanice set ime_kod = coalesce(p_kod, ime_kod), ime_rucno = p_kod is not null
   where jezik = p_jezik and stanica = p_stanica;
  if not found then raise exception 'lernen:stanica' using errcode = 'P0001'; end if;
end;
$$;
revoke all on function public.admin_lern_stanica_ime(text, text, text) from public, anon;
grant execute on function public.admin_lern_stanica_ime(text, text, text) to authenticated;

-- admin: objava karte jezika (igra je vidi)
create or replace function public.admin_lern_karta_objavi(p_jezik text, p_objavljeno boolean)
returns void
language plpgsql security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  update public.lern_karta set objavljeno = p_objavljeno, geaendert = now() where jezik = p_jezik;
  if not found then raise exception 'lernen:karta' using errcode = 'P0001'; end if;
end;
$$;
revoke all on function public.admin_lern_karta_objavi(text, boolean) from public, anon;
grant execute on function public.admin_lern_karta_objavi(text, boolean) to authenticated;

-- igra: objavljena karta jezika – linije, zone, stanice [x, y, ime] (ime = lema riječi na tom jeziku; Brojevi bez imena do 94-04)
create or replace function public.lern_karta_lesen(p_jezik text)
returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object('daten', k.daten, 'geaendert', k.geaendert,
           'stanice', coalesce((select jsonb_object_agg(s.stanica, jsonb_build_array(s.x, s.y, w.lema))
                                  from public.lern_karta_stanice s
                                  left join public.lern_woerter w on w.kod = s.ime_kod and w.sprache = s.jezik
                                 where s.jezik = k.jezik), '{}'::jsonb))
    from public.lern_karta k where k.jezik = p_jezik and k.objavljeno;
$$;
grant execute on function public.lern_karta_lesen(text) to anon, authenticated;

commit;

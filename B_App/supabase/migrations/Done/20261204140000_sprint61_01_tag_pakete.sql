-- Sprint 61-01 (odluke Kresimira 4. 12. 2026): paketi pitanja za vožnju dana – slažu se u bazi, odvojeno od trasa.
-- Paket = 8 pitanja Kataloga za jedan dan: po jedno iz svakog od 8 područja, 5 leicht + 2 mittel + 1 schwer,
-- najviše jedno iz iste podgrupe, najviše jedna kratka lista. Krug (runde) = svako pitanje najviše jednom;
-- kad se krug potroši, pakete_erzeugen slaže novi krug iz svih pitanja (nanovo izmiješano).
-- Ovdje:
--   katalog_fragen_spiel   – view: pitanja koja smiju u igru (bereit + freigabe + aktiv) s područjem, težinom, podgrupom
--   katalog_antworten_spiel – view: aktivni odgovori s rijetkošću na početku (ista formula kao web/scripts/katalog.mjs)
--   tag_pakete             – tablica paketa (spiel, runde, nr → 8 kat_id)
--   pakete_erzeugen(spiel) – slaže novi krug paketa; vraća broj paketa
-- Pristup: igrači ne čitaju (pitanja dana idu u igru tek preko dana, 61-03); admin čita (is_admin()); piše samo funkcija (service_role / admin).
-- Pokretanje: Supabase → SQL Editor → cijela datoteka → Run; zatim:  select public.pakete_erzeugen('de');

-- ───────────────────────── težina i područje pitanja ─────────────────────────
-- težina: percentil lakoće preko svih pitanja s ocjenom (kao katalog.mjs: 4/7 leicht, 2/7 mittel, 1/7 schwer);
-- izjednačenje: medijan top-5 posjećenosti odgovora (popularniji = lakši), zatim šifra. Ručna težina u meta.schwierigkeit ima prednost.
create or replace view public.katalog_fragen_spiel as
with top5 as (
  select a.edition, a.frage_code as code,
         (array_agg(t.pv_monat order by t.pv_monat desc))[1:5] as pv
    from public.katalog_antworten a
    join public.katalog_antworten_text t on t.edition = a.edition and t.code = a.code and t.sprache = 'de'
   where t.pv_monat is not null
   group by a.edition, a.frage_code
),
rang as (
  select f.edition, f.code,
         (row_number() over (order by f.leichtigkeit desc,
                                      coalesce(p.pv[cardinality(p.pv) / 2 + 1], 0) desc,
                                      f.code) - 0.5)
         / count(*) over () as p
    from public.katalog_fragen f
    left join top5 p on p.edition = f.edition and p.code = f.code
   where f.leichtigkeit is not null
)
select f.kat_id,
       f.edition,
       f.code,
       coalesce(f.bereich, g.bereich) as bereich,
       coalesce(f.meta ->> 'schwierigkeit',
                case when r.p is null then 'mittel'
                     when r.p < 4.0 / 7 then 'leicht'
                     when r.p < 6.0 / 7 then 'mittel'
                     else 'schwer' end) as stufe,
       f.untergruppe as basis,
       f.kurzliste,
       coalesce(f.typ, 'geschlossen') as typ
  from public.katalog_fragen f
  left join public.katalog_gruppen g on g.edition = f.edition and g.kod = f.gruppe
  left join rang r on r.edition = f.edition and r.code = f.code
 where f.status = 'bereit' and f.freigabe and f.aktiv;

comment on view public.katalog_fragen_spiel is 'Sprint 61-01: pitanja Kataloga koja smiju u igru – područje, težina (percentil lakoće), podgrupa';

-- rijetkost odgovora na početku: 1 − ln(1 + 100·pv/zbroj) / ln(101), između 0,05 i 0,95; bez posjećenosti 0,95
create or replace view public.katalog_antworten_spiel as
with a as (
  select a.edition, a.frage_code, a.code, a.jackpot, t.name, t.aliase, t.pv_monat,
         sum(t.pv_monat) over (partition by a.edition, a.frage_code) as summe
    from public.katalog_antworten a
    join public.katalog_antworten_text t on t.edition = a.edition and t.code = a.code and t.sprache = 'de'
   where a.status <> 'Neaktivno' and a.aktiv
)
select edition, frage_code, code, name, aliase, jackpot,
       case when pv_monat is null or coalesce(summe, 0) <= 0 then 0.95
            else round(least(0.95, greatest(0.05, 1 - ln(1 + 100.0 * pv_monat / summe) / ln(101)))::numeric, 3)
       end as seltenheit
  from a;

comment on view public.katalog_antworten_spiel is 'Sprint 61-01: aktivni odgovori s rijetkošću na početku (formula iz katalog.mjs)';

revoke all on public.katalog_fragen_spiel, public.katalog_antworten_spiel from public, anon, authenticated;
grant select on public.katalog_fragen_spiel, public.katalog_antworten_spiel to service_role;

-- ───────────────────────── paketi ─────────────────────────
create table if not exists public.tag_pakete (
  spiel    text not null references public.spiele (id) on delete cascade,
  runde    int  not null,                 -- krug: svako pitanje najviše jednom u krugu
  nr       int  not null,                 -- redni broj paketa u krugu (1 …)
  fragen   text[] not null check (cardinality(fragen) = 8),   -- kat_id, redom kao u igri
  angelegt timestamptz not null default now(),
  primary key (spiel, runde, nr)
);
comment on table public.tag_pakete is 'Sprint 61-01: paketi od 8 pitanja za vožnju dana (odvojeni od trasa); dan uzima sljedeći neiskorišteni paket (61-03)';

alter table public.tag_pakete enable row level security;
drop policy if exists tag_pakete_admin on public.tag_pakete;
create policy tag_pakete_admin on public.tag_pakete for select to authenticated using (public.is_admin());

-- slaže NOVI krug paketa iz svih pitanja koja smiju u igru; vraća broj paketa u krugu.
-- Raspodjela težine po paketu: schwer i mittel dobivaju ona područja kojima je od te težine ostao najveći udio
-- (troši se razmjerno, pa krug traje što dulje); područje bez lakih pitanja mora dati mittel.
create or replace function public.pakete_erzeugen(p_spiel text default 'de', p_seed double precision default null)
returns int
language plpgsql
security definer
set search_path = ''
as $$
declare
  c_bereiche constant text[] := array['geografie', 'natur', 'essen', 'sport', 'kultur', 'wissenschaft', 'alltag', 'offen'];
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
  if not exists (select 1 from public.spiele where id = p_spiel) then
    raise exception 'nepoznata igra %', p_spiel;
  end if;
  if p_seed is not null then perform setseed(p_seed); end if;

  select coalesce(max(runde), 0) + 1 into v_runde from public.tag_pakete where spiel = p_spiel;

  drop table if exists pg_temp._pool;
  create temp table _pool on commit drop as
    select kat_id, bereich, stufe, basis, kurzliste, false as genutzt, random() as zufall
      from public.katalog_fragen_spiel
     where bereich = any (c_bereiche) and stufe in ('leicht', 'mittel', 'schwer');

  loop
    v_ok := false;
    for v_versuch in 1 .. 40 loop
      -- schwer: područje s najvećim preostalim udjelom teških (malo slučajnosti)
      select x.bereich into v_schwer
        from (select bereich,
                     count(*) filter (where stufe = 'schwer')::numeric / count(*) as anteil
                from pg_temp._pool where not genutzt group by bereich) x
       where x.anteil > 0
       order by x.anteil * (0.8 + 0.4 * random()) desc
       limit 1;
      exit when v_schwer is null;

      -- mittel: područja bez lakih (obavezno) + ostala po udjelu srednjih, ukupno 2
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
        -- kratku listu štedimo: najviše jedna po paketu, i to samo ako nema obične
        select p.kat_id, p.basis, p.kurzliste into v_k
          from pg_temp._pool p
         where not p.genutzt and p.bereich = v_b and p.stufe = v_stufe
           and not (p.basis = any (v_basis))
           and (not v_kurz or not p.kurzliste)
         order by p.kurzliste, random()
         limit 1;
        if not found then
          v_ok := false;
          exit;
        end if;
        v_paket := v_paket || v_k.kat_id;
        v_basis := v_basis || v_k.basis;
        v_kurz := v_kurz or v_k.kurzliste;
      end loop;
      exit when v_ok;
    end loop;
    exit when not v_ok;

    v_nr := v_nr + 1;
    update pg_temp._pool set genutzt = true where kat_id = any (v_paket);
    insert into public.tag_pakete (spiel, runde, nr, fragen) values (p_spiel, v_runde, v_nr, v_paket);
  end loop;

  if v_nr = 0 then
    raise exception 'nijedan paket – nema dovoljno pitanja (bereit + freigabe) po područjima i težini';
  end if;
  return v_nr;
end;
$$;

revoke all on function public.pakete_erzeugen(text, double precision) from public, anon, authenticated;
grant execute on function public.pakete_erzeugen(text, double precision) to service_role;

-- provjera nakon  select public.pakete_erzeugen('de');
-- select runde, count(*) as pakete from public.tag_pakete group by runde;
-- select f.bereich, f.stufe, count(*) from public.tag_pakete t, unnest(t.fragen) k join public.katalog_fragen_spiel f on f.kat_id = k group by 1, 2 order by 1, 2;

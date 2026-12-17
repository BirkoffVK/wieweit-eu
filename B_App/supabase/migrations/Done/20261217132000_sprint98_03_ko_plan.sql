-- Sprint 98-03 (Kresimir 17. 12. 2026): zajednicki_plan_erzeugen – zaliha iz de-DE (pogled filtriran na jedan izvor, ≈ 1 s),
-- a samo šifre koje de-DE nema iz ostalih izvora (snimka katalog_stufen). Staro: pogled za svih 48 izvora (17,6 s).
-- Pravilo isto kao prije („iz de-DE, inače prva skupina“); provjereno prije zamjene: 152 / 152 šifre, 0 razlika.

create or replace function public.zajednicki_plan_erzeugen(p_ab date, p_tage integer, p_broj integer default 6)
 returns integer
 language plpgsql
 security definer
 set search_path to ''
as $function$
declare
  v_d date;
  v_n int := 0;
  v_slot int;
  v_stufe text;
  v_mittel int := greatest(1, p_broj / 4);
  v_codes text[];
  v_bereiche text[];
  v_basis text[];
  v_kurz boolean;
  v_k record;
begin
  if p_ab is null or coalesce(p_tage, 0) < 1 or p_tage > 400 or p_broj not between 4 and 12 then raise exception 'zajednicko:zeitraum'; end if;
  perform pg_advisory_xact_lock(hashtext('zajednicki_plan'));
  drop table if exists pg_temp._zp;
  -- zaliha: šifre razine ko; područje / težina / podgrupa iz de-DE (inače prva skupina koja pitanje ima u igri) – 98-03
  create temp table _zp on commit drop as
    with de as (
      select s.code, s.bereich, s.stufe, s.basis, s.kurzliste
        from public.katalog_fragen_spiel s
       where s.zielgruppe = 'de-DE'
         and s.code in (select f.code from public.katalog_fragen f where f.razina = 'ko')
         and s.bereich is not null
    ), ost as (
      select distinct on (f.code) f.code, coalesce(f.bereich, g.bereich) as bereich,
             coalesce(f.meta ->> 'schwierigkeit', st.stufe, 'mittel') as stufe, f.untergruppe as basis, f.kurzliste
        from public.katalog_fragen f
        left join public.katalog_gruppen g on g.edition = f.edition and g.kod = f.gruppe
        left join public.katalog_stufen st on st.kat_id = f.kat_id
       where f.razina = 'ko' and f.status = 'bereit' and f.freigabe and f.aktiv
         and coalesce(f.bereich, g.bereich) is not null
         and not exists (select 1 from de where de.code = f.code)
       order by f.code, f.zielgruppe
    )
    select x.code, x.bereich, x.stufe, x.basis, x.kurzliste,
           (select count(*) from public.zajednicki_plan p where x.code = any (p.fragen))::int as koristeno
      from (select * from de union all select * from ost) x;
  if (select count(*) from pg_temp._zp) < p_broj then raise exception 'zajednicko:zaliha'; end if;

  for v_d in select generate_series(p_ab, p_ab + p_tage - 1, interval '1 day')::date loop
    continue when exists (select 1 from public.zajednicki_plan where datum = v_d);
    v_codes := '{}'; v_bereiche := '{}'; v_basis := '{}'; v_kurz := false;
    for v_slot in 1 .. p_broj loop
      v_stufe := case when v_slot = 1 then 'schwer' when v_slot <= 1 + v_mittel then 'mittel' else 'leicht' end;
      select z.code, z.bereich, z.basis, z.kurzliste into v_k
        from pg_temp._zp z
       where not (z.code = any (v_codes)) and not (z.bereich = any (v_bereiche))
         and (z.basis is null or not (z.basis = any (v_basis))) and (not v_kurz or not z.kurzliste)
       order by z.koristeno, (z.stufe = v_stufe) desc, random()
       limit 1;
      -- 9+ pitanja: područja se smiju ponoviti
      if not found then
        select z.code, z.bereich, z.basis, z.kurzliste into v_k
          from pg_temp._zp z
         where not (z.code = any (v_codes)) and (not v_kurz or not z.kurzliste)
         order by z.koristeno, (z.stufe = v_stufe) desc, random()
         limit 1;
      end if;
      exit when not found;
      v_codes := v_codes || v_k.code;
      v_bereiche := v_bereiche || v_k.bereich;
      if v_k.basis is not null then v_basis := v_basis || v_k.basis; end if;
      v_kurz := v_kurz or coalesce(v_k.kurzliste, false);
      update pg_temp._zp set koristeno = koristeno + 1 where code = v_k.code;
    end loop;
    if cardinality(v_codes) <> p_broj then raise exception 'zajednicko:zaliha'; end if;
    insert into public.zajednicki_plan (datum, fragen) values (v_d, v_codes);
    v_n := v_n + 1;
  end loop;
  return v_n;
end;
$function$;

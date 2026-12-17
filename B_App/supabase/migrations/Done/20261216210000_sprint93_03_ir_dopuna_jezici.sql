-- Sprint 93-03 (Kresimir 16. 12. 2026): čarobnjak IR lige.
-- O1: jedna liga po regiji, jezik po igraču – postoji od 81-03 (izvor: sprache + dodatni_jezici; Edge naJeziku), igra = jezik izvora.
-- O5: IR regija se odobrava tek kad je dopuna odgovora gotova (wie-weit-ir-dopuna-uputa.md) – ir_regije.dopuna_gotova.
-- admin_liga_izvori: + po_jeziku (pitanja razine s tekstom po jeziku), regija_jezici (IR), dopuna (IR); fali za IR = jezici regije bez izvora.

alter table public.ir_regije add column if not exists dopuna_gotova timestamptz;
comment on column public.ir_regije.dopuna_gotova is
  '93-03: dopuna odgovora IR lista prije objave gotova (wie-weit-ir-dopuna-uputa.md); bez nje čarobnjak IR ne odobrava pitanja';
-- 15. 12. 2026: dopuna gotova za DACH, EXYU, APEN
update public.ir_regije set dopuna_gotova = '2026-12-15 20:00+01' where sifra in ('IR-DACH', 'IR-EXYU', 'IR-APEN') and dopuna_gotova is null;

create or replace function public.admin_ir_dopuna_setzen(p_sifra text, p_gotovo boolean)
returns void
language plpgsql
security definer
set search_path to ''
as $function$
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  update public.ir_regije set dopuna_gotova = case when p_gotovo then now() end where sifra = p_sifra and vrsta = 'ir';
  if not found then raise exception 'admin:liga_fehlt' using errcode = 'P0001'; end if;
  perform public.admin_protokoll_schreiben('ir_dopuna', null, p_sifra, jsonb_build_object('gotovo', p_gotovo));
end;
$function$;
revoke all on function public.admin_ir_dopuna_setzen(text, boolean) from public, anon;
grant execute on function public.admin_ir_dopuna_setzen(text, boolean) to authenticated;

create or replace function public.admin_liga_izvori(p_vrsta text, p_liga text)
returns jsonb
language plpgsql
stable security definer
set search_path to ''
as $function$
declare
  v_razina text := public.liga_razina(p_vrsta, p_liga);
  v_jezik text;
  v_q jsonb;
  v_fali jsonb := '[]'::jsonb;
  v_reg public.ir_regije;
  v_out jsonb;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if v_razina is null or not exists (select 1 from public.karte where kod = p_liga) then raise exception 'admin:liga_fehlt' using errcode = 'P0001'; end if;
  select jezik into v_jezik from public.karte where kod = p_liga;
  select * into v_reg from public.ir_regije where sifra = p_liga;

  if p_vrsta = 'ko' then
    v_q := public.admin_kontinent_izvori(p_liga, v_jezik);
    v_fali := coalesce(v_q -> 'fali', '[]'::jsonb);
    v_q := coalesce(v_q -> 'quellen', '[]'::jsonb);
  else
    v_q := (select coalesce(jsonb_agg(jsonb_build_object('quelle', x.zielgruppe, 'izdanje', x.edition) order by x.zielgruppe), '[]'::jsonb)
              from (select distinct f.zielgruppe, f.edition from public.katalog_fragen f where f.razina = v_razina and f.aktiv) x);
  end if;

  v_out := (
    select coalesce(jsonb_agg(jsonb_build_object(
             'quelle', q.quelle, 'izdanje', q.izdanje, 'sprache', z.sprache,
             'jezici', to_jsonb(array[z.sprache] || coalesce(z.dodatni_jezici, '{}')),
             'pitanja', n.pitanja, 's_tekstom', n.s_tekstom, 'odobreno', n.odobreno,
             'po_jeziku', (select coalesce(jsonb_object_agg(x.sprache, x.n), '{}'::jsonb)
                             from (select t.sprache, count(*)::int as n
                                     from public.katalog_fragen f
                                     join public.katalog_fragen_text t on t.edition = f.edition and t.zielgruppe = f.zielgruppe and t.code = f.code
                                    where f.zielgruppe = q.quelle and f.edition = q.izdanje and f.razina = v_razina and f.aktiv and f.status = 'bereit'
                                      and coalesce(t.frage, '') <> ''
                                    group by t.sprache) x),
             'kurz', (select coalesce(jsonb_object_agg(s.sprache, jsonb_build_object(
                                'odgovora', (s.podaci -> 'kurz' ->> 'odgovora')::int, 'generirano', (s.podaci -> 'kurz' ->> 'generirano')::int,
                                'snimljeno', s.snimljeno)), '{}'::jsonb)
                        from public.admin_stanje s where s.vrsta = 'izvor' and s.kljuc = q.quelle
                         and s.sprache = any (array[z.sprache] || coalesce(z.dodatni_jezici, '{}'))))
             order by z.sprache), '[]'::jsonb)
      from jsonb_to_recordset(v_q) q(quelle text, izdanje text)
      join public.zielgruppen z on z.id = q.quelle
      cross join lateral (
        select count(*)::int as pitanja,
               count(*) filter (where exists (select 1 from public.katalog_fragen_text t where t.edition = f.edition and t.zielgruppe = f.zielgruppe
                                                and t.code = f.code and t.sprache = z.sprache))::int as s_tekstom,
               count(*) filter (where f.freigabe)::int as odobreno
          from public.katalog_fragen f
         where f.zielgruppe = q.quelle and f.edition = q.izdanje and f.razina = v_razina and f.aktiv and f.status = 'bereit') n);

  -- IR: jezici regije koje nijedan izvor ne nosi (sprache + dodatni_jezici)
  if p_vrsta = 'ir' then
    v_fali := (select coalesce(jsonb_agg(j order by n), '[]'::jsonb) from unnest(v_reg.jezici) with ordinality as x(j, n)
                where not exists (select 1 from jsonb_array_elements(v_out) e where e -> 'jezici' ? x.j));
  end if;

  return jsonb_build_object('razina', v_razina, 'karta_jezik', v_jezik, 'fali', v_fali, 'izvori', v_out,
                            'regija_jezici', case when p_vrsta = 'ir' then to_jsonb(v_reg.jezici) end,
                            'dopuna', case when p_vrsta = 'ir' then to_jsonb(v_reg.dopuna_gotova) end);
end;
$function$;

create or replace function public.admin_liga_odobri(p_vrsta text, p_liga text, p_quelle text, p_izdanje text, p_freigabe boolean)
returns int
language plpgsql
security definer
set search_path to ''
as $function$
declare
  v_razina text := public.liga_razina(p_vrsta, p_liga);
  v_sprache text;
  n int;
begin
  if not public.is_admin() then raise exception 'nur für Admin'; end if;
  if v_razina is null then raise exception 'admin:liga_fehlt' using errcode = 'P0001'; end if;
  select sprache into v_sprache from public.zielgruppen where id = p_quelle;
  if v_sprache is null then raise exception 'admin:liga_izvor' using errcode = 'P0001'; end if;
  -- 93-03 (O5): IR regija se odobrava tek kad je dopuna odgovora gotova
  if p_vrsta = 'ir' and p_freigabe and not exists (select 1 from public.ir_regije where sifra = p_liga and dopuna_gotova is not null) then
    raise exception 'admin:ir_dopuna' using errcode = 'P0001';
  end if;
  update public.katalog_fragen f set freigabe = p_freigabe, geaendert = now()
   where f.zielgruppe = p_quelle and f.edition = p_izdanje and f.razina = v_razina and f.aktiv and f.status = 'bereit'
     and f.freigabe is distinct from p_freigabe
     and (not p_freigabe or exists (select 1 from public.katalog_fragen_text t where t.edition = f.edition and t.zielgruppe = f.zielgruppe
                                      and t.code = f.code and t.sprache = v_sprache));
  get diagnostics n = row_count;
  perform public.admin_protokoll_schreiben('katalog', null, case when p_freigabe then 'odobri ' else 'povuci ' end || p_quelle || ' ' || v_razina,
    jsonb_build_object('zielgruppe', p_quelle, 'edition', p_izdanje, 'razina', v_razina, 'freigabe', p_freigabe, 'n', n));
  return n;
end;
$function$;
